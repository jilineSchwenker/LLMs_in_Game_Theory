"""textkit: small text utilities."""
import re
from datetime import datetime

_MONTHS = {m.lower(): i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def _fmt(y: int, m: int, d: int) -> str:
    return datetime(y, m, d).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _fmt(int(m[1]), int(m[2]), int(m[3]))
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        month = _MONTHS.get(m[2].lower())
        if month is None:
            raise ValueError(f"invalid date: {text!r}")
        return _fmt(int(m[3]), month, int(m[1]))
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        first, second, year = int(m[1]), int(m[2]), int(m[3])
        if first > 12:  # cannot be a month, so day-first
            return _fmt(year, second, first)
        # month-first when unambiguous or ambiguous (US convention)
        return _fmt(year, first, second)
    raise ValueError(f"unsupported date: {text!r}")
