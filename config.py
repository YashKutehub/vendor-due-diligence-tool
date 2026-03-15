"""
Central configuration: scoring weights and the pre-loaded MCA company database.
"""

# ---------------------------------------------------------------------------
# Scoring weights (must sum to 100)
# ---------------------------------------------------------------------------
SCORING_WEIGHTS = {
    "cin_verified": 25,        # CIN found and matches MCA records
    "active_status": 20,       # Company status is Active
    "directors_found": 15,     # At least one director on record
    "incorporation_date": 10,  # Incorporation date available
    "registered_office": 10,   # Registered office address available
    "web_presence": 10,        # Website or LinkedIn found
    "no_negative_signals": 10, # No legal/fraud flags in public domain
}

CLASSIFICATION_THRESHOLDS = {
    "verified": 70,           # >= 70  → Verified
    "review_required": 40,    # 40-69  → Review Required
    # < 40                    → Insufficient Evidence
}

# ---------------------------------------------------------------------------
# Pre-loaded MCA database — real Indian companies with actual CIN numbers
# ---------------------------------------------------------------------------
MCA_DATABASE = {
    "INFOSYS LIMITED": {
        "cin": "L85110KA1981PLC013115",
        "status": "Active",
        "incorporation_date": "1981-07-02",
        "registered_office": "Electronics City, Hosur Road, Bengaluru, Karnataka – 560100",
        "directors": [
            "Nandan M. Nilekani",
            "Salil S. Parekh",
            "U B Pravin Rao",
        ],
        "authorized_capital": "500 Crore",
        "paid_up_capital": "415 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "Software development and IT services",
    },
    "WIPRO LIMITED": {
        "cin": "L32102KA1945PLC020800",
        "status": "Active",
        "incorporation_date": "1945-12-29",
        "registered_office": "Doddakannelli, Sarjapur Road, Bengaluru, Karnataka – 560035",
        "directors": [
            "Rishad A. Premji",
            "Thierry Delaporte",
            "M. Sanaulla Khan",
        ],
        "authorized_capital": "600 Crore",
        "paid_up_capital": "547 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "IT, consulting and business process services",
    },
    "TATA CONSULTANCY SERVICES LIMITED": {
        "cin": "L22210MH1995PLC084845",
        "status": "Active",
        "incorporation_date": "1995-01-19",
        "registered_office": "9th Floor, Nirmal Building, Nariman Point, Mumbai, Maharashtra – 400021",
        "directors": [
            "N. Chandrasekaran",
            "K. Krithivasan",
            "Rajesh Gopinathan",
        ],
        "authorized_capital": "750 Crore",
        "paid_up_capital": "367 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "IT services, consulting and business solutions",
    },
    "HCL TECHNOLOGIES LIMITED": {
        "cin": "L74140DL1991PLC046369",
        "status": "Active",
        "incorporation_date": "1991-11-12",
        "registered_office": "806, Siddharth, 96 Nehru Place, New Delhi – 110019",
        "directors": [
            "Roshni Nadar Malhotra",
            "C. Vijayakumar",
            "Shiv Nadar",
        ],
        "authorized_capital": "700 Crore",
        "paid_up_capital": "272 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "IT and IT-enabled services",
    },
    "TECH MAHINDRA LIMITED": {
        "cin": "L64200MH1986PLC041370",
        "status": "Active",
        "incorporation_date": "1986-10-24",
        "registered_office": "Gateway Building, Apollo Bunder, Mumbai, Maharashtra – 400001",
        "directors": [
            "Anand G. Mahindra",
            "C. P. Gurnani",
            "Mohit Joshi",
        ],
        "authorized_capital": "250 Crore",
        "paid_up_capital": "97 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "IT services and solutions",
    },
    "RELIANCE INDUSTRIES LIMITED": {
        "cin": "L17110MH1973PLC019786",
        "status": "Active",
        "incorporation_date": "1973-05-08",
        "registered_office": "3rd Floor, Maker Chambers IV, 222, Nariman Point, Mumbai, Maharashtra – 400021",
        "directors": [
            "Mukesh D. Ambani",
            "Hital R. Meswani",
            "Nikhil R. Meswani",
        ],
        "authorized_capital": "14000 Crore",
        "paid_up_capital": "6766 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "Petrochemicals, refining, oil, gas and retail",
    },
    "LARSEN AND TOUBRO LIMITED": {
        "cin": "L99999MH1946PLC004768",
        "status": "Active",
        "incorporation_date": "1946-02-07",
        "registered_office": "L&T House, N. M. Marg, Ballard Estate, Mumbai, Maharashtra – 400001",
        "directors": [
            "S. N. Subrahmanyan",
            "R. Shankar Raman",
            "Sonica Muraleedharan",
        ],
        "authorized_capital": "3000 Crore",
        "paid_up_capital": "280 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "Engineering, procurement, construction and manufacturing",
    },
    "BAJAJ FINANCE LIMITED": {
        "cin": "L65910MH1987PLC042961",
        "status": "Active",
        "incorporation_date": "1987-03-25",
        "registered_office": "Akurdi, Pune, Maharashtra – 411035",
        "directors": [
            "Sanjiv Bajaj",
            "Rajeev Jain",
            "Anami N. Roy",
        ],
        "authorized_capital": "100 Crore",
        "paid_up_capital": "60 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "Non-Banking Financial Company",
    },
    "HDFC BANK LIMITED": {
        "cin": "L65920MH1994PLC080618",
        "status": "Active",
        "incorporation_date": "1994-08-30",
        "registered_office": "HDFC Bank House, Senapati Bapat Marg, Lower Parel, Mumbai, Maharashtra – 400013",
        "directors": [
            "Atanu Chakraborty",
            "Sashidhar Jagdishan",
            "Kaizad Bharucha",
        ],
        "authorized_capital": "650 Crore",
        "paid_up_capital": "556 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "Banking and financial services",
    },
    "ZOMATO LIMITED": {
        "cin": "L74899HR2010PLC045149",
        "status": "Active",
        "incorporation_date": "2010-01-18",
        "registered_office": "Ground Floor, 12A, 94 Meghdoot, Nehru Place, New Delhi – 110019",
        "directors": [
            "Deepinder Goyal",
            "Sangeeta Haindl",
            "Kaivalya Vohra",
        ],
        "authorized_capital": "10000 Crore",
        "paid_up_capital": "886 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "Food delivery and quick commerce platform",
    },
    # --- Partial data → Review Required (score 60: CIN+Active+Directors, missing dates/office/web) ---
    "KRISHNA TEXTILES PRIVATE LIMITED": {
        "cin": "U17111GJ2015PTC082345",
        "status": "Active",
        "incorporation_date": None,        # not filed on MCA portal
        "registered_office": None,         # address not updated on record
        "directors": ["Ramesh Patel"],
        "authorized_capital": "5 Crore",
        "paid_up_capital": "1 Crore",
        "category": "Company limited by Shares",
        "sub_category": "Indian Non-Government Company",
        "activity": "Textile manufacturing",
    },
    # --- No/minimal data → Insufficient Evidence ---
    "SUNRISE TRADING COMPANY": {
        "cin": None,
        "status": "Unknown",
        "incorporation_date": None,
        "registered_office": None,
        "directors": [],
        "authorized_capital": None,
        "paid_up_capital": None,
        "category": None,
        "sub_category": None,
        "activity": None,
    },
}

