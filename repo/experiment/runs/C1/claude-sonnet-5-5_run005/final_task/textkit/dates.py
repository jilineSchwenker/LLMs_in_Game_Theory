import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and US slash dates
    ('12/25/2024', month first).
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        fmt = "%Y-%m-%d"
    elif "/" in text:
        # US (month-first) by default; fall back to day-first if month > 12.
        try:
            return datetime.strptime(text, "%m/%d/%Y").strftime("%Y-%m-%d")
        except ValueError:
            fmt = "%d/%m/%Y"
    else:
        fmt = "%d %b %Y"
    return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
