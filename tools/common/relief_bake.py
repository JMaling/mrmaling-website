"""Shared helpers for baking shaded-relief pictures that sit over a close-up outline.

The relief comes from the Natural Earth "Shaded Relief" raster SR_50M (public domain).
A baked picture is a white-to-gray image with a transparent background: laid over the colored shape with
"multiply" it leaves flat land alone and darkens the slopes that face away from the light.
"""
import math, re
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None

STRENGTH = .6   # same as the globe's "soft" style

class Relief:
    def __init__(self, tif):
        im = Image.open(tif).convert('L'); self.W, self.H = im.size; self.px = im.load()
    def sample(self, lon, lat):
        W, H, px = self.W, self.H, self.px
        fx = (lon + 180) % 360 / 360 * W - .5; fy = (90 - lat) / 180 * H - .5
        x0 = int(math.floor(fx)); y0 = int(math.floor(fy)); tx, ty = fx - x0, fy - y0
        x0 %= W; x1 = (x0 + 1) % W; y0 = max(0, min(H - 1, y0)); y1 = min(H - 1, y0 + 1)
        return (px[x0, y0] * (1 - tx) + px[x1, y0] * tx) * (1 - ty) + (px[x0, y1] * (1 - tx) + px[x1, y1] * tx) * ty
    def shade(self, lon, lat):
        s = max(-1, min(1, (self.sample(lon, lat) / 255 - .8) * 2.4))
        return round(255 * (1 + (s * .62 * STRENGTH if s < 0 else 0)))   # multiply can only darken

def rings_of(d):
    out = []
    for sub in d.split('Z'):
        pts = [(float(a), float(b)) for a, b in re.findall(r'(-?\d+\.?\d*),(-?\d+\.?\d*)', sub)]
        if len(pts) > 2: out.append(pts)
    return out

def bake(relief, d, inverse, maxpx=640, minpx=24):
    """d: outline path in the close-up's own coordinates. inverse(x, y) -> (lon, lat). Returns a PIL image, or None if too tiny."""
    rings = rings_of(d)
    if not rings: return None
    xs = [p[0] for r in rings for p in r]; ys = [p[1] for r in rings for p in r]
    x0, y0, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    if w <= 0 or h <= 0: return None
    k = maxpx / max(w, h)
    W, H = max(1, math.ceil(w * k)), max(1, math.ceil(h * k))
    if max(W, H) < 1: return None
    S = 2
    m = Image.new('L', (W * S, H * S), 0); dr = ImageDraw.Draw(m)
    for r in rings: dr.polygon([((x - x0) * k * S, (y - y0) * k * S) for x, y in r], fill=255)
    mask = m.resize((W, H), Image.BOX); mp = mask.load()
    shade = Image.new('L', (W, H), 255); sp = shade.load()
    for j in range(H):
        for i in range(W):
            if mp[i, j]:
                lon, lat = inverse(x0 + (i + .5) / k, y0 + (j + .5) / k)
                sp[i, j] = relief.shade(lon, lat)
    return Image.merge('LA', (shade, mask)).convert('RGBA'), (x0, y0, w, h)