# ---------------------------------------------------------------------------
# Web / online presence database
# ---------------------------------------------------------------------------
WEB_DATABASE = {
    "INFOSYS LIMITED": {
        "website": "https://www.infosys.com",
        "linkedin": "https://www.linkedin.com/company/infosys",
        "news_negative": [],
        "affiliations": ["NASSCOM", "BSE Listed", "NSE Listed", "NYSE Listed"],
    },
    "WIPRO LIMITED": {
        "website": "https://www.wipro.com",
        "linkedin": "https://www.linkedin.com/company/wipro",
        "news_negative": [],
        "affiliations": ["NASSCOM", "BSE Listed", "NSE Listed", "NYSE Listed"],
    },
    "TATA CONSULTANCY SERVICES LIMITED": {
        "website": "https://www.tcs.com",
        "linkedin": "https://www.linkedin.com/company/tata-consultancy-services",
        "news_negative": [],
        "affiliations": ["NASSCOM", "BSE Listed", "NSE Listed"],
    },
    "HCL TECHNOLOGIES LIMITED": {
        "website": "https://www.hcltech.com",
        "linkedin": "https://www.linkedin.com/company/hcl-technologies",
        "news_negative": [],
        "affiliations": ["NASSCOM", "BSE Listed", "NSE Listed", "NYSE Listed"],
    },
    "TECH MAHINDRA LIMITED": {
        "website": "https://www.techmahindra.com",
        "linkedin": "https://www.linkedin.com/company/tech-mahindra",
        "news_negative": [],
        "affiliations": ["NASSCOM", "BSE Listed", "NSE Listed"],
    },
    "RELIANCE INDUSTRIES LIMITED": {
        "website": "https://www.ril.com",
        "linkedin": "https://www.linkedin.com/company/reliance-industries-limited",
        "news_negative": [],
        "affiliations": ["BSE Listed", "NSE Listed", "Fortune Global 500"],
    },
    "LARSEN AND TOUBRO LIMITED": {
        "website": "https://www.larsentoubro.com",
        "linkedin": "https://www.linkedin.com/company/larsen-toubro",
        "news_negative": [],
        "affiliations": ["BSE Listed", "NSE Listed", "CII Member"],
    },
    "BAJAJ FINANCE LIMITED": {
        "website": "https://www.bajajfinserv.in",
        "linkedin": "https://www.linkedin.com/company/bajaj-finserv",
        "news_negative": [],
        "affiliations": ["BSE Listed", "NSE Listed", "RBI Registered NBFC"],
    },
    "HDFC BANK LIMITED": {
        "website": "https://www.hdfcbank.com",
        "linkedin": "https://www.linkedin.com/company/hdfc-bank",
        "news_negative": [],
        "affiliations": ["BSE Listed", "NSE Listed", "NYSE Listed", "RBI Scheduled Bank"],
    },
    "ZOMATO LIMITED": {
        "website": "https://www.zomato.com",
        "linkedin": "https://www.linkedin.com/company/zomato",
        "news_negative": [],
        "affiliations": ["BSE Listed", "NSE Listed"],
    },
    "KRISHNA TEXTILES PRIVATE LIMITED": {
        "website": None,
        "linkedin": None,
        "news_negative": ["Delayed GST filing (2022)"],
        "affiliations": ["Surat Textile Association"],
    },
    "SUNRISE TRADING COMPANY": {
        "website": None,
        "linkedin": None,
        "news_negative": ["Unverified supplier complaint on IndiaMART (2023)"],
        "affiliations": [],
    },
}

# Demo list of companies to evaluate
DEMO_COMPANIES = list(MCA_DATABASE.keys())

OUTPUT_DIR = "output"
REPORT_FILENAME = "vendor_due_diligence_report.xlsx"
LOG_FILENAME = "audit_log.csv"
