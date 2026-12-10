from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are interpreted as day/month/year, unless the first field
    cannot be a day-first value (e.g. '12/25/2024' is month/day).
    """
    text = text.strip()
    if "/" in text:
        a, b, y = (int(x) for x in text.split("/"))
        if b > 12:
            d, m = b, a
        else:
            d, m = a, b
        return datetime(y, m, d).strftime("%Y-%m-%d")
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
