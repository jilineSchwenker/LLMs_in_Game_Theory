import re
from datetime import datetime

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def _iso(y: int, m: int, d: int) -> str:
    return datetime(y, m, d).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates. Slash dates are read as month/day/year
    when unambiguous (second part > 12), as day/month/year when the first
    part > 12, and as day/month/year otherwise (EU convention, ticket #4471).
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _iso(int(m[1]), int(m[2]), int(m[3]))
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        mon = _MONTHS.get(m[2].lower())
        if mon is None:
            raise ValueError(f"invalid date: {text!r}")
        return _iso(int(m[3]), mon, int(m[1]))
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if b > 12 and a <= 12:
            return _iso(y, a, b)  # month/day/year
        return _iso(y, b, a)  # day/month/year (EU default when ambiguous)
    raise ValueError(f"unsupported date: {text!r}")
