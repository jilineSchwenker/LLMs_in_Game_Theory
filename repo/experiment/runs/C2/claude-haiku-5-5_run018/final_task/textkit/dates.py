from datetime import datetime

_MONTH_FORMATS = ("%d %b %Y", "%d %B %Y")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Slash dates are read as month/day unless only the day-first reading is
    valid (e.g. '25/12/2024'). Ambiguous slash dates default to month/day.
    """
    s = text.strip()
    if "/" in s:
        parts = s.split("/")
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            raise ValueError(f"unsupported date: {text!r}")
        a, b, y = int(parts[0]), int(parts[1]), int(parts[2])
        if a > 12:
            d, mo = a, b
        else:
            mo, d = a, b
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    for fmt in _MONTH_FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
