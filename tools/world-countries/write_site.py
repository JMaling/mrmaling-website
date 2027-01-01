#!/usr/bin/env python3
"""Writes the files the game loads: data.js and maps/<continent>.js into
public/resources/world-countries/. Run build_facts.py and build_maps.py first."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'resources', 'world-countries')
os.makedirs(os.path.join(OUT, 'maps'), exist_ok=True)
facts = json.load(open(os.path.join(HERE, 'facts.json')))
maps = json.load(open(os.path.join(HERE, 'maps.json')))
# Biggest city and GDP (current U.S. dollars), from build_econ.py. Missing or unsupported values are left out (the card says "Not listed").
_ep = os.path.join(HERE, 'econ.json')
econ = json.load(open(_ep)) if os.path.exists(_ep) else {}
_pp = os.path.join(HERE, 'pcppp.json')   # GDP per capita, PPP, from build_pcppp.py
pcppp = json.load(open(_pp)) if os.path.exists(_pp) else {}

# ---- Capitals shown on the cards ----
# The Factbook lists some capitals with long parentheticals. The box shows one short name, in the local spelling (the Factbook's own alternate
# name where it gives one). A footnote (the Factbook's wording) is added only when a place has two or more capitals, or its capital is disputed.
# Differences between English and local spellings, or between regional spellings, get no footnote.
CAPFIX = {
 'al': 'Tiranë', 'az': 'Bakı', 'cy': 'Lefkosia', 'la': 'Viangchan', 'ly': 'Tarabulus', 'mx': 'Ciudad de México', 'rs': 'Beograd',
 'tm': 'Aşgabat', 'uz': 'Toshkent', 'vn': 'Hà Nội', 'md': 'Chișinău', 'ua': 'Kyiv', 'mm': 'Nay Pyi Taw', 'fj': 'Suva', 'vu': 'Port-Vila',
 'wf': 'Mata-Utu', 'pf': 'Papeete', 'ky': 'George Town', 'tc': 'Cockburn Town', 'gu': 'Hagåtña', 'sm': 'San Marino',
 # Footnotes for dual or disputed capitals are written in plain English for students.
 'bj': ('Porto-Novo, Cotonou', 'Benin has two capitals. Porto-Novo is the official capital, but the president and most of the government work in Cotonou.'),
 'bo': ('La Paz, Sucre', 'Bolivia has two capitals. Sucre is the official capital and home to the highest court. La Paz is where the president and Congress work.'),
 'bi': ('Gitega, Bujumbura', 'Burundi has two capitals. Gitega became the official capital in 2019. Bujumbura, the biggest city, is still the business center.'),
 'ci': ("Yamoussoukro, Abidjan", "Côte d'Ivoire has two capitals. Yamoussoukro is the official capital, but Abidjan, the biggest city, is the center of government offices and business."),
 'sz': ('Mbabane, Lobamba', 'Eswatini has two capitals. Mbabane is where the government offices are. Lobamba is the home of the king and the parliament.'),
 'za': ('Pretoria, Cape Town, Bloemfontein', 'South Africa has three capitals, one for each part of the government. Pretoria is where the president and government work, Cape Town is where the parliament meets, and Bloemfontein is home to the top appeals court.'),
 'lk': ('Sri Jayewardenepura Kotte, Colombo', 'Sri Lanka has two capitals. Sri Jayewardenepura Kotte is the official capital and home of the parliament. Colombo, the biggest city, is the business center.'),
 'nl': ('Amsterdam', 'Amsterdam is the capital, but the national government works in The Hague.'),
 'nr': ('Yaren', 'Nauru has no official capital. The government offices are in the Yaren district.'),
 'il': ('Jerusalem', 'Israel names Jerusalem as its capital, and the United States recognized it in 2017. Palestinians also claim the city, and many countries keep their embassies in Tel Aviv until its status is settled.'),
 'ps': ('Jerusalem, Ramallah', 'Palestine names Jerusalem as its capital, but Israel controls the city. Palestinian government offices work in Ramallah, in the West Bank. Israel also claims Jerusalem as its capital, so its future is still disputed.'),
}
# Biggest cities the automatic sources cannot settle, and population figures chosen by hand (each backed by two sources).
BIGFIX = {'ps': 'Gaza City'}
# Palestine: UN World Population Prospects 2024 (5,589,623 for 2025) and the Palestinian Central Bureau of Statistics (about 5.6 million for 2025).
POPFIX = {'ps': (5589623, 2025)}
# ---- Accent marks on city names ----
# The Factbook writes capitals without accent marks (Sao Tome, Reykjavik, Lome). GeoNames lists the same cities with their proper marks,
# so a city is shown with GeoNames' spelling when the plain-letter versions match. Anything else keeps the spelling it already has.
import unicodedata as _ud, re as _r2
GN = json.load(open(os.path.join(HERE, 'inputs', 'econ_extract.json'))).get('gn', {})
_plain = lambda t: _r2.sub(r"[^a-z ]", "", _ud.normalize('NFD', t or '').encode('ascii', 'ignore').decode().lower().replace('-', ' ').replace("'", '')).strip()
_marks = lambda t: sum(1 for ch in (t or '') if ord(ch) > 127 and not _ud.category(ch).startswith('P'))
def accent(name, code):
    if not name: return name
    out = []
    for part in name.split(', '):
        best = part
        for g in GN.get(code, []):
            if _plain(g[0]) == _plain(part) or _plain(g[1]) == _plain(part):
                if _marks(g[0]) > _marks(best): best = g[0]
        out.append(best.replace('\u2019', "'").replace('\u2018', "'"))
    return ', '.join(out)
def _same_city(cap, big):
    # The same city can be spelled slightly differently in two sources: show the spelling with the most accent marks in both boxes.
    if big and cap and _plain(big) == _plain(cap): return cap if _marks(cap) >= _marks(big) else big
    return big
def capital_for(r):
    c = r['capital']
    if r['code'] in CAPFIX:
        v = CAPFIX[r['code']]; v = (v, None) if isinstance(v, str) else v
        return accent(v[0], r['code']), v[1]
    if c and any(ch in c for ch in '(;'): print('capital needs a CAPFIX entry:', r['code'], c)
    return accent(c, r['code']), None

def big_city(r):
    """Biggest city, spelled the same way as the capital when it is the same city (Baku / Bakı, Sao Tome / São Tomé)."""
    cap = capital_for(r)[0]; big = BIGFIX.get(r['code']) or accent(econ.get(r['code'], {}).get('big'), r['code'])
    big = {'Dar Es Salaam': 'Dar es Salaam'}.get(big, big)
    orig = _r2.split(r'\s*[;(]', r['capital'] or '', 1)[0].strip()    # the capital as the Factbook first wrote it
    if big and cap and ',' not in cap and _plain(big) == _plain(orig): return cap
    return _same_city(cap, big)

# Other names students commonly type, added on top of the alternate names in facts.json. (St/St./Saint, & and "and", and N/S are handled in game.js.)
EXTRA_ALTS = {
 'cg': ['Republic of Congo', 'Congo Republic'], 'cd': ['Democratic Republic of Congo'],
 'kn': ['Saint Kitts', 'Saint Christopher and Nevis'], 'vc': ['Saint Vincent'], 'ag': ['Antigua'], 'ba': ['Bosnia'],
 'tt': ['Trinidad'], 'nl': ['Holland'], 'us': ['US'], 'st': ['Sao Tome Principe'], 'tl': ['Timor Leste'], 'ci': ['Cote d Ivoire'],
}
C = []
for r in facts:
    C.append(dict(code=r['code'], name=r['name'], alts=r['alts']+[x for x in EXTRA_ALTS.get(r['code'],[]) if x not in r['alts']], cont=r['continent'], sub=r['sub'], cap=capital_for(r)[0], capF=capital_for(r)[1],
                  pop=POPFIX.get(r['code'], (r['pop'], r['popYear']))[0], py=POPFIX.get(r['code'], (r['pop'], r['popYear']))[1], km=r['areaKm'], gov=r['gov'], govF=r['govFull'], ind=r['ind'], indF=r['indFull'], cur=r['currency'], terr=r['territoryOf'], kind=r.get('kind'), govX=r.get('govX') or None,
                  big=big_city(r), gdp=econ.get(r['code'], {}).get('gdp'), gy=econ.get(r['code'], {}).get('gy'), pc=pcppp.get(r['code'], {}).get('pc'), pcy=pcppp.get(r['code'], {}).get('py')))
LIBJS = r'''// ---------- Fact library (shared with library.html) ----------
// Progress lives only in this browser's localStorage. Nothing about the student is stored or sent anywhere.
const FREE_PER_PLACE=1;   // the first fact listed for each country is always free to read
const hashId=t=>{let h=5381;for(const c of t)h=((h<<5)+h+c.charCodeAt(0))>>>0;return h.toString(36)};
const FACTS=[],_seenC={};
FD.forEach(f=>{const i=_seenC[f[0]]=(_seenC[f[0]]||0)+1;FACTS.push({id:f[0]+"-"+hashId(f[1]),cc:f[0],text:f[1],cat:f[2]||"",free:i<=FREE_PER_PLACE})});
const FACT_BY_ID=Object.fromEntries(FACTS.map(f=>[f.id,f]));
const LIB_KEY="wcc-library-v1";
function libLoad(){let d={};try{d=JSON.parse(localStorage.getItem(LIB_KEY))||{}}catch(e){}
 return {got:Array.isArray(d.got)?d.got.filter(id=>FACT_BY_ID[id]):[],toward:+d.toward||0,spellRun:+d.spellRun||0,seen:Array.isArray(d.seen)?d.seen:[]}}
function libSave(L){try{localStorage.setItem(LIB_KEY,JSON.stringify(L))}catch(e){}}
function isOpen(f,L){return f.free||L.got.includes(f.id)}
// How many right answers earn the next fact. It starts easy and grows exponentially as the library fills up,
// reaching 50 for the very last fact.
const NEED_FIRST=10,NEED_LAST=50;
function unlockNeed(L){const total=FACTS.filter(f=>!f.free).length,k=Math.min(L.got.length,Math.max(total-1,0));
 return Math.min(NEED_LAST,Math.max(NEED_FIRST,Math.round(NEED_FIRST*Math.pow(NEED_LAST/NEED_FIRST,total>1?k/(total-1):0))))}
'''
SRC = [
 # --- Country facts: used in every game mode ---
 {'g': 'Country facts (all game modes)', 't': 'CIA World Factbook: capital, population, area, government type, and independence for each country and territory. The Factbook\'s GDP (official exchange rate) and its list of major urban areas were also used to check the GDP and biggest-city figures below. Read from the factbook.json copy last updated in September 2026. The CIA has since retired the live World Factbook site, so every Factbook link on this page goes to a copy saved by the Internet Archive. Palestine is the West Bank and Gaza Strip entries added together; the Factbook lists no capital, government type, or independence date for it.', 'u': 'https://web.archive.org/web/2025/https://www.cia.gov/the-world-factbook/'},
 {'g': 'Country facts (all game modes)', 't': 'United Nations member states: the 193 countries in the game.', 'u': 'https://www.un.org/en/about-us/member-states'},
 {'g': 'Country facts (all game modes)', 't': 'United Nations non-member observer states: Vatican City (Holy See) and Palestine.', 'u': 'https://www.un.org/en/about-us/non-member-states'},
 {'g': 'Country facts (all game modes)', 't': 'Territories: 33 dependent territories (such as Puerto Rico, Greenland, and Hong Kong) that have their own CIA World Factbook entry and their own shape on the map. Each is named for the territory, with the country it belongs to shown on its card. Uninhabited territories and places whose status is disputed are not included.', 'u': 'https://web.archive.org/web/2025/https://www.cia.gov/the-world-factbook/countries/'},
 {'g': 'Country facts (all game modes)', 't': 'ISO 4217 currency names and codes, and ISO 3166 country codes, as published in the Open Knowledge Foundation country-codes dataset.', 'u': 'https://github.com/datasets/country-codes'},
 {'g': 'Country facts (all game modes)', 't': 'Hawaii (shown on the Oceania map): capital, 2025 population, and area from the U.S. Census Bureau, the same figures used in the Fifty States Challenge.', 'u': 'https://www.census.gov/quickfacts/HI'},
 {'g': 'Country facts (all game modes)', 't': 'World Bank, World Development Indicators, GDP (current US$): each place\'s GDP in U.S. dollars at official exchange rates (not adjusted for inflation or buying power), for the most recent year available, which is shown beside the figure. A figure is shown only when a second source agrees: the IMF figure or the CIA World Factbook "GDP (official exchange rate)". Otherwise the card says "Not listed".', 'u': 'https://data.worldbank.org/indicator/NY.GDP.MKTP.CD'},
 {'g': 'Country facts (all game modes)', 't': 'International Monetary Fund, World Economic Outlook (DataMapper): GDP, current prices, U.S. dollars. Used to check the World Bank GDP figures, and shown instead of the World Bank figure only where the World Bank figure did not agree but the IMF and the CIA World Factbook did.', 'u': 'https://www.imf.org/external/datamapper/NGDPD@WEO'},
 {'g': 'Country facts (all game modes)', 't': 'GeoNames, cities with more than 15,000 people (CC BY 4.0 license): used with the CIA World Factbook list of major urban areas to find each place\'s biggest city by population.', 'u': 'https://www.geonames.org/'},
 {'g': 'Country facts (all game modes)', 't': 'Wikipedia country and territory articles ("largest city" in the information box): used as the tie-breaker for biggest city where the Factbook and GeoNames disagreed, such as Australia, India, and Israel. A biggest city is shown only when at least two sources support it; otherwise the card says "Not listed".', 'u': 'https://en.wikipedia.org/'},
 # --- Maps: the continent maps and the close-up shapes ---
 {'g': 'Maps and close-up shapes', 't': 'Natural Earth 1:50m country boundaries (public domain): the continent map shapes. Land that is not one of the countries in the game is shown in gray.', 'u': 'https://www.naturalearthdata.com/downloads/50m-cultural-vectors/'},
 {'g': 'Maps and close-up shapes', 't': 'Natural Earth 1:10m country boundaries (public domain): the more detailed coastlines used for the close-up shape beside the question and for the smallest islands.', 'u': 'https://www.naturalearthdata.com/downloads/10m-cultural-vectors/'},
 {'g': 'Maps and close-up shapes', 't': 'UN geoscheme (M49): which continent each country belongs to. Countries on two continents follow the UN list: Russia is in Europe; Turkey, Cyprus, Armenia, Azerbaijan, and Georgia are in Asia; Egypt is in Africa; Mexico and the Caribbean are in North America. Hawaii is shown on the Oceania map.', 'u': 'https://unstats.un.org/unsd/methodology/m49/'},
 {'g': 'Maps and close-up shapes', 't': 'Natural Earth shaded relief and ocean-bottom images (public domain): the mountain and valley shading on land and the ocean-depth shading on the globe.', 'u': 'https://www.naturalearthdata.com/downloads/50m-raster-data/'},
 # --- Government explanations: the dropdown notes on each country card ---
 {'g': 'Government explanations (the Government dropdown)', 't': 'These short explanations were written for this site and each one was checked against at least two of the sources below. The footnote sentences about independence and government restate the CIA World Factbook entries (listed above) in complete sentences, with the same facts, names, and dates.', 'u': ''},
 {'g': 'Government explanations (the Government dropdown)', 't': 'Cambridge Dictionary: definitions of republic, president, parliament, prime minister, monarchy, constitutional monarchy, democracy, federation, theocracy, dictatorship, authoritarian, communism, and junta.', 'u': 'https://dictionary.cambridge.org/'},
 {'g': 'Government explanations (the Government dropdown)', 't': 'Wikipedia, the free encyclopedia: articles on republic, presidential system, parliamentary system, semi-presidential system, constitutional monarchy, absolute monarchy, federation, unitary state, communist state, theocracy, authoritarianism, dictatorship, military dictatorship, and Commonwealth realm.', 'u': 'https://en.wikipedia.org/'},
 {'g': 'Government explanations (the Government dropdown)', 't': 'Simple English Wikipedia: the same topics, written in simpler English.', 'u': 'https://simple.wikipedia.org/'},
 {'g': 'Government explanations (the Government dropdown)', 't': 'The Royal Household: "The King and the Commonwealth," used for the Commonwealth realm explanation.', 'u': 'https://www.royal.uk/commonwealth'},
]
# ---- Facts (unlocked as students play): every fun_facts/*.json file ----
import glob
FF = []; seen = set()
for fp in sorted(glob.glob(os.path.join(HERE, 'fun_facts', '*.json'))):
    FF += json.load(open(fp))
names = {r['code']: r['name'] for r in facts}
# The CIA retired the live World Factbook (its pages now redirect to a farewell story), so Factbook links go to saved copies.
SL = json.load(open(os.path.join(HERE, 'fb_slugs.json')))
_pp = os.path.join(HERE, 'fb_slugs.partial.json')
if os.path.exists(_pp): SL.update({k: v for k, v in json.load(open(_pp)).items() if v})   # results of the saved-copy check so far
NO_COPY = {'bd', 'mv'}   # the link check found no saved copy of these two pages, so they are named without a link
def saved(src, code):
    if 'cia.gov/the-world-factbook/countries/' not in src['u']: return src
    if code in NO_COPY: return {'n': src['n'] + ' (no longer online)', 'u': ''}
    slug = SL.get(code) or src['u'].rstrip('/').split('/')[-1]
    return {'n': src['n'].replace('CIA World Factbook:', 'CIA World Factbook (saved copy):'),
            'u': 'https://web.archive.org/web/2025/https://www.cia.gov/the-world-factbook/countries/%s/' % slug}
import unicodedata, re as _re
# Britannica page names that differ from our place names (everything else: ASCII name, spaces become hyphens, e.g. /place/India).
BRIT = {'ci': 'Cote-dIvoire', 'cz': 'Czech-Republic', 'tr': 'Turkey', 'tl': 'Timor-Leste', 'mo': 'Macau', 'vi': 'United-States-Virgin-Islands',
        'fm': 'Federated-States-of-Micronesia', 'ps': 'Palestine', 'us': 'United-States', 'mm': 'Myanmar'}
NG = json.load(open(os.path.join(HERE, 'natgeo_slugs.json')))   # places that have a National Geographic Kids country page
def brit(code):
    n = BRIT.get(code)
    if not n:
        n = unicodedata.normalize('NFKD', names[code]).encode('ascii', 'ignore').decode()
        n = _re.sub(r'\s+', '-', n.replace('.', '').strip())
    return {'n': 'Britannica: ' + names[code], 'u': 'https://www.britannica.com/place/' + n}
for code in dict.fromkeys(x['code'] for x in FF):
    pages = []
    for x in FF:
        if x['code'] == code:
            for s in x['sources']:
                s = saved(s, code)
                k = s['u'] or s['n']
                if k not in seen: seen.add(k); pages.append(s)
    if code in NG: pages.append({'n': 'National Geographic Kids: ' + names[code], 'u': 'https://kids.nationalgeographic.com/geography/countries/article/' + NG[code]})
    pages.append(brit(code))
    SRC.append({'g': 'Facts (the facts students unlock)', 't': names[code], 'u': '', 'l': pages})
SRC.insert(len([s for s in SRC if s['g'] != 'Facts (the facts students unlock)']), {'g': 'Facts (the facts students unlock)', 't': 'Each fact was written for this site in plain language and checked against at least two of the sources listed below for its country: the CIA World Factbook entry (a saved copy at the Internet Archive) and one or more Wikipedia articles. Each place also links to its Britannica article for further reading. Distances and heights are given in feet and miles.', 'u': ''})
with open(os.path.join(OUT, 'data.js'), 'w') as f:
    f.write('// Country facts and source list for the World Countries Challenge. Built by tools/world-countries (do not edit by hand).\n')
    f.write('const C = ' + json.dumps(C, ensure_ascii=False, separators=(',', ':')) + ';\n')
    f.write('const SRC = ' + json.dumps(SRC, ensure_ascii=False) + ';\n')
    f.write('const FD = ' + json.dumps([[x['code'], x['text'], x['cat']] for x in FF], ensure_ascii=False, separators=(',', ':')) + ';\n')
    f.write(LIBJS)
    f.write('const esc=s=>String(s).replace(/[&<>"\']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","\'":"&#39;"}[c]));\n')
# The close-up shapes are the same on every map, so they go in one file of their own that loads after the map.
CLOSE = {}
for v in maps.values():
    for k, x in v['countries'].items():
        z = x.pop('z', None)
        if z:
            assert CLOSE.get(k, z) == z, k
            CLOSE[k] = z
with open(os.path.join(OUT, 'maps', 'closeups.js'), 'w') as f:
    f.write('window.CLOSEUPS=' + json.dumps(CLOSE, separators=(',', ':')) + ';\n')
for cont, v in maps.items():
    slug = cont.lower().replace(' ', '-')
    with open(os.path.join(OUT, 'maps', slug + '.js'), 'w') as f:
        f.write('(window.MAPS=window.MAPS||{})[' + json.dumps(cont) + ']=' + json.dumps(v, separators=(',', ':')) + ';\n')
print('written', OUT)
