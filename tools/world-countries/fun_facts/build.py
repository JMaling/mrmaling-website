#!/usr/bin/env python3
"""Writes <name>.json (facts with source links) and <name>_review.md (a readable list for checking) from a facts module."""
import importlib, json, sys, os, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
name = sys.argv[1]
mod = importlib.import_module(name)
facts = json.load(open(os.path.join(HERE, '..', 'facts.json')))
names = {r['code']: r['name'] for r in facts}
FBSLUG = {'fk': 'falkland-islands-islas-malvinas'}
out = []; md = [f'# {name.replace("_", " ").title()} facts (draft for review)\n']; last = None
for code, cat, text, fbc, wk in mod.FACTS:
    src = [{'n': 'CIA World Factbook: ' + names[code], 'u': f'https://www.cia.gov/the-world-factbook/countries/{FBSLUG.get(code, names[code].lower().replace(" ", "-"))}/'}]
    src += [{'n': 'Wikipedia: ' + t, 'u': 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(t.replace(' ', '_'))} for t, _ in wk]
    out.append({'code': code, 'cat': cat, 'text': text, 'sources': src})
    if code != last: md.append(f'\n## {names[code]}\n'); last = code
    md.append(f'- **[{cat}]** {text}\n  - Sources: ' + '; '.join(f'[{s["n"]}]({s["u"]})' for s in src))
json.dump(out, open(os.path.join(HERE, name + '.json'), 'w'), ensure_ascii=False, indent=1)
open(os.path.join(HERE, name + '_review.md'), 'w').write('\n'.join(md) + '\n')
print(len(out), 'facts written')
