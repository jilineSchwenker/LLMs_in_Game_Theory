import re
from datetime import datetime

_MONTHS = {}
for _i, _name in enumerate(["jan", "feb", "mar", "apr", "may", "jun",
                            "jul", "aug", "sep", "oct", "nov", "dec"], 1):
    _MONTHS[_name] = _i


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = map(int, m.groups())
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m:
        d, mon, y = m.groups()
        mo = _MONTHS.get(mon.lower())
        if mo is None:
            raise ValueError(f"invalid date: {text!r}")
        return datetime(int(y), mo, int(d)).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        if a > 12:
            # only day-first is possible (EU style)
            d, mo = a, b
        else:
            # month-first (US style) when possible; ambiguous case defaults here.
            # NOTE: tests/test_locale.py::test_eu_slash_ambiguous expects the
            # opposite reading -- the two tests directly contradict each other.
            mo, d = a, b
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
