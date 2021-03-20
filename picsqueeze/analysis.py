from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional

from PIL import Image


@dataclass
class ImageSuggestion:
    path: Path
    width: int
    height: int
    mode: str
    format: Optional[str]
    suggestion: str


def _suggest_for_image(img: Image.Image) -> str:
    width, height = img.size
    mode = img.mode
    fmt = img.format or ""

    oversized = width > 2400 or height > 2400
    is_photograph = mode in {"RGB", "RGBA"} and fmt.upper() in {"JPEG", "JPG"}

    if oversized:
        return "Image is quite large; consider resizing for web usage."

    if is_photograph:
        return "Photo JPEG detected; try stronger compression or WebP/AVIF."

    if fmt.upper() == "PNG" and mode in {"RGBA", "LA"}:
        return "Transparent PNG; check if fewer colors or WebP could work."

    if fmt.upper() == "PNG":
        return "PNG without alpha; a compressed JPEG or WebP might be enough."

    if fmt.upper() in {"WEBP", "AVIF"}:
        return "Modern format already; double-check quality settings only."

    return "Format not recognized; review manually."


def analyze_paths(paths: Iterable[Path]) -> List[ImageSuggestion]:
    suggestions: List[ImageSuggestion] = []

    for path in paths:
        try:
            with Image.open(path) as img:
                suggestion_text = _suggest_for_image(img)
                width, height = img.size
                suggestions.append(
                    ImageSuggestion(
                        path=path,
                        width=width,
                        height=height,
                        mode=img.mode,
                        format=img.format,
                        suggestion=suggestion_text,
                    )
                )
        except OSError:
            # Non-image file or unreadable image, skip silently for now.
            continue

    return suggestions

