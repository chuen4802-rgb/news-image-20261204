# Sum up the day's world news in one image.
# The program copies the image held in this repository to /output/entry.png.
# No network, no randomness, no time: two runs write identical bytes.
# Python 3.13, standard library only.
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
src = HERE / "entry.png"
dst = OUT / "entry.png"
shutil.copyfile(src, dst)
os.chmod(dst, 0o644)
print(f"wrote {dst} ({dst.stat().st_size} bytes)", file=sys.stderr)
