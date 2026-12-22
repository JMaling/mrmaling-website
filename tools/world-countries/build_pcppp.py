#!/usr/bin/env python3
"""Builds pcppp.json: GDP per capita, PPP (current international dollars) for each place.

Sources (a figure is shown only when two of the three agree within 15%):
  World Bank NY.GDP.PCAP.PP.CD, IMF DataMapper PPPPC, CIA World Factbook "Real GDP per capita" (latest year).
  python3 build_pcppp.py FACTBOOK_DIR   (the folder holding fb/<code>.json, from inputs/factbook-json.tgz)
Requests are sequential and carry only a generic client name."""
import csv, json, os, re, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
FB = sys.argv[1]
UA = 'classroom-geography-data-builder/1.0 (static educational site)'
def get(u, ua=UA): return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': ua}), timeout=120).read())
facts = json.load(open(os.path.join(HERE, 'facts.json'))); CODES = [r['code'] for r in facts]
cc = {r['ISO3166-1-Alpha-2'].lower(): r['ISO3166-1-Alpha-3'] for r in csv.DictReader(open(os.path.join(HERE, 'inputs/cc.csv'), encoding='utf-8'))}
ALIAS = {'xk': ['XKX', 'UVK'], 'ps': ['PSE', 'WBG'], 'tw': ['TWN']}
iso = lambda c: ALIAS.get(c) or ([cc[c]] if c in cc else [])
wb = {r['countryiso3code']: [int(r['date']), r['value']] for r in get('https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.CD?format=json&mrnev=1&per_page=1000')[1] if r['value'] and r['countryiso3code']}
imf = get('https://www.imf.org/external/datamapper/api/v1/PPPPC', 'curl/8.7.1')['values']['PPPPC']
def fbv(c):
    try: d = json.load(open(os.path.join(FB, 'fb', c + '.json')))['Economy'].get('Real GDP per capita') or {}
    except Exception: return None
    ks = sorted((k for k in d if re.match(r'Real GDP per capita \d{4}$', k)), reverse=True)
    if not ks: return None
    m = re.match(r'\$([\d,]+)', d[ks[0]]['text'])
    return [float(m.group(1).replace(',', '')), int(ks[0][-4:])] if m else None
close = lambda a, b: abs(a / b - 1) <= .15
out, rep = {}, {}
for c in CODES:
    w = next((wb[i] for i in iso(c) if i in wb), None)
    im = next((imf[i] for i in iso(c) if i in imf), None)
    f = fbv(c)
    iy = str(w[0]) if w and im and str(w[0]) in im else ('2024' if im and '2024' in im else None)
    iv = im[iy] if iy else None
    pick = None
    if w and iv and str(w[0]) == iy and close(w[1], iv): pick = [round(w[1]), w[0], 'WB+IMF']
    elif w and f and abs(w[0] - f[1]) <= 3 and close(w[1], f[0]): pick = [round(w[1]), w[0], 'WB+Factbook']
    elif iv and f and abs(int(iy) - f[1]) <= 3 and close(iv, f[0]): pick = [round(iv), int(iy), 'IMF+Factbook']
    out[c] = {'pc': pick[0], 'py': pick[1]} if pick else {'pc': None, 'py': None}
    rep[c] = [pick and pick[2], w, iv, f]
json.dump(out, open(os.path.join(HERE, 'pcppp.json'), 'w'), indent=0)
json.dump(rep, open('/private/tmp/claude-501/s/125433320062/scratchpad/pcppp_report.json', 'w'), indent=0)
print('shown %d of %d' % (sum(1 for v in out.values() if v['pc']), len(out)))
