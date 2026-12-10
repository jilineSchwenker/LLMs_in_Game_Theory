import re
from datetime import date

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024', month first; if the
    first field cannot be a month, it is treated as day first).
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})", s)):
        d, y = int(m.group(1)), int(m.group(3))
        try:
            mo = _MONTHS.index(m.group(2).lower()) + 1
        except ValueError:
            raise ValueError(f"bad month: {text!r}")
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)):
        a, b, y = map(int, m.groups())
        mo, d = (a, b) if a <= 12 else (b, a)
    else:
        raise ValueError(f"unsupported date: {text!r}")
    return date(y, mo, d).isoformat()
