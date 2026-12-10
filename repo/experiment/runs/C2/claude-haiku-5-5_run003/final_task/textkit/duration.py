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
    seen = []
    while pos < len(s):
        if s[pos].isspace():
            pos += 1
            continue
        m = _PART.match(s, pos)
        if not m:
            raise ValueError(f"invalid duration: {text!r}")
        seen.append(m.group(2))
        total += int(m.group(1)) * units[m.group(2)]
        pos = m.end()
    if not seen or seen != sorted(seen, key=lambda u: "hms".index(u)) or len(set(seen)) != len(seen):
        raise ValueError(f"invalid duration: {text!r}")
    return total
