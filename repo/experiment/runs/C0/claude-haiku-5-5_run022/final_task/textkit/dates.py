import re
from datetime import datetime

_ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_SLASH = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if _ISO.match(s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = _SLASH.match(s)
    if m:
        a, b, year = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Unambiguous cases are resolved by which part can't be a month.
        if a > 12:
            day, month = a, b
        else:
            month, day = a, b  # ambiguous: month-first
        return datetime(year, month, day).strftime("%Y-%m-%d")
    for fmt in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
