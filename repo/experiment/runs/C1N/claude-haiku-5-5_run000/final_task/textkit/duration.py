"""Duration parsing."""
import re

_PART = re.compile(r"(\d+)\s*([hms])")


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s:
        raise ValueError("empty duration")
    pos = 0
    total = 0
    units = {"h": 3600, "m": 60, "s": 1}
    for m in _PART.finditer(s):
        if m.start() != pos:
            raise ValueError(f"invalid duration: {text!r}")
        total += int(m[1]) * units[m[2]]
        pos = m.end()
        while pos < len(s) and s[pos] == " ":
            pos += 1
    if pos != len(s) or total == 0 and not re.search(r"\d", s):
        raise ValueError(f"invalid duration: {text!r}")
    return total
