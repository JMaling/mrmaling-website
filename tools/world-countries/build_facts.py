#!/usr/bin/env python3
"""Builds facts.json for the World Countries game from published sources only.
Nothing here is written by hand except the short display names (which country or
territory is called what) and accepted alternate spellings.

Sources (see inputs/):
  UN member list ........ un.org/en/about-us/member-states  (193 members, ISO codes from flags)
  Observers ............. Vatican City (Holy See) and State of Palestine, added by the teacher
  Territories ........... dependent territories that have their own CIA World Factbook entry and
                          their own shape in Natural Earth (uninhabited and disputed-status places left out)
  CIA World Factbook .... capital, population, area, government type, independence
                          (factbook/factbook.json mirror; Palestine = West Bank + Gaza Strip entries)
  ISO 4217 + UN M49 ..... currency and continent/sub-region (datasets/country-codes, from ISO and UN)
"""
import csv, json, re, html, os, tarfile, io
HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, 'inputs')

un = json.load(open(os.path.join(IN, 'un.json')))
cc = {r['ISO3166-1-Alpha-2'].lower(): r for r in csv.DictReader(open(os.path.join(IN, 'cc.csv')))}
tf = tarfile.open(os.path.join(IN, 'factbook-json.tgz'))
def fb(key):
    return json.load(io.TextIOWrapper(tf.extractfile(f'fb/{key}.json'), encoding='utf-8'))

codes = [c for c, _, _ in un] + ['va', 'ps']
assert len(codes) == 195 and len(set(codes)) == 195

# Territories: ISO code -> (display name, owning country's ISO code)
TERRITORIES = {
 'nf': ('Norfolk Island', 'au'), 'mo': ('Macao', 'cn'), 'hk': ('Hong Kong', 'cn'), 'gl': ('Greenland', 'dk'),
 'fo': ('Faroe Islands', 'dk'), 'pm': ('Saint Pierre and Miquelon', 'fr'), 'wf': ('Wallis and Futuna', 'fr'),
 'mf': ('Saint Martin', 'fr'), 'bl': ('Saint Barthélemy', 'fr'), 'pf': ('French Polynesia', 'fr'),
 'nc': ('New Caledonia', 'fr'), 'aw': ('Aruba', 'nl'), 'cw': ('Curaçao', 'nl'), 'sx': ('Sint Maarten', 'nl'),
 'nu': ('Niue', 'nz'), 'ck': ('Cook Islands', 'nz'), 'sh': ('Saint Helena', 'gb'), 'pn': ('Pitcairn Islands', 'gb'),
 'ai': ('Anguilla', 'gb'), 'fk': ('Falkland Islands', 'gb'), 'ky': ('Cayman Islands', 'gb'), 'bm': ('Bermuda', 'gb'),
 'vg': ('British Virgin Islands', 'gb'), 'tc': ('Turks and Caicos Islands', 'gb'), 'ms': ('Montserrat', 'gb'),
 'je': ('Jersey', 'gb'), 'gg': ('Guernsey', 'gb'), 'im': ('Isle of Man', 'gb'),
 'mp': ('Northern Mariana Islands', 'us'), 'vi': ('U.S. Virgin Islands', 'us'), 'gu': ('Guam', 'us'),
 'as': ('American Samoa', 'us'), 'pr': ('Puerto Rico', 'us'),
}

