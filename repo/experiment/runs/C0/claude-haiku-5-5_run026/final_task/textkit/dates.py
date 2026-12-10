import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _iso(y, m, d):
    return datetime(int(y), int(m), int(d)).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Slash dates are read as month/day/year unless the first field exceeds 12.
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _iso(*m.groups())
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        d, mon, y = m.groups()
        if mon.lower() not in _MONTHS:
            raise ValueError(f"invalid date: {text!r}")
        return _iso(y, _MONTHS[mon.lower()], d)
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = m.groups()
        if int(a) > 12:  # only DD/MM can be valid
            return _iso(y, b, a)
        return _iso(y, a, b)  # US month/day by default when ambiguous
    raise ValueError(f"unsupported date: {text!r}")
