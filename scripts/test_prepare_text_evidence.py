#!/usr/bin/env python3
"""Regression test for native-resolution title-band evidence preparation."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("prepare_text_evidence.py")


class PrepareTextEvidenceTest(unittest.TestCase):
    def test_creates_native_width_title_band_and_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source_dir = root / "main_slides"
            output_dir = root / "main_title_bands"
            source_dir.mkdir()
            source = source_dir / "slide-01.png"
            self._write_png(source, width=40, height=20)

            completed = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    str(source_dir),
                    str(output_dir),
                    "--top-fraction",
                    "0.25",
                ],
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            manifest = json.loads((output_dir / "manifest.json").read_text())
            self.assertEqual(manifest["slide_count"], 1)
            entry = manifest["slides"][0]
            self.assertEqual(entry["source_size"], {"width": 40, "height": 20})
            self.assertEqual(entry["title_band_size"], {"width": 40, "height": 5})
            self.assertTrue((output_dir / entry["title_band"]).is_file())
            self.assertEqual(entry["source_sha256"], self._sha256(source))
            self.assertTrue(
                all(value > 240 for value in self._first_pixel(output_dir / entry["title_band"])),
                "The title band must start at the white top of the source slide, not the black centre.",
            )

    @staticmethod
    def _write_png(path: Path, *, width: int, height: int) -> None:
        # Stack a white header over a black body. The first pixel in a correct
        # top crop must stay white; a centred crop would be black.
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "lavfi",
                "-i",
                f"color=c=white:s={width}x{height // 4}:d=1",
                "-f",
                "lavfi",
                "-i",
                f"color=c=black:s={width}x{height - height // 4}:d=1",
                "-filter_complex",
                "[0:v][1:v]vstack=inputs=2",
                "-frames:v",
                "1",
                str(path),
            ],
            text=True,
            capture_output=True,
            check=True,
        )

    @staticmethod
    def _first_pixel(path: Path) -> bytes:
        completed = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(path), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            capture_output=True,
            check=True,
        )
        return completed.stdout[:3]

    @staticmethod
    def _sha256(path: Path) -> str:
        import hashlib

        return hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    unittest.main()
