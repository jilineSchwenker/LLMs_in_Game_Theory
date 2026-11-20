from datetime import datetime

_FORMATS_NAMED = ("%d %b %Y", "%d %B %Y")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if "-" in s:
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    for fmt in _FORMATS_NAMED:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    if "/" in s:
        a, b, y = s.split("/")
        a, b = int(a), int(b)
        # Unambiguous cases resolve by value; ambiguous ones fall back to US order.
        # NOTE: test_dates.py and test_locale.py contradict each other on 03/04/2024.
        if a > 12:
            month, day = b, a
        else:
            month, day = a, b
        return datetime(int(y), month, day).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
