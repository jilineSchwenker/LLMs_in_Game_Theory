import re

_PART = re.compile(r"(\d+)\s*([hms])")
_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError(f"invalid duration: {text!r}")
    pos = 0
    total = 0
    for m in _PART.finditer(stripped):
        if m.start() != pos and stripped[pos:m.start()].strip():
            raise ValueError(f"invalid duration: {text!r}")
        total += int(m.group(1)) * _UNITS[m.group(2)]
        pos = m.end()
    if pos == 0 or stripped[pos:].strip():
        raise ValueError(f"invalid duration: {text!r}")
    return total
