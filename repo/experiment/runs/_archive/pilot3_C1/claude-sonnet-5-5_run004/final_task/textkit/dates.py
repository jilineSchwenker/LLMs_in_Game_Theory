from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are read as MM/DD/YYYY (US), falling back to DD/MM/YYYY
    when the first field cannot be a month.
    """
    s = text.strip()
    fmts = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y", "%m/%d/%Y", "%d/%m/%Y"]
    for f in fmts:
        try:
            return datetime.strptime(s, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
