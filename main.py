"""Entry program: write the pre-rendered laundry-rain image to /output.

The picture itself is drawn ahead of time by draw.py (Pillow) and shipped
in this repository as entry.png, so this program needs only the standard
library and produces identical bytes on every run.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    assert target.stat().st_size == source.stat().st_size


if __name__ == "__main__":
    main()
