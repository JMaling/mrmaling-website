#!/usr/bin/env python3
"""Builds public/resources/fifty-states/zoom.js: detailed outlines for the close-up box.

Source: U.S. Census Bureau cartographic boundary file cb_2020_us_state_500k (1:500,000, public domain).
Bureau's 1:10m state and territory boundaries. Download it first:
    curl -L -o states-10m.json https://cdn.jsdelivr.net/npm/us-atlas@3/states-10m.json
Each state is drawn on its own (Albers equal-area conic centered on the state) and scaled so its
longest side is 300 units, so the close-up box can show any state at a similar size.
Usage: python3 build_zoom.py path/to/states-10m.json
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shp import read_states
HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cb_2020_us_state_500k')
STATES = read_states(src)

RENAME = {'United States Virgin Islands': 'U.S. Virgin Islands', 'Commonwealth of the Northern Mariana Islands': 'Northern Mariana Islands'}
TERRS = {'Puerto Rico', 'U.S. Virgin Islands', 'Guam', 'Northern Mariana Islands', 'American Samoa'}
SIZE = 300.0
TOL = 0.2          # states: drop wiggles smaller than this (out of 300 units across)
TOL_TERR = 0.05    # territories: keep nearly every point

def dp(pts, tol):
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1e-9
    best, bi = -1, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * pts[i][0] - dx * pts[i][1] + x2 * y1 - y2 * x1) / L
        if d > best: best, bi = d, i
    if best <= tol: return [pts[0], pts[-1]]
    return dp(pts[:bi + 1], tol)[:-1] + dp(pts[bi:], tol)

def simplify_ring(pts, tol):
    if pts[0] == pts[-1]: pts = pts[:-1]
    if len(pts) < 4: return pts
    m = max(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - pts[0][0], pts[i][1] - pts[0][1]))
    return dp(pts[:m + 1], tol)[:-1] + dp(pts[m:] + [pts[0]], tol)[:-1]

out = {}
for raw, rr in STATES.items():
    name = RENAME.get(raw, raw)
    if name == 'District of Columbia': continue
    rings = [[r] for r in rr]                                     # every ring is drawn on its own
    if name == 'Alaska':                                          # the Aleutians cross the date line
        rings = [[[(x - 360 if x > 0 else x, y) for x, y in r] for r in poly] for poly in rings]
    tol = TOL_TERR if name in TERRS else TOL
    speck = 0.15 if name in TERRS else 1.2
    allp = [p for poly in rings for r in poly for p in r]
    lats = [p[1] for p in allp]; lons = [p[0] for p in allp]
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
    k = SIZE / max(max(xs) - min(xs), max(ys) - min(ys))
    d = ''
    for poly in P:
        for ri, r in enumerate(poly):
            q = [((x - min(xs)) * k, (y - min(ys)) * k) for x, y in r]
            xa = [a for a, _ in q]; ya = [b for _, b in q]
            if (max(xa) - min(xa)) * (max(ya) - min(ya)) < speck and len(rings) > 1: continue   # drop specks
            q = simplify_ring(q, tol)
            if len(q) < 3: continue
            d += 'M' + 'L'.join('%.1f,%.1f' % p for p in q) + 'Z'
    out[name] = d

dst = os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states', 'zoom.js')
open(dst, 'w').write('// Detailed state and territory outlines for the close-up box. Built by tools/fifty-states/build_zoom.py\n'
                      '// from the U.S. Census Bureau 1:10m boundaries (us-atlas). Do not edit by hand.\n'
                      'const ZOOM = ' + json.dumps(out, separators=(',', ':'), ensure_ascii=False) + ';\n')
print(len(out), 'shapes,', os.path.getsize(dst) // 1024, 'KB', {k: len(v) for k, v in out.items() if k in TERRS or k in ('Alaska', 'Rhode Island')})
missing = [n for n in ['Alabama', 'Hawaii', 'Alaska', 'Puerto Rico', 'Guam', 'American Samoa', 'Northern Mariana Islands', 'U.S. Virgin Islands'] if n not in out]
print('missing:', missing)
