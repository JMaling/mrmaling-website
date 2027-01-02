#!/usr/bin/env python3
"""Writes public/resources/fifty-states/bea.js: each state's GDP and GDP per capita, straight from the
U.S. Bureau of Economic Analysis (BEA) Regional API.

  GDP ........... table SAGDP2, line 1 (current dollars, millions)
  Population .... table SAINC1, line 2 (BEA's annual population series, the same year as the GDP)
  GDP per capita  = GDP / population (current dollars), computed here from those two BEA numbers

The API key is read from the BEA_API_KEY environment variable and is never written to any file.
The latest year that every state has in both tables is used. GDP is annual, so this needs refreshing once a year
(the scheduled workflow in .github/workflows/refresh-bea.yml does it)."""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states', 'bea.js')
KEY = os.environ.get('BEA_API_KEY')
if not KEY: sys.exit('Set BEA_API_KEY first.')
def get(url):
    # BEA's site is sometimes briefly unavailable (HTTP 503), so wait and try again a few times before giving up.
    for wait in (15, 60, 180, 0):
        try: return urllib.request.urlopen(url, timeout=120).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: sys.exit('BEA refused the request: HTTP %d' % e.code)
            why = 'HTTP %d' % e.code
        except OSError as e: why = type(e).__name__
        print('BEA did not answer (%s).' % why + (' Trying again in %d seconds.' % wait if wait else ''), flush=True)
        time.sleep(wait)
    sys.exit('BEA is unavailable right now. The game keeps its current figures. Run this again later.')
def table(name, line):
    q = urllib.parse.urlencode(dict(UserID=KEY, method='GetData', datasetname='Regional', TableName=name, LineCode=line, Year='LAST5', GeoFips='STATE', ResultFormat='JSON'))
    r = json.loads(get('https://apps.bea.gov/api/data/?' + q))['BEAAPI']
    if 'Results' not in r or 'Data' not in r['Results']: sys.exit('BEA error: %s' % str(r)[:300])
    out = {}
    for x in r['Results']['Data']:
        try: out.setdefault(x['GeoName'].rstrip('* '), {})[int(x['TimePeriod'])] = float(x['DataValue']) * 10 ** int(x['UNIT_MULT'])
        except ValueError: pass
    return out
gdp, pop = table('SAGDP2', 1), table('SAINC1', 2)
names = [n for n in gdp if n != 'United States' and n in pop and ' ' not in n.split(',')[-1][:0]]
states = [n for n in names if not n.endswith('Region') and n not in ('Far West', 'Great Lakes', 'Mideast', 'New England', 'Plains', 'Rocky Mountain', 'Southeast', 'Southwest')]
years = set.intersection(*[set(gdp[n]) & set(pop[n]) for n in states])
y = max(years)
out = {n: {'gdp': round(gdp[n][y]), 'pc': round(gdp[n][y] / pop[n][y]), 'year': y} for n in sorted(states)}
assert len(out) == 51, len(out)
open(OUT, 'w').write('// GDP and GDP per capita by state: U.S. Bureau of Economic Analysis (tables SAGDP2 and SAINC1). Built by tools/fifty-states/build_bea.py.\nconst BEA = ' + json.dumps(out, separators=(',', ':')) + ';\n')
print('wrote %d states, year %d' % (len(out), y))
