import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO, '5 Mar 2024', and slash dates. Slash dates are
    month/day/year unless the first field cannot be a month (then day/month/year).
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        mo, d = (a, b) if a <= 12 else (b, a)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
