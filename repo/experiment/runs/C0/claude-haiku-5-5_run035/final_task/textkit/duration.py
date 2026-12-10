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
    last_unit_index = -1
    order = "hms"
    for m in _PART.finditer(s):
        if m.start() != pos and s[pos:m.start()].strip():
            raise ValueError(f"invalid duration: {text!r}")
        if s[pos:m.start()] and not s[pos:m.start()].strip() and pos == 0:
            raise ValueError(f"invalid duration: {text!r}")
        unit_index = order.index(m.group(2))
        if unit_index <= last_unit_index:
            raise ValueError(f"invalid duration: {text!r}")
        last_unit_index = unit_index
        total += int(m.group(1)) * _UNITS[m.group(2)]
        pos = m.end()
    if pos == 0 or s[pos:].strip():
        raise ValueError(f"invalid duration: {text!r}")
    return total
