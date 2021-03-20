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

## Status

Work in progress. The CLI and analysis core are being sketched out step by
step with small, incremental changes.

