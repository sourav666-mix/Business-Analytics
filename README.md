# DeepThought Internship Assignment Submission
### Business Analytics Internship — Target Company Research

---

## Submission Contents

| File | Description | Assignment Part |
|------|-------------|----------------|
| `25_companies_pune.csv` | 25 scored companies (Pune, Specialty Chemicals + Precision Auto + Medical Devices) with full evidence for every criterion | Part A — CSV deliverable |
| `methodology.md` | Research process, sources used, yield analysis, lessons learned | Part A — Methodology document |
| `scoring_pipeline.py` | Python + Playwright + Claude API scoring pipeline for at-scale ICP evaluation | Part A — Code |
| `1000_company_proposal.md` | Full write-up: sourcing methods (Question 1) + 1000-company scale-up plan (Question 2) | Part B — Proposal |
| `README.md` | This file | — |

---

## City and Segment Selection

**City: Pune**

Rationale: Pune is one of India's highest-density clusters for all three target segments:
- **Specialty chemicals:** Multiple Rs.100–500Cr chemistry companies HQ their R&D and leadership in Pune while operating plants in Roha, Mahad, and the Vapi/Ankleshwar corridor.
- **Medical devices:** Growing Hinjawadi/Baner medtech corridor. Sahajanand Medical Technologies (cardiac stents) maintains R&D in Pune.
- **Precision auto components:** Chakan, Bhosari, Pimpri-Chinchwad MIDC — one of India's most concentrated Tier-1 auto supplier zones.

**Segments:**
- Basket A: Specialty chemicals (pharma intermediates, performance chemicals, industrial biotech)
- Basket B: Medical devices (cardiovascular, instrumentation)
- Basket C: Precision auto components (specialty manufactured components)

---

## Key Findings

### Companies that passed (A and B band)

| Company | Score | Segment | Why |
|---------|-------|---------|-----|
| Sudarshan Chemical Industries | 100 | Specialty pigments | Gen-3 INSEAD MD, DSIR R&D, 75+ export countries, SAP |
| Praj Industries | 100 | Biorefinery / SAF | IIT Bombay M.Tech founder, SAF pioneer, PLI tailwind, professional CEO appointed |
| Lumax Industries | 100 | Auto lighting | Toyota Grade-A IATF supplier, SAP, second-gen operator |
| Garware Technical Fibres | 100 | Technical textiles | UHMWPE pioneer, 75+ export countries, Boston University MD |
| Sahajanand Medical Technologies | 100 | Cardiac stents | 50+ patents, USFDA-cleared, MS Mech Eng founder |
| Minda Industries | 100 | Auto electricals | EV switch transition, Toyota/Honda supplier, SAP |
| Ami Organics | 93 | Pharma intermediates | USFDA-compliant, China+1 beneficiary, 22% CAGR |
| Force Motors | 83 | Specialty vehicles | IIT+Stanford MD, defence vehicles, structured operations |
| Hikal Limited | 78 | Pharma intermediates | USFDA/EU-GMP, gen-2 MD, temporary revenue dip |
| Pinnacle Industries | 76 | Auto seating | EV bus supplier, IATF 16949, growing with Olectra/JBM |
| Fermenta Biotech | 73 | Industrial biotech | PhD founder, DSIR, Vitamin B12 by fermentation |
| Kalyani Steels | 68 | Specialty steel | IIT+Duke MD, bearing steel for SKF/Timken |
| Electronica Machine Tools | 63 | EDM machines | Genuine Indian EDM manufacturer, COEP founder |
| Chemi Industries | 51 | Water treatment chemicals | Borderline — needs further research |

### Key patterns in failures

1. **Revenue ceiling violations** (7 companies): Aarti Industries, Bharat Forge, Thermax, Divi's, Zydus, Nuvoco, Serum Institute — strong Federer characteristics but revenue >>Rs.500Cr
2. **PE/MNC ownership** (5 companies): Emcure (Bain), Strides (PE), Sandvik (Swedish MNC), Kistler (Swiss MNC), Suven Pharma (Advent Int'l)
3. **Service companies misidentified as producers** (3 companies): Aragen (CRO), Vimta Labs (testing), generic consulting firms
4. **Insufficient data** (2 companies): Unilab Automation, BEW Engineering — interesting segments but unverifiable DM and no growth signals

---

## How to Use the Scoring Pipeline

```bash
# Install dependencies
pip install playwright anthropic pandas tqdm
playwright install chromium

# Set your Anthropic API key
export ANTHROPIC_API_KEY=your_key_here

# Run on a CSV of company names and websites
python scoring_pipeline.py --input my_companies.csv --output scored.csv
```

Input CSV must have at minimum: `Company Name`, `Website` columns.

The pipeline handles:
- Hard pre-filtering (traders, no-website companies, revenue ceiling from known data)
- Website scraping (multi-page, Playwright, politeness delays)
- Claude Haiku first-pass scoring with JSON output
- Claude Sonnet re-scoring for borderline companies (< 55/100)
- Auto-QA flags for human review (stale evidence, inflation patterns)

---

## Part B Note

**Part B (Sourcing Methods + 1000-Company Proposal)** is in `1000_company_proposal.md`.

The hand-drawn diagram of the 1000-company funnel must be submitted separately in the Internshala chat window (photo of hand-drawn diagram). That is the one element of this submission that cannot be digitally generated — as the assignment correctly notes, it forces you to think through the logic yourself.

---

*Submitted for DeepThought Business Analytics Internship*
