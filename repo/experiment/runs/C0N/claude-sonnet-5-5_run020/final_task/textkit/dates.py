import re
from datetime import date

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are read month/day/year unless that is impossible.
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        y, m, d = map(int, text.split("-"))
    elif (mt := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", text)):
        d, y = int(mt[1]), int(mt[3])
        m = _MONTHS.index(mt[2].lower()) + 1
    elif (mt := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)):
        a, b, y = map(int, mt.groups())
        m, d = (a, b) if a <= 12 else (b, a)
    else:
        raise ValueError(f"unsupported date: {text!r}")
    return date(y, m, d).isoformat()
