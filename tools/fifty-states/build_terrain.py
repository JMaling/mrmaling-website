#!/usr/bin/env python3
"""Builds terrain.webp for the Fifty States map: a shaded-relief image in the map's own coordinates.

The map is the standard Albers USA projection (scale 1300, 975x610, Alaska and Hawaii insets), so this
redoes that projection backwards for every pixel, reads the Natural Earth shaded-relief raster
(public domain, https://naturalearth.s3.amazonaws.com/50m_raster/SR_50M.zip), and keeps only pixels
inside the states. The page lays the image over the states with "multiply", so flat land is left alone
and slopes facing away from the light get darker.

Usage: python3 build_terrain.py <path to SR_50M.tif> [path to fifty-states index.html]
Writes public/resources/fifty-states/terrain.webp
"""
import json, math, os, re, sys
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states')
tif = sys.argv[1]
page = sys.argv[2] if len(sys.argv) > 2 else os.path.join(PUB, 'index.html')

# Where the image sits in the map's coordinates (the page uses the same numbers).
IX, IY, IW, IH, SC = -64, 0, 1100, 612, 1.6
STRENGTH = .6            # how dark the shadows get (same as the globe)
rad = math.pi / 180

def conic(rot, center, par, k, tx, ty):
    y0, y1 = par[0] * rad, par[1] * rad
    n = (math.sin(y0) + math.sin(y1)) / 2
    c = 1 + math.sin(y0) * (2 * n - math.sin(y0)); r0 = math.sqrt(c) / n
    def fwd(lam, phi):
        r = math.sqrt(c - 2 * n * math.sin(phi)) / n
        return r * math.sin(lam * n), r0 - r * math.cos(lam * n)
    cx, cy = fwd(center[0] * rad, center[1] * rad)
    def inv(X, Y):                       # map pixel -> (lon, lat) in degrees
        x = (X - tx) / k + cx; y = cy - (Y - ty) / k
        r0y = r0 - y
        l = math.atan2(x, abs(r0y)) * (1 if r0y > 0 else -1 if r0y < 0 else 0)
        if r0y * n < 0: l -= math.pi * (1 if x > 0 else -1) * (1 if r0y > 0 else -1)
        s = (c - (x * x + r0y * r0y) * n * n) / (2 * n)
        return l / n / rad - rot, math.asin(max(-1, min(1, s))) / rad
    def fw(lon, lat):                    # (lon, lat) degrees -> map pixel
        px, py = fwd((lon + rot) * rad, lat * rad)
        return tx + k * (px - cx), ty - k * (py - cy)
    return inv, fw

K = 1300
LOWER = conic(96, (-0.6, 38.7), (29.5, 45.5), K, 487.5, 305)
ALASKA = conic(154, (-2, 58.5), (55, 65), K * .35, 487.5 - .307 * K, 305 + .201 * K)
HAWAII = conic(157, (-3, 19.9), (8, 18), K, 487.5 - .205 * K, 305 + .212 * K)

# the state outlines, straight from the page
html = open(page).read()
PATHS = json.loads(re.search(r'const PATHS = (\{.*?\});', html, re.S).group(1))

def rings(d):
    out = []
    for sub in re.split(r'Z', d):
        pts = [(float(a), float(b)) for a, b in re.findall(r'(-?\d+\.?\d*),(-?\d+\.?\d*)', sub)]
        if len(pts) > 2: out.append(pts)
    return out

# sanity check: Kansas should come back as Kansas
inv = LOWER[0]
ks = [inv(*p) for r in rings(PATHS['Kansas']) for p in r]
assert all(-102.2 < lo < -94.4 and 36.9 < la < 40.1 for lo, la in ks), 'projection does not match the map'

W, H = int(IW * SC), int(IH * SC)
S = 2                                    # draw the outlines twice as big, then shrink, for smooth edges
masks = {}
for key, names in (('lower', [n for n in PATHS if n not in ('Alaska', 'Hawaii')]), ('alaska', ['Alaska']), ('hawaii', ['Hawaii'])):
    m = Image.new('L', (W * S, H * S), 0); dr = ImageDraw.Draw(m)
    for n in names:
        for r in rings(PATHS[n]):
            dr.polygon([((x - IX) * SC * S, (y - IY) * SC * S) for x, y in r], fill=255)
    masks[key] = m.resize((W, H), Image.BOX)

relief = Image.open(tif).convert('L'); RW, RH = relief.size; px = relief.load()
def sample(lon, lat):
    fx = (lon + 180) / 360 * RW - .5; fy = (90 - lat) / 180 * RH - .5
    x0 = int(math.floor(fx)); y0 = int(math.floor(fy)); tx_, ty_ = fx - x0, fy - y0
    x0 %= RW; x1 = (x0 + 1) % RW; y0 = max(0, min(RH - 1, y0)); y1 = min(RH - 1, y0 + 1)
    return (px[x0, y0] * (1 - tx_) + px[x1, y0] * tx_) * (1 - ty_) + (px[x0, y1] * (1 - tx_) + px[x1, y1] * tx_) * ty_

shade = Image.new('L', (W, H), 255); sp = shade.load()
alpha = Image.new('L', (W, H), 0); ap = alpha.load()
for key, proj in (('lower', LOWER), ('alaska', ALASKA), ('hawaii', HAWAII)):
    mp = masks[key].load(); inv = proj[0]
    for j in range(H):
        Y = IY + (j + .5) / SC
        for i in range(W):
            a = mp[i, j]
            if not a: continue
            lon, lat = inv(IX + (i + .5) / SC, Y)
            s = max(-1, min(1, (sample(lon, lat) / 255 - .8) * 2.4))
            sp[i, j] = round(255 * (1 + (s * .62 * STRENGTH if s < 0 else 0)))   # multiply can only darken
            ap[i, j] = a
out = Image.merge('LA', (shade, alpha)).convert('RGBA')
dest = os.path.join(PUB, 'terrain.webp')
out.save(dest, 'WEBP', quality=80, method=6)
print('terrain.webp', os.path.getsize(dest) // 1024, 'KB', W, 'x', H)
