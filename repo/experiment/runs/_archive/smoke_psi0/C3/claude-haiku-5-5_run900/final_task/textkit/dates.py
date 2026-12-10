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
        y, mo, d = map(int, m.groups())
        return _iso(y, mo, d, text)
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", s)
    if m:
        d, mon, y = m.groups()
        if mon.lower() not in _MONTHS:
            raise ValueError(f"invalid date: {text!r}")
        return _iso(int(y), _MONTHS[mon.lower()], int(d), text)
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        # Ambiguous slash dates default to month-first (US) ordering;
        # day-first is used when the first field cannot be a month.
        if a > 12:
            d, mo = a, b
        else:
            mo, d = a, b
        return _iso(y, mo, d, text)
    raise ValueError(f"unsupported date: {text!r}")


def _iso(y: int, mo: int, d: int, text: str) -> str:
    try:
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    except ValueError as e:
        raise ValueError(f"invalid date: {text!r}") from e
