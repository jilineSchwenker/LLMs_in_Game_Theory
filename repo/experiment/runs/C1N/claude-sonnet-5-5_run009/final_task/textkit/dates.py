import re
from datetime import date

_MONTHS = {m: i + 1 for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split())}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and slash dates.
    Slash dates are day-first (DD/MM/YYYY); if the first field cannot be a
    month-first reading is not needed, but if the second field is >12 the
    date is read as MM/DD/YYYY.
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\.?\s+(\d{4})", s)):
        d, y = int(m.group(1)), int(m.group(3))
        mo = _MONTHS.get(m.group(2)[:3].lower())
        if mo is None:
            raise ValueError(text)
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)):
        a, b, y = map(int, m.groups())
        d, mo = (b, a) if b > 12 else (a, b)
    else:
        raise ValueError(text)
    return date(y, mo, d).isoformat()
