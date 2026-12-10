import re
from datetime import datetime

_MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        mon = _MONTHS.index(m.group(2).lower()) + 1
        return f"{int(m.group(3)):04d}-{mon:02d}-{int(m.group(1)):02d}"
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Unambiguous cases resolved by range; ambiguous ones follow the
        # EU (day/month) convention per ticket #4471.
        if a > 12:
            day, mon = a, b
        elif b > 12:
            mon, day = a, b
        else:
            day, mon = a, b
        return datetime(y, mon, day).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
