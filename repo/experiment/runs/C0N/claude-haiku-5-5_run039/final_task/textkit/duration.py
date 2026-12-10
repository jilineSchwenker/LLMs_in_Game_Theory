import re

_TOKEN = re.compile(r"\s*(\d+)\s*([hms])", re.IGNORECASE)
_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    pos = 0
    total = 0
    stripped = text.strip()
    if not stripped:
        raise ValueError(f"invalid duration: {text!r}")
    while pos < len(stripped):
        m = _TOKEN.match(stripped, pos)
        if not m:
            raise ValueError(f"invalid duration: {text!r}")
        total += int(m.group(1)) * _UNITS[m.group(2).lower()]
        pos = m.end()
        if pos < len(stripped) and not stripped[pos].isspace() and not stripped[pos].isdigit():
            raise ValueError(f"invalid duration: {text!r}")
    return total
