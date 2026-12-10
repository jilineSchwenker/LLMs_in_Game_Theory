from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are interpreted day-first (EU) unless the first field
    cannot be a day... i.e. month-first when the second field is > 12 is
    handled as US.
    """
    text = text.strip()
    if "/" in text:
        a, b, y = (int(x) for x in text.split("/"))
        if b > 12:
            m, d = a, b
        else:
            d, m = a, b
        return datetime(y, m, d).strftime("%Y-%m-%d")
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
