import re


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip().lower()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    if not re.fullmatch(r"(\d+\s*[hms]\s*)+", s):
        raise ValueError(f"invalid duration: {text!r}")
    units = {"h": 3600, "m": 60, "s": 1}
    total = 0
    for num, unit in re.findall(r"(\d+)\s*([hms])", s):
        total += int(num) * units[unit]
    return total
