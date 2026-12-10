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
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})", s)
    if m and m.group(2)[:3].lower() in _MONTHS:
        d, mon, y = int(m.group(1)), _MONTHS[m.group(2)[:3].lower()], int(m.group(3))
        return f"{y:04d}-{mon:02d}-{d:02d}"
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Unambiguous cases: one part must be > 12 to be the day.
        if a > 12:
            d, mon = a, b
        elif b > 12:
            mon, d = a, b
        else:
            # Ambiguous: default to US month/day ordering.
            mon, d = a, b
        datetime(y, mon, d)  # validates
        return f"{y:04d}-{mon:02d}-{d:02d}"
    raise ValueError(f"unsupported date: {text!r}")
