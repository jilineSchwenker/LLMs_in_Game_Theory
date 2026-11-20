import re
from datetime import datetime

_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Unambiguous forms first: a value > 12 identifies the day position.
        if b > 12 and a <= 12:
            month, day = a, b
        elif a > 12 and b <= 12:
            month, day = b, a
        else:
            month, day = a, b  # ambiguous: default to US month/day order
        return datetime(y, month, day).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
