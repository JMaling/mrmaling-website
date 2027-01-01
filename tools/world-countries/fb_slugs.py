#!/usr/bin/env python3
"""Finds the Factbook page name for each place and checks that the Internet Archive has a saved copy.
The CIA retired its live World Factbook site (every country page now redirects to a farewell story), so the
source links in the games point to the saved copies: https://web.archive.org/web/2025/<old Factbook address>.
Writes fb_slugs.json {code: slug}. Run: python3 fb_slugs.py"""
import json, re, os, time, unicodedata, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
FB = '/private/tmp/claude-501/s/729624056074/scratchpad/fb/fb/'     # local copy of the Factbook data, one JSON per place
facts = json.load(open(os.path.join(HERE, 'facts.json')))
def slug(s, ap='-'):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = s.replace("'", ap)
    s = re.sub(r'[^a-z0-9 -]', '', s)
    return re.sub(r'\s+', '-', s.strip())
EXTRA = {'ci': ['cote-d-ivoire', 'cote-divoire', 'ivory-coast'], 'tr': ['turkey-turkiye', 'turkiye', 'turkey'], 'va': ['holy-see-vatican-city', 'holy-see'],
         'ps': ['gaza-strip', 'west-bank'], 'vi': ['virgin-islands', 'united-states-virgin-islands'], 'mo': ['macau', 'macao'],
         'sh': ['saint-helena-ascension-and-tristan-da-cunha'], 'cd': ['congo-democratic-republic-of-the'], 'cg': ['congo-republic-of-the'],
         'fm': ['micronesia-federated-states-of'], 'bs': ['bahamas-the'], 'gm': ['gambia-the'], 'mm': ['burma'], 'kr': ['korea-south'], 'kp': ['korea-north']}
def cands(r):
    c = r['code']; out = list(EXTRA.get(c, []))
    f = FB + c + '.json'; names = []
    if os.path.exists(f):
        cn = json.load(open(f)).get('Government', {}).get('Country name', {})
        for k in ('conventional short form', 'conventional long form'):
            t = cn.get(k, {}).get('text') if isinstance(cn.get(k), dict) else None
            if t and t.lower() != 'none': names.append(t)
    names.append(r['name'])
    for n in names:
        for ap in ('-', ''):
            s = slug(n, ap)
            if s and s not in out: out.append(s)
    return out
def ok(s):
    u = 'https://web.archive.org/web/2025/https://www.cia.gov/the-world-factbook/countries/%s/' % s
    for k in range(5):
        time.sleep(1.2)                       # the Internet Archive blocks fast bursts, so go slowly, one at a time
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60)
            return r.status == 200
        except urllib.error.HTTPError as e:
            if e.code == 404: return False
            time.sleep(10 * (k + 1))
        except Exception:
            time.sleep(20 * (k + 1))
    return False
def work(r):
    for s in cands(r):
        if ok(s): return r['code'], s
    return r['code'], None
PART = os.path.join(HERE, 'fb_slugs.partial.json')       # progress is saved after every place, so a stop loses nothing
res = json.load(open(PART)) if os.path.exists(PART) else {}
for r in facts:
    if r['code'] == 'us-hi' or r['code'] in res: continue
    c, s = work(r); res[c] = s
    json.dump(res, open(PART, 'w')); print(c, s, flush=True)
json.dump({c: s for c, s in res.items() if s}, open(os.path.join(HERE, 'fb_slugs.json'), 'w'), indent=0, sort_keys=True)
print('found', sum(1 for s in res.values() if s), 'missing', [c for c, s in res.items() if not s])
print({c: s for c, s in res.items() if s and s != slug(next(r['name'] for r in facts if r['code'] == c))})