# Display names: the UN short name, with the leading "the" noted by the UN dropped,
# except where the UN formal-style name is long and a plain name is used instead.
NAMES = {
 'bo': 'Bolivia', 'bn': 'Brunei', 'kp': 'North Korea', 'kr': 'South Korea',
 'cd': 'Democratic Republic of the Congo', 'cg': 'Republic of the Congo',
 'ci': "Côte d'Ivoire", 'tr': 'Türkiye', 'ir': 'Iran', 'la': 'Laos', 'md': 'Moldova',
 'ru': 'Russia', 'sy': 'Syria', 'tz': 'Tanzania', 've': 'Venezuela', 'vn': 'Vietnam',
 'gb': 'United Kingdom', 'us': 'United States', 'ps': 'Palestine', 'va': 'Vatican City',
 'fm': 'Micronesia', 'nl': 'Netherlands', 'ph': 'Philippines',
}
# Other accepted spellings in Spell It (older or shorter names students may type).
ALTS = {
 'tr': ['Turkey', 'Turkiye'], 'cz': ['Czech Republic'], 'sz': ['Swaziland'], 'ci': ['Ivory Coast', "Cote d'Ivoire"],
 'mm': ['Burma'], 'tl': ['East Timor'], 'mk': ['Macedonia'], 'cv': ['Cape Verde'],
 'cd': ['DR Congo', 'DRC', 'Congo Kinshasa'], 'cg': ['Congo', 'Congo Brazzaville'],
 'va': ['Vatican', 'Holy See'], 'us': ['USA', 'United States of America', 'America'],
 'gb': ['UK', 'Great Britain', 'Britain'], 'ru': ['Russian Federation'], 'kr': ['Korea South', 'Republic of Korea'],
 'kp': ['Korea North'], 'bs': ['The Bahamas'], 'gm': ['The Gambia'], 'ae': ['UAE'], 'st': ['Sao Tome'],
 'fm': ['Federated States of Micronesia'], 'ps': ['State of Palestine'],
 'mo': ['Macau'], 'fo': ['Faeroe Islands'], 'fk': ['Falklands', 'Falkland Islands Islas Malvinas'],
 'vi': ['US Virgin Islands', 'Virgin Islands'], 'vg': ['BVI'], 'pn': ['Pitcairn'], 'cw': ['Curacao'],
 'bl': ['Saint Barthelemy', 'St Barts', 'Saint Barts'], 'mp': ['Northern Marianas'], 'tc': ['Turks and Caicos'],
 'pm': ['St Pierre and Miquelon'], 'mf': ['St Martin'], 'sx': ['St Maarten'], 'sh': ['St Helena'],
}
THE = {'us', 'gb', 'nl', 'ph', 'ae'}   # "Territory of the United States" etc.

def name_of(c):
    if c in TERRITORIES: return TERRITORIES[c][0]
    if c in NAMES: return NAMES[c]
    n = cc[c]['UNTERM English Short'].strip()
    return re.sub(r'\s*\(the\)$', '', n)

def clean(x):
    if not isinstance(x, dict) or 'text' not in x: return None
    t = html.unescape(re.sub(r'<[^>]+>', '', x['text'])).replace('\xa0', ' ').strip()
    return t or None

def num(s):
    m = re.match(r'\s*([\d,]*\.?\d+)', s or '')
    return float(m.group(1).replace(',', '')) if m else None

def region(c):
    r = cc[c]
    if r['Region Name'] == 'Americas':
        return 'South America' if r['Intermediate Region Name'] == 'South America' else 'North America'
    return r['Region Name']

def drop_note(s):
    return re.split(r';\s*note\s*-', s, 1)[0].strip() if s else s

def cap_first(s):
    return s[0].upper() + s[1:] if s else s

MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'
def ordinal(n):
    return f"{n}{'th' if 11 <= n % 100 <= 13 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
def fix_dates(s):
    """'4 July 1776' -> 'July 4th, 1776'"""
    return re.sub(rf'\b(\d{{1,2}}) ({MONTHS}) (\d{{1,4}})\b', lambda m: f'{m[2]} {ordinal(int(m[1]))}, {m[3]}', s) if s else s

MINOR = {'a', 'an', 'and', 'of', 'the', 'in', 'on', 'to', 'by', 'for', 'with', 'under', 'or', 'but', 'as', 'at', 'from'}
def title_case(s):
    if not s: return s
    out = []
    for i, w in enumerate(s.split(' ')):
        def cap(tok):
            m = re.match(r'^([^A-Za-z]*)([A-Za-z].*)$', tok)
            if not m or tok.isupper(): return tok
            return m[1] + m[2][0].upper() + m[2][1:]
        bare = re.sub(r'[^a-z]', '', w.lower())
        if i > 0 and bare in MINOR: out.append(w.lower())
        else: out.append('-'.join(cap(p) for p in w.split('-')))
    return ' '.join(out)

def short_part(s):
    """What fits in a fact box: the text before the first parenthesis or semicolon."""
    return re.split(r'\s*[;(]', s, 1)[0].strip() if s else s

