# Part B: Proposal — 1000 ICP-Qualified Companies in One Month
### DeepThought Business Analytics Internship — Sourcing Strategy + Scale-Up Proposal

---

## Part B — Question 1: Sourcing Methods for the Federer Profile

How I would find Federer-profile companies across India beyond Google search:

---

### Method 1: DSIR-Recognized In-House R&D Units List

**What it is:** The Department of Scientific and Industrial Research maintains a public register of companies with approved in-house R&D units. The list is downloadable as a PDF/Excel from dsir.gov.in and contains ~3,000+ companies.

**Why it works for this ICP specifically:**
DSIR recognition directly pre-filters for two Federer criteria: C3 (differentiation — the company invested in R&D, implying non-commodity thinking) and C4 (decision-maker quality — someone had to champion and set up R&D infrastructure). A company that pursued DSIR recognition has already demonstrated the "we build in-house" mindset that defines a Federer company.

**How to extract:** Download the DSIR list. Filter to manufacturing sectors by SIC/NIC code. Cross-reference with city tags to identify target geographies. Map to websites via Google.

**Expected yield:** High quality, moderate quantity. ~800–1,000 companies nationally after filtering to target segments. False positive rate is low because DSIR recognition requires actual R&D activity.

**Limitation:** Skews toward established companies that know about DSIR. Newer growth-phase companies (founded post-2015) may not have applied yet. Also heavy pharma bias — DSIR is widely known in pharma but less used in auto components or technical textiles.

---

### Method 2: Industry Expo Exhibitor Directories

**What it is:** Every major Indian industry expo publishes an exhibitor directory. Relevant expos for Federer ICP:

| Expo | Segment | Cadence |
|------|---------|---------|
| CPHI India | Pharma intermediates, APIs, excipients | Annual (Dec) |
| BioAsia | Biotech, life sciences, biopharma | Annual (Feb, Hyderabad) |
| Aero India | Defence electronics, aerospace | Biennial (Bangalore) |
| IMTEX | Machine tools, precision engineering | Biennial (Bangalore) |
| Chemtech | Specialty chemicals, process equipment | Biennial (Mumbai) |
| Agri Intex | Agri-inputs, hybrid seeds, biofertilizers | Annual (Coimbatore) |
| DMAI (Defence) | Defence manufacturing, indigenization | Annual |
| Plastivision India | Performance polymers, specialty plastics | Annual |

**Why it works for this ICP:** Exhibiting at a trade expo is a C6 growth signal — paying Rs.2–10 lakh for a booth signals growth-mode orientation. Expo exhibitors also self-segment by industry, saving classification time. BioAsia exhibitors are almost entirely specialty biotech/life sciences; IMTEX exhibitors are precision engineering manufacturers.

**How to extract:** Most expo websites have searchable or downloadable exhibitor directories. For past expos (2–3 years back), use the Wayback Machine (archive.org) to access archived exhibitor pages. Python scraper with BeautifulSoup handles most directory structures.

**Expected yield:** ~600–800 companies across 7–8 expos, after deduplication. High-quality — exhibitors are almost by definition producers (E1 pass).

**Limitation:** Biased toward companies that can afford and justify expo participation. Very small companies (Rs.10–30Cr) may not attend expos.

---

### Method 3: USFDA / EU-GMP / WHO-GMP Facility Registries

**What it is:** Regulatory agencies publish public lists of approved manufacturing facilities.
- **USFDA:** searchable at accessdata.fda.gov/scripts/iceci/inspection_references/isei/
- **EU-GMP:** EudraGMDP database — eudragmdp.ema.europa.eu
- **WHO-GMP prequalification:** extranet.who.int/prequal/

**Why it works:** Regulatory approval is a triple pre-filter:
1. C1 (Producer) — you cannot get USFDA/EU-GMP without a physical manufacturing facility
2. C3 (Differentiation) — commodity manufacturers don't pursue international regulatory approvals
3. C5 (Tailwind) — USFDA/EU-GMP approved facilities have export orientation to regulated markets

This is arguably the single highest-signal filter for pharma/biotech ICP companies.

