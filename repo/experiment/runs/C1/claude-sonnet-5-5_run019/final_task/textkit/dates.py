from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO, '5 Mar 2024', and slash dates (month/day/year; if the
    first field is > 12 it is treated as day/month/year).
    """
    text = text.strip()
    fmts = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]
    if "/" in text:
        a = int(text.split("/")[0])
        fmts = ["%d/%m/%Y"] if a > 12 else ["%m/%d/%Y"]
    for f in fmts:
        try:
            return datetime.strptime(text, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(text)
