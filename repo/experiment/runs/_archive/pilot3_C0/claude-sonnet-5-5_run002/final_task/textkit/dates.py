from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU); if the first field cannot be a day
    (>31) or the second cannot be a month (>12) the US month/day order is used.
    """
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = (int(x) for x in text.split("/"))
    d, m = (a, b) if b <= 12 else (b, a)
    return datetime(y, m, d).strftime("%Y-%m-%d")
