from pathlib import Path

from picsqueeze.analysis import _suggest_for_image  # type: ignore
from PIL import Image


def _make_image(width: int, height: int, mode: str, fmt: str | None):
    img = Image.new(mode, (width, height))
    img.format = fmt  # type: ignore[attr-defined]
    return img


def test_large_image_triggers_resize_suggestion():
    img = _make_image(3000, 2000, "RGB", "JPEG")
    text = _suggest_for_image(img)
    assert "resizing" in text.lower()


def test_png_without_alpha_gets_format_hint(tmp_path: Path):
    img = _make_image(800, 600, "RGB", "PNG")
    text = _suggest_for_image(img)
    assert "png" in text.lower()
