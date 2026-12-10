import re
from datetime import datetime

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun",
           "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        datetime.strptime(s, "%Y-%m-%d")
        return s
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        d, mon, y = int(m.group(1)), _MONTHS.index(m.group(2).lower()) + 1, int(m.group(3))
        return datetime(y, mon, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:            # must be day/month
            d, mon = a, b
        elif b > 12:          # must be month/day
            mon, d = a, b
        else:                 # ambiguous: resolved by the convention below
            mon, d = a, b
        return datetime(y, mon, d).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
