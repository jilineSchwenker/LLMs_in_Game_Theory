import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU), falling back to month/day/year
    when the first field cannot be a month... i.e. when the second field
    cannot be a month.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        d, mo = (a, b) if b <= 12 else (b, a)
        return f"{y:04d}-{mo:02d}-{d:02d}"
    return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
