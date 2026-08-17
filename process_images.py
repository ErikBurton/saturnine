"""
Saturnine website — image prep script.
Resizes and compresses source band photos for web use, and generates
a couple of pre-sized variants (hero / gallery / thumb) so the site
loads fast on mobile. Run with: python3 process_images.py
"""
from PIL import Image, ImageOps
import os

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

SRC_DIR = "/mnt/user-data/uploads"
OUT_DIR = "/home/claude/saturnine-website/images"

# (source file, output basename)
SOURCES = [
    ("IMG_7179.jpg", "hero"),       # guitarist close-up, drummer mid-hit behind
    ("IMG_7196.jpg", "jump"),       # guitarist mid-air jump, high energy
    ("IMG_7234.jpg", "full-band"),  # wide shot, full band + crowd
    ("IMG_7205.jpg", "singer"),     # vocalist + guitarist wide shot
    ("43A482BA-8137-46D0-9F2D-3BBED2C487C7.jpeg", "bassist-solo"),
    ("F0918304-CB81-40C9-9363-E8D39218ECCF.jpeg", "mohawk-mic"),
    ("6ED1219E-37F2-4E3B-9474-21F8349499B8.jpeg", "duo-bass-purple"),
    ("DD000ACA-F3AC-4E56-8026-11039E607709.jpeg", "drummer-cymbals"),
    ("3A2334F7-7367-43FE-B349-D1E1437B9F6D.jpeg", "duo-smile"),
    ("1219CE6A-E87B-4D96-B206-9405934F4B48.jpeg", "crowd"),
    ("4AB1F107-6E85-42FE-B47A-88EFC5F38080.jpeg", "pantera-singer"),
    ("E412A46F-B1C2-4A3E-A217-9F1111AA86B9.heic", "band-group"),  # full band, arms around each other
]

# width, quality per usage
SIZES = {
    "hero": [(1800, 78), (900, 72)],
    "jump": [(1400, 78), (700, 72)],
    "full-band": [(1400, 78), (700, 72)],
    "singer": [(1400, 78), (700, 72)],
    "bassist-solo": [(700, 76)],
    "mohawk-mic": [(900, 76)],
    "duo-bass-purple": [(900, 76)],
    "drummer-cymbals": [(900, 76)],
    "duo-smile": [(900, 76)],
    "crowd": [(900, 76)],
    "pantera-singer": [(700, 76)],
    "band-group": [(1200, 78), (700, 72)],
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
