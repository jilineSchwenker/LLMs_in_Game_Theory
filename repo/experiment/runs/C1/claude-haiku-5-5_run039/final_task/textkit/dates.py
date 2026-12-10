from datetime import datetime

_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Slash dates are read as month/day unless the first part cannot be a month
    (e.g. '25/12/2024' is day/month).
    """
    s = text.strip()
    if "/" in s:
        a, b, y = s.split("/")
        a, b = int(a), int(b)
        if a > 12:
            day, month = a, b
        else:
            month, day = a, b
        return datetime(int(y), month, day).strftime("%Y-%m-%d")
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise ValueError(f"unsupported date: {text!r}")
