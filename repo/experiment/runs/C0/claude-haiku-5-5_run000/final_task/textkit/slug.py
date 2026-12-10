import re
import unicodedata


def slugify(text: str) -> str:
    """Return a lowercase URL slug: ASCII letters and digits separated by single hyphens."""
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    return "-".join(re.findall(r"[a-z0-9]+", ascii_text.lower()))
