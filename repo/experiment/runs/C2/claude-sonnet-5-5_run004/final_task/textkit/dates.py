import re
from datetime import datetime

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU, per ticket #4471), unless the
    second field is >12 and the first is not (then month/day/year).
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})", s)
    if m:
        d, mon, y = int(m[1]), _MONTHS.index(m[2].lower()) + 1, int(m[3])
        return datetime(y, mon, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        d, mo = (b, a) if b > 12 else (a, b)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
