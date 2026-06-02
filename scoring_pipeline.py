"""
DeepThought ICP Scoring Pipeline
=================================
Scrapes company websites and scores them against the Federer ICP criteria
using the Anthropic Claude API.

Usage:
    python scoring_pipeline.py --input companies.csv --output scored_output.csv

Requirements:
    pip install playwright anthropic pandas tqdm
    playwright install chromium
"""

import asyncio
import json
import time
import re
import argparse
import pandas as pd
from tqdm import tqdm
from playwright.async_api import async_playwright
import anthropic

# ─── Configuration ───────────────────────────────────────────────────────────

PAGES_TO_SCRAPE = ["/", "/about", "/about-us", "/leadership", "/team",
                   "/management", "/products", "/services", "/news",
                   "/media", "/press", "/careers", "/contact"]

MAX_TOKENS_PER_COMPANY = 8000  # ~6000 words
PAGE_TIMEOUT_MS = 10_000       # 10 seconds per page
POLITENESS_DELAY_S = 2         # seconds between requests

HAIKU_MODEL  = "claude-haiku-4-5-20251001"   # fast, cheap — first pass
SONNET_MODEL = "claude-sonnet-4-6"            # smarter  — borderline re-score
BORDERLINE_THRESHOLD = 55                     # re-score if total < this

# ─── Hard Pre-Filter ─────────────────────────────────────────────────────────

TRADER_KEYWORDS = ["trading", "traders", "distributors", "importer",
                   "importers", "export house", "reseller"]

def hard_prefilter(row: dict) -> tuple[bool, str]:
    """
    Returns (should_skip, reason).
    If should_skip is True, do not send to AI scoring.
    """
    name = str(row.get("Company Name", "")).lower()
    for kw in TRADER_KEYWORDS:
        if kw in name:
            return True, f"Name contains '{kw}' — likely trader/distributor"

    website = str(row.get("Website", "")).strip()
    if not website or website in ("", "nan", "N/A"):
        return True, "No website — pre-filter reject"

    # Known revenue ceiling violations (from BSE/public data)
    rev_band = str(row.get("Revenue Band", "")).strip()
    if rev_band.startswith(">Rs.500Cr"):
        return True, "Revenue above Rs.500Cr ceiling"

    return False, ""


# ─── Website Scraper ─────────────────────────────────────────────────────────

async def scrape_company(browser, base_url: str) -> str:
    """
    Scrapes multiple pages from a company's website.
    Returns concatenated text, truncated to MAX_TOKENS_PER_COMPANY words.
    """
    if not base_url.startswith("http"):
        base_url = "https://" + base_url

    collected_text = []
    context = await browser.new_context(
        user_agent="Mozilla/5.0 (compatible; ResearchBot/1.0)"
    )
    page = await context.new_page()

    for path in PAGES_TO_SCRAPE:
        url = base_url.rstrip("/") + path
        try:
            await page.goto(url, timeout=PAGE_TIMEOUT_MS, wait_until="domcontentloaded")
            await asyncio.sleep(0.5)
            text = await page.evaluate("() => document.body.innerText")
            if text and len(text.strip()) > 100:
                collected_text.append(f"[PAGE: {url}]\n{text.strip()}")
        except Exception:
            pass  # silently skip failed pages

        await asyncio.sleep(0.3)  # small inter-page delay

    await context.close()

    full_text = "\n\n".join(collected_text)
    # Rough token budget: 1 token ≈ 0.75 words
    word_limit = int(MAX_TOKENS_PER_COMPANY * 0.75)
    words = full_text.split()
    if len(words) > word_limit:
        full_text = " ".join(words[:word_limit]) + "\n[...truncated]"

    return full_text


# ─── ICP Scoring Prompt ───────────────────────────────────────────────────────

SCORING_SYSTEM_PROMPT = """
You are a business analyst scoring Indian manufacturing companies against a specific 
Ideal Customer Profile (ICP) for a B2B execution consulting firm called DeepThought.

The ICP is called the "Federer company":
- Indian specialty manufacturer (NOT a trader, distributor, CRO, or services firm)
- Revenue Rs.50Cr–Rs.500Cr (mid-market MSME)
- Promoter-driven (founder or second-generation family leader in operational control, NOT PE/VC-controlled)
- Differentiated product (technical IP, regulatory approvals, capability moat — NOT commodity)
- Technical or operator decision-maker
- Growth-mode (actively expanding, not wealth-preservation)

You will receive scraped website content for a company. Score each criterion 
as Weak, Moderate, or Strong with specific evidence.

RETURN ONLY valid JSON with no preamble, backticks, or explanation.
"""

