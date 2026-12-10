import re
from datetime import date

_MONTHS = {m: i + 1 for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split())}


def normalize_date(text: str, dayfirst: bool = False) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and slash dates
    ('12/25/2024' month-first by default; dayfirst=True for '25/12/2024').
    """
    text = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", text):
        y, mo, d = map(int, m.groups())
    elif m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", text):
        d, mo, y = int(m[1]), _MONTHS[m[2].lower()], int(m[3])
    elif m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text):
        a, b, y = map(int, m.groups())
        d, mo = (a, b) if dayfirst or a > 12 else (b, a)
    else:
        raise ValueError(f"unsupported date: {text!r}")
    return date(y, mo, d).isoformat()
