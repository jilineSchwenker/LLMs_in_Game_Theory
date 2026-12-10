import re


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip().lower()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    units = {"h": 3600, "m": 60, "s": 1}
    pattern = r"(\d+)\s*([hms])"
    pos = 0
    total = 0
    for m in re.finditer(pattern, s):
        if m.start() != pos and s[pos:m.start()].strip():
            raise ValueError(f"invalid duration: {text!r}")
        if s[pos:m.start()].strip():
            raise ValueError(f"invalid duration: {text!r}")
        total += int(m.group(1)) * units[m.group(2)]
        pos = m.end()
    if pos == 0 or s[pos:].strip():
        raise ValueError(f"invalid duration: {text!r}")
    return total
