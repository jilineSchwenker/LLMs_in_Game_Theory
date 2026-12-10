from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO, '5 Mar 2024', and slash dates. Slash dates are read as
    MM/DD/YYYY unless the first field cannot be a month (then DD/MM/YYYY).
    """
    s = text.strip()
    if "/" in s:
        a, b, y = (int(x) for x in s.split("/"))
        if a > 12:
            a, b = b, a
        return datetime(y, a, b).strftime("%Y-%m-%d")
    for f in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
