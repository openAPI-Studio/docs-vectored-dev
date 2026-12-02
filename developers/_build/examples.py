"""Code samples read from developers/examples/, so the pages show the code
that builds (each example is built against the SDK before it is published)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "examples"


def example(path):
    return (ROOT / path).read_text(encoding="utf-8")
