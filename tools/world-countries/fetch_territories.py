#!/usr/bin/env python3
"""Adds the Factbook entries for the dependent territories to inputs/factbook-json.tgz."""
import json, os, io, tarfile, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); IN = os.path.join(HERE, 'inputs')
# ISO code -> Factbook (GEC) code
TERR_GEC = {'nf':'nf','mo':'mc','hk':'hk','gl':'gl','fo':'fo','pm':'sb','wf':'wf','mf':'rn','bl':'tb','pf':'fp','nc':'nc',
 'aw':'aa','cw':'uc','sx':'nn','nu':'ne','ck':'cw','sh':'sh','pn':'pc','ai':'av','fk':'fk','ky':'cj','bm':'bd','vg':'vi',
 'tc':'tk','ms':'mh','je':'je','gg':'gk','im':'im','mp':'cq','vi':'vq','gu':'gq','as':'aq','pr':'rq'}
files = {l.split('/')[1][:2]: l for l in open(os.path.join(IN, 'fbfiles.txt')).read().split()}
tgz = os.path.join(IN, 'factbook-json.tgz')
old = tarfile.open(tgz); keep = {m.name: old.extractfile(m).read() for m in old.getmembers() if m.isfile()}
for c, g in TERR_GEC.items():
    d = urllib.request.urlopen('https://raw.githubusercontent.com/factbook/factbook.json/master/' + files[g], timeout=40).read()
    keep[f'fb/{c}.json'] = d
with tarfile.open(tgz, 'w:gz') as t:
    for n, b in keep.items():
        ti = tarfile.TarInfo(n); ti.size = len(b); t.addfile(ti, io.BytesIO(b))
json.dump(TERR_GEC, open(os.path.join(IN, 'terr_gec.json'), 'w'))
for c in TERR_GEC:
    d = json.loads(keep[f'fb/{c}.json']); print(c, d['Government']['Country name']['conventional short form']['text'])
