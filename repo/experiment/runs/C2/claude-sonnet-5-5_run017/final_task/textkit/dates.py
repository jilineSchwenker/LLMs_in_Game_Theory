import re
from datetime import date

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024', month first; if the first
    number is > 12 it is treated as the day).
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?,?\s+(\d{4})", s)):
        d, y = int(m.group(1)), int(m.group(3))
        name = m.group(2)[:3].lower()
        if name not in _MONTHS:
            raise ValueError(text)
        mo = _MONTHS.index(name) + 1
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)):
        a, b, y = map(int, m.groups())
        mo, d = (b, a) if a > 12 else (a, b)
    else:
        raise ValueError(text)
    return date(y, mo, d).isoformat()
