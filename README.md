# Vendor Due Diligence Tool

## Problem Statement

Small businesses in India — especially MSMEs and startups — face real risks when onboarding new vendors or suppliers. Paid due diligence services (like Dun & Bradstreet, Creditsafe, or professional CA reports) cost anywhere from ₹5,000 to ₹50,000 per vendor check, making them unaffordable for most SMEs. Yet the consequences of onboarding a fraudulent or non-existent supplier can be severe: financial loss, GST fraud exposure, or supply chain disruption.

This tool solves that problem by automating basic vendor verification using publicly available Indian company data — primarily the MCA (Ministry of Corporate Affairs) registry — and scoring each vendor on a 0–100 risk scale, completely free.

---

## What It Does

1. **MCA Registry Lookup** — Verifies the company's CIN (Corporate Identification Number), active status, directors, incorporation date, and registered office from MCA records.
2. **Web Presence Check** — Confirms the vendor has an official website, LinkedIn profile, or industry affiliation.
3. **Negative Signal Detection** — Flags any public complaints, legal notices, or regulatory issues found in the public domain.
4. **Risk Scoring (0–100)** — Assigns a composite score based on data completeness and quality.
5. **Classification** — Categorises each vendor as:
   - **Verified** (≥ 70): Sufficient evidence of legitimacy
   - **Review Required** (40–69): Partial data; manual follow-up recommended
   - **Insufficient Evidence** (< 40): Too little data; high caution advised
6. **Excel Report** — Generates a 3-sheet colour-coded Excel file for easy review.

---

## How to Run

### Prerequisites

- Python 3.10 or above
- pip

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the demo

```bash
python main.py --demo
```

This evaluates 12 pre-loaded Indian companies (including Infosys, TCS, Wipro, HDFC Bank, Zomato, and two smaller/unknown companies) and saves the Excel report to the `output/` folder.

### Run tests

```bash
pytest tests/test_classifier.py -v
```

---

## Project Structure

```
vendor-due-diligence-tool/
│
├── config.py                  # Scoring weights + MCA/web pre-loaded database
├── main.py                    # Orchestrator with progress bar & terminal output
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── mca_lookup.py          # MCA registry lookup (exact + partial match)
│   ├── web_researcher.py      # Web/LinkedIn/affiliation check
│   ├── risk_classifier.py     # Scoring and classification engine
│   └── report_builder.py      # 3-sheet colour-coded Excel + CSV log generator
│
├── tests/
│   └── test_classifier.py     # 9 unit tests for scoring/classification logic
│
└── output/                    # Generated reports saved here (git-ignored)
    ├── vendor_due_diligence_report.xlsx
    └── audit_log.csv
```

---

## Tech Stack

| Component | Library |
|---|---|
| Data manipulation | pandas |
| Excel generation | openpyxl |
| HTTP requests | requests |
| HTML parsing | beautifulsoup4 |
| Unit testing | pytest |

---

## Scoring Weights

| Signal | Points |
|---|---|
| CIN confirmed in MCA | 25 |
| Company status is Active | 20 |
| Directors on record | 15 |
| Incorporation date available | 10 |
| Registered office address available | 10 |
| Web presence (website / LinkedIn) | 10 |
| No negative signals in public domain | 10 |
| **Total** | **100** |

---

## Future Improvements

- [ ] Live MCA API integration via the official MCA21 portal
- [ ] GST verification via the GSTIN public search API
- [ ] Company court case lookup (eCourts public data)
- [ ] Automated web scraping for news/negative signals
- [ ] Bulk CSV upload of vendor lists for batch processing
- [ ] WhatsApp/email report delivery for non-technical users
- [ ] Director DIN (Director Identification Number) cross-check
- [ ] EPFO/ESIC compliance check for labour law signals
- [ ] Dashboard UI (Streamlit or Flask) for non-technical users
- [ ] Historical score tracking to detect sudden changes

---

## Disclaimer

This tool uses pre-loaded public data for demonstration purposes. The MCA CIN numbers and company details are real, sourced from the public MCA portal. Always complement this tool with manual verification before making high-value vendor decisions.
