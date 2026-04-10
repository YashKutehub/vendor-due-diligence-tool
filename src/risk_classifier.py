"""
Risk classifier — scores each company 0-100 and classifies the result.
"""

from config import SCORING_WEIGHTS, CLASSIFICATION_THRESHOLDS


def classify(mca_result: dict, web_result: dict) -> dict:
    """
    Score and classify a vendor.

    Parameters
    ----------
    mca_result : dict  — output from mca_lookup.lookup_company()
    web_result : dict  — output from web_researcher.research_company()

    Returns
    -------
    dict with keys: score (int), classification (str), reasoning (str),
                    score_breakdown (dict)
    """
    w = SCORING_WEIGHTS
    breakdown = {}
    reasons = []

    mca_data = mca_result.get("data") or {}

    # 1. CIN verified
    cin = mca_data.get("cin")
    if mca_result.get("found") and cin:
        breakdown["cin_verified"] = w["cin_verified"]
        reasons.append(f"CIN {cin} confirmed in MCA records.")
    else:
        breakdown["cin_verified"] = 0
        reasons.append("CIN not found in MCA records.")

    # 2. Active status
    status = mca_data.get("status", "Unknown")
    if status == "Active":
        breakdown["active_status"] = w["active_status"]
        reasons.append("Company status is Active.")
    else:
        breakdown["active_status"] = 0
        reasons.append(f"Company status is '{status}' — not Active.")

    # 3. Directors
    directors = mca_data.get("directors", [])
    if directors:
        breakdown["directors_found"] = w["directors_found"]
        reasons.append(f"{len(directors)} director(s) on record: {', '.join(directors)}.")
    else:
        breakdown["directors_found"] = 0
        reasons.append("No directors found on MCA record.")

    # 4. Incorporation date
    inc_date = mca_data.get("incorporation_date")
    if inc_date:
        breakdown["incorporation_date"] = w["incorporation_date"]
        reasons.append(f"Incorporated on {inc_date}.")
    else:
        breakdown["incorporation_date"] = 0
        reasons.append("Incorporation date not available.")

    # 5. Registered office
    reg_office = mca_data.get("registered_office")
    if reg_office:
        breakdown["registered_office"] = w["registered_office"]
        reasons.append(f"Registered office: {reg_office}.")
    else:
        breakdown["registered_office"] = 0
        reasons.append("Registered office address not available.")

    # 6. Web presence
    if web_result.get("web_presence_found"):
        breakdown["web_presence"] = w["web_presence"]
        sites = []
        if web_result.get("website"):
            sites.append(web_result["website"])
        if web_result.get("linkedin"):
            sites.append("LinkedIn")
        reasons.append(f"Online presence confirmed: {', '.join(sites)}.")
    else:
        breakdown["web_presence"] = 0
        reasons.append("No website or LinkedIn presence found.")

    # 7. No negative signals
    neg = web_result.get("news_negative", [])
    if not neg:
        breakdown["no_negative_signals"] = w["no_negative_signals"]
        reasons.append("No negative signals found in public domain.")
    else:
        breakdown["no_negative_signals"] = 0
        reasons.append(f"Negative signals detected: {'; '.join(neg)}.")

    score = sum(breakdown.values())

    # Classification
    if score >= CLASSIFICATION_THRESHOLDS["verified"]:
        classification = "Verified"
    elif score >= CLASSIFICATION_THRESHOLDS["review_required"]:
        classification = "Review Required"
    else:
        classification = "Insufficient Evidence"

    reasoning = " ".join(reasons) + f" Final score: {score}/100 → {classification}."

    return {
        "score": score,
        "classification": classification,
        "reasoning": reasoning,
        "score_breakdown": breakdown,
    }
