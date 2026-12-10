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
    seen = []
    for m in re.finditer(r"\s*(\d+)\s*([hms])", s):
        if m.start() != pos:
            break
        pos = m.end()
        total += int(m.group(1)) * units[m.group(2)]
        seen.append(m.group(2))
    if pos != len(s) or not seen:
        raise ValueError(f"invalid duration: {text!r}")
    if seen != sorted(seen, key=lambda u: "hms".index(u)) or len(set(seen)) != len(seen):
        raise ValueError(f"invalid duration: {text!r}")
    return total
