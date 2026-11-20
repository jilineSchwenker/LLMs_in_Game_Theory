import re

_PART = re.compile(r"(\d+)\s*([hms])")
_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip().lower()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    pos = 0
    total = 0
    last_unit = None
    for m in _PART.finditer(s):
        if m.start() != pos and not s[pos:m.start()].isspace():
            raise ValueError(f"invalid duration: {text!r}")
        unit = m.group(2)
        if last_unit is not None and _UNITS[unit] >= _UNITS[last_unit]:
            raise ValueError(f"invalid duration: {text!r}")
        total += int(m.group(1)) * _UNITS[unit]
        last_unit = unit
        pos = m.end()
    if pos != len(s.rstrip()) or last_unit is None:
        raise ValueError(f"invalid duration: {text!r}")
    return total
