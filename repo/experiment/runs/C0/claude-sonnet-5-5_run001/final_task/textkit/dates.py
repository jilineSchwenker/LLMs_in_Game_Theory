import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024', month first).
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    if "/" in s:
        a, b, y = (int(x) for x in s.split("/"))
        if a > 12:
            a, b = b, a
        return f"{y:04d}-{a:02d}-{b:02d}"
    return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
