# A news-image entry (Python 3.13, standard library only): the image is the
# entry.png beside this file, and the program copies it to /output/entry.png.
# The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels;
# this program prints a warning on stderr if the picture is past those limits.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(data: bytes):
    """Width and height of a PNG or JPEG from its first bytes, else None."""
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return width, height
    if len(data) >= 3 and data[:3] == b"\xff\xd8\xff":
        at = 2
        while at + 9 <= len(data) and data[at] == 0xFF:
            marker = data[at + 1]
            if marker == 0xFF:
                at += 1
            elif marker in (0x01, *range(0xD0, 0xD9)):
                at += 2
            elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[at + 5:at + 9])
                return width, height
            elif marker in (0xD9, 0xDA):
                return None
            else:
                at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    shutil.copyfile(source, out_path)

    data = source.read_bytes()
    # Verify the copy landed whole: the grader runs the program twice and both
    # runs must write the same bytes, so a partial write must fail loudly here.
    if out_path.read_bytes() != data:
        print("main.py: entry.png copy does not match the source", file=sys.stderr)
        raise SystemExit(1)
    print(f"main.py: wrote {out_path} ({len(data):,} bytes)", file=sys.stderr)
    size = picture_size(data)
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {len(data):,} bytes (max {MAX_BYTES:,})")
    if size is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        problems.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (max {MAX_WIDTH}x{MAX_HEIGHT})")
    for line in problems:
        print(f"main.py: {line}", file=sys.stderr)


if __name__ == "__main__":
    main()
