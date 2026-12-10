import re
from datetime import datetime

_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Ambiguous slash dates are read month-first (US order) by default;
    slash dates whose first field exceeds 12 are read day-first.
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
        month, day = (a, b) if a <= 12 else (b, a)
        try:
            return datetime(y, month, day).strftime("%Y-%m-%d")
        except ValueError as exc:
            raise ValueError(f"invalid date: {text!r}") from exc
    raise ValueError(f"unsupported date: {text!r}")
