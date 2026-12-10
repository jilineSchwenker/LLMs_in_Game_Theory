from datetime import datetime

_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').

    Slash dates are read as month/day/year when that is valid. Ambiguous
    slash dates (both parts <= 12) therefore resolve to month-first.
    """
    s = text.strip()
    if "/" in s:
        a, b, year = s.split("/")
        a, b = int(a), int(b)
        y = int(year)
        if a > 12 and b <= 12:
            return datetime(y, b, a).strftime("%Y-%m-%d")
        return datetime(y, a, b).strftime("%Y-%m-%d")
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise ValueError(f"unsupported date: {text!r}")
