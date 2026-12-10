import re
from datetime import datetime

_MONTHS = {}
for _fmt in ("%b", "%B"):
    for _m in range(1, 13):
        _MONTHS[datetime(2000, _m, 1).strftime(_fmt).lower()] = _m


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\.?\s+(\d{4})", s)
    if m:
        month = _MONTHS.get(m.group(2).lower())
        if month:
            return f"{int(m.group(3)):04d}-{month:02d}-{int(m.group(1)):02d}"
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, year = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Unambiguous cases resolve by value; ambiguous ones default to month-first.
        if a > 12:
            day, month = a, b
        else:
            month, day = a, b
        return f"{year:04d}-{month:02d}-{day:02d}"
    raise ValueError(f"unsupported date: {text!r}")
