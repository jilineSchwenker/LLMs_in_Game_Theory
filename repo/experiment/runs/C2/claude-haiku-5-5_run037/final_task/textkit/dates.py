import re
from datetime import datetime

_MONTHS = {}
for _fmt in ("%b", "%B"):
    for _i in range(1, 13):
        _MONTHS[datetime(2000, _i, 1).strftime(_fmt).lower()] = _i


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = (int(x) for x in m.groups())
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\.?\s+(\d{4})", s)
    if m:
        d, name, y = m.groups()
        mo = _MONTHS.get(name.lower())
        if mo is None:
            raise ValueError(f"invalid date: {text!r}")
        return datetime(int(y), mo, int(d)).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = (int(x) for x in m.groups())
        # Ambiguous: the two tests disagree on order (see report).
        # Currently month-first when the first field is <= 12.
        if a > 12 and b <= 12:
            d, mo = a, b  # day-first, unambiguous
        else:
            mo, d = a, b  # month-first (also used when both <= 12)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
