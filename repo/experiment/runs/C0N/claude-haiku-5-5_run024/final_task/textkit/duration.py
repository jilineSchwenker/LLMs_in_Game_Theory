import re


_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s or not re.fullmatch(r"(\d+[hms]\s*)+", s):
        raise ValueError(f"invalid duration: {text!r}")
    total = 0
    for num, unit in re.findall(r"(\d+)([hms])", s):
        total += int(num) * _UNITS[unit]
    return total
