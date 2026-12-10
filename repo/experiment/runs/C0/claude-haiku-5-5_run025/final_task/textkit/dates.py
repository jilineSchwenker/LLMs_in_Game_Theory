import re
from datetime import datetime

_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, year = int(m.group(1)), int(m.group(2)), m.group(3)
        # Slash dates are month-first (US); fall back to day-first when only valid that way.
        if 1 <= a <= 12 and 1 <= b <= 31 and _valid(year, a, b):
            return f"{year}-{a:02d}-{b:02d}"
        if 1 <= b <= 12 and _valid(year, b, a):
            return f"{year}-{b:02d}-{a:02d}"
        raise ValueError(f"invalid date: {text!r}")
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")


def _valid(year: str, month: int, day: int) -> bool:
    try:
        datetime(int(year), month, day)
        return True
    except ValueError:
        return False
