#!/usr/bin/env python3
"""Create native-pixel title bands for text-rendering review evidence.

The script deliberately fails if it cannot make the crops.  A review must not
silently fall back to a resized gallery image for a missing/garbled-text claim.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path


IMAGE_SUFFIXES = {".bmp", ".jpeg", ".jpg", ".png", ".ppm", ".tif", ".tiff", ".webp"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def crop_with_pillow(source: Path, destination: Path, band_height: int) -> tuple[int, int]:
    from PIL import Image  # type: ignore[import-not-found]

    with Image.open(source) as image:
        width, height = image.size
        image.crop((0, 0, width, band_height)).save(destination, format="PNG")
    return width, height


def ffprobe_dimensions(source: Path) -> tuple[int, int]:
    completed = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height",
            "-of",
            "json",
            str(source),
        ],
        text=True,
        capture_output=True,
        check=False,
    )
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or completed.stdout.strip())
    streams = json.loads(completed.stdout).get("streams", [])
    try:
        stream = streams[0]
        return int(stream["width"]), int(stream["height"])
    except (IndexError, KeyError, TypeError, ValueError) as exc:
        raise RuntimeError(f"Could not read dimensions for {source}") from exc


def crop_with_ffmpeg(source: Path, destination: Path, width: int, band_height: int) -> None:
    completed = subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(source),
            "-vf",
            f"crop={width}:{band_height}:0:0",
            "-frames:v",
            "1",
            str(destination),
        ],
        text=True,
        capture_output=True,
        check=False,
    )
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or completed.stdout.strip())


def make_title_band(source: Path, destination: Path, fraction: float) -> dict[str, object]:
    try:
        from PIL import Image  # type: ignore[import-not-found]  # noqa: F401
    except ModuleNotFoundError:
        if shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None:
            raise RuntimeError(
                "Native title-band evidence requires Pillow or ffmpeg/ffprobe. "
                "Install one of them; do not continue with scaled preview images."
            )
        width, height = ffprobe_dimensions(source)
        band_height = max(1, math.ceil(height * fraction))
        crop_with_ffmpeg(source, destination, width, band_height)
        backend = "ffmpeg"
    else:
        with Image.open(source) as image:
            width, height = image.size
        band_height = max(1, math.ceil(height * fraction))
        crop_with_pillow(source, destination, band_height)
        backend = "Pillow"

    return {
        "source": source.name,
        "source_size": {"width": width, "height": height},
        "source_sha256": sha256(source),
        "title_band": destination.name,
        "title_band_size": {"width": width, "height": band_height},
        "title_band_sha256": sha256(destination),
        "backend": backend,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create native-pixel title bands and a manifest for slide-review evidence."
    )
    parser.add_argument("source_dir", type=Path, help="Directory containing numbered rendered main slides")
    parser.add_argument("output_dir", type=Path, help="New directory for title-band PNGs and manifest")
    parser.add_argument(
        "--top-fraction",
        type=float,
        default=0.22,
        help="Top fraction of every slide to retain (default: 0.22)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not 0 < args.top_fraction <= 1:
        raise ValueError("--top-fraction must be greater than 0 and at most 1")
    if not args.source_dir.is_dir():
        raise ValueError(f"Source directory does not exist: {args.source_dir}")
    if args.output_dir.exists():
        raise ValueError(f"Output directory already exists: {args.output_dir}")

    slides = sorted(
        path for path in args.source_dir.iterdir() if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES
    )
    if not slides:
        raise ValueError(f"No rendered slide images found in: {args.source_dir}")

    args.output_dir.mkdir(parents=True)
    entries = []
    try:
        for source in slides:
            destination = args.output_dir / f"{source.stem}.png"
            entries.append(make_title_band(source, destination, args.top_fraction))
    except Exception:
        shutil.rmtree(args.output_dir)
        raise

    manifest = {
        "schema": "review-defense-deck/title-evidence/v1",
        "source_dir": str(args.source_dir),
        "top_fraction": args.top_fraction,
        "slide_count": len(entries),
        "slides": entries,
    }
    (args.output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Created {len(entries)} native-pixel title bands in {args.output_dir}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
