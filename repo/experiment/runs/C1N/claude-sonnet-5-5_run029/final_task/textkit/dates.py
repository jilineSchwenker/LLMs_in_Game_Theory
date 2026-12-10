import re
import unicodedata
from datetime import datetime

_MONTHS = {m: i + 1 for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split())}


def normalize_date(text: str, dayfirst: bool = False) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and slash dates
    ('12/25/2024'). Slash dates are month-first by default; pass
    dayfirst=True for day-first (EU). A slash date whose first/second
    field can only be a day is interpreted accordingly.
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", t)):
        d, mo, y = int(m[1]), _MONTHS.get(m[2].lower()), int(m[3])
        if mo is None:
            raise ValueError(text)
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)):
        a, b, y = map(int, m.groups())
        if a > 12:
            d, mo = a, b
        elif b > 12:
            mo, d = a, b
        elif dayfirst:
            d, mo = a, b
        else:
            mo, d = a, b
    else:
        raise ValueError(text)
    return datetime(y, mo, d).strftime("%Y-%m-%d")
