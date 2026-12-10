from datetime import datetime
import re


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU), unless the first part is >12... 
    month-first is used only when the second part is >12.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        d, mo = (b, a) if b > 12 else (a, b)
        return f"{y:04d}-{mo:02d}-{d:02d}"
    return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
