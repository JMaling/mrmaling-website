#!/usr/bin/env python3
"""Builds the map shapes for the World Countries game from Natural Earth 1:50m
admin-0 countries (public domain), projected per continent with an Albers
equal-area conic projection and simplified. Output: maps.json
  { continent: { w, h, countries: {code: {d, area, c, o, v?}}, context, inset? } }
  c = marker position for tiny countries, o = the real island, v = the view rectangle for inset shapes.
North America has an inset: the Caribbean, zoomed in, to the right of the main map.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
facts = {r['code']: r for r in json.load(open(os.path.join(HERE, 'facts.json')))}
ne = json.load(open(os.path.join(HERE, 'inputs', 'ne50.geojson')))

# lon0, lat0, lat1, lat2 (Albers), window = lon range, lat range used to fit the view
VIEWS = {
 'Africa':        dict(p=(20, 0, -15, 25),  lon=(-27, 60),   lat=(-37, 38)),
 'Asia':          dict(p=(90, 30, 15, 50),  lon=(25, 147),   lat=(-12, 56)),
 'Europe':        dict(p=(15, 52, 38, 66),  lon=(-26, 50),   lat=(34, 72)),
 'North America': dict(p=(-100, 40, 20, 60), lon=(-170, -50), lat=(7, 76)),
 'South America': dict(p=(-60, -15, -5, -35), lon=(-84, -33), lat=(-57, 14)),
 'Oceania':       dict(p=(160, -15, -30, -5), lon=(112, 232), lat=(-48, 24)),
}
W = 1000.0
MAIN_W_NA = 590.0                       # North America shares the width with the Caribbean inset
CARIB = dict(p=(-72, 19, 14, 25), lon=(-86, -58), lat=(9.5, 28))
INSET_W = 405.0
DOT_AREA = 130
FINE_TOL = 0.1                          # simplification for big countries: a tenth of a map pixel, so still sharp at 12x zoom

def albers(p):
    l0, f0, f1, f2 = [math.radians(v) for v in p]
    n = (math.sin(f1) + math.sin(f2)) / 2
    C = math.cos(f1) ** 2 + 2 * n * math.sin(f1)
    r0 = math.sqrt(C - 2 * n * math.sin(f0)) / n
    def proj(lon, lat):
        lam = math.radians(lon)
        while lam - l0 > math.pi: lam -= 2 * math.pi
        while lam - l0 < -math.pi: lam += 2 * math.pi
        r = math.sqrt(max(C - 2 * n * math.sin(math.radians(lat)), 0)) / n
        th = n * (lam - l0)
        return r * math.sin(th), -(r0 - r * math.cos(th))
    return proj

def equal_earth():
    """Equal Earth projection (area-true, whole world, centered on 0 degrees longitude)."""
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    def proj(lon, lat):
        th = math.asin(math.sqrt(3) / 2 * math.sin(math.radians(lat))); lam = math.radians(lon)
        x = 2 * math.sqrt(3) * lam * math.cos(th) / (3 * (A1 + 3 * A2 * th ** 2 + th ** 6 * (7 * A3 + 9 * A4 * th ** 2)))
        y = th * (A1 + A2 * th ** 2 + th ** 6 * (A3 + A4 * th ** 2))
        return x, -y
    return proj

def dp(pts, tol):
    if len(pts) < 4: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]; bx, by = pts[b]
        dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
        dmax, idx = 0, None
        for i in range(a + 1, b):
            px, py = pts[i]
            if L == 0: d = (px - ax) ** 2 + (py - ay) ** 2
            else:
                t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L))
                d = (px - ax - t * dx) ** 2 + (py - ay - t * dy) ** 2
            if d > dmax: dmax, idx = d, i
        if idx is not None and dmax > tol * tol:
            keep[idx] = True; stack += [(a, idx), (idx, b)]
    return [p for p, k in zip(pts, keep) if k]

def area(pts):
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2

def centroid(pts):
    a = 0; cx = cy = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % len(pts)]
        c = x1 * y2 - x2 * y1; a += c; cx += (x1 + x2) * c; cy += (y1 + y2) * c
    if a == 0: return pts[0]
    return cx / (3 * a), cy / (3 * a)

# ---- features (Hawaii is split out of the United States so it can sit in the Oceania map) ----
feats = []
for f in ne['features']:
    p = f['properties']
    if p['ADM0_A3'] == 'ATA': continue
    code = (p['ISO_A2_EH'] or '').lower()
    code = code if code in facts else None
    g = f['geometry']
    polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    rings = [poly[0] for poly in polys]
    if code == 'us':
        hi = [r for r in rings if 18 < sum(q[1] for q in r) / len(r) < 23 and -161 < sum(q[0] for q in r) / len(r) < -154]
        rest = [r for r in rings if r not in hi]
        if hi: feats.append(dict(code='us-hi', name='Hawaii', rings=hi))
        rings = rest
    feats.append(dict(code=code, name=p['NAME'], rings=rings))
have = {f['code'] for f in feats if f['code']}
assert have == set(facts), sorted(set(facts) ^ have)

# Natural Earth 1:10m coastlines: used for the tiny places, which grow on hover and need a faithful shoreline.
fine = {}
for f in json.load(open(os.path.join(HERE, 'inputs', 'ne10.geojson')))['features']:
    code = (f['properties']['ISO_A2_EH'] or '').lower()
    if code not in facts: continue
    g = f['geometry']
    polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for poly in polys:
        r = poly[0]
        hi = code == 'us' and 18 < sum(q[1] for q in r) / len(r) < 23 and -161 < sum(q[0] for q in r) / len(r) < -154
        fine.setdefault('us-hi' if hi else code, []).append(r)

def fit(proj, lon, lat, codes, width):
    """Scale/offset so the given countries (the part inside the lon/lat window) fill `width`."""
    lo0, lo1 = lon; la0, la1 = lat
    xs = []; ys = []
    for f in feats:
        if f['code'] not in codes: continue
        for ring in f['rings']:
            for lo, la in ring:
                l = lo
                while l < lo0 - 180: l += 360
                while l > lo0 + 180: l -= 360
                if lo0 <= l <= lo1 and la0 <= la <= la1:
                    px, py = proj(lo, la); xs.append(px); ys.append(py)
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    pad = (x1 - x0) * 0.003
    x0 -= pad; x1 += pad; y0 -= pad; y1 += pad
    sc = width / (x1 - x0)
    return (x0, y0, sc, (y1 - y0) * sc)

# ---- Close-up outlines ----
# Each close-up is drawn on its own: only the main landmass (overseas pieces and far-off islands are left out), in an equal-area conic
# projection fitted to that country, so its shape and proportions are true. build_zoom_relief.py uses ZC (zoomproj.json 'countries')
# to line the shaded relief up with these outlines.
GAP_KM = 300           # pieces closer than this to the main landmass belong to it (Corsica, Sicily, Japan's islands); farther ones do not
ZC = {}; ZC_CACHE = {}
def _wrap(l, ref):
    while l - ref > 180: l -= 360
    while l - ref < -180: l += 360
    return l
def _kmgap(pa, pb):
    best = 1e18
    for lo, la in pa:
        for lo2, la2 in pb:
            dx = (lo - _wrap(lo2, lo)) * math.cos(math.radians((la + la2) / 2)) * 111.2; dy = (la - la2) * 111.2
            d = dx * dx + dy * dy
            if d < best: best = d
    return math.sqrt(best)
def _sample(r, n):
    st = max(1, len(r) // n); return r[::st]
def main_landmass(rings):
    ref = sum(p[0] for p in max(rings, key=lambda r: len(r))) / max(len(max(rings, key=lambda r: len(r))), 1)
    rr = [[(_wrap(lo, ref), la) for lo, la in r] for r in rings]
    ar = lambda r: area(r) * math.cos(math.radians(sum(p[1] for p in r) / len(r)))
    order = sorted(range(len(rr)), key=lambda i: -ar(rr[i]))
    left = set(order); clusters = []
    while left:
        seed = next(i for i in order if i in left); left.discard(seed)
        members = [seed]; pts = _sample(rr[seed], 80); grown = True
        while grown:
            grown = False
            for i in [j for j in order if j in left]:
                r = rr[i]; lo0 = min(p[0] for p in r); lo1 = max(p[0] for p in r); la0 = min(p[1] for p in r); la1 = max(p[1] for p in r)
                # quick reject: bounding box of the piece farther than GAP_KM from every sampled point
                near = [p for p in pts if lo0 - 12 <= p[0] <= lo1 + 12 and la0 - 8 <= p[1] <= la1 + 8]
                if near and _kmgap(_sample(r, 24), near[::max(1, len(near) // 400)]) <= GAP_KM:
                    left.discard(i); members.append(i); pts += _sample(r, 40); grown = True
        clusters.append(members)
    best = max(clusters, key=lambda m: sum(ar(rr[i]) for i in m))
    return [rr[i] for i in best]
def closeup(k):
    if k in ZC_CACHE: return ZC_CACHE[k]
    out = None
    if k in fine:
        rings = main_landmass(fine[k])
        las = [p[1] for r in rings for p in r]; los = [p[0] for r in rings for p in r]
        la0, la1 = min(las), max(las); lo_mid = (min(los) + max(los)) / 2
        f1 = la0 + (la1 - la0) / 6; f2 = la1 - (la1 - la0) / 6
        while abs(math.sin(math.radians(f1)) + math.sin(math.radians(f2))) / 2 < 0.05: f2 += 1   # keep it a true cone near the equator
        p = (round(lo_mid, 3), round((la0 + la1) / 2, 3), round(f1, 3), round(f2, 3))
        proj = albers(p)
        pr = [[proj(lo, la) for lo, la in r] for r in rings]
        xs = [q[0] for r in pr for q in r]; ys = [q[1] for r in pr for q in r]
        x0, y0 = min(xs), min(ys); ext = max(max(xs) - x0, max(ys) - y0)
        if ext > 0:
            sc = 400 / ext
            pts = [[((x - x0) * sc, (y - y0) * sc) for x, y in r] for r in pr]
            W2 = max(q[0] for r in pts for q in r); H2 = max(q[1] for r in pts for q in r)
            vw = max(W2 * 1.35, H2 * 1.35 * 3.1); tol = max(0.005, 0.25 * (vw / 3.1) / 150)   # about a quarter of a screen pixel in the close-up
            z = ''.join('M' + 'L'.join(f'{x:.2f},{y:.2f}' for x, y in dp(r, tol)) + 'Z' for r in pts)
            ZC[k] = dict(kind='albers', p=list(p), x0=x0, y0=y0, sc=sc)
            out = dict(z=z)
    ZC_CACHE[k] = out
    return out

def shapes(proj, fitres, offset, rect, codes, cull=40):
    """Project every feature. Returns (countries for `codes`, context path, land rings for placing markers)."""
    x0, y0, sc, _ = fitres; ox, oy = offset
    rx, ry, rw, rh = rect
    T = lambda lo, la: ((proj(lo, la)[0] - x0) * sc + ox, (proj(lo, la)[1] - y0) * sc + oy)
    countries = {}; context = []; land = []
    for f in feats:
        isgame = f['code'] in codes
        parts = []; info = []
        for ring in f['rings']:
            if not isgame and f['code'] == 'us-hi': continue
            if not isgame and any(abs(ring[i][0] - ring[i - 1][0]) > 180 for i in range(1, len(ring))): continue
            pts = [T(lo, la) for lo, la in ring]
            bx0 = min(p[0] for p in pts); bx1 = max(p[0] for p in pts)
            by0 = min(p[1] for p in pts); by1 = max(p[1] for p in pts)
            if bx1 < rx - cull or bx0 > rx + rw + cull or by1 < ry - cull or by0 > ry + rh + cull: continue
            a = area(pts)
            sp = dp(pts, 0.04 if isgame and a < DOT_AREA else 0.55)   # small islands keep fine detail so they stay sharp when enlarged
            if len(sp) < 4 and not isgame: continue
            if len(sp) < 3: sp = pts[:3]
            parts.append(sp); info.append((a, pts)); land.append((bx0, bx1, by0, by1, sp))
        if isgame and f['code'] in fine:   # every country uses the detailed 1:10m coastline, so outlines stay crisp when zoomed in
            # swap in the detailed coastline (area stays the 1:50m value so the small/large split does not change)
            keep = sum(a for a, _ in info); parts = []; info2 = []
            for ring in fine[f['code']]:
                pts = [T(lo, la) for lo, la in ring]
                bx0 = min(p[0] for p in pts); bx1 = max(p[0] for p in pts); by0 = min(p[1] for p in pts); by1 = max(p[1] for p in pts)
                if bx1 < rx - cull or bx0 > rx + rw + cull or by1 < ry - cull or by0 > ry + rh + cull: continue
                sp = dp(pts, 0.03 if keep < DOT_AREA else FINE_TOL)
                if len(sp) < 3: sp = pts[:3]
                parts.append(sp); info2.append((area(pts), pts))
            if parts:
                info = [(keep * a / max(sum(x for x, _ in info2), 1e-9), pts) for a, pts in info2]
        if not parts: continue
        d = ''.join('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in sp) + 'Z' for sp in parts)
        if isgame:
            big = max(info, key=lambda r: r[0]); cx, cy = centroid(big[1])
            e = countries.setdefault(f['code'], dict(d='', area=0, big=0, c=[0, 0]))
            e['d'] += d; e['area'] += sum(a for a, _ in info)
            if big[0] >= e['big']: e['big'] = big[0]; e['c'] = [round(cx, 1), round(cy, 1)]
        else:
            context.append(d)
    # Outline for the close-up box: the country's own main landmass, in its own projection (see closeup()).
    for k, e in countries.items():
        c = closeup(k)
        if c: e['z'] = c['z']
    return countries, ''.join(context), land

def place_dots(countries, land, bounds):
    """Tiny countries get a round marker beside the island (never on land), joined to it by a line."""
    bx0, bx1, by0, by1 = bounds
    dots = sorted((k for k, v in countries.items() if v['area'] < DOT_AREA), key=lambda k: countries[k]['c'][1])
    for k in dots: countries[k]['o'] = list(countries[k]['c'])
    def on_land(x, y):
        for (rx0, rx1, ry0, ry1, pts) in land:
            if x < rx0 or x > rx1 or y < ry0 or y > ry1: continue
            ins = False; j = len(pts) - 1
            for i in range(len(pts)):
                xi, yi = pts[i]; xj, yj = pts[j]
                if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: ins = not ins
                j = i
            if ins: return True
        return False
    placed = []
    for k in dots:
        ox, oy = countries[k]['o']; spot = None
        for rad in (19, 26, 33, 40, 48, 56):
            for ang in range(0, 360, 20):
                x = ox + rad * math.cos(math.radians(ang - 60)); y = oy + rad * math.sin(math.radians(ang - 60))
                if x < bx0 + 12 or x > bx1 - 12 or y < by0 + 12 or y > by1 - 12: continue
                if on_land(x, y): continue
                if any(math.hypot(x - px, y - py) < 22 for px, py in placed): continue
                spot = (x, y); break
            if spot: break
        if not spot: spot = (ox + 19, oy - 19)
        placed.append(spot)
        countries[k]['c'] = [round(spot[0], 1), round(spot[1], 1)]
        countries[k]['o'] = [round(ox, 1), round(oy, 1)]

def finish(countries):
    return {k: {kk: (round(vv, 1) if kk == 'area' else vv) for kk, vv in v.items() if kk not in ('big',)} for k, v in countries.items()}

out = {}; ZP = {}   # ZP: how each map was projected, so build_zoom_relief.py can line shaded relief up with the close-up outlines
for cont, v in VIEWS.items():
    proj = albers(v['p'])
    in_cont = {c for c, r in facts.items() if r['continent'] == cont}
    if False:
        pass
    else:
        fr = fit(proj, v['lon'], v['lat'], in_cont, W)
        H = fr[3]
        countries, context, land = shapes(proj, fr, (0, 0), (0, 0, W, H), in_cont)
        for c_ in countries.values(): c_['c'] = [round(c_['c'][0], 1), round(c_['c'][1], 1)]
        out[cont] = dict(w=round(W), h=round(H), countries=finish(countries), context=context)
        ZP[cont] = dict(kind='albers', p=v['p'], x0=fr[0], y0=fr[1], sc=fr[2])
    miss = [c for c in in_cont if c not in out[cont]['countries']]
    print(cont, round(W), round(H), len(out[cont]['countries']), 'of', len(in_cont), 'NO SHAPE:' if miss else '', miss or '')

# ---- The whole world on one map (students drag and zoom to look around) ----
proj = equal_earth(); everyone = set(facts)
fr = fit(proj, (-180, 180), (-58, 84), everyone, W)
countries, context, land = shapes(proj, fr, (0, 0), (0, 0, W, fr[3]), everyone)
for c_ in countries.values(): c_['c'] = [round(c_['c'][0], 1), round(c_['c'][1], 1)]
place_dots(countries, land, (0, W, 0, fr[3]))
out['World'] = dict(w=round(W), h=round(fr[3]), countries=finish(countries), context=context)
ZP['World'] = dict(kind='ee', x0=fr[0], y0=fr[1], sc=fr[2])
ZP['countries'] = ZC
json.dump(ZP, open(os.path.join(HERE, 'zoomproj.json'), 'w'))
print('World', round(W), round(fr[3]), len(countries), 'of', len(everyone), sorted(everyone - set(countries)))
json.dump(out, open(os.path.join(HERE, 'maps.json'), 'w'), separators=(',', ':'))
