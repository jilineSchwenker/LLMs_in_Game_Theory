from datetime import datetime
import re

# Slash dates are treated as day/month/year (EU, ticket #4471) unless the
# first field cannot be a day-of-month... see below.
SLASH_DAY_FIRST = True


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD."""
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        d, mo = (a, b) if SLASH_DAY_FIRST else (b, a)
        if mo > 12:
            d, mo = mo, d
        return f"{y:04d}-{mo:02d}-{d:02d}"
    for fmt in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
