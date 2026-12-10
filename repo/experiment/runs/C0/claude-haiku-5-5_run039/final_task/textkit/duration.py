import re

_PART = re.compile(r"(\d+)\s*([hms])")
_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    pos = 0
    total = 0
    last_unit = -1
    order = "hms"
    while pos < len(s):
        if s[pos].isspace():
            pos += 1
            continue
        m = _PART.match(s, pos)
        if not m:
            raise ValueError(f"invalid duration: {text!r}")
        unit = m.group(2)
        idx = order.index(unit)
        if idx <= last_unit:
            raise ValueError(f"invalid duration: {text!r}")
        last_unit = idx
        total += int(m.group(1)) * _UNITS[unit]
        pos = m.end()
    return total
