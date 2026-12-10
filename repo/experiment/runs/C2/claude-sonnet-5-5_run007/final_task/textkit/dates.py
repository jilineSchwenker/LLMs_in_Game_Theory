import re
from datetime import datetime

_FORMATS = ("%Y-%m-%d", "%d %b %Y", "%d %B %Y")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are read as month/day/year (US), per the documented example.
    """
    text = text.strip()
    for f in _FORMATS:
        try:
            return datetime.strptime(text, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    if re.fullmatch(r"\d{1,2}/\d{1,2}/\d{4}", text):
        return datetime.strptime(text, "%m/%d/%Y").strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
