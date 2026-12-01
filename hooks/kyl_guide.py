"""Serve the Know Your Landscape guide as its original HTML page."""

from pathlib import Path


def on_post_build(config, **kwargs):
    docs = Path(config["docs_dir"])
    site = Path(config["site_dir"])
    source = docs / "kyl-guide" / "index.html"
    target = site / "community" / "know-your-landscape" / "index.html"
    if source.is_file() and target.parent.is_dir():
        target.write_bytes(source.read_bytes())
