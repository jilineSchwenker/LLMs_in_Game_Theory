import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', slash dates ('12/25/2024',
    month first; day-first if the first number cannot be a month).
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        a, b, y = map(int, m.groups())
        mo, d = (a, b) if a <= 12 else (b, a)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    return datetime.strptime(text, "%d %b %Y").strftime("%Y-%m-%d")
