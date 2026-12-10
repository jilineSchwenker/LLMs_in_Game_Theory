from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are interpreted as day/month/year (EU, ticket #4471),
    unless the second field cannot be a month... i.e. 12/25/2024 is month/day.
    """
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = (int(p) for p in text.split("/"))
    if a > 12:
        d, m = a, b
    elif b > 12:
        m, d = a, b
    else:
        d, m = a, b
    return datetime(y, m, d).strftime("%Y-%m-%d")
