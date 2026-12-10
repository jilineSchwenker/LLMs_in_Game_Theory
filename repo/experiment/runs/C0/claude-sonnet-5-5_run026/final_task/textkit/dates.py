import re
from datetime import date

_MON = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates: month/day/year, unless the first field exceeds 12 (then day/month/year).
    """
    text = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", text)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?,?\s+(\d{4})", text)):
        d, y = int(m.group(1)), int(m.group(3))
        mo = _MON.index(m.group(2).lower()) + 1
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)):
        a, b, y = map(int, m.groups())
        mo, d = (b, a) if a > 12 else (a, b)
    else:
        raise ValueError(f"unsupported date: {text!r}")
    return date(y, mo, d).isoformat()
