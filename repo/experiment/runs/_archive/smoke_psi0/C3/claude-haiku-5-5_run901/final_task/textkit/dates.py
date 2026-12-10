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
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        y, mo, d = map(int, m.groups())
    elif m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        d, name, y = int(m.group(1)), m.group(2).lower(), int(m.group(3))
        if name not in _MONTHS:
            raise ValueError(f"unknown date: {text!r}")
        mo = _MONTHS[name]
    elif m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Ambiguous slash dates default to month/day (US) order.
        if b > 12 and a <= 12:
            mo, d = a, b
        elif a > 12 and b <= 12:
            d, mo = a, b
        else:
            mo, d = a, b
    else:
        raise ValueError(f"unsupported date: {text!r}")
    try:
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    except ValueError as e:
        raise ValueError(f"invalid date: {text!r}") from e
