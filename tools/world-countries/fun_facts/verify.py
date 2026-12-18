#!/usr/bin/env python3
"""Checks every fact against its sources: the check strings must appear in the Factbook entry and in each Wikipedia article."""
import importlib, json, sys, re, html, urllib.request, urllib.parse, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'south_america')
FBDIR = sys.argv[2]
def fb_text(code):
    p = glob.glob(os.path.join(FBDIR, '**', code + '.json'), recursive=True)[0]
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', open(p).read().replace('\\n', ' ')))).lower()
import time
CF = '/private/tmp/claude-501/s/729624056074/scratchpad/wikicache_%s.json' % mod.__name__
cache = json.load(open(CF)) if os.path.exists(CF) else {}
def wiki(title):
    if title not in cache:
        u = 'https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&redirects=1&format=json&titles=' + urllib.parse.quote(title)
        r = urllib.request.Request(u, headers={'User-Agent': 'classroom-site-build/1.0'})
        for k in range(6):
            try:
                d = json.load(urllib.request.urlopen(r, timeout=30)); break
            except urllib.error.HTTPError as e:
                if e.code != 429: raise
                time.sleep(5 * (k + 1))
        time.sleep(1.2)
        pg = next(iter(d['query']['pages'].values()))
        cache[title] = (pg.get('extract') or '').lower() if 'missing' not in pg else None
        json.dump(cache, open(CF, 'w'))
    return cache[title]
bad = 0
for i, (code, cat, text, fbc, wk) in enumerate(mod.FACTS):
    t = fb_text(code); probs = []
    for c in fbc:
        if c.lower() not in t: probs.append('FACTBOOK missing: ' + c)
    for title, checks in wk:
        w = wiki(title)
        if w is None: probs.append('WIKI page missing: ' + title); continue
        for c in checks:
            if c.lower() not in w: probs.append(f'WIKI {title} missing: {c}')
    if probs: bad += 1; print(code, text[:60], '\n   ', '\n    '.join(probs))
print(len(mod.FACTS), 'facts,', bad, 'with problems')
