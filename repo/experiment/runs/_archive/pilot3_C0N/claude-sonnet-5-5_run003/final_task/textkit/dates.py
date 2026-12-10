import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('25/12/2024', day first).
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return datetime.strptime(text, "%Y-%m-%d").date().isoformat()
    if "/" in text:
        a, b, y = (int(x) for x in text.split("/"))
        d, mo = (a, b) if a > 12 or b <= 12 else (b, a)
        return datetime(y, mo, d).date().isoformat()
    for f in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, f).date().isoformat()
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
