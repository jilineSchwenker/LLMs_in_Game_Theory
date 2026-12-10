import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are treated as US (MM/DD/YYYY), unless the first field
    is > 12, in which case they are DD/MM/YYYY.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        mo, d = (b, a) if a > 12 else (a, b)
        return f"{y:04d}-{mo:02d}-{d:02d}"
    return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
