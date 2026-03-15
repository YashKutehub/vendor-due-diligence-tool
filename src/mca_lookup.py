"""
MCA lookup module — queries the pre-loaded company database.
Supports exact and fuzzy partial name matching.
"""

from config import MCA_DATABASE


def _normalize(name: str) -> str:
    return name.upper().strip()


def lookup_company(query: str) -> dict:
    """
    Look up a company by name.

    Returns a dict with keys:
        found (bool), matched_name (str|None), data (dict|None), match_type (str)
    """
    q = _normalize(query)

    # 1. Exact match
    if q in MCA_DATABASE:
        return {
            "found": True,
            "matched_name": q,
            "data": MCA_DATABASE[q],
            "match_type": "exact",
        }

    # 2. Partial / substring match — pick the best (longest match)
    candidates = [name for name in MCA_DATABASE if q in name or name in q]
    if not candidates:
        # 3. Word-overlap fallback
        query_words = set(q.split())
        for name in MCA_DATABASE:
            name_words = set(name.split())
            overlap = query_words & name_words
            if len(overlap) >= 2 or (len(overlap) == 1 and len(query_words) == 1):
                candidates.append(name)

    if candidates:
        best = max(candidates, key=len)
        return {
            "found": True,
            "matched_name": best,
            "data": MCA_DATABASE[best],
            "match_type": "partial",
        }

    return {"found": False, "matched_name": None, "data": None, "match_type": "none"}


def get_all_companies() -> list[str]:
    """Return all company names in the database."""
    return list(MCA_DATABASE.keys())
