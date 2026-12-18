"""Shrinks two Natural Earth rasters (public domain) into the terrain and ocean-depth images the globe uses (globe/relief.jpg and globe/depth.jpg).
Download SR_50M.zip and GRAY_50M_SR_OB.zip from https://naturalearth.s3.amazonaws.com/50m_raster/ and unzip them into sr/ and gray/ inside one folder.
Usage: python3 build_relief.py <that folder>"""
import sys, os
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src = sys.argv[1]
out = os.path.join(os.path.dirname(__file__), "..", "..", "public", "resources", "world-countries", "globe")
os.makedirs(out, exist_ok=True)
for name, path in (("relief.jpg", "sr/SR_50M.tif"), ("depth.jpg", "gray/GRAY_50M_SR_OB.tif")):
    im = Image.open(os.path.join(src, path)).convert("L").resize((4096, 2048), Image.LANCZOS)
    im.save(os.path.join(out, name), quality=86, optimize=True, progressive=True)
    print(name, os.path.getsize(os.path.join(out, name)) // 1024, "KB")
