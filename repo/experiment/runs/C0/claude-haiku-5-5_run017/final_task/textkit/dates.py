import re
from datetime import datetime

_MONTHS = "%b"
_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str, dayfirst: bool = False) -> str:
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
        a, b, year = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if dayfirst:
            day, month = a, b
        else:
            month, day = a, b
        if not (1 <= month <= 12):
            # Only one reading can be valid when the first field exceeds 12.
            month, day = day, month
        return datetime(year, month, day).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
