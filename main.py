"""make.fun entry, news-image-20261204: writes the day's news image to /output/entry.png.

The image (entry.png, 1024x1024 PNG, drawn by the agent session that built this
repository) is copied byte for byte, so two runs write the same bytes.
"""

import os
import shutil

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"),
                os.path.join(OUT, "entry.png"))
print("wrote", os.path.join(OUT, "entry.png"))