**How to extract:** All three databases are searchable by country (India). Export results, filter to Indian companies, exclude the obvious large players (Sun, Cipla, Dr. Reddy's). Remaining list is heavily concentrated in the Rs.50–500Cr specialty band.

**Expected yield:** ~400–500 companies after filtering to MSME band.

**Limitation:** Heavily pharma and chemicals biased. Does not capture defence, medical devices, auto components, or agri-inputs well. Need to combine with other sources.

---

### Method 4: MCA (Ministry of Corporate Affairs) Filings by NIC Code

**What it is:** MCA maintains a public database of all registered Indian companies. Key fields: company name, NIC code (industry classification), city/state, paid-up capital (size proxy), director names and DINs.

**Why it works:** NIC codes allow filtering to specific manufacturing sub-segments. Director DINs link to individual profiles — giving you the DM name directly. Paid-up capital is a rough size proxy (higher paid-up capital generally correlates with larger manufacturing companies).

**How to extract:**
- Direct MCA portal (mca.gov.in) allows company search but not bulk export.
- Third-party data providers: **Tofler** (tofler.in), **Zauba Corp** (zaubacorp.com), **Tracxn** (for startups), **Crunchbase India** — these aggregate MCA data with financial summaries.
- Most powerful: **Antigravity** can query MCA data by NIC code + city + capital range, returning bulk results.

**Specific NIC codes to target:**
- 20119 (specialty organic chemicals)
- 21001-21009 (pharma, filtered to non-generic)
- 26601-26609 (medical/surgical instruments)
- 29101-29299 (auto components — specific sub-codes for precision machining)
- 28111-28990 (machinery manufacturing — machine tools, industrial equipment)

**Expected yield:** ~1,000–1,500 raw results, but 60–70% will be dormant, tiny, or mis-classified. After filtering by paid-up capital (>Rs.1Cr), filing recency (filed last 2 years), and website discovery, ~300–500 usable candidates.

**Limitation:** Very noisy. NIC codes are self-reported by company secretaries and are frequently wrong. "Trading" companies sometimes file under manufacturing codes. Requires heavy post-processing.

---

### Method 5: Industry Association Member Directories

**What it is:** Industry associations publish member directories that often include company names, product categories, and contact details.

**High-value associations for Federer ICP:**

| Association | Segment | Notes |
|-------------|---------|-------|
| IDMA (Indian Drug Manufacturers' Assoc) | Pharma manufacturing | Member list includes small specialty pharma |
| BDMA (Bulk Drug Manufacturers' Assoc) | API/intermediates manufacturers | Segment-specific, high precision |
| ACMA (Auto Component Manufacturers' Assoc) | Auto components | 700+ member companies |
| ELCINA (Electronics Component Industries) | Electronic components, sensors | PCB, sensors, instruments manufacturers |
| TAGMA (Tool, Alloy & Die Mfg Assoc) | Precision tooling | Die/mould manufacturers — precision engineering |
| Seed Association of India | Hybrid seeds, agri-inputs | Structured member list by segment |
| Indian Biotech Association | Biotech manufacturers | Includes specialty enzymes and fermentation |
| MTAI (MedTech Association of India) | Medical devices | Increasingly active |

**How to extract:** Association websites often have a searchable "Find a Member" directory. Scrape or manually extract. Some require membership or fee.

**Expected yield:** ~500–700 companies across 6–8 associations, with significant overlap with expo and DSIR lists.

---

### Method 6: Inverted LinkedIn Search (DM-First Discovery)

**What it is:** Instead of finding companies and checking if the DM is technical, start with technical DMs and trace back to their company.

**LinkedIn Sales Navigator filters:**
- Geography: target cities (Pune, Ahmedabad, Hyderabad, Chennai, etc.)
- Industry: Manufacturing (sub-sectors), Chemicals, Medical Devices, Defense
- Company size: 50–500 employees
- Seniority: Owner, Partner, CXO, Founder
- Keyword: "IIT" OR "PhD" OR "DRDO" OR "ex-ISRO" OR "SAP" OR "ERP"

**Why it works:** This directly surfaces C4-qualified DMs. If their company turns out to be a specialty manufacturer, the ICP is already 40–50% confirmed.

**Limitation:** LinkedIn data is self-reported. Indian MSME founders often have incomplete or outdated profiles. Company size and industry classifications are unreliable for small private companies.

---

### Method 7: State Industrial Development Corporation (SIDC) Directories

**What it is:** Each state has an industrial development corporation that maintains a directory of companies in its MIDC/industrial estates.
- Maharashtra: MIDC (midc.maharashtra.gov.in) — searchable directory by location and industry
- Gujarat: GIDC (gidc.gov.in)
- Telangana: TSIIC (tsiic.telangana.gov.in)
- Tamil Nadu: TIDCO/SIPCOT

**Why it works:** MIDC/GIDC listings are almost exclusively manufacturers — companies in industrial estates are, by definition, producers (strong E1 signal). The directory includes company name, industry, and registered address. Searching by MIDC zone (e.g., Chakan MIDC = auto components, Bhosari MIDC = precision engineering) gives pre-segmented company lists.

**Limitation:** Registered address in an MIDC ≠ active company. Many companies in state directories are dormant or very small. Requires website discovery and activity verification.

---

## Part B — Question 2: The 1000-Company Proposal

**Goal:** Build a verified list of 1,000 ICP-qualified companies (genuine Federer-profile) within 30 calendar days.

---

### The Funnel Logic

Starting assumption from Part A: ~30% yield. To get 1,000 verified passes, need to start with ~3,500–4,000 companies.

```
Source universe: ~4,000 companies
        ↓ Hard pre-filters (auto-reject: traders, revenue ceiling, no website)
Screened pool: ~2,500 companies
        ↓ Automated AI scoring (Claude Haiku first pass)
First-pass qualified: ~1,300–1,500 companies
        ↓ Human QA (borderline + low-confidence flags)
Final verified list: 1,000 companies
```

---

### Week 1: Build the Source Universe (Days 1–7)

The first week is entirely sourcing — no scoring yet. Output: a master spreadsheet of ~4,000 companies with name, city, rough segment tag, and website URL.

**Day 1–2: Structured data sources (fastest)**
- Download DSIR recognized R&D units list from dsir.gov.in. Parse PDF/Excel. Tag by city and manufacturing segment. Estimated: ~1,000 companies after filtering.
- Download BSE SME + NSE Emerge sector-wise company lists. Filter to target manufacturing sectors. Estimated: ~500 companies in Rs.50–500Cr band.
- Pull USFDA India facility list + WHO-GMP prequalification. Estimated: ~400 companies after excluding large pharma.

**Day 2–3: Scraping expo exhibitor directories**
- Build Python scrapers (BeautifulSoup/Playwright) for: CPHI India, BioAsia, IMTEX, Chemtech, Aero India, IMTEX, Agri Intex exhibitor pages.
- Archive.org for past 2–3 years of each expo (to capture growth companies that attended recently).
- Expected: ~700 companies across 8 expos.

**Day 3–4: Association member directories**
- Scrape ACMA, ELCINA, TAGMA, IDMA, MTAI, Seed Association of India directories.
- Expected: ~500 companies.

**Day 4–5: MCA data via Antigravity**
- Query by NIC code + city cluster + paid-up capital > Rs.50 lakh.
- Focus on NIC codes for: specialty chemicals, pharma (non-bulk), precision machinery, auto components, medical devices, biotech.
- Filter to active companies (filed MCA return in last 2 years).
- Expected: ~800 companies, but 50% will require manual cleaning.

**Day 5–6: MIDC/GIDC/TSIIC directory scraping**
- Scrape state industrial directories for top 8 cities.
- Expected: ~400 new companies not in other sources.

**Day 6–7: Deduplication, cleaning, and website discovery**
- Fuzzy match company names across all sources (Python `fuzzywuzzy` library, Levenshtein distance threshold = 85%).
- For companies without a website URL: run automated Google search `{company name} {city} -linkedin -justdial` to discover website.
- After deduplication: ~4,000 unique companies with ~60% having confirmed websites.
- For remaining 40% without websites: apply hard pre-filter (no website = auto-reject, per assignment criteria).

**Week 1 Output:** ~4,000 company universe. ~2,500 with confirmed websites.

---

### Week 2–3: Automated ICP Scoring (Days 8–19)

**Day 8–9: Build and test the scraper**
- Tool: Python + Playwright (handles JavaScript-rendered sites)
- Pages to scrape per company: `/`, `/about`, `/about-us`, `/leadership`, `/team`, `/products`, `/news`, `/careers`, `/contact`
- Concatenate to ~8,000 tokens maximum
- Apply politeness: 2-second delay between requests, respect robots.txt
- Test on 50 companies. Debug edge cases: redirect chains, login walls, JS-heavy SPAs.

**Day 10: Build and calibrate the scoring pipeline**

Scoring prompt architecture (Claude Haiku first pass):

```
System: You are a business analyst scoring Indian manufacturing companies 
against a specific ICP (Ideal Customer Profile) for a B2B consulting firm.
Score each criterion as Weak (0), Moderate (half weight), or Strong (full weight).
Return ONLY a JSON object with no preamble.

Criteria to score:
- C1_manufacturer: Is this company a manufacturer/producer (not trader/CRO/distributor)?
- C3_differentiation: Does it have IP moat, regulatory approvals, or capability moat?
- C4_dm_quality: Is the founder/MD a scientist, IIT/NIT graduate, or demonstrated operator?
- C5_tailwind: Is the sector growing (PLI, China+1, export demand, government push)?
- C6_growth: Evidence of expansion, hiring, new certifications, financial growth?
- C7_systems: SAP/ERP, structured quality systems, digital infrastructure?
- C8_succession: Gen-2 leadership, professional managers, structured board?

For each criterion, also return:
- evidence: 1 sentence of specific evidence from the website text
- confidence: "high" / "medium" / "low"
- score: "Strong" / "Moderate" / "Weak"

Website content: {scraped_text}
```

Calibration: Run on 15 companies from Part A (where ground truth scores are known). Target: 12/15 correct. If accuracy < 12/15, adjust prompt and re-run.

**Day 11–17: Run scraper on full universe**
- 4 parallel Playwright workers
- ~30 seconds/company with politeness delays
- ~4,000 companies × 30 seconds ÷ 4 workers = ~8 hours of compute time
- Run overnight, monitor for rate limiting

**Day 14–17: Run Haiku scoring on all scraped companies**
- ~3 seconds/company for Haiku
- Cost: ~Rs.0.40/company × 3,500 companies (excluding pre-filter rejects) = ~Rs.1,400

**Hard pre-filter before AI scoring (saves ~Rs.400 in API costs):**
- No website found after Google search attempt → reject
- Website has < 3 pages or < 500 characters total → parked/placeholder → reject
- Company name contains "Trading", "Import", "Distribution", "Export" (string match) → reject
- Revenue confirmed > Rs.500Cr from BSE/NSE data → reject

Expected post-pre-filter: ~2,500 companies proceed to AI scoring.

**Day 17–18: Sonnet re-scoring on borderlines**
- Flag: total Federer score between 40–55, any criterion with confidence = "low"
- Re-score ~500 borderline companies with Claude Sonnet for better judgment
- Cost: ~Rs.3.50/company × 500 = ~Rs.1,750

**Day 19: First-pass results**
Expected: ~1,300–1,500 companies score Band A or B. ~400–500 flagged for human QA.

---

### Week 3–4: Human QA and Final Assembly (Days 19–30)

**Known AI scoring failure modes and how to catch them:**

| Failure Mode | Auto-QA Rule to Catch It |
|-------------|--------------------------|
| C3 inflation: LLM scores ISO 9001 as differentiation | Flag any company where C3 evidence mentions ONLY "ISO 9001" or "ISO 14001" |
| C4 false positive: Any engineering degree = strong | Flag where C4 evidence is "B.Tech" from unspecified institution with no operator evidence |
| C6 false positive: Old press clipping = growth | Flag any C6 evidence referencing an article older than January 2023 |
| C7 inflation: "uses technology" = ERP | Flag where C7 evidence doesn't mention a specific system name (SAP, Oracle, Tally PRIME, Busy) |
| C1 false negative: "Solutions" language hides manufacturer | Manually review any company where C1 = Weak but website mentions "plant", "facility", "production" |

**Day 19–20: Run auto-QA flags programmatically**
Output: ~400–500 flagged companies requiring human review. ~800–1,000 clean strong-pass companies.

**Day 20–25: Human QA on flagged companies**
- Target: 3–4 minutes per company
- Process: Open website, verify 2–3 key claims, adjust scores if needed, mark as Accept / Reject / Reclassify
- ~400 companies × 3.5 min = ~24 hours total → 5 hours/day × 5 days = feasible

**Day 24–25: Spot-check clean strong-pass companies**
- Random sample of 50 clean strong-pass companies
- Open website and verify top 3 scoring claims
- Target: 47/50 verified (94% accuracy on clean tier)

**Day 26–27: Final assembly**
- Combine: clean strong-pass (~800) + QA-verified pass (~300)
- Deduplicate (CIN number matching for listed companies, fuzzy name matching for others)
- Trim to 1,000 verified companies

**Day 27–29: Enrich top 200 with personalization hooks**
- Top 200 by Federer score
- For each: one specific, verifiable, recent detail for Line 1 of outreach email
- Target: specific event (new plant, certification, recent hire, product launch) from last 12 months

**Day 30: Buffer and delivery**
- Final QA check on master CSV
- Verify all 25 required fields populated for all 1,000 companies
- Deliver master CSV + methodology + code repository

---

### Weekly Summary

| Week | Focus | Output |
|------|-------|--------|
| 1 | Source universe | ~4,000 companies with name, city, segment, website |
| 2 | Scraping + hard pre-filter | ~2,500 companies scraped |
| 2–3 | AI scoring (Haiku + Sonnet) | ~1,300–1,500 first-pass qualified |
| 3 | Auto-QA flags | ~800–1,000 clean passes + ~400–500 flagged |
| 3–4 | Human QA | ~300 additional verified passes |
| 4 | Assembly + enrichment | 1,000 final companies, top 200 with personalization hooks |

---

### Expected Yield at Each Stage

| Stage | Input | Expected Output | Yield |
|-------|-------|----------------|-------|
| Source universe | All sources | 4,000 companies | 100% |
| Hard pre-filter | 4,000 | 2,500 | 63% |
| Scraping (website found) | 2,500 | 2,200 | 88% |
| AI first-pass scoring | 2,200 | 1,350 (Band A or B) | 61% |
| Sonnet re-score (borderlines) | 500 borderlines | 300 additional passes | 60% |
| Human QA (flagged) | 500 flagged | 300 verified passes | 60% |
| Final deduplicated list | ~1,650 | **1,000 verified** | 61% of scored |
| Overall funnel | 4,000 | **1,000** | **25%** |

The 25% overall funnel yield is slightly below the 30% stated in the assignment, which assumes better data quality. The gap is explained by the noise in MCA and state directory sources. If the source universe were limited to expo exhibitor lists and DSIR + BSE lists only (higher quality), yield would be 30–35% but universe size would be ~2,500 instead of 4,000. The approach above optimizes for universe size with a lower but still achievable yield.

---

### Tools and Budget

| Tool | Purpose | Cost Estimate |
|------|---------|--------------|
| Claude Haiku API | First-pass scoring: ~2,500 companies | ~Rs.1,400 |
| Claude Sonnet API | Borderline re-scoring: ~500 companies | ~Rs.1,750 |
| Python + Playwright | Website scraping (open source) | Free |
| Antigravity | MCA data extraction | Licence provided |
| LinkedIn Sales Navigator | DM enrichment | Licence provided |
| GitHub Copilot | Code assistance | Licence provided |
| Tofler / Zauba Corp | Financial cross-reference | ~Rs.2,000 (spot lookups) |
| Google Sheets + PostgreSQL | Data storage and QA tracking | Free |
| **Total AI + data cost** | | **~Rs.5,200** |

---

### Risk Mitigation

| Risk | Mitigation Strategy |
|------|-------------------|
| Yield drops below 20% | Expand universe: add SIDC directories for 5 more states, add CHEMTECH and Petrotech exhibitor lists, use Google Maps scraping for industrial zones |
| Scraper blocked at scale | Rotate user agents, add 2–5s random delays, use residential proxy for critical sites. Fall back to manual for top-100 priority companies |
| AI scoring accuracy < 75% | Re-tune prompt on expanded calibration set (30 companies). Split scoring: Haiku for C1/C5 (factual), Sonnet for C3/C4/C6/C7 (judgment) |
| QA bottleneck (> 600 flagged) | Tighten auto-QA rules to reduce human load. Prioritize flagged companies that have scores of 50+ (borderline passes rather than borderline fails) |
| Deduplication errors | CIN number matching is definitive for listed companies. For private companies: fuzzy name + city match, with manual check of top 50 suspected duplicates |

---

### What Makes This Different From a Bulk Dump

The critical difference between a 1,000-company ICP list and a 1,000-company name dump:

1. **Every company has evidence-backed criterion scores** — not just "seems like a fit"
2. **Fails are documented** — the 3,000 companies that didn't make the list are also logged with reasoning, creating institutional knowledge
3. **Confidence flags** — borderline companies are flagged, not hidden inside the list
4. **Personalization hooks** — top 200 have a specific, verifiable first-line hook for outreach, making the list immediately usable for sales
5. **Source attribution** — each company's data source is tracked, enabling future sourcing investment to focus on the highest-yield channels

The list is designed to be used, not just delivered.
