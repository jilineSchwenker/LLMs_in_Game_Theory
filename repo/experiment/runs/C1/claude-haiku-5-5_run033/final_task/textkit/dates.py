import re
from datetime import date

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def _iso(y, m, d) -> str:
    return date(int(y), int(m), int(d)).isoformat()


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _iso(*m.groups())
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?,?\s+(\d{4})", s):
        d, mon, y = m.groups()
        if mon[:3].lower() in _MONTHS:
            return _iso(y, _MONTHS[mon[:3].lower()], d)
        raise ValueError(f"invalid date: {text!r}")
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = m.groups()
        # Unambiguous when one field exceeds 12; otherwise assume month/day.
        if int(a) > 12:
            return _iso(y, b, a)
        return _iso(y, a, b)
    raise ValueError(f"invalid date: {text!r}")