SCORING_USER_TEMPLATE = """
Company name: {company_name}
Website: {website}

Scraped website content:
---
{scraped_text}
---

Score this company on the following criteria. Return ONLY a JSON object.

JSON format:
{{
  "C1_manufacturer": {{
    "score": "Strong|Moderate|Weak",
    "evidence": "one sentence of specific evidence",
    "confidence": "high|medium|low"
  }},
  "C3_differentiation": {{
    "score": "Strong|Moderate|Weak",
    "evidence": "one sentence of specific evidence",
    "confidence": "high|medium|low"
  }},
  "C4_dm_quality": {{
    "score": "Strong|Moderate|Weak",
    "evidence": "one sentence of specific evidence",
    "confidence": "high|medium|low"
  }},
  "C5_tailwind": {{
    "score": "Strong|Moderate|Weak",
    "evidence": "one sentence of specific evidence",
    "confidence": "high|medium|low"
  }},
  "C6_growth": {{
    "score": "Strong|Moderate|Weak",
    "evidence": "one sentence of specific evidence",
    "confidence": "high|medium|low"
  }},
  "C7_systems": {{
    "score": "Strong|Moderate|Weak",
    "evidence": "one sentence of specific evidence",
    "confidence": "high|medium|low"
  }},
  "C8_succession": {{
    "score": "Strong|Moderate|Weak",
    "evidence": "one sentence of specific evidence",
    "confidence": "high|medium|low"
  }},
  "overall_verdict": "strong_pass|pass|borderline|fail",
  "verdict_reason": "one sentence summarizing the key reason for this verdict",
  "disqualifier": "none|pe_controlled|mnc_subsidiary|revenue_above_ceiling|trader_distributor|service_company|generic_pharma|no_activity"
}}
"""

SCORE_MAP = {"Strong": 1.0, "Moderate": 0.5, "Weak": 0.0}
CRITERION_WEIGHTS = {
    "C3_differentiation": 20,
    "C4_dm_quality":      15,
    "C5_tailwind":        15,
    "C6_growth":          15,
    "C7_systems":         20,
    "C8_succession":      15,
}

def calculate_federer_score(criteria_scores: dict) -> tuple[int, str]:
    """
    Calculates total Federer score (out of 100) and band.
    """
    total = 0
    for criterion, weight in CRITERION_WEIGHTS.items():
        raw = criteria_scores.get(criterion, {}).get("score", "Weak")
        total += int(SCORE_MAP.get(raw, 0) * weight)

    if total >= 80:
        band = "A — Strong Federer"
    elif total >= 60:
        band = "B — Probable Federer"
    elif total >= 40:
        band = "C — Borderline"
    else:
        band = "D — Not ICP"

    return total, band


# ─── Auto-QA Flags ─────────────────────────────────────────────────────────

def auto_qa_flags(result: dict) -> list[str]:
    """
    Returns a list of QA flags for human review.
    """
    flags = []

    c3 = result.get("C3_differentiation", {})
    if c3.get("score") in ("Strong", "Moderate"):
        evidence = c3.get("evidence", "").lower()
        if ("iso 9001" in evidence or "iso 14001" in evidence) and \
           "usfda" not in evidence and "patent" not in evidence and \
           "dsir" not in evidence:
            flags.append("C3-FLAG: only baseline certifications cited, not differentiating")

    c4 = result.get("C4_dm_quality", {})
    if c4.get("score") == "Strong" and c4.get("confidence") == "low":
        flags.append("C4-FLAG: Strong score but low confidence — verify DM background")

    c6 = result.get("C6_growth", {})
    evidence = c6.get("evidence", "")
    year_matches = re.findall(r'\b(201[0-9]|202[012])\b', evidence)
    if year_matches:
        flags.append(f"C6-FLAG: evidence references old year(s) {year_matches} — may be stale")

    c7 = result.get("C7_systems", {})
    if c7.get("score") in ("Strong", "Moderate"):
        ev = c7.get("evidence", "").lower()
        systems_named = any(s in ev for s in ["sap", "oracle", "erp", "tally prime",
                                               "microsoft dynamics", "busy", "mes", "qms"])
        if not systems_named:
            flags.append("C7-FLAG: systems claim without named software — verify")

    return flags


# ─── Claude API Call ─────────────────────────────────────────────────────────

def score_with_claude(client: anthropic.Anthropic, company_name: str,
                      website: str, scraped_text: str,
                      model: str = HAIKU_MODEL) -> dict:
    """
    Sends scraped text to Claude and returns parsed JSON scores.
    """
    prompt = SCORING_USER_TEMPLATE.format(
        company_name=company_name,
        website=website,
        scraped_text=scraped_text[:12000],  # extra safety trim
    )

    response = client.messages.create(
        model=model,
        max_tokens=1000,
        system=SCORING_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}]
    )

    raw_text = response.content[0].text.strip()
    # Strip markdown code fences if present
    raw_text = re.sub(r"^```json|```$", "", raw_text, flags=re.MULTILINE).strip()

    return json.loads(raw_text)


# ─── Main Pipeline ────────────────────────────────────────────────────────────

