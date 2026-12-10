"""textkit: small text utilities."""
import re
from datetime import datetime

_FORMATS = ["%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').

    Slash dates: if one field is greater than 12 it is unambiguous and is
    used to decide between month-first and day-first. If both fields are
    <= 12 the month-first (US) reading is used.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        datetime.strptime(s, "%Y-%m-%d")
        return s
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:
            day, month = a, b
        else:
            month, day = a, b
        return datetime(y, month, day).strftime("%Y-%m-%d")
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
