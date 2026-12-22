# Builds the Fifty States Challenge from template.html + paths.json.
#   artifact version -> tools/fifty-states/out/artifact/  (Google Fonts)
#   website version  -> site/public/resources/fifty-states/ (self-hosted fonts, home link)
import re, os
HERE=os.path.dirname(os.path.abspath(__file__))
T=open(os.path.join(HERE,'template.html')).read()
L=T.split('\n')
s=next(i for i,l in enumerate(L) if l.startswith('const RAW = ['))
e=next(i for i,l in enumerate(L) if l.startswith('const esc='))
data=L[s:e+1]
render=next(i for i,l in enumerate(L) if 'document.getElementById("srcList")' in l)
head_end=next(i for i,l in enumerate(L) if l.startswith('</style>'))
css='\n'.join(L[:head_end])
rest=L[:s]+[l for i,l in enumerate(L) if i>e and i!=render]
t='\n'.join(rest)
t=t.replace('return `<sup><a href="#src-${n}"','return `<sup><a href="sources.html#src-${n}"')
for n in (3,5,6): t=t.replace(f'href="#src-{n}"',f'href="sources.html#src-{n}"')
a=t.index('<section id="sources"'); b=t.index('</section>',a)+len('</section>')
t=t[:a]+'''<section id="srcLink" aria-label="Sources">
  <div class="wrap">
    <h2>Where do these facts come from?</h2>
    <p>Every fact in this game has a numbered footnote. Click any number, or open the full list of sources.</p>
    <a class="btn" href="sources.html">See all sources</a>
  </div>
</section>'''+t[b:]
t=t.replace('#sources{padding-top:34px;padding-bottom:50px}','#srcLink{background:var(--band);color:#fff;padding:40px 0 48px;margin-top:10px;background-image:radial-gradient(circle at 96% 120%,#ff5a4e 0 120px,transparent 121px),radial-gradient(circle at 82% -30%,#ffc93c 0 70px,transparent 71px)}#srcLink h2{font-size:clamp(30px,4vw,42px);color:var(--sun);margin-bottom:10px}#srcLink p{color:#e6f0ff;max-width:60ch;margin:0 0 18px}a.btn{display:inline-block;text-decoration:none}\n#sources{padding:34px 0 50px}')
t=t.replace('<script>\n{\nconst PATHS','<script src="data.js"></script>\n<script>\n{\nconst PATHS')
t=t.replace('__PATHS__',open(os.path.join(HERE,'paths.json')).read())
datajs='// Shared state data and source list for the game and the sources page\n'+'\n'.join(data)+'\n'
scss=re.sub(r'<meta name="claude:search"[^>]*>\n?','',css.replace('<title>Fifty States Challenge</title>','<title>Sources: Fifty States Challenge</title>'))
src=scss+'''
header{padding:26px 0 30px}
.back{display:inline-block;margin-top:14px;color:#fff;font-weight:700;font-size:20px}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div>
      <h1>Fifty States <span>Sources</span></h1>
      <p class="tag">Where every fact in the Fifty States Challenge comes from.</p>
      <a class="back" href="index.html">&larr; Back to the game</a>
    </div>
  </div>
</header>
<section id="sources" class="wrap">
  <h2>How the footnotes work</h2>
  <p>Each fact on a state's card has a small blue number. That number matches a source in the list below. Populations are 2020 Census counts. Elevations are the figures in the USGS table; some peaks have since been re-measured by a few feet.</p>
  <ol id="srcList"></ol>
  <p><a class="btn" href="index.html">Back to the game</a></p>
</section>
<script src="data.js"></script>
<script>
{
document.getElementById("srcList").innerHTML=SRC.map((s,i)=>`<li id="src-${i+1}">${esc(s.t)} <a href="${s.u}" target="_blank" rel="noopener">${esc(s.u)}</a></li>`).join("");
if(location.hash){const el=document.getElementById(location.hash.slice(1));if(el)el.scrollIntoView()}
}
</script>
</body>
</html>
'''

