import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def normalize_date(text: str, dayfirst: bool = False) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024'). Slash dates are
    month/day by default; pass dayfirst=True for day/month (EU).
    """
    text = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", text)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})", text)):
        d, y = int(m.group(1)), int(m.group(3))
        mo = _MONTHS.get(m.group(2).lower())
        if mo is None:
            raise ValueError(text)
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)):
        a, b, y = map(int, m.groups())
        mo, d = (b, a) if dayfirst else (a, b)
    else:
        raise ValueError(f"unsupported date: {text!r}")
    return datetime(y, mo, d).strftime("%Y-%m-%d")
