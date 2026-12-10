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
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})", s)
    if m:
        d, name, y = m.groups()
        mo = _MONTHS.get(name[:3].lower())
        if mo is None:
            raise ValueError(f"unsupported date: {text!r}")
        return datetime(int(y), mo, int(d)).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        if a > 12:
            # Only day-first is possible (EU style, e.g. 25/12/2024).
            a, b = b, a
        # Otherwise month-first (US), as documented in the README.
        return datetime(y, a, b).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
