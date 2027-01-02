#!/usr/bin/env python3
"""Builds index.html and sources.html for the World Countries Challenge into
public/resources/world-countries/ from style.css, game.js and the page shells below."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'resources', 'world-countries')
V = '20270101-4'
HEADER_JS = '''<script>
// The site header stays at the top while the page scrolls. Its height goes in --hdh, so the map and the card can be sized to fit under it.
(function(){var h=document.querySelector('.hd');if(!h)return;
function set(){document.documentElement.style.setProperty('--hdh',(getComputedStyle(h).position==='sticky'?h.offsetHeight:0)+'px')}
set();addEventListener('resize',set);addEventListener('load',set)})();
// The game selects the next button itself, so Return presses it. That button shows an outline only while someone is moving around with Tab.
addEventListener('keydown',function(e){if(e.key==='Tab')document.documentElement.classList.add('tabbing')},true);
addEventListener('pointerdown',function(){document.documentElement.classList.remove('tabbing')},true);
</script>
<script src="/assets/js/game-fit.js?v=20270102-3"></script>
'''
OPT_JS = """<script>
// Phones: the round settings are folded away until Options is pressed.
(function(){var o=document.getElementById('opts'),b=document.getElementById('optBtn');
b.addEventListener('click',function(){b.setAttribute('aria-expanded',o.classList.toggle('show'))})})();
</script>
"""
css = open(os.path.join(HERE, 'style.css')).read()
js = open(os.path.join(HERE, 'game.js')).read().replace('/*GLOBE*/', open(os.path.join(HERE, 'globe.js')).read())
fifty = open(os.path.join(HERE, '..', '..', 'public', 'resources', 'fifty-states', 'index.html')).read()
# Reuse the exact site header, footer band, favicon and head links from the Fifty States page so the two games match.
head_links = re.search(r'<link rel="preload".*?(?=<style>)', fifty, re.S).group(0)
icon = re.search(r'<link rel="icon"[^>]*>', fifty).group(0)
site_header = re.search(r'<a class="skip-link".*?</header>\n(?=<div class="game-top">)', fifty, re.S).group(0)
games_css = re.search(r'<link rel="stylesheet" href="/assets/css/games\.css[^>]*>', fifty).group(0)
src_link = re.search(r'<section id="srcLink"[^>]*>.*?</section>', fifty, re.S).group(0)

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
<meta name="description" content="Find each country on the map or globe, spell it right, and read its sourced facts.">
{icon}
<title>World Countries Challenge | Mr. Maling's Website</title>
{head_links}<style>{css}</style>
{games_css}
</head>
<body class="play">
{site_header}{top('World Countries <span>Challenge</span>', 'Find and spell every country, one continent at a time or the whole world at once.')}    <div class="board" aria-live="polite">
      <div class="stat"><b id="sScore">0</b><small>Score</small></div>
<div class="stat"><b id="sRounds">0</b><small>Rounds</small></div>
      <button type="button" class="stat pbbtn" id="pbBox"><span class="pbstack" aria-hidden="true"><span class="pbi on" data-m="find"><b>0</b><small>Best: Find It</small></span><span class="pbi" data-m="spell"><b>0</b><small>Best: Spell It</small></span><span class="pbi" data-m="choose"><b>0</b><small>Best: Choose + Spell</small></span><span class="pbi" data-m="clue"><b>0</b><small>Best: Clue Hunt</small></span></span><span class="visually-hidden" id="pbSR"></span></button>
    </div>
  </div>
  <div class="wrap">
    <nav class="modes" aria-label="Game modes">
      <button data-mode="find" aria-pressed="true" data-t="Find It">Find It</button>
      <button data-mode="spell" aria-pressed="false" data-t="Spell It">Spell It</button>
      <button data-mode="choose" aria-pressed="false" data-t="Choose + Spell">Choose + Spell</button>
      <button data-mode="clue" aria-pressed="false" data-t="Clue Hunt">Clue Hunt</button>
      <button data-mode="explore" aria-pressed="false" data-t="Explore">Explore</button>
    </nav>
  </div>
</div>

<div class="wrap opts" id="opts" role="region" aria-label="Game options">
  <label>Continent
    <select id="continent">
      <option selected>World</option><option>Africa</option><option>Asia</option><option>Europe</option><option>North America</option><option>Oceania</option><option>South America</option>
    </select>
  </label>
  <label>Round
    <select id="roundSize" aria-label="Round size: how many places"></select>
  </label>
  <button class="btn alt" id="newRound">New Round</button>
  <button class="btn optbtn" id="optBtn" type="button" aria-expanded="false" aria-controls="opts">Options</button>
  <a class="setlink" href="settings.html"><span aria-hidden="true">&#9881;</span> Settings</a>
  <div class="libbar">
    <div class="meter" id="meter" aria-live="polite"><span class="ring" id="ring"></span><span id="meterT"></span></div>
    <a class="libbtn" href="library.html"><span><span class="lg">My Fact </span>Library</span> <b id="libN">0</b></a>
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
    </div>
  </div>
  <div class="side">
    <aside class="panel" id="panel" aria-live="polite"></aside>
    <figure class="zoombox" id="zoom" hidden><svg id="zsvg" viewBox="0 0 10 10" role="img" aria-label="A close-up of the country's shape"></svg></figure>
  </div>
</main>
<div class="legend-bar" role="region" aria-label="Map key"><div class="wrap"><div class="legend" id="legend"></div></div></div>

{src_link}

<script src="data.js?v={V}"></script>
<script>
{js}</script>
{HEADER_JS}{OPT_JS}</body>
</html>
'''
open(os.path.join(OUT, 'index.html'), 'w').write(index)

sources = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="The sources behind every fact in the World Countries Challenge.">
{icon}
<title>Sources: World Countries Challenge | Mr. Maling's Website</title>
{head_links}<style>{css}
header .back{{display:inline-block;margin-top:14px;color:#fff;font-weight:700;font-size:20px}}
#sources{{padding:34px 22px 50px;max-width:1000px;margin-inline:auto}}#sources ol{{padding-left:1.4em;columns:1;display:block}}#sources h2{{margin-top:30px}}#sources li{{margin:0 0 14px;line-height:1.45}}
</style>
{games_css}
</head>
<body class="read">
{site_header}{top('World Countries <span>Sources</span>', 'Where every fact in the World Countries Challenge comes from.', '      <a class="back" href="index.html">&larr; Back to the Game</a>\n')}  </div>
</div>
<main id="main" tabindex="-1"><section id="sources" class="wrap">
  <h2>How the Facts Were Collected</h2>
  <p>The numbers and names on a country card come from the sources below. Populations are the most recent estimates the CIA World Factbook gives for each country (Palestine uses the United Nations 2025 estimate, which agrees with the Palestinian Central Bureau of Statistics), and the year is shown next to each number. GDP per capita (PPP) is shown in current international dollars, and a figure appears only when two of three sources agree: the World Bank, the IMF, and the CIA World Factbook. Where a source has no entry for a country, the card says &ldquo;Not listed&rdquo;.</p>
  <p>The game covers the 193 member states of the United Nations, the two observer states (Vatican City and Palestine), and 33 dependent territories, each shown under its own name. It does not take a position on any border or dispute. On a country card, Government and Independence show a short version, and a numbered footnote gives more detail.</p>
  <div id="srcList"></div>
  <p><a class="btn" href="index.html">Back to the Game</a></p>
</section></main>
<script src="data.js?v={V}"></script>
<script>
const groups=[...new Set(SRC.map(s=>s.g))];
document.getElementById("srcList").innerHTML=groups.map(g=>`<h2>${{esc(g.replace(/(^|[ (])(?!and |of |the |in |to |a )([a-z])/g,(_,a,b)=>a+b.toUpperCase()))}}</h2><ol>${{SRC.filter(s=>s.g===g).map(s=>`<li>${{esc(s.t)}}${{s.l?": "+s.l.map(x=>x.u?`<a href="${{x.u}}" target="_blank" rel="noopener">${{esc(x.n)}}</a>`:esc(x.n)).join("; "):""}}${{s.u?` <a href="${{s.u}}" target="_blank" rel="noopener">${{esc(s.u)}}</a>`:""}}</li>`).join("")}}</ol>`).join("");
</script>
</body>
</html>
'''
open(os.path.join(OUT, 'sources.html'), 'w').write(sources)

settings = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Game settings for the World Countries Challenge: territories, pop-ups, and terrain.">
{icon}
<title>Settings: World Countries Challenge | Mr. Maling's Website</title>
{head_links}<style>{css}
header .back{{display:inline-block;margin-top:14px;color:#fff;font-weight:700;font-size:20px}}
#settings{{padding:30px 22px 50px;max-width:760px;margin-inline:auto}}
#settings h2{{margin:0 0 6px}}#settings p.lead{{margin:0 0 18px;color:var(--soft)}}
.set-row{{display:flex;align-items:flex-start;gap:18px;padding:18px 0;border-top:2px dashed var(--line);font-size:20px;line-height:1.35}}
.set-row .trk{{margin-top:4px}}.set-row b{{display:block;font-size:22px}}.set-row small{{display:block;font-size:17px;font-weight:400;color:var(--soft);margin-top:2px}}
.set-row[hidden]{{display:none}}
.set-done{{margin-top:22px}}
</style>
{games_css}
</head>
<body class="read">
{site_header}{top('World Countries <span>Settings</span>', 'Choose how the game looks and behaves.')}  </div>
</div>
<main id="main" tabindex="-1"><section id="settings" class="wrap">
  <h2>Settings</h2>
  <p class="lead">These are saved on this device only. They take effect the next time the game opens.</p>
  <label class="tgl set-row"><input type="checkbox" role="switch" data-key="wcc-terr" data-on="1"><span class="trk" aria-hidden="true"></span><span><b>Include Territories</b><small>Adds the 33 dependent territories, like Puerto Rico and Guam, to the map and to your rounds.</small></span></label>
  <label class="tgl set-row"><input type="checkbox" role="switch" data-key="wcc-limit" data-on="1"><span class="trk" aria-hidden="true"></span><span><b>Limit Pop-Ups</b><small>No message boxes or arrows over the map. The map flashes green or red instead, and unlock pop-ups wait until the round ends.</small></span></label>
  <label class="tgl set-row" id="terrainRow"><input type="checkbox" role="switch" data-key="wcc-terrain" data-on="1" data-default="1"><span class="trk" aria-hidden="true"></span><span><b>Show Terrain</b><small>Shows mountains and ocean depth on the globe and in the country close-ups.</small></span></label>
  <a class="btn set-done" href="index.html">Back to the Game</a>
</section></main>
<script>
(function(){{
 var gl=document.createElement("canvas").getContext("webgl2");
 if(!gl)document.getElementById("terrainRow").hidden=true;   // terrain only shows where the browser supports it
 document.querySelectorAll("input[data-key]").forEach(function(i){{
  var v=null;try{{v=localStorage.getItem(i.dataset.key)}}catch(e){{}}
  i.checked=v===null?i.dataset.default==="1":v==="1";
  i.addEventListener("change",function(){{try{{localStorage.setItem(i.dataset.key,i.checked?"1":"0")}}catch(e){{}}}});
 }});
}})();
</script>
</body>
</html>
'''
open(os.path.join(OUT, 'settings.html'), 'w').write(settings)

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
    </div>
    <a class="btn" href="index.html">Play to Unlock More</a>
  </div>
  <form class="libbar2" role="search" aria-label="Fact library" onsubmit="return false">
    <button class="btn ghost" id="mode" type="button">Stack All My Facts</button>
    <label><span class="visually-hidden">Continent</span><select id="fReg"></select></label>
    <label class="sq"><span class="visually-hidden">Search facts</span><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="#1C1B1A" d="M15.4 9.8Q15.1 11.9 14.6 12.8Q14 13.6 13.3 14.2Q12.5 14.8 11.6 15Q10.6 15.2 9.7 15.1Q8.8 15 7.9 14.6Q7 14.3 6.4 13.6Q5.7 12.9 5.4 12Q5.1 11.2 5 10.3Q5 9.4 5.2 8.5Q5.5 7.6 6.1 6.9Q6.7 6.2 7.5 5.8Q8.2 5.3 9.1 5.1Q10 4.9 10.9 5.1Q11.8 5.3 12.6 5.8Q13.3 6.3 13.9 7Q14.4 7.7 14.7 8.6Q15 9.4 14.9 10.5L14.8 11.5A1.3 1.3 0 0 0 18 11.8L18 11.8Q18.2 9.1 17.7 7.7Q17.3 6.2 16.4 5.1Q15.5 3.9 14.2 3.1Q13 2.4 11.5 2.1Q10.1 1.9 8.6 2.1Q7.1 2.3 5.9 3.1Q4.6 3.8 3.7 5Q2.8 6.2 2.4 7.6Q1.9 9 2 10.4Q2.1 11.9 2.7 13.2Q3.4 14.5 4.4 15.5Q5.4 16.6 6.8 17.2Q8.1 17.8 9.5 17.9Q10.9 17.9 12.3 17.4Q13.6 16.9 14.7 16.1Q15.8 15.2 16.5 14Q17.2 12.8 17.5 11.5L17.8 10.2A1.3 1.3 0 0 0 15.4 9.8Z"/><path fill="#1C1B1A" d="M14 16.1Q16.1 18.3 17.2 19.4Q18.2 20.5 19.3 21.5L20.4 22.6A1.6 1.6 0 0 0 22.6 20.3L22.6 20.3Q20.4 18.2 19.3 17.1Q18.2 16.1 17.1 15.1L16 14A1.6 1.6 0 0 0 14 16.1Z"/></svg><input id="fq" type="search" placeholder="Search" autocomplete="off"></label>
    <span id="count" role="status"></span>
  </form>
  <div id="list"></div><p class="visually-hidden" id="say" aria-live="polite"></p>
  <div class="privacy">
    <p><b>Your library stays on this device.</b> This web browser saves it. You don't need a name or an account, and nothing is sent anywhere. Clearing the browser's data will erase it. <a href="sources.html">See All Sources</a></p>
    <button class="btn ghost" id="reset" type="button">Start My Library Over</button>
  </div>
</main>
<script src="data.js?v=''' + V + '''"></script>
<script>
// How this game's facts sort into piles. The library itself is /assets/js/fact-library.js.
const LIB_CFG={key:f=>f.cc,places:L=>C.filter(c=>FACTS.some(f=>f.cc===c.code)).sort((a,b)=>a.name.localeCompare(b.name)).map(c=>({key:c.code,name:c.name,reg:c.cont})),
 allRegs:"All Continents",everyone:"All Countries",split:"Split by Country"};
</script>
<script src="/assets/js/fact-library.js?v=20261231-2"></script>
</body>
</html>
'''
open(os.path.join(OUT, 'library.html'), 'w').write(library)
print('library written')

# Every page also loads the shared script that keeps one word from sitting alone on the last line of body text.
for _n in ('index.html', 'sources.html', 'settings.html', 'library.html'):
    _p = os.path.join(OUT, _n); _s = open(_p).read()
    if 'no-orphans.js' not in _s:
        _i = _s.rindex('</body>'); open(_p, 'w').write(_s[:_i] + '<script src="/assets/js/header.js" defer></script>\n<script src="/assets/js/no-orphans.js" defer></script>\n' + _s[_i:])
