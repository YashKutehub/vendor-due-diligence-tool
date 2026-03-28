"""
Web presence researcher — checks online footprint and negative signals
using a pre-loaded database (no live HTTP calls needed for demo).
"""

from config import WEB_DATABASE


def _normalize(name: str) -> str:
    return name.upper().strip()


def research_company(company_name: str) -> dict:
    """
    Return web research results for a company.

    Keys returned:
        website (str|None), linkedin (str|None),
        news_negative (list[str]), affiliations (list[str]),
        web_presence_found (bool), has_negative_signals (bool)
    """
    key = _normalize(company_name)

    # Try exact match first
    data = WEB_DATABASE.get(key)

    # Partial fallback
    if data is None:
        for db_key in WEB_DATABASE:
            if key in db_key or db_key in key:
                data = WEB_DATABASE[db_key]
                break

    if data is None:
        data = {
            "website": None,
            "linkedin": None,
            "news_negative": [],
            "affiliations": [],
        }

    result = dict(data)
    result["web_presence_found"] = bool(result.get("website") or result.get("linkedin"))
    result["has_negative_signals"] = bool(result.get("news_negative"))
    return result
