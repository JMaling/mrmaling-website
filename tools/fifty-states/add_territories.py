#!/usr/bin/env python3
"""One-time patch: adds the "Include Territories" switch and the five U.S. territories
(Puerto Rico, U.S. Virgin Islands, Guam, Northern Mariana Islands, American Samoa)
to the Fifty States game.

Run from tools/fifty-states after build_territories.py:
    python3 add_territories.py [public|template]
Each replacement must match exactly once; the script stops and says which one did not.
(It refuses to run twice on the same file.)
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.environ.get('TERR_PUB') or os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states')
FF = os.path.join(HERE, '..', 'world-countries', 'fun_facts')
TD = json.load(open(os.path.join(HERE, 'territories.json')))

# ---- card data (CIA World Factbook entries; imperial units) ----
# name, ab, factbook slug, code, capital, under-U.S.-rule-since, population, popYear, highest point, feet, area sq mi, house delegate note
T = [
 ('Puerto Rico',             'PR', 'puerto-rico',              'pr', 'San Juan',        1898, 2984841, 2025, 'Cerro de Punta',   4390, 3515),
 ('U.S. Virgin Islands',     'VI', 'virgin-islands',           'vi', 'Charlotte Amalie',1917,  103792, 2025, 'Crown Mountain',   1555,  737),
 ('Guam',                    'GU', 'guam',                     'gu', 'Hagåtña',         1898,  169532, 2024, 'Mount Lamlam',     1332,  210),
 ('Northern Mariana Islands','MP', 'northern-mariana-islands', 'mp', 'Saipan',          1986,   51118, 2024, 'Agrihan Volcano',  3166,  179),
 ('American Samoa',          'AS', 'american-samoa',           'as', 'Pago Pago',       1900,   43268, 2025, 'Lata Mountain',    3163,   86),
]

def load_facts():
    by = {}
    for p in (os.path.join(FF, 'oceania.json'), os.path.join(HERE, 'territory_facts_pr_vi.json')):
        if os.path.exists(p):
            for r in json.load(open(p)):
                by.setdefault(r['code'], []).append(r)
    return by

def rows_js():
    by = load_facts(); rows = []; srcs = {}
    for name, ab, slug, code, cap, yr, pop, py, peak, ft, area in T:
        fs = by.get(code, [])
        if not fs and os.environ.get('TERR_STUB'): fs = [dict(text='TEST FACT %d about %s.' % (i, name), cat='geography', sources=[]) for i in range(3)]
        if not fs: sys.exit('no facts yet for ' + code)
        facts = [[f['text'], 't:' + name, f['cat']] for f in fs]
        cia = 'https://web.archive.org/web/2025/https://www.cia.gov/the-world-factbook/countries/%s/' % slug
        wiki = []
        for f in fs:
            for s in f['sources']:
                if s['u'].startswith('https://en.wikipedia.org') and s['u'] not in [w[1] for w in wiki]:
                    wiki.append([s['n'].replace('Wikipedia: ', ''), s['u']])
        srcs[name] = dict(cia=cia, w=wiki)
        rows.append('["%s", "%s", "%s", %d, null, "", %d, "%s", %d, "Territories", %s, %d]' % (
            name, ab, cap, yr, pop, peak, ft, json.dumps(facts, ensure_ascii=False), py))
    return ',\n'.join(rows), srcs

def terr_js(srcs):
    d = {'t': [dict(n=t['name'], d=t['d'], k=t['click']) for t in TD['terr']],
         'b': [dict(x=b['x'], y=b['y'], w=b['w'], h=b['h'], n=b['n']) for b in TD['boxes']],
         'c': TD['caps']}
    return json.dumps(d, separators=(',', ':'), ensure_ascii=False)

TOGGLE_CSS = (".tgl{display:inline-flex;align-items:center;gap:8px;cursor:pointer;font-weight:700;font-size:15px;line-height:1.1;min-height:0}\n"
 ".tgl span:last-child{display:block}\n"
 ".mapbox{transition:background .25s}.mapbox.fl-good{background:#8fe3a6}.mapbox.fl-bad{background:#f5949e}\n"
 ".tgl input{position:absolute;opacity:0;width:1px;height:1px}\n"
 ".tgl .trk{width:50px;height:28px;border-radius:999px;background:#fff;border:2px solid var(--ink);position:relative;transition:background .2s;flex:none}\n"
 ".tgl .trk::after{content:\"\";position:absolute;top:2px;left:2px;width:20px;height:20px;border-radius:50%;background:var(--ink);transition:transform .2s}\n"
 ".tgl input:checked + .trk{background:var(--good)}\n"
 ".tgl input:checked + .trk::after{transform:translateX(22px)}\n"
 ".tgl input:focus-visible + .trk{outline:3px solid var(--ink);outline-offset:3px}\n"
 ".st.tr:not(.target):not(.sel):not(.last):not(:hover){stroke-width:.7}\n"
 ".tfr{fill:none;stroke:var(--soft);stroke-width:1.2;stroke-dasharray:4 3;pointer-events:none}\n"
 ".tfr.click{fill:#ffffff00;pointer-events:all;cursor:pointer}.tfr.click:hover{fill:#ffffff55}\n"
 ".thit{fill:none;stroke:transparent;stroke-width:14;stroke-linejoin:round;pointer-events:all;cursor:pointer}\n"
 ".tcap{font-size:9.5px;font-weight:700;fill:var(--soft);pointer-events:none}\n"
 "svg.noterr .tr{visibility:hidden;pointer-events:none}\n"
 "@media (prefers-reduced-motion:reduce){.tgl .trk,.tgl .trk::after{transition:none}}\n")

def rep(txt, old, new, label, once=True):
    n = txt.count(old)
    if n != 1: raise SystemExit('PATCH FAILED (%s): found %d times: %s' % (label, n, old[:90].replace('\n', ' ')))
    return txt.replace(old, new)

def patch_data(t):
    rows, srcs = rows_js()
    t = rep(t, ']]\n];\n\nconst NPS = {', ']],\n' + rows + '\n];\n\nconst NPS = {', 'raw rows')
    t = rep(t, 'reg:r[9],facts:r[10]}));', 'reg:r[9],facts:r[10],popY:r[11]||2025,terr:r[9]==="Territories"}));', 'S map')
    t = rep(t, '"Wisconsin": 8, "Wyoming": 1};', '"Wisconsin": 8, "Wyoming": 1, ' + ', '.join('"%s": 1' % x[0] for x in T) + '};', 'reps')
    t = rep(t, '"Wisconsin": 65496, "Wyoming": 97813};', '"Wisconsin": 65496, "Wyoming": 97813, ' + ', '.join('"%s": %d' % (x[0], x[10]) for x in T) + '};', 'area')
    t = rep(t, 'S.forEach(s=>SRC.push({k:"b:"+s.name,', 'S.filter(s=>!s.terr).forEach(s=>SRC.push({k:"b:"+s.name,', 'brit src')
    tsrc = ('// ---- U.S. territories (shown only when the Include Territories switch is on) ----\n'
      'const TSRC = ' + json.dumps(srcs, ensure_ascii=False) + ';\n'
      'SRC.push({k:"tcards",t:"CIA World Factbook entries for Puerto Rico, the U.S. Virgin Islands, Guam, the Northern Mariana Islands, and American Samoa. They give each territory\'s capital, population (2024 or 2025 estimate), total area, highest point, and the year it came under U.S. rule. Feet and square miles are converted from the Factbook\'s metric figures. The CIA has retired the Factbook website, so these links open saved copies.",u:"https://web.archive.org/web/2025/https://www.cia.gov/the-world-factbook/countries/"});\n'
      'SRC.push({k:"tmap",t:"Natural Earth. 1:10m Cultural Vectors, Admin 0 map units (public domain), source of the territory map shapes. They are drawn enlarged inside small boxes, and only the main islands are shown.",u:"https://www.naturalearthdata.com/downloads/10m-cultural-vectors/"});\n'
      'SRC.push({k:"tdel",t:"U.S. House of Representatives. \\"Congressional Delegates and Resident Commissioner\\" (each territory elects one non-voting member).",u:"https://www.house.gov/representatives"});\n'
      'S.filter(s=>s.terr).forEach(s=>SRC.push({k:"t:"+s.name,t:`CIA World Factbook, "${s.name}," and these Wikipedia articles used for the ${s.name} facts:`,u:TSRC[s.name].cia,w:TSRC[s.name].w}));\n')
    t = rep(t, 'const NUM={};SRC.forEach', tsrc + 'const NUM={};SRC.forEach', 'tsrc')
    t = rep(t, 'const NEED_FIRST=10,NEED_LAST=50;',
      'const TERR_KEY="fsc-terr";\n'
      'function terrOn(){try{return localStorage.getItem(TERR_KEY)==="1"}catch(e){return false}}\n'
      '// Territory facts count only when the student has the Include Territories switch on (or has already unlocked one).\n'
      'function terrShown(L){return terrOn()||L.got.some(id=>FACT_BY_ID[id]&&FACT_BY_ID[id].reg==="Territories")}\n'
      'const NEED_FIRST=10,NEED_LAST=50;', 'terr helpers')
    t = rep(t, 'const total=FACTS.filter(f=>!f.free).length,k=', 'const total=FACTS.filter(f=>!f.free&&(f.reg!=="Territories"||terrOn())).length,k=', 'need total')
    return t, srcs

def patch_css_root(t):
    return rep(t, '--ne:#ff9f7a;--mw:#ffd65c;--so:#8fdc9b;--we:#9fd3ff;', '--ne:#ff9f7a;--mw:#ffd65c;--so:#8fdc9b;--we:#9fd3ff;--te:#f7b2d9;', 'css root')

def patch_game(t, srcs):
    t = patch_css_root(t)
    t = rep(t, '.st.r-West{fill:var(--we)}', '.st.r-West{fill:var(--we)}.st.r-Territories{fill:var(--te)}', 'territory fill')
    t = rep(t, '.opts .btn{justify-content:center}\n', '.opts .btn{justify-content:center}\n' + TOGGLE_CSS, 'toggle css')
    t = rep(t, '.opts select,.opts .meter{box-shadow:0 4px 0 var(--line)}\n', '.opts select,.opts .meter{box-shadow:0 4px 0 var(--line)}\n.opts .meter{background:none;border:0;box-shadow:none;padding:0;height:auto;gap:0}\n.opts .meter #meterT{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}\n.opts .meter .ring{width:46px;height:46px}.opts .meter .ring::after{content:attr(data-n);display:flex;align-items:center;justify-content:center;width:34px;height:34px;font:800 17px/1 "Atkinson Hyperlegible",sans-serif;color:var(--ink)}\n', 'meter ring only')
    t = rep(t, ' $("ring").style.setProperty("--p",Math.min(LIB.toward/N*100,100));', ' $("ring").style.setProperty("--p",Math.min(LIB.toward/N*100,100));$("ring").dataset.n=need;$("meter").title=$("meterT").textContent;', 'meter title')
    t = rep(t, '$("meterT").textContent="Every fact unlocked!";', '$("meterT").textContent="Every fact unlocked!";$("meter").title="Every fact unlocked!";$("ring").dataset.n="\u2713";', 'meter title done')
    t = rep(t, '<option>Northeast</option><option>Midwest</option><option>South</option><option>West</option>\n    </select>',
      '<option>Northeast</option><option>Midwest</option><option>South</option><option>West</option><option value="Territories" hidden disabled>Territories</option>\n    </select>', 'region opt')
    t = rep(t, '<option value="all">All 50 States</option>', '<option value="all" id="regAll">All 50 States</option>', 'regAll')
    t = rep(t, '<button class="btn alt" id="newRound">New Round</button>\n',
      '<button class="btn alt" id="newRound">New Round</button>\n  <label class="tgl"><input type="checkbox" id="terrT" role="switch"><span class="trk" aria-hidden="true"></span><span>Include<br>Territories</span></label>\n  <label class="tgl"><input type="checkbox" id="limitT" role="switch"><span class="trk" aria-hidden="true"></span><span>Limit<br>Popups</span></label>\n', 'toggle html')
    t = rep(t, '<span><i style="background:var(--we)"></i>West</span>', '<span><i style="background:var(--we)"></i>West</span>\n      <span id="legTerr" hidden><i style="background:var(--te)"></i>Territories</span>', 'legend')
    t = rep(t, '// name, abbr, capital, statehood year, order, nickname, 2020 pop, highest point, feet, region, facts [text, source]\n',
      '// name, abbr, capital, statehood year, order, nickname, 2020 pop, highest point, feet, region, facts [text, source]\n'
      '// U.S. territories: map shapes drawn enlarged inside small boxes (see tools/fifty-states/build_territories.py)\n'
      'const TD=' + terr_js(srcs) + ';\nconst TDP=Object.fromEntries(TD.t.map(x=>[x.n,x.d]));\n', 'TD data')
    t = rep(t, 'p.setAttribute("d",PATHS[s.name]);p.setAttribute("class","st r-"+s.reg);', 'p.setAttribute("d",PATHS[s.name]||TDP[s.name]);p.setAttribute("class","st r-"+s.reg+(s.terr?" tr":""));', 'path build')
    t = rep(t, 'EL["Kansas"].setAttribute("tabindex","0");',
      '''// Territories: dashed boxes (some are click targets), wide invisible click paths, and captions that do not name anything.
TD.b.forEach(b=>{const r=document.createElementNS(NS,"rect");r.setAttribute("x",b.x);r.setAttribute("y",b.y);r.setAttribute("width",b.w);r.setAttribute("height",b.h);r.setAttribute("rx",6);r.setAttribute("class","tfr tr"+(b.n?" click":""));if(b.n)r.dataset.name=b.n;svg.insertBefore(r,svg.firstChild)});
TD.t.forEach(x=>{const h=document.createElementNS(NS,"path");h.setAttribute("d",x.d);h.setAttribute("class","thit tr");h.dataset.name=x.n;svg.appendChild(h)});
TD.c.forEach(c=>{const e=document.createElementNS(NS,"text");e.setAttribute("x",c.x);e.setAttribute("y",c.y);e.setAttribute("class","tcap tr");e.textContent=c.t;svg.appendChild(e)});
EL["Kansas"].setAttribute("tabindex","0");''', 'territory elements')
    t = rep(t, ' S.forEach(t=>{const b=EL[t.name].getBBox();x0=Math.min(x0,b.x);', ' S.forEach(t=>{if(t.terr)return;const b=EL[t.name].getBBox();x0=Math.min(x0,b.x);', 'fit')
    t = rep(t, 'function label(n,m){if(SMALL.includes(n))return;', 'function label(n,m){if(SMALL.includes(n)||byName[n].terr)return;', 'label')
    t = rep(t, ' S.forEach(s=>{if(s.name===n)return;const dx=ctr[s.name][0]', ' S.forEach(s=>{if(s.name===n||s.terr&&!TERR_ON)return;const dx=ctr[s.name][0]', 'arrows')
    t = rep(t, 'function pool(){const r=$("region").value;return S.filter(s=>r==="all"||s.reg===r)}', 'function pool(){const r=$("region").value;return S.filter(s=>(!s.terr||TERR_ON)&&(r==="all"||s.reg===r))}', 'pool')
    t = rep(t, 'function lockedFacts(){return FACTS.filter(f=>!isOpen(f,LIB))}', 'function lockedFacts(){return FACTS.filter(f=>!isOpen(f,LIB)&&(f.reg!=="Territories"||TERR_ON))}', 'locked')
    t = rep(t, '{Northeast:"ne",Midwest:"mw",South:"so",West:"we"}', '{Northeast:"ne",Midwest:"mw",South:"so",West:"we",Territories:"te"}', 'ureg')
    t = rep(t, '<small>Population (2025)</small>', '<small>Population (${s.popY||2025})</small>', 'pop label')
    t = rep(t, '${typeof REPS!=="undefined"?REPS[s.name]:""}', '${typeof REPS!=="undefined"?REPS[s.name]+(s.terr?" (non-voting)":""):""}', 'reps chip')
    t = rep(t, '<div class="chip"><small>Statehood</small><b>${s.year} (#${s.ord})</b></div>',
      '${s.terr?`<div class="chip"><small>Under U.S. rule since</small><b>${s.year}</b></div>`:`<div class="chip"><small>Statehood</small><b>${s.year} (#${s.ord})</b></div>`}', 'statehood chip')
    t = rep(t, '<div class="chip"><small>Nickname</small><b>${esc(s.nick)}</b></div>', '${s.nick?`<div class="chip"><small>Nickname</small><b>${esc(s.nick)}</b></div>`:""}', 'nick chip')
    t = rep(t, '<div class="more">Read more: <a href="https://www.britannica.com/place/${s.name.replace(/ /g,"-")}" target="_blank" rel="noopener">Britannica on ${esc(s.name)}</a> &middot;',
      '<div class="more">Read more: ${s.terr?`<a href="${TSRC[s.name].cia}" target="_blank" rel="noopener">CIA World Factbook on ${esc(s.name)}</a>`:`<a href="https://www.britannica.com/place/${s.name.replace(/ /g,"-")}" target="_blank" rel="noopener">Britannica on ${esc(s.name)}</a>`} &middot;', 'more link')
    t = rep(t, ' const opts=[`It is nicknamed the <b>${esc(s.nick)}</b>.`,`Its capital is <b>${esc(s.cap)}</b>.`,`Its highest point is <b>${esc(s.peak)}</b>.`];',
      ' const opts=[`Its capital is <b>${esc(s.cap)}</b>.`,`Its highest point is <b>${esc(s.peak)}</b>.`];if(s.nick)opts.push(`It is nicknamed the <b>${esc(s.nick)}</b>.`);', 'clue')
    t = rep(t, '<p class="prompt">Find this state on the map:</p>', '<p class="prompt">Find this ${cur.terr?"territory":"state"} on the map:</p>', 'find')
    t = rep(t, '<p class="prompt">Which state is it? Choose it on the map.</p>', '<p class="prompt">Which ${cur.terr?"territory":"state"} is it? Choose it on the map.</p>', 'which')
    t = rep(t, 'Type the name of the state with the thick dark outline (it is purple).', 'Type the name of the ${cur.terr?"territory":"state"} with the thick dark outline (it is purple).', 'spell prompt')
    t = rep(t, 'style="flex-basis:100%">State name</label>', 'style="flex-basis:100%">${cur.terr?"Territory":"State"} name</label>', 'spell label')
    t = rep(t, 'a=cur.name.toLowerCase();', 'a=norm(cur.name);', 'tiles')
    t = rep(t, 'if(norm(v)===cur.name.toLowerCase()){', 'if(norm(v)===norm(cur.name)){', 'spell check')
    t = rep(t, '${last?"See Results":"Next State"} &rarr;', '${last?"See Results":cur.terr?"Next Territory":"Next State"} &rarr;', 'next btn')
    t = rep(t, '$("region").addEventListener("change",newRound);\nboard();meter();newRound();',
      '''$("region").addEventListener("change",newRound);
// "Include Territories": shows the five territory insets and adds them to the rounds. The choice is remembered on this device only.
let TERR_ON=terrOn();
function setTerr(on,save){
 TERR_ON=on;svg.classList.toggle("noterr",!on);$("terrT").checked=on;$("legTerr").hidden=!on;
 const o=$("region").querySelector('[value="Territories"]');o.hidden=!on;o.disabled=!on;if(!on&&$("region").value==="Territories")$("region").value="all";
 $("regAll").textContent=on?"States + Territories":"All 50 States";
 svg.setAttribute("aria-label","Map of the United States"+(on?" and its territories":"")+". Use the arrow keys to move between places and Enter to choose one.");
 if(save)try{localStorage.setItem(TERR_KEY,on?"1":"0")}catch(e){}
 meter();
}
$("terrT").addEventListener("change",()=>{setTerr($("terrT").checked,true);newRound()});
setTerr(TERR_ON,false);
// "Limit Popups": no message boxes or arrows over the map. The result shows in the panel and the map background flashes green or red.
// Unlock pop-ups wait until the round ends.
let LIMIT_ON=false;try{LIMIT_ON=localStorage.getItem("fsc-limit")==="1"}catch(e){}
let flT;function flash(k){const m=document.querySelector(".mapbox");m.classList.remove("fl-good","fl-bad");m.classList.add("fl-"+k);clearTimeout(flT);flT=setTimeout(()=>m.classList.remove("fl-"+k),750)}
$("limitT").checked=LIMIT_ON;
$("limitT").addEventListener("change",()=>{LIMIT_ON=$("limitT").checked;try{localStorage.setItem("fsc-limit",LIMIT_ON?"1":"0")}catch(e){}});
board();meter();newRound();''', 'init')
    t = rep(t, 'function toast(msg,kind,ms){ms=ms||1900;', 'function toast(msg,kind,ms){if(LIMIT_ON){flash(kind==="no"?"bad":"good");const f=$("fb");if(f){f.className="fb "+(kind==="no"?"no":"ok");f.textContent=msg}return}ms=ms||1900;', 'toast limit')
    t = rep(t, 'function pointAt(name,label,sr){', 'function pointAt(name,label,sr){if(LIMIT_ON){flash("bad");const f=$("fb");if(f){f.className="fb no";f.textContent=sr}return}', 'pointer limit')
    t = rep(t, 'function say(t){tip.textContent=t;', 'function say(t){if(LIMIT_ON){const f=$("fb");if(f){f.className="fb no";f.textContent=t}return}tip.textContent=t;', 'say limit')
    t = rep(t, ' if(pending.length)setTimeout(showUnlock,700);', ' if(pending.length&&!LIMIT_ON)setTimeout(showUnlock,700);', 'unlock limit')
    return t

def patch_library(t):
    t = patch_css_root(t)
    t = rep(t, '.r-West{--rc:var(--we)}', '.r-West{--rc:var(--we)}.r-Territories{--rc:var(--te)}', 'lib css')
    t = rep(t, 'const lockable=FACTS.filter(f=>!f.free).length,free=FACTS.length-lockable;',
      'const showT=terrShown(L),inL=f=>showT||f.reg!=="Territories";\nconst lockable=FACTS.filter(f=>!f.free&&inL(f)).length,free=FACTS.filter(f=>f.free&&inL(f)).length;', 'lib counts')
    t = rep(t, '$("fState").innerHTML+=S.map(s=>', '$("fState").innerHTML+=S.filter(s=>showT||!s.terr).map(s=>', 'lib states')
    t = rep(t, 'const newest=new Set(L.got.slice(-3));', 'if(showT)$("fReg").innerHTML+="<option>Territories</option>";\nconst newest=new Set(L.got.slice(-3));', 'lib region')
    t = rep(t, '  if(st&&s.name!==st||rg&&s.reg!==rg)return;', '  if(s.terr&&!showT||st&&s.name!==st||rg&&s.reg!==rg)return;', 'lib loop')
    return t

def patch_sources(t):
    t = patch_css_root(t)
    return rep(t, '<li id="src-${i+1}">${esc(s.t)} <a href="${s.u}" target="_blank" rel="noopener">${esc(s.u)}</a></li>',
      '<li id="src-${i+1}">${esc(s.t)} <a href="${s.u}" target="_blank" rel="noopener">${esc(s.u)}</a>${s.w?`<br>Wikipedia: ${s.w.map(w=>`<a href="${w[1]}" target="_blank" rel="noopener">${esc(w[0])}</a>`).join(", ")}`:""}</li>', 'sources li')

def run_public():
    files = {}
    for name in ('data.js', 'index.html', 'library.html', 'sources.html'):
        p = os.path.join(PUB, name); t = open(p).read()
        if 'TERR_KEY' in t or 'Include Territories' in t or 'r-Territories' in t: sys.exit(name + ' is already patched')
        files[name] = (p, t)
    d, srcs = patch_data(files['data.js'][1])
    out = {'data.js': d, 'index.html': patch_game(files['index.html'][1], srcs),
           'library.html': patch_library(files['library.html'][1]), 'sources.html': patch_sources(files['sources.html'][1])}
    for name, t in out.items(): open(files[name][0], 'w').write(t)   # nothing is written unless every patch matched
    print('public files patched')

if __name__ == '__main__':
    run_public()
