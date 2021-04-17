import argparse
from pathlib import Path
from typing import List

from .analysis import analyze_paths
from .files import iter_image_files, normalize_paths


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="picsq",
        description="Scan images and print simple optimization suggestions.",
    )
    parser.add_argument(
        "paths",
        nargs="+",
        help="One or more files or directories containing images.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Only show the first N images (0 = no limit).",
    )
    return parser


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    roots = normalize_paths(args.paths)
    all_images = []
    for root in roots:
        all_images.extend(iter_image_files(root))

    if args.limit and args.limit > 0:
        all_images = all_images[: args.limit]

    suggestions = analyze_paths(all_images)

    if not suggestions:
        print("No readable images found.")
        return 0

    for item in suggestions:
        rel = Path(item.path)
        print(f"{rel} [{item.width}x{item.height} {item.mode} {item.format}]")
        print(f"  -> {item.suggestion}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
