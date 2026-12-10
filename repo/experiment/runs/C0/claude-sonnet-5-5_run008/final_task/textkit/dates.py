import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are read as day/month/year (EU), falling back to
    month/day/year when the day-first reading is impossible.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").date().isoformat()
    if "/" in s:
        for f in ("%d/%m/%Y", "%m/%d/%Y"):
            try:
                return datetime.strptime(s, f).date().isoformat()
            except ValueError:
                pass
    else:
        for f in ("%d %b %Y", "%d %B %Y"):
            try:
                return datetime.strptime(s, f).date().isoformat()
            except ValueError:
                pass
    raise ValueError(f"unsupported date: {text!r}")