lib=re.sub(r'<meta name="claude:search"[^>]*>\n?','',css.replace('<title>Fifty States Challenge</title>','<title>My Fact Library: Fifty States Challenge</title>'))+'''
header{padding:26px 0 30px}
.back{display:inline-block;margin-top:14px;color:#fff;font-weight:700;font-size:20px}
.libtop{display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;padding:26px 0 8px}
.found{flex:1 1 320px}
.found .big{margin:0}
.found .prog{height:18px;max-width:520px}
.found p{margin:4px 0;color:var(--soft);font-size:18px}
.filters{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:end;background:var(--card);border:3px solid var(--line);border-radius:22px;padding:16px 18px;margin:10px 0 6px}
.filters label{display:flex;flex-direction:column;gap:4px;font-size:17px;font-weight:700}
.filters input{min-height:50px;border-radius:12px;border:2px solid var(--line);background:var(--bg);color:var(--ink);padding:4px 14px;font-size:20px;width:min(340px,80vw)}
.filters input:focus,.filters select:focus{border-color:var(--band)}
#count{color:var(--soft);font-size:18px;margin:10px 2px 0}
.stgroup{margin:26px 0}
.stgroup h2{font-size:34px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
.stgroup h2 small{font-family:"Atkinson Hyperlegible",sans-serif;font-size:17px;color:var(--soft);font-weight:400}
.pill{font-family:"Atkinson Hyperlegible",sans-serif;font-size:16px;font-weight:700;border-radius:99px;padding:2px 12px;color:#14213d}
.r-Northeast{--rc:var(--ne)}.r-Midwest{--rc:var(--mw)}.r-South{--rc:var(--so)}.r-West{--rc:var(--we)}
.cards{list-style:none;padding:0;margin:12px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.fc{background:var(--card);border:3px solid var(--line);border-left:12px solid var(--rc);border-radius:18px;padding:14px 16px 12px;display:flex;flex-direction:column;gap:8px}
.fc p{margin:0}
.fc .tagline{font-size:15px;font-weight:700;color:var(--soft);text-transform:uppercase;letter-spacing:.06em}
.fc.new .tagline{color:var(--band2)}
.fc.lock{background:repeating-linear-gradient(135deg,var(--bg) 0 14px,var(--card) 14px 28px);border-left-color:var(--line);color:var(--soft);justify-content:center;min-height:120px;font-size:18px}
.fc.lock b{display:flex;gap:8px;align-items:center;color:var(--ink)}
.lockico{display:inline-block;width:14px;height:12px;border-radius:3px;background:currentColor;position:relative;margin-top:6px;flex:none}
.lockico::before{content:"";position:absolute;left:2px;top:-7px;width:6px;height:7px;border:2px solid currentColor;border-bottom:0;border-radius:6px 6px 0 0}
.fc:target{outline:4px solid var(--sun);animation:glow 1.6s 2}
@keyframes glow{50%{box-shadow:0 0 0 10px #ffc93c66}}
.empty{background:var(--card);border:3px dashed var(--line);border-radius:22px;padding:24px;margin:20px 0;font-size:21px}
a.btn{display:inline-block;text-decoration:none}
.privacy{color:var(--soft);font-size:17px;max-width:70ch;border-top:3px solid var(--line);margin-top:40px;padding:18px 0 50px}
.privacy .btn.ghost{min-height:44px;font-size:17px;margin-top:6px}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div>
      <h1>My Fact <span>Library</span></h1>
      <p class="tag">Every fact you unlock in the Fifty States Challenge is saved here.</p>
      <a class="back" href="index.html">&larr; Back to the game</a>
    </div>
  </div>
</header>
<main class="wrap" style="display:block">
  <div class="libtop">
    <div class="found">
      <span class="big" id="foundN"></span>
      <div class="prog"><i id="foundBar"></i></div>
      <p id="foundT"></p>
    </div>
    <a class="btn" href="index.html">Play to unlock more</a>
  </div>
  <form class="filters" id="filters" role="search" aria-label="Filter facts" onsubmit="return false">
    <label>Search facts<input id="q" type="search" placeholder="Try volcano, river, or a name" autocomplete="off"></label>
    <label>State<select id="fState"><option value="">All states</option></select></label>
    <label>Region<select id="fReg"><option value="">All regions</option><option>Northeast</option><option>Midwest</option><option>South</option><option>West</option></select></label>
    <label>Show<select id="fShow"><option value="">All facts</option><option value="open">Facts I can read</option><option value="got">Facts I unlocked</option><option value="lock">Still locked</option></select></label>
  </form>
  <p id="count" aria-live="polite"></p>
  <div id="list"></div>
  <div class="privacy">
    <p><b>Your library stays on this device.</b> It is saved in this web browser only. No names or accounts are used, and nothing is sent anywhere. Clearing the browser's data will erase it.</p>
    <button class="btn ghost" id="reset" type="button">Start my library over</button>
  </div>
</main>
<script src="data.js"></script>
<script>
{
const $=id=>document.getElementById(id);
const fn=(k,st)=>{const key=k==="b"?"b:"+st.name:k;const n=NUM[key];return `<sup><a href="sources.html#src-${n}" title="Source ${n}">${n}</a></sup>`};
const L=libLoad();
const lockable=FACTS.filter(f=>!f.free).length,free=FACTS.length-lockable;
$("foundN").textContent=`${L.got.length} of ${lockable} facts unlocked`;
$("foundBar").style.width=(L.got.length/lockable*100)+"%";
$("foundT").textContent=`Plus ${free} free facts that everyone can read. The first facts take 10 right answers to unlock, and later ones take more (up to 50). Right now the next fact takes ${unlockNeed(L)} right answers.`;
$("fState").innerHTML+=S.map(s=>`<option>${esc(s.name)}</option>`).join("");
const newest=new Set(L.got.slice(-3));
function render(){
 const q=$("q").value.trim().toLowerCase(),st=$("fState").value,rg=$("fReg").value,show=$("fShow").value;
 let shown=0,out="";
 S.forEach(s=>{
  if(st&&s.name!==st||rg&&s.reg!==rg)return;
  const nameHit=q&&s.name.toLowerCase().includes(q);
  const items=FACTS.filter(f=>f.st===s.name).filter(f=>{
   const open=isOpen(f,L);
   if(show==="open"&&!open||show==="lock"&&open||show==="got"&&!L.got.includes(f.id))return false;
   if(q&&!nameHit)return open&&f.text.toLowerCase().includes(q);
   return true;
  });
  if(!items.length)return;
  const openN=FACTS.filter(f=>f.st===s.name&&isOpen(f,L)).length,all=FACTS.filter(f=>f.st===s.name).length;
  shown+=items.length;
  out+=`<section class="stgroup r-${s.reg}"><h2>${esc(s.name)} <span class="pill" style="background:var(--rc)">${s.reg}</span><small>${openN} of ${all} facts open</small></h2><ul class="cards">`+
   items.map(f=>isOpen(f,L)
    ?`<li class="fc${newest.has(f.id)?" new":""}" id="${f.id}"><span class="tagline">${f.free?"Free fact":newest.has(f.id)?"Just unlocked":"Unlocked"}${f.cat?` &middot; ${esc(f.cat)}`:""}</span><p>${esc(f.text)}${fn(f.src,s)}</p></li>`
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
def write(d,files):
    os.makedirs(d,exist_ok=True)
    for n,c in files.items(): open(os.path.join(d,n),'w').write(c)
write(os.path.join(HERE,'out','artifact'),{'index.html':t,'data.js':datajs,'sources.html':src,'library.html':lib})
# website variant
V='20261215-1'
def site(h,title):
    h=re.sub(r'<meta name="claude:search"[^>]*>\n?','',h)
    h=h.replace(f'<title>{title}</title>',f'<title>{title} &mdash; Mr. Maling\'s Website</title>')
    h=h.replace('<header>\n  <div class="wrap">\n    <div>\n','<header>\n  <div class="wrap">\n    <div>\n      <a class="home" href="/">&larr; Mr. Maling\'s Website</a>\n',1)
    h=h.replace('</style>','.home{display:inline-block;color:#fff;font-weight:700;font-size:19px;margin-bottom:8px;text-decoration:underline;text-underline-offset:3px}@media (min-width:901px) and (max-height:900px){.home{font-size:17px;margin-bottom:2px}}\n</style>',1)
    h=re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com[^"]*" rel="stylesheet">','<link rel="stylesheet" href="/assets/css/fonts.css?v='+V+'">',h)
    d={'Fifty States Challenge':'Find each U.S. state on the map, spell it right, and unlock sourced facts as you play.','Sources: Fifty States Challenge':'The numbered sources behind every fact in the Fifty States Challenge.','My Fact Library: Fifty States Challenge':'Every fact you have unlocked in the Fifty States Challenge, saved on this device only.'}[title]
    h=h.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n','<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="description" content="'+d+'">\n<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">\n',1)
    assert 'class="home"' in h and 'googleapis' not in h
    return h
write(os.path.join(HERE,'..','..','public','resources','fifty-states'),{'index.html':site(t,'Fifty States Challenge'),'data.js':datajs,'sources.html':site(src,'Sources: Fifty States Challenge'),'library.html':site(lib,'My Fact Library: Fifty States Challenge')})
print('built')
