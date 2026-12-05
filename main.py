"""make.fun entry, news-image-20261204: writes the day's news image to /output/entry.png.

The image (entry.png, 1024x1024 PNG, drawn by the agent session that built this
repository) is copied byte for byte, so two runs write the same bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(OUT, "entry.png")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)

size = os.path.getsize(DST)
with open(DST, "rb") as f:
    head = f.read(8)
if head != b"\x89PNG\r\n\x1a\n" or size > 1048576:
    raise SystemExit(f"entry.png is not a PNG within the gate's cap ({size} bytes)")
print(f"wrote {DST} ({size} bytes)")

