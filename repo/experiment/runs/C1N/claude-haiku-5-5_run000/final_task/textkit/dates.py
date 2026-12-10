"""Date normalisation."""
import re
from datetime import datetime

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _fmt(int(m[1]), int(m[2]), int(m[3]), text)
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})", s)
    if m and m[2][:3].lower() in _MONTHS:
        return _fmt(int(m[3]), _MONTHS[m[2][:3].lower()], int(m[1]), text)
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12:  # day first (unambiguous)
            return _fmt(y, b, a, text)
        # ambiguous / month-first: US ordering
        return _fmt(y, a, b, text)
    raise ValueError(f"unsupported date: {text!r}")


def _fmt(y, mo, d, orig):
    try:
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError(f"invalid date: {orig!r}") from None
