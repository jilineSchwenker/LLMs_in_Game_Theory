import re
from datetime import date

_MON = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU, ticket #4471); if the first number
    cannot be a month-day swap (second number > 12) it is read as month/day.
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", t)):
        d, y = int(m.group(1)), int(m.group(3))
        mo = _MON[m.group(2).lower()]
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)):
        a, b, y = map(int, m.groups())
        d, mo = (a, b) if b <= 12 else (b, a)
    else:
        raise ValueError(text)
    return date(y, mo, d).isoformat()
