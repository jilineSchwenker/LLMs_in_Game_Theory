import re
from datetime import date

_MONTHS = {m: i + 1 for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split())}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and slash dates.
    Slash dates are day-first (EU, ticket #4471) unless the first number
    cannot be a day-of-month-valid... i.e. if the second number > 12 it is
    read as month/day ('12/25/2024').
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", t)):
        d, mo, y = int(m[1]), _MONTHS.get(m[2].lower()), int(m[3])
        if mo is None:
            raise ValueError(text)
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)):
        a, b, y = map(int, m.groups())
        d, mo = (b, a) if b > 12 else (a, b)
    else:
        raise ValueError(text)
    return date(y, mo, d).isoformat()
