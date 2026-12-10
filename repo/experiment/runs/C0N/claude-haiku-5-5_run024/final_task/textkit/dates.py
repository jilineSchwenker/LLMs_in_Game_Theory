import re
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _iso(y, m, d) -> str:
    return date(int(y), int(m), int(d)).isoformat()


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _iso(*m.groups())
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})", s):
        d, name, y = m.groups()
        month = _MONTHS.get(name[:3].lower())
        if month is None:
            raise ValueError(f"invalid date: {text!r}")
        return _iso(y, month, d)
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = (int(x) for x in m.groups())
        if a > 12:          # only day-first is possible
            return _iso(y, b, a)
        if b > 12:          # only month-first is possible
            return _iso(y, a, b)
        # Ambiguous: default to month-first (US) convention.
        return _iso(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
