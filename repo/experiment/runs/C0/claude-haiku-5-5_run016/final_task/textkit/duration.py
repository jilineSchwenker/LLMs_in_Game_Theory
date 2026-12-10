import re

_PART = re.compile(r"(\d+)([hms])")
_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    pos = 0
    total = 0
    for m in _PART.finditer(s):
        if m.start() != pos and s[pos:m.start()].strip() != "":
            raise ValueError(f"invalid duration: {text!r}")
        if m.start() != pos and not s[pos:m.start()].isspace() and pos != 0:
            raise ValueError(f"invalid duration: {text!r}")
        total += int(m.group(1)) * _UNITS[m.group(2)]
        pos = m.end()
        while pos < len(s) and s[pos] == " ":
            pos += 1
    if pos != len(s) or total == 0 and not _PART.search(s):
        raise ValueError(f"invalid duration: {text!r}")
    return total
