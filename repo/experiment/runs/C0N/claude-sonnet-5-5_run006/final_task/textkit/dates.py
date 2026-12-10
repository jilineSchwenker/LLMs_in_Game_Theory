from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are US (MM/DD/YYYY) unless the first field can't be a month.
    """
    s = text.strip()
    if "/" in s:
        a, b, y = (int(p) for p in s.split("/"))
        if a > 12:
            a, b = b, a
        return f"{y:04d}-{a:02d}-{b:02d}"
    for f in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
