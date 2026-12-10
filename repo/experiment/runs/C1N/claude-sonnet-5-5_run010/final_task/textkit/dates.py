import re
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supports ISO, '5 Mar 2024', and slash dates. Slash dates are DD/MM/YYYY,
    unless the first number cannot be a day-of-month-compatible month
    (i.e. second number > 12), in which case MM/DD/YYYY.
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        y, m, d = map(int, text.split("-"))
    elif (mt := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", text)):
        d, m, y = int(mt[1]), _MONTHS[mt[2].lower()], int(mt[3])
    elif (mt := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)):
        a, b, y = int(mt[1]), int(mt[2]), int(mt[3])
        d, m = (b, a) if b > 12 else (a, b)
    else:
        raise ValueError(f"unsupported date: {text!r}")
    return date(y, m, d).isoformat()
