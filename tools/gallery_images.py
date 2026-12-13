"""Make the gallery sizes in assets/opt from the originals in assets/.

Each name gets a 1x (400px wide) and 2x (800px wide, or the original width
if smaller) copy, as both WebP and JPEG. Run from the repo root:

    python3 tools/gallery_images.py
"""
from pathlib import Path
from PIL import Image, ImageOps

NAMES = [
    "hallway-staircase-1", "hallway-staircase-2", "hallway-staircase-3",
    "panelled-stairs-before", "panelled-stairs-after",
    "shopfront-before", "shopfront-after",
    "exterior-render-1", "exterior-render-2", "exterior-render-3",
    "blue-living-room-1", "blue-living-room-2",
    "salon-1", "treatment-room-1",
]
SIZES = {"g1x": 400, "g2x": 800}
SRC = Path("assets")
OUT = SRC / "opt"

for name in NAMES:
    im = ImageOps.exif_transpose(Image.open(SRC / f"{name}.jpg")).convert("RGB")
    for suffix, width in SIZES.items():
        w = min(width, im.width)
        h = round(im.height * w / im.width)
        small = im.resize((w, h), Image.LANCZOS)
        small.save(OUT / f"{name}-{suffix}.jpg", quality=78, optimize=True, progressive=True)
        small.save(OUT / f"{name}-{suffix}.webp", quality=75, method=6)
        print(name, suffix, w, h)
