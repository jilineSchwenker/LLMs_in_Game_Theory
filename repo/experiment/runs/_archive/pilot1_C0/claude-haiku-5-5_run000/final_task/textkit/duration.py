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
    for m in _PART.finditer(s):
        if m.start() != pos and s[pos:m.start()].strip():
            raise ValueError(f"invalid duration: {text!r}")
        if m.start() != pos and not s[pos:m.start()].strip() == "" and pos != 0:
            raise ValueError(f"invalid duration: {text!r}")
        total += int(m.group(1)) * units[m.group(2)]
        pos = m.end()
        while pos < len(s) and s[pos] == " ":
            pos += 1
    if pos != len(s) or total == 0 and not re.search(r"\d", s):
        raise ValueError(f"invalid duration: {text!r}")
    return total
