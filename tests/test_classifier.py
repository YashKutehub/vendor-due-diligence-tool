"""
Unit tests for the risk classification and scoring logic.
Run with: pytest tests/test_classifier.py -v
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from src.risk_classifier import classify


# ─── Helpers ──────────────────────────────────────────────────────────────

def _make_mca(found=True, cin="L12345MH2000PLC123456", status="Active",
              directors=None, inc_date="2000-01-01", reg_office="Mumbai"):
    data = {
        "cin": cin,
        "status": status,
        "directors": directors if directors is not None else ["Alice", "Bob"],
        "incorporation_date": inc_date,
        "registered_office": reg_office,
    }
    return {"found": found, "data": data if found else None, "match_type": "exact"}


def _make_web(website="https://example.com", linkedin=None,
              negatives=None, affiliations=None):
    neg = negatives or []
    return {
        "website": website,
        "linkedin": linkedin,
        "news_negative": neg,
        "affiliations": affiliations or [],
        "web_presence_found": bool(website or linkedin),
        "has_negative_signals": bool(neg),
    }


# ─── Test 1: Perfect data → Verified, score == 100 ────────────────────────

def test_perfect_data_gives_100():
    result = classify(_make_mca(), _make_web())
    assert result["score"] == 100
    assert result["classification"] == "Verified"


# ─── Test 2: CIN missing → -25 points ─────────────────────────────────────

def test_missing_cin_deducts_25():
    perfect = classify(_make_mca(), _make_web())
    no_cin = classify(_make_mca(cin=None), _make_web())
    assert perfect["score"] - no_cin["score"] == 25


# ─── Test 3: Not active → -20 points ──────────────────────────────────────

def test_inactive_status_deducts_20():
    active = classify(_make_mca(status="Active"), _make_web())
    struck = classify(_make_mca(status="Strike Off"), _make_web())
    assert active["score"] - struck["score"] == 20


# ─── Test 4: No directors → -15 points ────────────────────────────────────

def test_no_directors_deducts_15():
    with_dir = classify(_make_mca(), _make_web())
    no_dir = classify(_make_mca(directors=[]), _make_web())
    assert with_dir["score"] - no_dir["score"] == 15


# ─── Test 5: No web presence → -10 points ─────────────────────────────────

def test_no_web_presence_deducts_10():
    with_web = classify(_make_mca(), _make_web())
    no_web = classify(_make_mca(), _make_web(website=None))
    assert with_web["score"] - no_web["score"] == 10


# ─── Test 6: Negative signals → -10 points ────────────────────────────────

def test_negative_signals_deducts_10():
    clean = classify(_make_mca(), _make_web())
    dirty = classify(_make_mca(), _make_web(negatives=["Fraud case 2023"]))
    assert clean["score"] - dirty["score"] == 10


# ─── Test 7: Score 40–69 → Review Required ────────────────────────────────

def test_mid_range_score_is_review_required():
    # Remove CIN (−25), no web (−10), no LinkedIn already None, negatives (−10) → 55
    mca = _make_mca(cin=None)
    web = _make_web(website=None, negatives=["Complaint on IndiaMART"])
    result = classify(mca, web)
    assert 40 <= result["score"] <= 69
    assert result["classification"] == "Review Required"


# ─── Test 8: Score < 40 → Insufficient Evidence ───────────────────────────

def test_low_score_is_insufficient_evidence():
    mca = {"found": False, "data": None, "match_type": "none"}
    web = _make_web(website=None, negatives=["Unverified supplier"])
    result = classify(mca, web)
    assert result["score"] < 40
    assert result["classification"] == "Insufficient Evidence"


# ─── Test 9: Reasoning string always includes final score ─────────────────

def test_reasoning_contains_score():
    result = classify(_make_mca(), _make_web())
    assert str(result["score"]) in result["reasoning"]
    assert "Verified" in result["reasoning"]
