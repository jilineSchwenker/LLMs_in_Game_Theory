import re
def parse_duration(text):
    s = text.replace(" ", "")
    if not s or not re.fullmatch(r"(\d+[hms])+", s):
        raise ValueError(text)
    mult = {"h": 3600, "m": 60, "s": 1}
    return sum(int(n) * mult[u] for n, u in re.findall(r"(\d+)([hms])", s))
