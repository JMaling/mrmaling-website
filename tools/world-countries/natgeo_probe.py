#!/usr/bin/env python3
"""Checks which places have a National Geographic Kids country page. Writes natgeo_slugs.json {code: slug}."""
import json, re, os, time, unicodedata, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
facts = json.load(open(os.path.join(HERE, 'facts.json')))
def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().replace("'", '')
    return re.sub(r'\s+', '-', re.sub(r'[^a-z0-9 -]', '', s).strip())
out = {}
for r in facts:
    if r['code'] == 'us-hi': continue
    s = slug(r['name'])
    try:
        x = urllib.request.urlopen(urllib.request.Request('https://kids.nationalgeographic.com/geography/countries/article/' + s, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40)
        if x.status == 200: out[r['code']] = s
    except Exception: pass
    time.sleep(0.5)
json.dump(out, open(os.path.join(HERE, 'natgeo_slugs.json'), 'w'), indent=0, sort_keys=True)
print(len(out), 'of', len(facts))
