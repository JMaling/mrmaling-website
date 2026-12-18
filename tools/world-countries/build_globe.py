#!/usr/bin/env python3
"""Builds the globe data for the World Countries game from Natural Earth (public domain): outlines in longitude/latitude,
 globe/coarse.js (1:50m, loads first) and globe/fine.js (1:10m, loads when students zoom in).
  GLOBE.c  = { code: { r: [flat [lon,lat,...] rings], a: [lon,lat] label point, t: 1 if tiny } }
  GLOBE.x  = [flat rings] for land that is not a game place (Antarctica, disputed areas)
Run: python3 build_globe.py"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'resources', 'world-countries', 'globe')
os.makedirs(OUT, exist_ok=True)
facts = {r['code']: r for r in json.load(open(os.path.join(HERE, 'facts.json')))}

def dp(pts, tol):
    if len(pts) < 4: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop(); ax, ay = pts[a]; bx, by = pts[b]; dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy; dmax, idx = 0, None
        for i in range(a + 1, b):
            px, py = pts[i]
            if L == 0: d = (px - ax) ** 2 + (py - ay) ** 2
            else:
                t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L)); d = (px - ax - t * dx) ** 2 + (py - ay - t * dy) ** 2
            if d > dmax: dmax, idx = d, i
        if idx is not None and dmax > tol * tol: keep[idx] = True; stack += [(a, idx), (idx, b)]
    return [p for p, k in zip(pts, keep) if k]
def area(pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2
def load(name):
    out = []
    for f in json.load(open(os.path.join(HERE, 'inputs', name)))['features']:
        p = f['properties']
        if p['ADM0_A3'] == 'ATA': code = 'ata'
        else:
            code = (p['ISO_A2_EH'] or '').lower(); code = code if code in facts else None
        g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        rings = [poly[0] for poly in polys]
        if code == 'us':      # Hawaii is its own place
            hi = [r for r in rings if 18 < sum(q[1] for q in r) / len(r) < 23 and -161 < sum(q[0] for q in r) / len(r) < -154]
            if hi: out.append(('us-hi', hi))
            rings = [r for r in rings if r not in hi]
        out.append((code, rings))
    return out
def inside(x, y, ring):
    ins = False; j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: ins = not ins
        j = i
    return ins
def label_point(ring):
    """A point inside the biggest piece, far from its edges (a quick version of polylabel)."""
    xs = [p[0] for p in ring]; ys = [p[1] for p in ring]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    k = math.cos(math.radians((y0 + y1) / 2)); best = ((x0 + x1) / 2, (y0 + y1) / 2); bd = -1
    seg = [(ring[i - 1], ring[i]) for i in range(len(ring))]
    def dist(x, y):
        d = 1e18
        for (ax, ay), (bx, by) in seg:
            dx, dy = (bx - ax) * k, by - ay; L = dx * dx + dy * dy; px, py = (x - ax) * k, y - ay
            t = 0 if L == 0 else max(0, min(1, (px * dx + py * dy) / L)); d = min(d, (px - t * dx) ** 2 + (py - t * dy) ** 2)
        return d
    n = 14
    for ix in range(n + 1):
        for iy in range(n + 1):
            x = x0 + (x1 - x0) * ix / n; y = y0 + (y1 - y0) * iy / n
            if inside(x, y, ring):
                d = dist(x, y)
                if d > bd: bd, best = d, (x, y)
    cx, cy = best; st = max(x1 - x0, y1 - y0) / n
    for _ in range(3):
        st /= 2.5
        for ix in range(-2, 3):
            for iy in range(-2, 3):
                x = cx + ix * st; y = cy + iy * st
                if inside(x, y, ring):
                    d = dist(x, y)
                    if d > bd: bd, best = d, (x, y)
        cx, cy = best
    return best
def flat(r): return [round(v, 2) for p in r for v in p]
def build(src, tol, tiny_src=None, tiny_tol=0.01, keep_area=0.0):
    c = {}; x = []; tinies = {}
    for code, rings in src:
        rs = []
        for r in rings:
            pts = [(q[0], q[1]) for q in r]; a = area(pts)
            ext = max(max(p[0] for p in pts) - min(p[0] for p in pts), max(p[1] for p in pts) - min(p[1] for p in pts))
            sp = dp(pts, min(tol, ext / 12))
            if len(sp) < 3: continue
            rs.append((a, sp))
        if not rs: continue
        if code in (None, 'ata'):
            x += [flat(sp) for a, sp in rs if a > 0.4 or code == 'ata']; continue
        big = max(rs, key=lambda t: t[0])
        e = c.setdefault(code, dict(r=[], big=(0, None)))
        e['r'] += [flat(sp) for a, sp in rs if a >= keep_area or a == big[0]]
        if big[0] >= e['big'][0]: e['big'] = (big[0], big[1])
    return c, x
coarse_src = load('ne50.geojson'); fine_src = load('ne10.geojson')
c, x = build(coarse_src, 0.07, keep_area=0.05)
fc, _ = build(fine_src, 0.012, keep_area=0.0005)
for code in fc:
    if code not in c: c[code] = fc[code]      # micro-states that only exist in the 1:10m data
# Places that are tiny in 1:50m get their detailed shape from 1:10m in both files
tiny = {}
for code, e in c.items():
    xs = [v for r in e['r'] for v in r[0::2]]; ys = [v for r in e['r'] for v in r[1::2]]
    ext = max(max(xs) - min(xs), max(ys) - min(ys)); tiny[code] = ext < 1.6
for code, t in tiny.items():
    if t and code in fc: c[code]['r'] = fc[code]['r']
out_c = {}
for code, e in c.items():
    bp = fc[code]['big'][1] if code in fc and fc[code]['big'][1] else e['big'][1]
    a = label_point(list(bp)) if bp else (0, 0)
    out_c[code] = dict(r=e['r'], a=[round(a[0], 2), round(a[1], 2)], t=1 if tiny[code] else 0)
miss = set(facts) - set(out_c)
assert not miss, miss
open(os.path.join(OUT, 'coarse.js'), 'w').write('window.GLOBE=' + json.dumps(dict(c=out_c, x=x), separators=(',', ':')) + ';\n')
open(os.path.join(OUT, 'fine.js'), 'w').write('window.GLOBE_FINE=' + json.dumps({k: v['r'] for k, v in fc.items()}, separators=(',', ':')) + ';\n')
for n in ('coarse.js', 'fine.js'): print(n, os.path.getsize(os.path.join(OUT, n)) // 1000, 'KB')
print(len(out_c), 'places;', sum(1 for v in out_c.values() if v['t']), 'tiny')
