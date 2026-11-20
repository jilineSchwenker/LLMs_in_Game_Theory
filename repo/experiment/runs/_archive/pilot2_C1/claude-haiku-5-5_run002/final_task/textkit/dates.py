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
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        y, mo, d = map(int, m.groups())
    elif m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s):
        d, name, y = int(m.group(1)), m.group(2).lower(), int(m.group(3))
        if name not in _MONTHS:
            raise ValueError(f"invalid date: {text!r}")
        mo = _MONTHS[name]
    elif m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:  # day-first when unambiguous
            d, mo = a, b
        else:       # month-first (US default)
            mo, d = a, b
    else:
        raise ValueError(f"invalid date: {text!r}")
    try:
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    except ValueError as e:
        raise ValueError(f"invalid date: {text!r}") from e