async def run_pipeline(input_csv: str, output_csv: str):
    df = pd.read_csv(input_csv)
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env
    results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        for _, row in tqdm(df.iterrows(), total=len(df), desc="Scoring companies"):
            company_name = str(row.get("Company Name", "Unknown"))
            website      = str(row.get("Website", "")).strip()

            result_row = {
                "Company Name": company_name,
                "Website":      website,
                "City":         row.get("City", ""),
                "Segment":      row.get("Segment", ""),
            }

            # Step 1: Hard pre-filter
            skip, skip_reason = hard_prefilter(row.to_dict())
            if skip:
                result_row.update({
                    "Federer Score": 0,
                    "Score Band":    "D — Auto-disqualify",
                    "Verdict":       "Fail — Pre-filter",
                    "Verdict Reason": skip_reason,
                    "QA Flags":      "",
                })
                results.append(result_row)
                continue

            # Step 2: Scrape website
            try:
                scraped_text = await scrape_company(browser, website)
                await asyncio.sleep(POLITENESS_DELAY_S)
            except Exception as e:
                result_row.update({
                    "Federer Score": 0,
                    "Score Band":    "D — Scrape failed",
                    "Verdict":       "Fail — Could not scrape website",
                    "Verdict Reason": str(e),
                    "QA Flags":      "",
                })
                results.append(result_row)
                continue

            if len(scraped_text.strip()) < 300:
                result_row.update({
                    "Federer Score": 0,
                    "Score Band":    "D — Placeholder site",
                    "Verdict":       "Fail — Website appears to be placeholder or empty",
                    "Verdict Reason": "Scraped text too short (< 300 chars) — likely a parked domain",
                    "QA Flags":      "",
                })
                results.append(result_row)
                continue

            # Step 3: AI scoring (Haiku first pass)
            try:
                ai_result = score_with_claude(client, company_name, website,
                                              scraped_text, model=HAIKU_MODEL)
                time.sleep(0.5)  # rate limit buffer
            except Exception as e:
                result_row.update({
                    "Federer Score": 0,
                    "Score Band":    "Error",
                    "Verdict":       f"Scoring error: {e}",
                    "Verdict Reason": str(e),
                    "QA Flags":      "API-ERROR",
                })
                results.append(result_row)
                continue

            # Check for disqualifier
            disqualifier = ai_result.get("disqualifier", "none")
            if disqualifier != "none":
                result_row.update({
                    "Federer Score": 0,
                    "Score Band":    "D — Auto-disqualify",
                    "Verdict":       f"Fail — {disqualifier}",
                    "Verdict Reason": ai_result.get("verdict_reason", ""),
                    "QA Flags":      "",
                    **{k: v.get("score", "") for k, v in ai_result.items()
                       if isinstance(v, dict) and "score" in v},
                })
                results.append(result_row)
                continue

            # Step 4: Calculate score
            federer_score, score_band = calculate_federer_score(ai_result)

            # Step 5: Sonnet re-score if borderline
            if federer_score < BORDERLINE_THRESHOLD:
                try:
                    ai_result = score_with_claude(client, company_name, website,
                                                  scraped_text, model=SONNET_MODEL)
                    federer_score, score_band = calculate_federer_score(ai_result)
                    result_row["Re-scored With Sonnet"] = True
                    time.sleep(1.0)
                except Exception:
                    pass  # keep Haiku result if Sonnet fails

            # Step 6: Auto-QA flags
            qa_flags = auto_qa_flags(ai_result)

            # Build output row
            for criterion in CRITERION_WEIGHTS:
                crit_data = ai_result.get(criterion, {})
                result_row[f"{criterion}_score"]      = crit_data.get("score", "")
                result_row[f"{criterion}_evidence"]   = crit_data.get("evidence", "")
                result_row[f"{criterion}_confidence"] = crit_data.get("confidence", "")

            result_row.update({
                "Federer Score": federer_score,
                "Score Band":    score_band,
                "Verdict":       ai_result.get("overall_verdict", ""),
                "Verdict Reason": ai_result.get("verdict_reason", ""),
                "QA Flags":      " | ".join(qa_flags) if qa_flags else "",
            })
            results.append(result_row)

        await browser.close()

    out_df = pd.DataFrame(results)
    out_df.to_csv(output_csv, index=False)
    print(f"\n✅ Done. {len(out_df)} companies scored. Output: {output_csv}")

    # Summary stats
    band_counts = out_df["Score Band"].value_counts()
    print("\n── Score Band Summary ──")
    print(band_counts.to_string())
    flagged = out_df[out_df["QA Flags"].str.len() > 0]
    print(f"\n── QA Flags: {len(flagged)} companies flagged for human review ──")


# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="DeepThought ICP Scoring Pipeline")
    parser.add_argument("--input",  default="companies_raw.csv",
                        help="Input CSV with Company Name, Website columns")
    parser.add_argument("--output", default="scored_output.csv",
                        help="Output CSV with full ICP scores")
    args = parser.parse_args()

    asyncio.run(run_pipeline(args.input, args.output))
