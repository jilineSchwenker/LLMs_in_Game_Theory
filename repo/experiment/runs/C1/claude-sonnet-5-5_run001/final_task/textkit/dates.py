import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day-first (DD/MM/YYYY) unless the first field > 12
    is impossible as a day... i.e. if the second field > 12 it is the day (US order).
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        a, b, y = map(int, m.groups())
        if b > 12:
            mo, d = a, b
        else:
            d, mo = a, b
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    for fmt in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
