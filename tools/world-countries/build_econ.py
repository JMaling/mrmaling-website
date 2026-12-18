#!/usr/bin/env python3
"""Builds econ.json: each place's biggest city and its GDP in current U.S. dollars (official exchange rates, not PPP).

  python3 build_econ.py            use inputs/econ_extract.json (works offline); download first if it is missing
  python3 build_econ.py --refresh  download everything again

Sources (each figure needs two to agree before it is shown):
  GDP ........ World Bank NY.GDP.MKTP.CD, IMF DataMapper NGDPD, and the CIA World Factbook "GDP (official exchange rate)"
  Biggest city  CIA World Factbook "Major urban areas - population", GeoNames cities15000, and the Wikipedia country
                infobox "largest city" (used as the tie-breaker when the first two disagree or one is missing)
Raw downloads are cached in CACHE; the compact numbers the decisions use are saved in inputs/econ_extract.json.
Requests are sequential and carry only a generic client name."""
import csv, html, io, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
INP = os.path.join(HERE, 'inputs')
EXTRACT = os.path.join(INP, 'econ_extract.json')
CACHE = '/private/tmp/claude-501/s/729624056074/scratchpad/econ'
FBDIR = '/private/tmp/claude-501/s/729624056074/scratchpad/fb/fb'
UA = 'classroom-geography-data-builder/1.0 (static educational site)'
REFRESH = '--refresh' in sys.argv
os.makedirs(CACHE, exist_ok=True)

facts = json.load(open(os.path.join(HERE, 'facts.json')))
CODES = [r['code'] for r in facts]
NAME = {r['code']: r['name'] for r in facts}
CAP = {r['code']: (r['capital'] or '') for r in facts}

def get(url, tries=6, binary=False):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                d = r.read()
            return d if binary else d.decode('utf-8')
        except Exception as e:
            last = e; time.sleep(2 + 4 * i)
    raise RuntimeError('could not fetch %s: %s' % (url, last))

def cached(name, url, binary=False):
    p = os.path.join(CACHE, name)
    if REFRESH or not os.path.exists(p) or os.path.getsize(p) == 0:
        d = get(url, binary=binary)
        open(p, 'wb' if binary else 'w', **({} if binary else {'encoding': 'utf-8'})).write(d)
    return open(p, 'rb' if binary else 'r', **({} if binary else {'encoding': 'utf-8'})).read()

# ---------- codes ----------
cc = {r['ISO3166-1-Alpha-2'].lower(): r['ISO3166-1-Alpha-3'] for r in csv.DictReader(open(os.path.join(INP, 'cc.csv'), encoding='utf-8'))}
ALIAS = {'xk': ['XKX', 'UVK'], 'ps': ['PSE', 'WBG'], 'tw': ['TWN']}
def iso3s(code):
    return ALIAS.get(code) or ([cc[code]] if code in cc else [])

