# PicSqueeze - Image Optimization Helper

PicSqueeze is a small command line helper that scans a folder of images and
prints simple suggestions about how they could be optimized.

The focus of this project is on explaining **what** to improve (dimensions,
format, potential compression) instead of actually performing destructive
operations.

This is a solo side project, so the code aims to stay lightweight and easy
to understand.

## Quick idea

- Point PicSqueeze at a directory
- It walks files and detects basic image metadata
- It prints a report with rough optimization hints

The tool is intentionally conservative: it never overwrites images or writes
new files. You can wire it into your own workflow or just run it ad hoc.

## Usage

After installing the package (or running it via `python -m`), you can invoke:

```bash
picsq ./assets
```

The output is a plain text list with one entry per image, including size,
mode, detected format and a short suggestion line.

You can point it at individual image files as well:

```bash
picsq hero.jpg avatar.png
```

The CLI has no configuration system yet; the idea is to keep the tool small
and make options grow only when needed.

## Status

Work in progress. The CLI and analysis core are being sketched out step by
step with small, incremental changes.

## Local development

If you want to poke at the code locally:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
make test
```

The tests are intentionally light and mostly serve as a safety net around the
image suggestion heuristics and file discovery helpers.
