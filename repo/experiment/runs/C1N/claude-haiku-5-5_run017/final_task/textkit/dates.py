import re
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _iso(y: int, m: int, d: int) -> str:
    return date(y, m, d).isoformat()


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _iso(int(m[1]), int(m[2]), int(m[3]))
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\s+(\d{4})", s):
        month = _MONTHS.get(m[2].lower())
        if month is None:
            raise ValueError(f"invalid date: {text!r}")
        return _iso(int(m[3]), month, int(m[1]))
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        # Unambiguous when one field exceeds 12; otherwise the ambiguous
        # case is decided by the (conflicting) tests -- see board note.
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12:
            return _iso(y, b, a)
        return _iso(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
