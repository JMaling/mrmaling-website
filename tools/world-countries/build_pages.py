#!/usr/bin/env python3
"""Builds index.html and sources.html for the World Countries Challenge into
public/resources/world-countries/ from style.css, game.js and the page shells below."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'resources', 'world-countries')
V = '20261218-1'
css = open(os.path.join(HERE, 'style.css')).read()
js = open(os.path.join(HERE, 'game.js')).read().replace('/*GLOBE*/', open(os.path.join(HERE, 'globe.js')).read())
fifty = open(os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states', 'index.html')).read()
# Reuse the exact site header, footer band and head links from the Fifty States page so the two games match.
head_links = re.search(r'<link rel="preload".*?(?=<style>)', fifty, re.S).group(0)
site_header = re.search(r'<a class="skip-link".*?</div>\n(?=<div class="game-top">)', fifty, re.S).group(0)
src_link = re.search(r'<section id="srcLink">.*?</section>', fifty, re.S).group(0)

def top(h1, tag, extra=''):
    return f'''<div class="game-top">
  <div class="wrap">
    <div>
      <h1>{h1}</h1>
      <p class="tag">{tag}</p>{extra}
    </div>
'''

index = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>World Countries Challenge &mdash; Mr. Maling's Website</title>
{head_links}<style>{css}</style>
</head>
<body>
{site_header}{top('World Countries <span>Challenge</span>', 'Find them, spell them, and learn about every country, one continent at a time or the whole world at once.')}    <div class="board" aria-live="polite">
      <div class="stat"><b id="sScore">0</b><small>Score</small></div>
<div class="stat"><b id="sRounds">0</b><small>Rounds</small></div>
      <button type="button" class="stat pbbtn" id="pbBox"><span class="pbstack" aria-hidden="true"><span class="pbi on" data-m="find"><b>0</b><small>Best: Find It</small></span><span class="pbi" data-m="spell"><b>0</b><small>Best: Spell It</small></span><span class="pbi" data-m="clue"><b>0</b><small>Best: Clue Hunt</small></span></span><span class="visually-hidden" id="pbSR"></span></button>
    </div>
  </div>
  <div class="wrap">
    <nav class="modes" aria-label="Game modes">
      <button data-mode="find" aria-pressed="true">Find It</button>
      <button data-mode="spell" aria-pressed="false">Spell It</button>
      <button data-mode="clue" aria-pressed="false">Clue Hunt</button>
      <button data-mode="explore" aria-pressed="false">Explore</button>
    </nav>
  </div>
</header>

<div class="wrap opts" id="opts">
  <label>Continent
    <select id="continent">
      <option selected>World</option><option>Africa</option><option>Asia</option><option>Europe</option><option>North America</option><option>Oceania</option><option>South America</option>
    </select>
  </label>
  <button class="btn alt" id="newRound">New Round</button>
  <label class="tgl"><input type="checkbox" id="terrT" role="switch"><span class="trk" aria-hidden="true"></span><span>Include<br>Territories</span></label>
  <label class="tgl"><input type="checkbox" id="limitT" role="switch"><span class="trk" aria-hidden="true"></span><span>Limit<br>Popups</span></label>
  <label class="tgl"><input type="checkbox" id="terrainT" role="switch" checked><span class="trk" aria-hidden="true"></span><span>Show<br>Terrain</span></label>
  <div class="libbar">
    <div class="meter" id="meter" aria-live="polite"><span class="ring" id="ring"></span><span id="meterT"></span></div>
    <a class="libbtn" href="library.html">My Fact Library <b id="libN">0</b></a>
  </div>
</div>

<main class="wrap" id="main" tabindex="-1">
  <div>
    <div class="mapbox">
      <div class="tip" id="tip" role="status"></div>
      <div class="toast" id="toast" role="status" aria-live="polite"></div>
      <div class="pointer" id="pointer" role="status" aria-live="polite"></div>
      <svg id="map" viewBox="0 0 1000 700" role="group" aria-label="Map of the continent. Use the arrow keys to move between countries and Enter to choose one."></svg>
      <div class="zctl" role="group" aria-label="Map zoom"><button type="button" id="zin" aria-label="Zoom in" title="Zoom in (plus key)">+</button><button type="button" id="zout" aria-label="Zoom out" title="Zoom out (minus key)" disabled>&minus;</button><button type="button" id="zreset" aria-label="Show the whole map" title="Show the whole map (0 key)" disabled>&#x21F1;</button></div>
      <div id="gkb" tabindex="0" role="application" aria-label="Globe. Arrow keys turn the globe, plus and minus zoom, and Enter chooses the place under the center mark." hidden></div><span class="visually-hidden" id="gSR" aria-live="polite"></span>
      <div class="zhint" aria-hidden="true">Drag to move &middot; scroll to zoom</div>
    </div>
    <div class="legend" id="legend"></div>
  </div>
  <div class="side">
    <aside class="panel" id="panel" aria-live="polite"></aside>
    <figure class="zoombox" id="zoom" hidden><svg id="zsvg" viewBox="0 0 10 10" role="img" aria-label="A close-up of the country's shape"></svg></figure>
  </div>
</main>

{src_link}

<script src="data.js?v={V}"></script>
<script>
{js}</script>
</body>
</html>
'''
open(os.path.join(OUT, 'index.html'), 'w').write(index)

sources = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sources: World Countries Challenge &mdash; Mr. Maling's Website</title>
{head_links}<style>{css}
header .back{{display:inline-block;margin-top:14px;color:#fff;font-weight:700;font-size:20px}}
#sources{{padding:34px 22px 50px;max-width:1000px;margin-inline:auto}}#sources ol{{padding-left:1.4em;columns:1;display:block}}#sources h2{{margin-top:30px}}#sources li{{margin:0 0 14px;line-height:1.45}}
</style>
</head>
<body>
{site_header}{top('World Countries <span>Sources</span>', 'Where every fact in the World Countries Challenge comes from.', '      <a class="back" href="index.html">&larr; Back to the game</a>\n')}  </div>
</header>
<main id="main" tabindex="-1"><section id="sources" class="wrap">
  <h2>How the facts were collected</h2>
  <p>The numbers and names on a country card come from the sources below. Populations are the most recent estimates the CIA World Factbook gives for each country, and the year is shown next to each number. Areas are converted from square kilometers to square miles. Where a source has no entry for a country, the card says &ldquo;Not listed&rdquo;.</p>
  <p>The game covers the 193 member states of the United Nations, the two observer states (Vatican City and Palestine), and 33 dependent territories, each shown under its own name. It does not take a position on any border or dispute. On a country card, Government and Independence show a short version, and a numbered footnote gives more detail.</p>
  <div id="srcList"></div>
  <p><a class="btn" href="index.html">Back to the game</a></p>
</section></main>
<script src="data.js?v={V}"></script>
<script>
const groups=[...new Set(SRC.map(s=>s.g))];
document.getElementById("srcList").innerHTML=groups.map(g=>`<h2>${{esc(g)}}</h2><ol>${{SRC.filter(s=>s.g===g).map(s=>`<li>${{esc(s.t)}}${{s.l?": "+s.l.map(x=>`<a href="${{x.u}}" target="_blank" rel="noopener">${{esc(x.n)}}</a>`).join("; "):""}}${{s.u?` <a href="${{s.u}}" target="_blank" rel="noopener">${{esc(s.u)}}</a>`:""}}</li>`).join("")}}</ol>`).join("");
</script>
</body>
</html>
'''
open(os.path.join(OUT, 'sources.html'), 'w').write(sources)
print('pages written')

# ---- library.html: every fact a student has unlocked (built from the Fifty States library page's look) ----
lib_src = open(os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states', 'library.html')).read()
head_part = lib_src[:lib_src.index('<main class="wrap"')]
head_part = (head_part.replace('Fifty States', 'World Countries').replace('data.js?v=20261216-9', 'data.js?v=' + V))
head_part = re.sub(r'Every fact you unlock in the World Countries Challenge is saved here\.', 'Every fact you unlock in the World Countries Challenge is saved here.', head_part)
library = head_part + '''<main class="wrap" id="main" tabindex="-1" style="display:block">
  <div class="libtop">
    <div class="found">
      <span class="big" id="foundN"></span>
      <div class="prog"><i id="foundBar"></i></div>
      <p id="foundT"></p>
    </div>
    <a class="btn" href="index.html">Play to unlock more</a>
  </div>
  <form class="filters" id="filters" role="search" onsubmit="return false">
    <label>Search facts<input id="q" type="search" placeholder="Try volcano, river, or a name" autocomplete="off"></label>
    <label>Country<select id="fState"><option value="">All countries</option></select></label>
    <label>Continent<select id="fReg"><option value="">All continents</option></select></label>
    <label>Show<select id="fShow"><option value="">All facts</option><option value="open">Facts I can read</option><option value="got">Facts I unlocked</option><option value="lock">Still locked</option></select></label>
  </form>
  <p id="count" aria-live="polite"></p>
  <div id="list"></div>
  <div class="privacy">
    <p><b>Your library stays on this device.</b> It is saved in this web browser only. No names or accounts are used, and nothing is sent anywhere. Clearing the browser's data will erase it.</p>
    <button class="btn ghost" id="reset" type="button">Start my library over</button>
  </div>
</main>
<script src="data.js?v=''' + V + '''"></script>
<script>
{
const $=id=>document.getElementById(id);
const L=libLoad();
const lockable=FACTS.filter(f=>!f.free).length,free=FACTS.length-lockable;
const places=C.filter(c=>FACTS.some(f=>f.cc===c.code)).sort((a,b)=>a.name.localeCompare(b.name));
const conts=[...new Set(places.map(c=>c.cont))].sort();
$("foundN").textContent=`${L.got.length} of ${lockable} facts unlocked`;
$("foundBar").style.width=(L.got.length/lockable*100)+"%";
$("foundT").textContent=`Plus ${free} free facts that everyone can read. Early facts take only a few right answers to unlock, and later ones take more (up to 50). Right now the next fact takes ${unlockNeed(L)} right answers. Facts are ready for ${conts.join(", ")} so far, with more continents coming.`;
$("fState").innerHTML+=places.map(s=>`<option value="${s.code}">${esc(s.name)}</option>`).join("");
$("fReg").innerHTML+=conts.map(s=>`<option>${esc(s)}</option>`).join("");
const newest=new Set(L.got.slice(-3));
function render(){
 const q=$("q").value.trim().toLowerCase(),st=$("fState").value,rg=$("fReg").value,show=$("fShow").value;
 let shown=0,out="";
 places.forEach(s=>{
  if(st&&s.code!==st||rg&&s.cont!==rg)return;
  const nameHit=q&&s.name.toLowerCase().includes(q);
  const items=FACTS.filter(f=>f.cc===s.code).filter(f=>{
   const open=isOpen(f,L);
   if(show==="open"&&!open||show==="lock"&&open||show==="got"&&!L.got.includes(f.id))return false;
   if(q&&!nameHit)return open&&f.text.toLowerCase().includes(q);
   return true;
  });
  if(!items.length)return;
  const openN=FACTS.filter(f=>f.cc===s.code&&isOpen(f,L)).length,all=FACTS.filter(f=>f.cc===s.code).length;
  shown+=items.length;
  out+=`<section class="stgroup" style="--rc:var(--band)"><h2>${esc(s.name)} <span class="pill" style="background:var(--rc);color:#fff">${esc(s.cont)}</span><small>${openN} of ${all} facts open</small></h2><ul class="cards">`+
   items.map(f=>isOpen(f,L)
    ?`<li class="fc${newest.has(f.id)?" new":""}" id="${f.id}"><span class="tagline">${f.free?"Free fact":newest.has(f.id)?"Just unlocked":"Unlocked"}${f.cat?` &middot; ${esc(f.cat)}`:""}</span><p>${esc(f.text)}</p></li>`
    :`<li class="fc lock"><b><span class="lockico" aria-hidden="true"></span>Locked fact</b>Keep playing to unlock this ${esc(s.name)} fact.</li>`).join("")+`</ul></section>`;
 });
 $("list").innerHTML=out||`<div class="empty">No facts match. Try a different word, or clear the filters.</div>`;
 $("count").textContent=`Showing ${shown} ${shown===1?"fact":"facts"}.`;
}
["q","fState","fReg","fShow"].forEach(id=>$(id).addEventListener("input",render));
$("reset").addEventListener("click",()=>{if(confirm("Erase every fact you have unlocked on this device? This can't be undone.")){try{localStorage.removeItem(LIB_KEY)}catch(e){}location.reload()}});
render();
if(location.hash){const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el){el.scrollIntoView({block:"center"})}}
}
</script>
</body>
</html>
'''
open(os.path.join(OUT, 'library.html'), 'w').write(library)
print('library written')
