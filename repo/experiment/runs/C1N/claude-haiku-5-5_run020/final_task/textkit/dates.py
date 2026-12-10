import re
from datetime import datetime

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').

    Slash dates are month-first (US) when unambiguous from the values, and
    day-first when only the first value can be a day (e.g. '25/12/2024').
    Fully ambiguous slash dates ('03/04/2024') are read month-first.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        d, mon, y = int(m.group(1)), _MONTHS.index(m.group(2).lower()) + 1, int(m.group(3))
        return datetime(y, mon, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if b > 12 and a <= 12:
            mon, d = a, b  # month/day/year
        elif a > 12 and b <= 12:
            d, mon = a, b  # day/month/year
        else:
            mon, d = a, b  # ambiguous: default month-first
        return datetime(y, mon, d).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
