#!/usr/bin/env python3
"""Builds the shaded-relief pictures for the World Countries close-up box: public/resources/world-countries/zr/<code>.webp.
Each picture covers the bounding box of that country's close-up outline ('z' in maps.json; its own projection is in zoomproj.json under 'countries'), so the page can
lay it over the shape with "multiply". Run build_maps.py first (it writes maps.json and zoomproj.json).
Relief: Natural Earth SR_50M (public domain). Usage: python3 build_zoom_relief.py <SR_50M.tif>
"""
import json, math, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from relief_bake import Relief, bake, rings_of
MAPS = json.load(open(os.path.join(HERE, 'maps.json'))); ZP = json.load(open(os.path.join(HERE, 'zoomproj.json')))
DST = os.path.join(HERE, '..', '..', 'public', 'resources', 'world-countries', 'zr')
MIN_DEG = .6     # places smaller than this get no relief: the picture would just be a blur
relief = Relief(sys.argv[1])

def inverse_for(z):
    x0, y0, sc = z['x0'], z['y0'], z['sc']
    if z['kind'] == 'albers':
        l0, f0, f1, f2 = [math.radians(v) for v in z['p']]
        n = (math.sin(f1) + math.sin(f2)) / 2; C = math.cos(f1) ** 2 + 2 * n * math.sin(f1)
        r0 = math.sqrt(C - 2 * n * math.sin(f0)) / n; sg = 1 if n > 0 else -1
        def inv(X, Y):
            px = X / sc + x0; py = Y / sc + y0
            th = math.atan2(sg * px, sg * (py + r0)); r = sg * math.hypot(px, py + r0)
            s = (C - (r * n) ** 2) / (2 * n)
            return math.degrees(l0 + th / n), math.degrees(math.asin(max(-1, min(1, s))))
        return inv
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    def inv(X, Y):
        px = X / sc + x0; y = -(Y / sc + y0); th = y
        for _ in range(12):
            f = th * (A1 + A2 * th ** 2 + th ** 6 * (A3 + A4 * th ** 2)) - y
            df = A1 + 3 * A2 * th ** 2 + th ** 6 * (7 * A3 + 9 * A4 * th ** 2)
            th -= f / df
        lam = 3 * px * (A1 + 3 * A2 * th ** 2 + th ** 6 * (7 * A3 + 9 * A4 * th ** 2)) / (2 * math.sqrt(3) * math.cos(th))
        return math.degrees(lam), math.degrees(math.asin(2 * math.sin(th) / math.sqrt(3)))
    return inv

def job(a):
    code, d = a
    inv = inverse_for(ZP['countries'][code])
    pts = [p for r in rings_of(d) for p in r]
    if not pts: return 0
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    lo = [inv(x, y) for x in (min(xs), max(xs)) for y in (min(ys), max(ys))]
    if max(abs(lo[3][0] - lo[0][0]), abs(lo[3][1] - lo[0][1]), abs(lo[1][1] - lo[0][1]), abs(lo[2][0] - lo[0][0])) < MIN_DEG: return 0
    res = bake(relief, d, inv, maxpx=560)
    if not res: return 0
    os.makedirs(DST, exist_ok=True)
    f = os.path.join(DST, code + '.webp'); res[0].save(f, 'WEBP', quality=70, method=6)
    return os.path.getsize(f)

if __name__ == '__main__':
    # One close-up per country (every map uses the same outline), so one picture each.
    jobs = sorted({k: v['z'] for m in MAPS.values() for k, v in m['countries'].items() if v.get('z')}.items())
    with Pool(8) as p: sizes = p.map(job, jobs, chunksize=4)
    print(sum(1 for s in sizes if s), 'of', len(jobs), 'pictures,', sum(sizes) // 1024, 'KB')
