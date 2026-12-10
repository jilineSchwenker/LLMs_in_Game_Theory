from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and slash dates.
    Slash dates are day-first (EU, ticket #4471) unless the first field
    cannot be a day-of-month... i.e. unless the second field is >12.
    """
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = text.split("/")
    a, b, y = int(a), int(b), int(y)
    d, m = (b, a) if b > 12 and a <= 12 else (a, b)
    return datetime(y, m, d).strftime("%Y-%m-%d")