def fold(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
# The same place written two ways (GeoNames uses local names for a few places).
SYN = {fold_ : t for fold_, t in (('sanpawlilbahar', 'stpaulsbay'), ('ulanbator', 'ulaanbaatar'), ('rangoon', 'yangon'))}
def same(a, b):
    a, b = fold(a), fold(b)
    a, b = SYN.get(a, a), SYN.get(b, b)
    return len(a) >= 3 and len(b) >= 3 and (a == b or a in b or b in a)

# ---------- Factbook (local mirror) ----------
def fb_json(code):
    try: return json.load(open(os.path.join(FBDIR, code + '.json')))
    except Exception: return None
MULT = {'trillion': 1e12, 'billion': 1e9, 'million': 1e6, 'thousand': 1e3}
def fb_gdp(d):
    t = (d or {}).get('Economy', {}).get('GDP (official exchange rate)', {}).get('text')
    m = t and re.match(r'\$([\d,.]+)\s*(trillion|billion|million|thousand)?\s*\((\d{4})', t)
    return [float(m.group(1).replace(',', '')) * MULT.get(m.group(2), 1), int(m.group(3))] if m else None
def fb_urban(d):
    t = (d or {}).get('People and Society', {}).get('Major urban areas - population', {}).get('text')
    if not t: return []
    t = html.unescape(t)
    starts = [m for m in re.finditer(r'(?:^|(?<=[,;]\s))(\d[\d,]*(?:\.\d+)?)(?:\s+(million|thousand))?\s+(?=\S)', t)]
    out = []
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(t)
        name = t[m.end():end]
        name = re.sub(r'\s*\((?:19|20)\d\d\)\s*', ' ', name)           # (2023)
        iscap = bool(re.search(r'\((?:[a-z ]*capital)\)', name))
        name = re.sub(r'\s*\([^)]*(?:capital|seat of government)[^)]*\)', '', name)
        name = name.strip(' ,;')
        pop = float(m.group(1).replace(',', '')) * (1 if ',' in m.group(1) else MULT.get(m.group(2), 1))   # "872,000 million" is a typo in the source
        if name: out.append([name, pop, iscap])
    return out

# ---------- download everything the decisions need ----------
def download():
    ex = {}
    wb = json.loads(cached('wb.json', 'https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&mrnev=1&per_page=1000'))[1]
    ex['wb'] = {r['countryiso3code']: [int(r['date']), r['value']] for r in wb if r['value'] is not None and r['countryiso3code']}
    imf = json.loads(cached('imf.json', 'https://www.imf.org/external/datamapper/api/v1/NGDPD'))['values']['NGDPD']
    ex['imf'] = {k: {y: v for y, v in d.items() if 2015 <= int(y) <= 2026} for k, d in imf.items()}   # billions of dollars
    zf = zipfile.ZipFile(io.BytesIO(cached('cities15000.zip', 'https://download.geonames.org/export/dump/cities15000.zip', binary=True)))
    gn = {}
    for line in zf.read('cities15000.txt').decode('utf-8').splitlines():
        p = line.split('\t')
        cc2, adm1 = p[8].lower(), p[10]
        row = [p[1], p[2], int(p[14])]
        gn.setdefault(cc2, []).append(row)
        if cc2 == 'us' and adm1 == 'HI': gn.setdefault('us-hi', []).append(row)
    ex['gn'] = {k: sorted(v, key=lambda r: -r[2])[:5] for k, v in gn.items()}
    cached('countryInfo.txt', 'https://download.geonames.org/export/dump/countryInfo.txt')   # kept for reference (ISO codes and names)
    ex['fb'] = {c: {'gdp': fb_gdp(fb_json(c)), 'urban': fb_urban(fb_json(c))} for c in CODES}
    ex['wiki'] = {}; ex['wiki_v'] = 2
    return ex

# ---------- Wikipedia infobox (tie-breaker only) ----------
TITLE = {'gm': 'The Gambia', 'vi': 'United States Virgin Islands', 'ps': 'State of Palestine', 'mf': 'Collectivity of Saint Martin',
         'us-hi': 'Hawaii', 'cz': 'Czech Republic', 'ci': "Ivory Coast", 'tl': 'East Timor', 'bs': 'The Bahamas'}
def clean_wt(v):
    v = re.sub(r'<ref[^>]*?/>', '', v); v = re.sub(r'<ref[^>]*>.*?</ref>', '', v, flags=re.S)
    v = re.sub(r'<br\s*/?>', '|', v); v = re.sub(r'<!--.*?-->', '', v, flags=re.S)
    for _ in range(4): v = re.sub(r'\{\{(?:nowrap|nobold|small|nobr|lang|flagicon|plainlist|ubli?|ubl|unbulleted list)\|([^{}]*)\}\}', r'\1', v, flags=re.I)
    v = re.sub(r'\{\{[^{}]*\}\}', '', v)
    v = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r'\1', v)
    v = re.sub(r"'{2,}", '', v); v = re.sub(r'<[^>]+>', '', v)
    return html.unescape(v).strip()
def infobox(wt, key):
    m = re.search(r'^\|\s*' + key + r'\s*=\s*(.*?)(?=^\|\s*\w[\w ]*=|^\}\})', wt, flags=re.S | re.M)
    return clean_wt(m.group(1)) if m else None
def first_item(v):
    v = (v or '').split('|')[0].split('\n')[0]
    return re.sub(r'\s*\([^)]*\)', '', v).split(',')[0].strip()
def wiki_fetch(codes, ex):
    todo = [c for c in codes if c not in ex['wiki']]
    for i in range(0, len(todo), 10):
        batch = todo[i:i + 10]
        titles = {TITLE.get(c, NAME[c]): c for c in batch}
        url = ('https://en.wikipedia.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&format=json&formatversion=2&redirects=1&titles='
               + urllib.parse.quote('|'.join(titles)))
        data = json.loads(get(url))['query']
        redir = {r['from']: r['to'] for r in data.get('redirects', [])}
        norm = {r['from']: r['to'] for r in data.get('normalized', [])}
        pages = {p['title']: p for p in data['pages']}
        for t, c in titles.items():
            pg = pages.get(redir.get(norm.get(t, t), norm.get(t, t))) or pages.get(t)
            wt = pg['revisions'][0]['slots']['main']['content'] if pg and pg.get('revisions') else ''
            ex['wiki'][c] = {'title': pg['title'] if pg else t, 'largest': first_item(infobox(wt, 'largest_city') or infobox(wt, 'largest_settlement')),
                                'capital': first_item(infobox(wt, 'capital'))}
        time.sleep(1.2)

