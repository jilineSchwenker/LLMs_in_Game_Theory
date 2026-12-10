import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU, ticket #4471), falling back to
    month/day/year when the first field cannot be a month... i.e. when the
    second field cannot be a month.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    if "/" in s:
        a, b, y = (int(x) for x in s.split("/"))
        d, m = (a, b) if b <= 12 else (b, a)
        return datetime(y, m, d).strftime("%Y-%m-%d")
    return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
