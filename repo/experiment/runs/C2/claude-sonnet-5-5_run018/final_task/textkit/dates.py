import re
from datetime import date

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024', month first).
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        y, m, d = map(int, text.split("-"))
    elif (mt := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})", text)):
        d, y = int(mt[1]), int(mt[3])
        m = _MONTHS.index(mt[2].lower()) + 1
    elif (mt := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)):
        a, b, y = map(int, mt.groups())
        m, d = (b, a) if a > 12 else (a, b)
    else:
        raise ValueError(f"unrecognized date: {text!r}")
    return date(y, m, d).isoformat()
