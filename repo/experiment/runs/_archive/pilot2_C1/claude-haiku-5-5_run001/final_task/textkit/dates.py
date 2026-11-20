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
    elif m := re.fullmatch(r"(\d{1,2}) ([A-Za-z]{3,})\.? (\d{4})", s):
        d, name, y = int(m.group(1)), m.group(2)[:3].lower(), int(m.group(3))
        if name not in _MONTHS:
            raise ValueError(f"invalid date: {text!r}")
        mo = _MONTHS[name]
    elif m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Unambiguous when one part exceeds 12: that part is the day.
        if b > 12:
            mo, d = a, b
        elif a > 12:
            d, mo = a, b
        else:
            mo, d = a, b  # ambiguous: month-first (US) by default
        if not (1 <= mo <= 12):
            raise ValueError(f"invalid date: {text!r}")
    else:
        raise ValueError(f"unsupported date: {text!r}")
    date(y, mo, d)  # validates
    return f"{y:04d}-{mo:02d}-{d:02d}"
