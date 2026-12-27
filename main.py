#!/usr/bin/env python3
"""Night-shift penguin: ship the one picture this repo was built around.

The keeper is bigger than his lighthouse, one flipper on the crank and
the other wrapped around a mug, while the beam tucks three sleepy
boats in for the night. This program simply delivers that picture
to the place the judge looks for it.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "picture.png"


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_picture() -> None:
    head = PICTURE.read_bytes()[:8]
    if head != PNG_MAGIC:
        raise SystemExit(f"picture.png is not a PNG (starts {head!r})")
    size = PICTURE.stat().st_size
    if size > 1_048_576:
        raise SystemExit(f"picture.png is {size} bytes, over the 1 MiB gate")


def deliver(destination: Path) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, destination)
    return destination


def main() -> None:
    check_picture()
    try:
        written = deliver(Path("/output/entry.png"))
    except OSError:
        # Local dry run outside the judging box: keep the picture nearby.
        written = deliver(HERE / "output" / "entry.png")
    print(f"lamp lit, boats tucked in: {written} ({written.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
