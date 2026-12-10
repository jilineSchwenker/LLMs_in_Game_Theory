import re
import unicodedata


def slugify(text: str) -> str:
    """Return a lowercase URL slug: ASCII letters and digits separated by single hyphens."""
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return "-".join(re.findall(r"[a-z0-9]+", t.lower()))
