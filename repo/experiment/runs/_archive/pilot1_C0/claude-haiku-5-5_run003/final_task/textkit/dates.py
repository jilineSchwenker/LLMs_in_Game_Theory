"""textkit: small text utilities."""
import re
from datetime import date, datetime

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def _fmt(y: int, m: int, d: int) -> str:
    return date(y, m, d).isoformat()


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').

    Ambiguous slash dates (both parts <= 12) are read as month/day/year.
    Slash dates where only one reading is valid are resolved to that reading.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return _fmt(*map(int, s.split("-")))

    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        return _fmt(int(m.group(3)), _MONTHS[m.group(2).lower()], int(m.group(1)))

    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12 and b <= 12:
            return _fmt(y, b, a)       # day/month/year
        return _fmt(y, a, b)           # month/day/year (default)

    raise ValueError(f"unsupported date: {text!r}")
