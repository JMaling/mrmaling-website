#!/usr/bin/env python3
"""Builds the map shapes for the five U.S. territories used by the Fifty States game
(shown when the "Include Territories" switch is on). Source: U.S. Census Bureau 1:500,000
cartographic boundary file cb_2020_us_state_500k (public domain).

Each territory is drawn enlarged inside a small framed inset placed in open ocean
of the 975x610 Albers USA map (same coordinate frame as paths.json).
Only the main islands are drawn (the far-flung islets of the Northern Mariana
Islands and American Samoa are left out, so the shapes are readable).
Output: territories.json  { terr:[{name,ab,d,frame}], boxes:[{x,y,w,h,label?}], caps:[{x,y,t}] }
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from shp import read_states
# U.S. Census Bureau cartographic boundary file, 1:500,000 (public domain): cb_2020_us_state_500k
by = read_states(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cb_2020_us_state_500k'))

# name in Natural Earth, game name, abbreviation, longitude window, latitude window (keeps the main islands only)
TERR = [
 ('Puerto Rico',      'Puerto Rico',            'PR', (-68.0, -65.0), (17.8, 18.6)),
 ('United States Virgin Islands', 'U.S. Virgin Islands',    'VI', (-65.1, -64.5), (17.6, 18.5)),
 ('Guam',             'Guam',                   'GU', (144.0, 145.5), (13.0, 14.0)),
 ('Commonwealth of the Northern Mariana Islands', 'Northern Mariana Islands','MP', (145.0, 146.0), (14.0, 15.4)),
 ('American Samoa',   'American Samoa',         'AS', (-171.0, -169.3), (-14.6, -14.0)),
]
# group -> frame (x, y, w, h) in map pixels, and the territories drawn inside it
GROUPS = [
 dict(key='car', frame=(888, 241, 198, 66), members=['Puerto Rico', 'United States Virgin Islands'], click='shape'),
 dict(key='gu',  frame=(888, 331, 64, 60),  members=['Guam'],            click='frame'),
 dict(key='mp',  frame=(958, 331, 80, 60),  members=['Commonwealth of the Northern Mariana Islands'],  click='frame'),
 dict(key='as',  frame=(888, 397, 96, 60),  members=['American Samoa'],  click='frame'),
]
CAPS = [  # captions that do not give away any name
 dict(x=888, y=235, t='Caribbean territories, enlarged'),
 dict(x=888, y=325, t='Pacific territories, enlarged'),
]
PAD = 5

def rings(name, lon, lat):
    out = []
    for r in by[name]:
        cx = sum(p[0] for p in r) / len(r); cy = sum(p[1] for p in r) / len(r)
        if lon[0] <= cx <= lon[1] and lat[0] <= cy <= lat[1]:
            out.append(r)
    return out

def dp(pts, tol):
    if len(pts) < 4: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1e-9
    best, bi = -1, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * pts[i][0] - dx * pts[i][1] + x2 * y1 - y2 * x1) / L
        if d > best: best, bi = d, i
    if best <= tol: return [pts[0], pts[-1]]
    return dp(pts[:bi + 1], tol)[:-1] + dp(pts[bi:], tol)

res = {'terr': [], 'boxes': [], 'caps': CAPS, 'scales': {}}
meta = {t[0]: t for t in TERR}
for gp in GROUPS:
    allr = {n: rings(n, meta[n][3], meta[n][4]) for n in gp['members']}
    lons = [p[0] for rs in allr.values() for r in rs for p in r]
    lats = [p[1] for rs in allr.values() for r in rs for p in r]
    lat0 = (min(lats) + max(lats)) / 2; k = math.cos(math.radians(lat0))
    w = (max(lons) - min(lons)) * k; h = max(lats) - min(lats)
    fx, fy, fw, fh = gp['frame']
    s = min((fw - 2 * PAD) / w, (fh - 2 * PAD) / h)          # pixels per degree of latitude
    ox = fx + fw / 2 - (w * s) / 2; oy = fy + fh / 2 - (h * s) / 2
    res['scales'][gp['key']] = round(s / 22.6, 2)           # about how many times bigger than the main map (22.6 px per degree there)
    res['boxes'].append(dict(x=fx, y=fy, w=fw, h=fh, key=gp['key'], n=meta[gp['members'][0]][1] if gp['click'] == 'frame' else None))
    gname = {m: meta[m][1] for m in gp['members']}
    for n in gp['members']:
        d = ''
        for r in allr[n]:
            pts = [((p[0] - min(lons)) * k * s + ox, (max(lats) - p[1]) * s + oy) for p in r]
            pts = pts[:-1] if pts[0] == pts[-1] else pts
            m = max(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - pts[0][0], pts[i][1] - pts[0][1]))
            pts = dp(pts[:m + 1], 0.06)[:-1] + dp(pts[m:] + [pts[0]], 0.06)[:-1]
            if len(pts) < 3: continue
            d += 'M' + 'L'.join('%.1f,%.1f' % p for p in pts) + 'Z'
        res['terr'].append(dict(name=meta[n][1], ab=meta[n][2], d=d, group=gp['key'], click=gp['click']))
json.dump(res, open(os.path.join(HERE, 'territories.json'), 'w'), indent=1)
print({k: v for k, v in res['scales'].items()}, [(t['name'], len(t['d'])) for t in res['terr']])
