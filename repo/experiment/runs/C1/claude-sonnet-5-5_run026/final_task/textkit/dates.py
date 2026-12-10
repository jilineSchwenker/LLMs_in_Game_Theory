import re
from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU), falling back to month/day/year
    when the first field cannot be a month... i.e. when the second can't be a month.
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return text
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        a, b, y = map(int, m.groups())
        d, mo = (a, b) if b <= 12 else (b, a)
        return f"{y:04d}-{mo:02d}-{d:02d}"
    for f in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
