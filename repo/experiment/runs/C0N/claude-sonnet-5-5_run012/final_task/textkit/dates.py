import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates. Slash dates are day/month/year (EU);
    if the first field cannot be a day-of-month... see below.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        if b > 12:  # must be month/day
            a, b = b, a
        return datetime(y, b, a).strftime("%Y-%m-%d")
    return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
