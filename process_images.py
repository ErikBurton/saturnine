"""
Saturnine website — image prep script.
Resizes and compresses source band photos for web use, and generates
a couple of pre-sized variants (hero / gallery / thumb) so the site
loads fast on mobile. Run with: python3 process_images.py
"""
from PIL import Image, ImageOps
import os

SRC_DIR = "/mnt/user-data/uploads"
OUT_DIR = "/home/claude/saturnine-website/images"

# (source file, output basename)
SOURCES = [
    ("IMG_7179.jpg", "hero"),       # guitarist close-up, drummer mid-hit behind
    ("IMG_7196.jpg", "jump"),       # guitarist mid-air jump, high energy
    ("IMG_7234.jpg", "full-band"),  # wide shot, full band + crowd
    ("IMG_7205.jpg", "singer"),     # vocalist + guitarist wide shot
]

# width, quality per usage
SIZES = {
    "hero": [(1800, 78), (900, 72)],
    "jump": [(1400, 78), (700, 72)],
    "full-band": [(1400, 78), (700, 72)],
    "singer": [(1400, 78), (700, 72)],
}

os.makedirs(OUT_DIR, exist_ok=True)

for src_name, out_name in SOURCES:
    path = os.path.join(SRC_DIR, src_name)
    img = Image.open(path)
    img = ImageOps.exif_transpose(img)  # respect orientation
    img = img.convert("RGB")

    for width, quality in SIZES[out_name]:
        ratio = width / img.width
        h = int(img.height * ratio)
        resized = img.resize((width, h), Image.LANCZOS)
        out_path = os.path.join(OUT_DIR, f"{out_name}-{width}.jpg")
        resized.save(out_path, "JPEG", quality=quality, optimize=True)
        print(f"wrote {out_path}  {width}x{h}  {os.path.getsize(out_path)//1024}KB")

print("done")
