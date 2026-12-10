import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU, ticket #4471); if the month
    position is >12 they are read as month/day/year.
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        a, b, y = map(int, m.groups())
        d, mo = (a, b) if b <= 12 else (b, a)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    return datetime.strptime(text, "%d %b %Y").strftime("%Y-%m-%d")
