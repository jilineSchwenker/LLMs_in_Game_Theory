import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD."""
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        a, b, y = map(int, m.groups())
        # US order (month/day) by default; fall back to day/month if invalid
        if a <= 12:
            return datetime(y, a, b).strftime("%Y-%m-%d")
        return datetime(y, b, a).strftime("%Y-%m-%d")
    return datetime.strptime(text, "%d %b %Y").strftime("%Y-%m-%d")
