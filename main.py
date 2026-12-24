"""Write the Shiba barista picture to /output/entry.png.

The picture (chen's final version): minimalist cafe, lots of clean
negative space. A Shiba Inu in a simple apron leans over the counter,
head lowered, eyes locked on the cup, tongue tip out in concentration,
both paws steadying the milk pitcher. The latte art it is pouring is a
tiny portrait of its own face.
"""
import os
import shutil
import struct

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")

# Gate: whole PNG, at most 1 MiB, 1024x1024.
size = os.path.getsize(src)
assert 10_000 < size <= 1_048_576, f"entry.png is {size} bytes, gate is 1 MiB"
with open(src, "rb") as f:
    header = f.read(24)
assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
width, height = struct.unpack(">II", header[16:24])
assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"

os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
print(f"wrote /output/entry.png ({width}x{height}, {size} bytes)")
