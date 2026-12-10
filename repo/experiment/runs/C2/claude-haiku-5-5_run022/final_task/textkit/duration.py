import re

_PART = re.compile(r"(\d+)\s*([hms])")


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip().lower()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    pos = 0
    total = 0
    units = {"h": 3600, "m": 60, "s": 1}
    order = "hms"
    last = -1
    while pos < len(s):
        m = _PART.match(s, pos)
        if not m:
            raise ValueError(f"invalid duration: {text!r}")
        idx = order.index(m.group(2))
        if idx <= last:
            raise ValueError(f"invalid duration: {text!r}")
        last = idx
        total += int(m.group(1)) * units[m.group(2)]
        pos = m.end()
        while pos < len(s) and s[pos].isspace():
            pos += 1
    return total
