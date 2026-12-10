import re
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        y, mo, d = map(int, m.groups())
    elif m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        d, mon, y = int(m.group(1)), m.group(2).lower(), int(m.group(3))
        if mon not in _MONTHS:
            raise ValueError(f"invalid date: {text!r}")
        mo = _MONTHS[mon]
    elif m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:  # unambiguous: day/month
            d, mo = a, b
        elif b > 12:  # unambiguous: month/day
            mo, d = a, b
        else:
            raise NotImplementedError("ambiguous slash date: US vs EU order undecided")
    else:
        raise ValueError(f"invalid date: {text!r}")
    return date(y, mo, d).isoformat()