# ---------- decisions ----------
def pct(a, b): return abs(a / b - 1)
def decide_gdp(code, ex, rep):
    wb = next((ex['wb'][i] for i in iso3s(code) if i in ex['wb']), None)
    imfd = next((ex['imf'][i] for i in iso3s(code) if i in ex['imf']), None)
    fb = ex['fb'].get(code, {}).get('gdp')
    wy, wv = (wb[0], wb[1]) if wb else (None, None)
    iy = str(wy) if wy and imfd and str(wy) in imfd else ('2024' if imfd and '2024' in imfd else None)
    iv = imfd[iy] * 1e9 if iy else None
    note = dict(wb=wb, imf=[int(iy), iv] if iy else None, fb=fb)
    if wb and iv and str(wy) == iy and pct(wv, iv) <= .15: return [round(wv), wy], note, 'WB+IMF'
    if wb and fb and abs(wy - fb[1]) <= 3 and pct(wv, fb[0]) <= .20: return [round(wv), wy], note, 'WB+Factbook'
    if iv and fb and abs(int(iy) - fb[1]) <= 3 and pct(iv, fb[0]) <= .20: return [round(iv), int(iy)], note, 'IMF+Factbook'
    return None, note, 'unsupported'

def best_fb(ex, code):
    u = ex['fb'].get(code, {}).get('urban') or []
    return max(u, key=lambda r: r[1]) if u else None
def pretty(code, name):
    cp = CAP[code].split(' (')[0]
    if cp and fold(name) == fold(cp): return cp
    return name.title() if name.isupper() else name

def needs_wiki(code, ex):
    f, g = best_fb(ex, code), (ex['gn'].get(code) or [None])[0]
    if not f or not g: return True
    return not (same(f[0], g[0]) or same(f[0], g[1]))
def decide_city(code, ex, rep):
    f, g = best_fb(ex, code), (ex['gn'].get(code) or [None])[0]
    w = ex['wiki'].get(code) or {}
    cap = CAP[code].split(' (')[0]
    if f and g and (same(f[0], g[0]) or same(f[0], g[1])):
        fn = f[0]
        alt = re.search(r'\(([^)]*)\)', fn)            # "RANGOON (Yangon)" -> the alternate if GeoNames uses it
        base = re.sub(r'\s*\([^)]*\)', '', fn).strip()
        if alt and same(alt.group(1), g[0]): base = g[0]
        cand = [pretty(code, base), g[0]]
        name = max(cand, key=lambda x: sum(ord(ch) > 127 for ch in x)) if fold(cand[0]) == fold(cand[1]) else cand[0]
        return name, 'Factbook+GeoNames', dict(fb=f[0], gn=g[0])
    wn = w.get('largest')
    if wn and wn.lower() == 'capital': wn = cap
    note = dict(fb=f and f[0], gn=g and g[0], wiki=wn or None, wcap=w.get('capital') or None)
    sup = []
    if wn:
        if f and same(wn, f[0]): sup.append('Factbook')
        if g and (same(wn, g[0]) or same(wn, g[1])): sup.append('GeoNames')
        if sup:
            nm = pretty(code, wn)
            if g and fold(nm) == fold(g[0]):          # same spelling: keep accented Latin letters, but not exotic marks (e.g. the Tahitian glottal stop)
                lat = lambda x: sum(127 < ord(ch) < 256 for ch in x)
                nm = nm if lat(nm) > lat(g[0]) else (g[0] if lat(g[0]) > lat(nm) else (g[0] if any(ord(ch) > 255 for ch in nm) else nm))
            return nm, 'Wikipedia+' + '+'.join(sup), note
    elif w.get('capital') and g and not f and same(w['capital'], g[0]):     # a place with no separate "largest city": its capital is the only town
        return pretty(code, w['capital']), 'Wikipedia+GeoNames (capital is the only town)', note
    return None, 'unsupported', note

def main():
    if REFRESH or not os.path.exists(EXTRACT):
        ex = download()
    else:
        ex = json.load(open(EXTRACT))
    if ex.get('wiki_v') != 2: ex['wiki'] = {}; ex['wiki_v'] = 2
    if os.path.isdir(FBDIR): ex['fb'] = {c: {'gdp': fb_gdp(fb_json(c)), 'urban': fb_urban(fb_json(c))} for c in CODES}
    need = [c for c in CODES if needs_wiki(c, ex)]
    try:
        wiki_fetch(need, ex)
    except Exception as e:
        print('Wikipedia lookup failed (using what is saved):', e)
    json.dump(ex, open(EXTRACT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    out, rep = {}, {'gdp': {}, 'city': {}}
    for c in CODES:
        g, gnote, gwhy = decide_gdp(c, ex, rep)
        city, cwhy, cnote = decide_city(c, ex, rep)
        out[c] = {'big': city, 'gdp': g[0] if g else None, 'gy': g[1] if g else None}
        rep['gdp'][c] = (gwhy, gnote); rep['city'][c] = (cwhy, cnote)
    json.dump(out, open(os.path.join(HERE, 'econ.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump({k: {c: list(v) for c, v in d.items()} for k, d in rep.items()}, open(os.path.join(CACHE, 'econ_report.json'), 'w'), ensure_ascii=False, indent=0, default=str)
    n = lambda k: sum(1 for v in out.values() if v[k] is not None)
    print('GDP shown %d, not listed %d; biggest city filled %d, not listed %d' % (n('gdp'), len(out) - n('gdp'), n('big'), len(out) - n('big')))

if __name__ == '__main__':
    main()
