import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024', month first).
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        a, b, y = map(int, m.groups())
        if a > 12:  # must be day first
            a, b = b, a
        return datetime(y, a, b).strftime("%Y-%m-%d")
    return datetime.strptime(text, "%d %b %Y").strftime("%Y-%m-%d")
