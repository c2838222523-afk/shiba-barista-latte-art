"""Write the Shiba barista picture to /output/entry.png.

The picture: a focused Shiba Inu in a barista apron and bow tie, tongue
out in concentration, pouring a heart into a ceramic cup of latte.
"""
import os
import shutil
import struct

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")

size = os.path.getsize(src)
assert 10_000 < size <= 1_048_576, f"entry.png is {size} bytes, gate is 1 MiB"
with open(src, "rb") as f:
    header = f.read(24)
assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
width, height = struct.unpack(">II", header[16:24])
assert width <= 1024 and height <= 1024, f"entry.png is {width}x{height}"

os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
print(f"wrote /output/entry.png ({width}x{height}, {size} bytes)")