def build(c, key):
    d = fb(key); G = d['Government']; P = d['People and Society']; Ge = d['Geography']
    rec = {'code': c, 'name': name_of(c), 'alts': ALTS.get(c, []), 'continent': region(c),
           'sub': cc[c]['Intermediate Region Name'] or cc[c]['Sub-region Name'], 'territoryOf': None}
    if c in TERRITORIES:
        o = TERRITORIES[c][1]
        rec['territoryOf'] = ('the ' if o in THE else '') + name_of(o)
    pop = clean(P.get('Population', {}).get('total'))
    a_t = Ge.get('Area', {}); area_t = clean(a_t.get('total ') or a_t.get('total')); area_l = clean(a_t.get('land'))
    if c == 'ps':
        g = fb('ps-gz')
        pa = num(pop) + num(clean(g['People and Society']['Population']['total']))
        yr = re.search(r'\((\d{4}) est\.\)', pop)
        pop = f"{int(pa):,} ({yr[1]} est.)" if yr else f"{int(pa):,}"
        aa = num(area_t) + num(clean(g['Geography']['Area'].get('total ') or g['Geography']['Area'].get('total')))
        area_t = f"{int(aa):,} sq km"
        capital = gov = ind = None
    else:
        capital = drop_note(clean(G['Capital']['name'])) if 'Capital' in G else None
        gov = drop_note(clean(G.get('Government type')))
        ind = drop_note(clean(G.get('Independence')))
    rec['capital'] = capital
    # Government: Title Case; the box shows the main phrase, the footnote carries the whole Factbook entry.
    rec['gov'] = title_case(short_part(gov)) if gov else None
    rec['govFull'] = fix_dates(cap_first(gov)) if gov and (short_part(gov).lower() != gov.lower() or len(short_part(gov)) > 42) else None
    if c in TERRITORIES:   # a territory has no independence date
        rec['ind'] = rec['indFull'] = None
    else:
        rec['ind'] = cap_first(fix_dates(short_part(ind))) if ind else None
        rec['indFull'] = fix_dates(cap_first(ind)) if ind and short_part(ind) != ind else None
    import plain
    rec['govFull'] = plain.government(c, rec['govFull']) if rec['govFull'] else None
    rec['indFull'] = plain.independence(c, rec['indFull']) if rec['indFull'] else None
    rec['govX'] = plain.explain(rec['gov'], rec['govFull']) if rec['gov'] else []
    m = re.match(r'([\d,]+)\s*(?:\((\d{4})(?: est\.)?\))?', pop or '')
    rec['pop'] = int(m[1].replace(',', '')) if m else None
    rec['popYear'] = int(m[2]) if m and m[2] else None
    rec['areaKm'] = num(area_t) or num(area_l)
    names = [x.strip() for x in cc[c]['ISO4217-currency_name'].split(',') if x.strip()]
    codes4217 = [x.strip() for x in cc[c]['ISO4217-currency_alphabetic_code'].split(',') if x.strip()]
    rec['currency'] = ', '.join(f'{n} ({k})' for n, k in zip(names, codes4217)) if names and codes4217 else None
    return rec

out = [build(c, c if c != 'ps' else 'ps-we') for c in codes] + [build(c, c) for c in TERRITORIES]
# Hawaii: a U.S. state drawn on the Oceania map. Figures are the ones used on the Fifty States page (U.S. Census Bureau).
us = next(r for r in out if r['code'] == 'us')
out.append({'code': 'us-hi', 'name': 'Hawaii', 'alts': [], 'continent': 'Oceania', 'sub': 'Polynesia', 'territoryOf': 'the United States',
            'kind': 'State', 'capital': 'Honolulu', 'gov': None, 'govFull': None, 'ind': None, 'indFull': None,
            'pop': 1432820, 'popYear': 2025, 'areaKm': round(10932 / 0.386102), 'currency': us['currency']})
json.dump(out, open(os.path.join(HERE, 'facts.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'entries (195 countries +', len(TERRITORIES), 'territories)')
from collections import Counter
print(Counter(r['continent'] for r in out))
for k in ('capital', 'pop', 'areaKm', 'gov', 'ind', 'currency'):
    print(k, 'missing:', [r['code'] for r in out if not r[k]])
