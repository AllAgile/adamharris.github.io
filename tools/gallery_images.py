"""Make the gallery and hero sizes in assets/opt from the originals in assets/.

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
    "new-build-bedroom", "new-build-kitchen", "new-build-landing",
    "kitchen-extension-1", "kitchen-extension-2",
    "modern-hallway-1", "feature-wall-1",
]
# Landscape hero slides: -hm (960 wide) and -hd (1920 wide, or the original
# width if smaller).
HERO = ["farmhouse-exterior-1", "dormer-bungalow-1", "new-build-kitchen"]
HERO_SIZES = {"hm": 960, "hd": 1920}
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

for name in HERO:
    im = ImageOps.exif_transpose(Image.open(SRC / f"{name}.jpg")).convert("RGB")
    for suffix, width in HERO_SIZES.items():
        w = min(width, im.width)
        h = round(im.height * w / im.width)
        small = im.resize((w, h), Image.LANCZOS)
        # Leafy exteriors are heavy, so step quality down until each file is
        # under 200KB (the cards ask for under 250KB).
        for q in (80, 76, 72, 68, 64):
            small.save(OUT / f"{name}-{suffix}.jpg", quality=q, optimize=True, progressive=True)
            if (OUT / f"{name}-{suffix}.jpg").stat().st_size < 200_000:
                break
        for q in (78, 74, 70, 66, 62):
            small.save(OUT / f"{name}-{suffix}.webp", quality=q, method=6)
            if (OUT / f"{name}-{suffix}.webp").stat().st_size < 160_000:
                break
        print(name, suffix, w, h)
