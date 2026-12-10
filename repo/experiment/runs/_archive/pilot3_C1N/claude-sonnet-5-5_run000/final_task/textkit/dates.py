import re
import unicodedata
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and slash dates.
    Slash dates are day-first (EU, ticket #4471) unless only month-first
    is valid ('12/25/2024').
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        y, mo, d = map(int, m.groups())
        return date(y, mo, d).isoformat()
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\.?,?\s+(\d{4})", t)
    if m:
        mo = _MONTHS.get(m.group(2)[:3].lower())
        if mo:
            return date(int(m.group(3)), mo, int(m.group(1))).isoformat()
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)
    if m:
        a, b, y = map(int, m.groups())
        try:
            return date(y, b, a).isoformat()
        except ValueError:
            return date(y, a, b).isoformat()
    raise ValueError(f"unsupported date: {text!r}")
