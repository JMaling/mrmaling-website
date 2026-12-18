#!/usr/bin/env python3
"""Builds the shaded-relief pictures for the Fifty States close-up box: public/resources/fifty-states/zr/<state>.webp.
Each picture lines up exactly with that state's outline in zoom.js (it covers the outline's bounding box), so the page
lays it over the shape with "multiply". Uses the same per-state projection as build_zoom.py.
Relief: Natural Earth SR_50M (public domain). Usage: python3 build_zoom_relief.py <SR_50M.tif> [path to cb_2020_us_state_500k]
"""
import json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from shp import read_states
from relief_bake import Relief, bake
tif = sys.argv[1]
STATES = read_states(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'cb_2020_us_state_500k'))
RENAME = {'United States Virgin Islands': 'U.S. Virgin Islands', 'Commonwealth of the Northern Mariana Islands': 'Northern Mariana Islands'}
SIZE = 300.0
ZOOM = json.loads(re.search(r'const ZOOM = (\{.*\});', open(os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states', 'zoom.js')).read(), re.S).group(1))
DST = os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states', 'zr'); os.makedirs(DST, exist_ok=True)
relief = Relief(tif)
total = 0
for raw, rr in STATES.items():
    name = RENAME.get(raw, raw)
    if name not in ZOOM: continue
    rings = [[r] for r in rr]
    if name == 'Alaska': rings = [[[(x - 360 if x > 0 else x, y) for x, y in r] for r in poly] for poly in rings]
    allp = [p for poly in rings for r in poly for p in r]
    lats = [p[1] for p in allp]
    big = max(rings, key=lambda poly: len(poly[0]))[0]
    lon0 = sum(p[0] for p in big) / len(big)
    f0 = math.radians((min(lats) + max(lats)) / 2)
    f1 = math.radians(min(lats) + (max(lats) - min(lats)) / 6); f2 = math.radians(max(lats) - (max(lats) - min(lats)) / 6)
    n = (math.sin(f1) + math.sin(f2)) / 2; C = math.cos(f1) ** 2 + 2 * n * math.sin(f1)
    r0 = math.sqrt(max(C - 2 * n * math.sin(f0), 0)) / n
    def proj(p):
        th = n * math.radians(p[0] - lon0); r = math.sqrt(max(C - 2 * n * math.sin(math.radians(p[1])), 0)) / n
        return (r * math.sin(th), -(r0 - r * math.cos(th)))
    P = [[[proj(p) for p in r] for r in poly] for poly in rings]
    xs = [p[0] for poly in P for r in poly for p in r]; ys = [p[1] for poly in P for r in poly for p in r]
    mx, my = min(xs), min(ys); k = SIZE / max(max(xs) - mx, max(ys) - my)
    def inverse(X, Y):
        px = X / k + mx; py = Y / k + my
        th = math.atan2(px, py + r0); r = math.hypot(px, py + r0)
        s = (C - (r * n) ** 2) / (2 * n)
        return lon0 + math.degrees(th / n), math.degrees(math.asin(max(-1, min(1, s))))
    res = bake(relief, ZOOM[name], inverse)
    if not res: continue
    img, box = res
    f = os.path.join(DST, re.sub(r'[^a-z]+', '-', name.lower()).strip('-') + '.webp')
    img.save(f, 'WEBP', quality=72, method=6); total += os.path.getsize(f)
print(len(os.listdir(DST)), 'pictures,', total // 1024, 'KB')
