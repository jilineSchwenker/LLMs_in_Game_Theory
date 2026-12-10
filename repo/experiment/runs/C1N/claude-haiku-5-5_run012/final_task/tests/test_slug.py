from textkit.slug import slugify


def test_basic():
    assert slugify("Hello World") == "hello-world"


def test_collapses_whitespace():
    assert slugify("  Many   spaces  ") == "many-spaces"


def test_strips_punctuation_and_accents():
    assert slugify("Café & Bar!") == "cafe-bar"
