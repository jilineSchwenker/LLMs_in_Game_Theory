import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO, '5 Mar 2024', slash dates (US month/day by default;
    day/month if the first number is > 12).
    """
    t = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", t):
        return datetime.strptime(t, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)
    if m:
        a, b, y = map(int, m.groups())
        mo, d = (a, b) if a <= 12 else (b, a)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    for f in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(t, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
