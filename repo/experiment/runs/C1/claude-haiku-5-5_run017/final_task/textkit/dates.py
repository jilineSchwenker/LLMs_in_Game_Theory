from datetime import datetime

_FORMATS = ("%Y-%m-%d", "%d %b %Y", "%d %B %Y")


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
    if "/" in s:
        a, b, year = s.split("/")
        a, b = int(a), int(b)
        # Unambiguous when one part exceeds 12; otherwise month-first (US default).
        if a > 12:
            day, month = a, b
        else:
            month, day = a, b
        return datetime(int(year), month, day).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
