import re


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s:
        raise ValueError("empty duration")
    if not re.fullmatch(r"(\d+h\s*)?(\d+m\s*)?(\d+s)?", s) or not re.search(r"\d", s):
        raise ValueError(f"invalid duration: {text!r}")
    total = 0
    for value, unit in re.findall(r"(\d+)\s*([hms])", s):
        total += int(value) * {"h": 3600, "m": 60, "s": 1}[unit]
    return total
