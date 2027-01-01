#!/usr/bin/env python3
"""Checks every outside link on the student site and lists the ones that don't work.

Usage: python3 tools/common/check_links.py [--host nps.gov] [--limit 20] [--minutes 80]

It reads the built pages and the games' data files in public/, asks for each address once, and prints a Markdown report:
  Broken    the site says the page is gone (404 or 410), or the site's name no longer exists
  Unsure    the site refused the request, was down, or timed out. Open these by hand. Many sites block scripts but work in a browser.
  Not checked  time ran out (--minutes), or the site refused or ignored eight links in a row
It changes nothing. It exits with 1 when a link is broken.
"""
import argparse, collections, html, os, re, socket, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, urlsplit
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public')
UA = 'Mozilla/5.0 (compatible; classroom-link-check/1.0)'
SKIP = ('www.w3.org', 'mrmaling.com', 'www.mrmaling.com')   # www.w3.org appears only as the SVG namespace

def links():
    out = collections.defaultdict(set)
    for d, _, files in os.walk(PUB):
        for f in files:
            if not (f.endswith('.html') or f == 'data.js'): continue
            p = os.path.join(d, f)
            for u in re.findall(r'https?://[^\s"\'<>\\`]+', open(p, encoding='utf8').read()):
                u = html.unescape(u).split('#')[0]
                if '$' in u or urlsplit(u).netloc in SKIP: continue   # a $ means the address is put together by the page's script
                out[u].add(os.path.relpath(p, PUB))
    return out

def ask(u, method):
    r = urllib.request.Request(quote(u, safe="%/:=&?~#+!$,;'@()*[]"), method=method, headers={'User-Agent': UA, 'Accept': '*/*'})
    with urllib.request.urlopen(r, timeout=25) as x: return x.status

def check(u):
    why = ''
    if time.time() > DEADLINE: return 'skipped', 'not reached'
    for method in ('HEAD', 'GET', 'GET'):   # some sites answer HEAD wrongly, so a failure is always asked again with GET
        try:
            ask(u, method); return 'ok', ''
        except urllib.error.HTTPError as e:
            why = str(e.code)
            if method == 'GET' and e.code in (404, 410): return 'broken', why
            if method == 'GET' and e.code in (401, 403): return 'unsure', why   # refused; asking again won't help
            if e.code == 429: time.sleep(min(int(e.headers.get('Retry-After') or 10) if (e.headers.get('Retry-After') or '10').isdigit() else 10, 60))
        except Exception as e:
            r = getattr(e, 'reason', e); why = str(r) or type(r).__name__
            if method == 'GET' and isinstance(r, socket.gaierror) and r.errno == socket.EAI_NONAME: return 'broken', 'no such site'
        time.sleep(1)
    return 'unsure', why

def one_host(us):   # one request at a time to each site, with a pause, to be polite
    res = []; misses = 0
    for u in us:
        res.append((u, 'skipped', 'site stopped answering') if misses >= GIVE_UP else (u,) + check(u))
        misses = misses + 1 if res[-1][1] == 'unsure' else 0 if misses < GIVE_UP else misses
        if res[-1][1] != 'skipped': time.sleep(0.15)
    print(f'{len(us)} done: {urlsplit(us[0]).netloc}', file=sys.stderr, flush=True)   # progress, so a long run shows where it is
    return res

DEADLINE = float('inf'); GIVE_UP = 8   # after this many unsure answers in a row, leave the rest of that site
def main():
    global DEADLINE
    a = argparse.ArgumentParser(); a.add_argument('--host', default=''); a.add_argument('--limit', type=int, default=0); a.add_argument('--minutes', type=float, default=0)
    a = a.parse_args()
    if a.minutes: DEADLINE = time.time() + a.minutes * 60
    L = links(); hosts = collections.defaultdict(list)
    for u in sorted(L):
        if a.host in urlsplit(u).netloc: hosts[urlsplit(u).netloc].append(u)
    if a.limit: hosts = {h: us[:a.limit] for h, us in hosts.items()}
    with ThreadPoolExecutor(24) as ex: res = [r for g in ex.map(one_host, hosts.values()) for r in g]
    n = collections.Counter(r[1] for r in res)
    print(f"# Link check\n\n{len(res)} links: {n['ok']} work, {n['broken']} broken, {n['unsure']} unsure, {n['skipped']} not checked.")
    for k, t in (('broken', 'Broken'), ('unsure', 'Unsure (open by hand)'), ('skipped', 'Not checked')):
        rows = [r for r in res if r[1] == k]
        if rows: print(f'\n## {t}\n')
        for u, _, why in rows: print(f"- {u} ({why}), in {', '.join(sorted(L[u]))}")
    return 1 if n['broken'] else 0

if __name__ == '__main__': sys.exit(main())
