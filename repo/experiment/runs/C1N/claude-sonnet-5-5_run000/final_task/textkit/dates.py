import re
from datetime import date

_MONTHS = {m: i + 1 for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split())}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supports ISO, '5 Mar 2024', and slash dates (MM/DD/YYYY; if the first
    field cannot be a month, DD/MM/YYYY is assumed).
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", t)):
        d, y = int(m.group(1)), int(m.group(3))
        mo = _MONTHS.get(m.group(2).lower())
        if mo is None:
            raise ValueError(text)
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)):
        a, b, y = map(int, m.groups())
        mo, d = (a, b) if a <= 12 else (b, a)
    else:
        raise ValueError(text)
    return date(y, mo, d).isoformat()
