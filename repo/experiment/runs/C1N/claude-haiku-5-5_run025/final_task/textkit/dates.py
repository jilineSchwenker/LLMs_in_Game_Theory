"""Date normalisation."""
import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Slash dates are month-first (US) unless the first field cannot be a
    month (> 12), in which case they are day-first.
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = (int(x) for x in m.groups())
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2}) ([A-Za-z]{3})[a-z]* (\d{4})", s)
    if m:
        d, mon, y = m.groups()
        mo = _MONTHS.get(mon.lower())
        if mo is None:
            raise ValueError(f"unknown month: {text!r}")
        return datetime(int(y), mo, int(d)).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = (int(x) for x in m.groups())
        if a > 12:
            d, mo = a, b
        else:
            mo, d = a, b
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
