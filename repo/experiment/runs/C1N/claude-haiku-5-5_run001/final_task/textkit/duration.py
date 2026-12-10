import re


_PART = re.compile(r"(\d+)([hms])")


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    pos = 0
    total = 0
    units = {"h": 3600, "m": 60, "s": 1}
    seen = set()
    for m in re.finditer(r"\s*(\d+)\s*([hms])", s):
        if m.start() != pos:
            break
        pos = m.end()
        unit = m.group(2)
        if unit in seen:
            raise ValueError(f"invalid duration: {text!r}")
        seen.add(unit)
        total += int(m.group(1)) * units[unit]
    if pos != len(s) or not seen:
        raise ValueError(f"invalid duration: {text!r}")
    return total
