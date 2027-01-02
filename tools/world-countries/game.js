{
// ---------- Map ----------
const NS="http://www.w3.org/2000/svg";
const svg=document.getElementById("map");
const $=id=>document.getElementById(id);
const fmt=n=>n.toLocaleString("en-US");
const byName={};C.forEach(c=>byName[c.name]=c);
const CONTS=["World","Africa","Asia","Europe","North America","Oceania","South America"];
const slug=c=>c.toLowerCase().replace(/ /g,"-");
const SUBCLS=["s0","s1","s2","s3","s4","s5"];
const DOT_AREA=130,LABEL_AREA=650;   // map-pixel areas: smaller gets a dot / no check mark inside

const LISTCODE={};C.forEach(c=>LISTCODE[c.name]=c.code);
let terrOn=false;try{terrOn=localStorage.getItem("wcc-terr")==="1"}catch(e){}   // set on the Settings page
const isTerr=s=>!!s.terr&&!s.kind;   // Hawaii is a state, so it stays when territories are off
let cont="",M=null,LIST=[],EL={},PATH={},POLE=lazyPole(),DOTC={},AREA={},SUBIDX={},labG=null,landG=null,dotG=null,ready=false;
const hit=svg.createSVGPoint();
function inC(n,x,y){const d=DOTC[n];if(d){const dx=x-d[0],dy=y-d[1];return dx*dx+dy*dy<=d[2]*d[2]}hit.x=x;hit.y=y;return PATH[n].isPointInFill(hit)}

function loadMap(c){return new Promise((ok,bad)=>{
 if(window.MAPS&&MAPS[c])return ok(MAPS[c]);
 const s=document.createElement("script");s.src="maps/"+slug(c)+".js?v=20270101-1";s.onload=()=>ok(MAPS[c]);s.onerror=bad;document.head.appendChild(s)})}

function buildMap(c){
 cont=c;M=MAPS[c];
 const inView=x=>c==="World"||x.cont===c,grp=x=>c==="World"?x.cont:x.sub;
 LIST=C.filter(x=>inView(x)&&(terrOn||!isTerr(x))).sort((a,b)=>a.name.localeCompare(b.name));
 const subs=[...new Set(LIST.map(grp))];SUBIDX={};subs.forEach((s,i)=>SUBIDX[s]=i);
 if($("zoom"))$("zoom").hidden=true;svg.innerHTML="";EL={};PATH={};POLE=lazyPole();DOTC={};AREA={};
 fitBase();
 svg.setAttribute("aria-label",`Map of ${c==="World"?"the world":c}. Use the arrow keys to move between countries and Enter to choose one. Plus and minus zoom the map.`);
 const defs=document.createElementNS(NS,"defs");
 defs.innerHTML='<pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#e11d48"/><rect width="4" height="10" fill="#ffffffcc"/></pattern><pattern id="hatchLast" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#ffc93c"/><rect width="4" height="10" fill="#1B2440"/></pattern>';
 svg.appendChild(defs);
 const ctx=document.createElementNS(NS,"path");ctx.setAttribute("class","ctx");ctx.setAttribute("d",M.context);svg.appendChild(ctx);
 // Biggest first, so small countries are drawn on top of their neighbors.
 // Territories that are switched off are drawn as plain gray land.
 C.filter(x=>inView(x)&&!terrOn&&isTerr(x)&&M.countries[x.code]).forEach(x=>{const q=document.createElementNS(NS,"path");q.setAttribute("class","ctx");q.setAttribute("d",M.countries[x.code].d);svg.appendChild(q)});
 const I=null;
 landG=document.createElementNS(NS,"g");dotG=document.createElementNS(NS,"g");svg.appendChild(landG);svg.appendChild(dotG);
 const order=LIST.slice().sort((a,b)=>M.countries[b.code].area-M.countries[a.code].area);
 order.forEach(x=>{
  const m=M.countries[x.code],g=document.createElementNS(NS,"g");
  g.setAttribute("class","cn "+SUBCLS[SUBIDX[grp(x)]%SUBCLS.length]);g.dataset.name=x.name;g.setAttribute("role","button");g.setAttribute("aria-label",x.name);g.setAttribute("tabindex","-1");
  const p=document.createElementNS(NS,"path");p.setAttribute("d",m.d);g.appendChild(p);PATH[x.name]=p;AREA[x.name]=m.area;
  if(m.area<DOT_AREA){
   // Tiny places keep their real shape (drawn a little bolder); a larger invisible circle makes them easy to hit, and they grow on hover.
   g.classList.add("tiny");const r=10;DOTC[x.name]=[m.c[0],m.c[1],r];
   const h=document.createElementNS(NS,"circle");h.setAttribute("class","hit");h.setAttribute("cx",m.c[0]);h.setAttribute("cy",m.c[1]);h.setAttribute("r",r);g.appendChild(h);
  }
  (m.area<DOT_AREA?dotG:landG).appendChild(g);EL[x.name]=g;
  g.addEventListener("mouseenter",()=>{raise(x.name);peek(x.name)});
  g.addEventListener("mouseleave",()=>peek(null));
  g.addEventListener("focus",()=>peek(x.name));g.addEventListener("blur",()=>peek(null));
 });
 labG=document.createElementNS(NS,"g");svg.appendChild(labG);
 EL[LIST[0].name].setAttribute("tabindex","0");
 // legend
 const lg=subs.length>1?subs.map((s,i)=>`<span><i class="${SUBCLS[i%SUBCLS.length]}"></i>${esc(s)}</span>`).join(""):"";
 $("legend").innerHTML=lg+`<span><i class="lastkey"></i>Last One Missed</span>`;
 if(GL.on)gRebuild();
}
// Pole of inaccessibility: the spot inside a country farthest from its border and from the edge of the view,
// used for the check mark and for aiming the arrow.
// Label spots are found the first time a country needs one (a label, a hint, an arrow), not for all ~250 at load.
function lazyPole(){return new Proxy({},{get(t,n){if(typeof n!=="string"||!PATH[n])return t[n];return t[n]||(t[n]=DOTC[n]?[DOTC[n][0],DOTC[n][1]]:pole(n))}})}
function pole(n){
 const el=PATH[n],b=el.getBBox(),len=el.getTotalLength(),N=Math.min(360,Math.max(90,Math.round(len/3))),bp=[];
 for(let i=0;i<N;i++){const q=el.getPointAtLength(len*i/N);bp.push(q.x,q.y)}
 const R=M.countries[LISTCODE[n]].v||[0,0,M.w,M.h];
 for(let t=R[0];t<=R[0]+R[2];t+=15){bp.push(t,R[1],t,R[1]+R[3])}for(let t=R[1];t<=R[1]+R[3];t+=15){bp.push(R[0],t,R[0]+R[2],t)}
 const x0=Math.max(b.x,R[0]),y0=Math.max(b.y,R[1]),x1=Math.min(b.x+b.width,R[0]+R[2]),y1=Math.min(b.y+b.height,R[1]+R[3]);
 let best=[(x0+x1)/2,(y0+y1)/2],bd=-1;
 const scan=(ax,ay,bx,by,st)=>{for(let x=ax;x<=bx;x+=st)for(let y=ay;y<=by;y+=st){if(!inC(n,x,y))continue;let d=1e18;for(let k=0;k<bp.length;k+=2){const dx=bp[k]-x,dy=bp[k+1]-y,e=dx*dx+dy*dy;if(e<d)d=e}if(d>bd){bd=d;best=[x,y]}}};
 const st=Math.max(x1-x0,y1-y0)/30||1;scan(x0,y0,x1,y1,st);
 const c=best;scan(c[0]-st,c[1]-st,c[0]+st,c[1]+st,st/6);return best;
}
// Close-up of a small place's shape, beside the question: shown while pointing at it, and held for the country being asked about.
let peeked=null;
function held(){
 if(mode==="explore")return LIST.find(s=>EL[s.name]&&EL[s.name].classList.contains("sel"));
 if(spelling()&&cur&&!answered)return cur;
 return null}
function peek(n){peeked=n;showZoom()}
// The close-up shapes load after the map, so the map appears sooner. If they can't load, the close-up uses the map's own shape.
let closeups="";
function loadCloseups(){if(closeups)return;closeups="loading";const s=document.createElement("script"),end=()=>{closeups="done";showZoom()};s.src="maps/closeups.js?v=20270101-1";s.onload=s.onerror=end;document.head.appendChild(s)}
function showZoom(){
 const z=$("zoom");if(!z)return;
 const asking=mode!=="explore"&&cur&&!answered&&!done;   // close-ups only while a question is being answered, never on a fact card
 const nm=asking?(mode!=="choose"&&peeked||(held()||{}).name):null;
 if(!nm||!PATH[nm]||closeups!=="done"){z.hidden=true;return}
 z.hidden=false;   // it has to be visible to measure the shape
 const g=EL[nm],zs=$("zsvg");
 zs.innerHTML=`<g class="${g.getAttribute("class").replace(/\btiny\b/,"")}"><path d="${(window.CLOSEUPS||{})[LISTCODE[nm]]||PATH[nm].getAttribute("d")}"/></g>`;
 const b=zs.querySelector("path").getBBox(),w=Math.max(b.width,0.5),h=Math.max(b.height,0.5),box=3.1;   // box: width:height of the preview
 if(GL.terr){const im=document.createElementNS(NS,"image");im.setAttribute("href","zr/"+LISTCODE[nm]+".webp?v=20261219-1");im.setAttribute("x",b.x);im.setAttribute("y",b.y);im.setAttribute("width",b.width);im.setAttribute("height",b.height);im.setAttribute("preserveAspectRatio","none");im.setAttribute("class","zterr");im.addEventListener("error",()=>im.remove());zs.appendChild(im)}   // shaded relief, lined up with the outline (built by build_zoom_relief.py)
 const vw=Math.max(w*1.35,h*1.35*box),vh=vw/box,cx=b.x+b.width/2,cy=b.y+b.height/2;
 zs.setAttribute("viewBox",`${cx-vw/2} ${cy-vh/2} ${vw} ${vh}`);
 const BG=["#1B2440","#3b1d5a","#0b4a4f","#2f3b12"];let hsh=0;for(const ch of nm)hsh=(hsh*31+ch.charCodeAt(0))>>>0;
 z.style.background=BG[hsh%BG.length];
 z.hidden=false}
function raise(n){const e=EL[n];if(e&&e!==e.parentNode.lastChild)e.parentNode.appendChild(e)}
function cls(n,c,on){GL.dirty=true;if(!EL[n])return;EL[n].classList.toggle(c,on);if(on&&(c==="target"||c==="sel"||c==="wrong"||c==="last"))raise(n)}
function resetMap(){peeked=null;LIST.forEach(s=>["got","miss","last","wrong","target","sel","dim"].forEach(c=>cls(s.name,c,false)));labG.innerHTML="";GL.marks={};GL.dirty=true}
// Check/cross mark, only where the country is large enough to hold it (the others show it by color).
function label(n,m){GL.marks[n]=m;GL.dirty=true;if(DOTC[n]||AREA[n]<LABEL_AREA)return;const t=document.createElementNS(NS,"text");t.setAttribute("class","lab");t.setAttribute("x",POLE[n][0]);t.setAttribute("y",POLE[n][1]);t.textContent=m;labG.appendChild(t)}
const tip=$("tip");let tipT;
function say(t){if(LIMIT_ON){const f=$("fb");if(f){f.className="fb no";f.textContent=t}return}tip.textContent=t;tip.classList.add("on");clearTimeout(tipT);tipT=setTimeout(()=>tip.classList.remove("on"),1600)}
// ---------- Drag and zoom: grab the map to move it; scroll, pinch, or use the buttons to zoom ----------
const MAXZ=12,mapbox=document.querySelector(".mapbox");
let VB={x:0,y:0,w:1000,h:700},BASE={x:0,y:0,w:1000,h:700},suppress=false;
// The view always fills the whole card: where the card is wider than the map, the map is centered and the sea continues to the edges.
function fitBase(){
 if(!M)return;mapbox.style.maxWidth="";if(GL.on){svg.setAttribute("viewBox",`0 0 ${M.w} ${M.h}`);BASE={x:0,y:0,w:M.w,h:M.h};VB={x:0,y:0,w:M.w,h:M.h};return}svg.setAttribute("viewBox",`0 0 ${M.w} ${M.h}`);
 const mar=M.w/M.h;let r=svg.getBoundingClientRect();
 // On a tall map the height is the limit and the card would be wider than the map: narrow the card so the map reaches all four borders.
 if(r.width&&r.height&&r.width/r.height>mar+.002){mapbox.style.maxWidth=Math.ceil(r.height*mar+(mapbox.offsetWidth-r.width))+"px";r=svg.getBoundingClientRect()}
 const ar=r.width&&r.height?r.width/r.height:mar;
 let w=M.w,h=M.h;if(ar>mar)w=M.h*ar;else h=M.w/ar;
 BASE={x:(M.w-w)/2,y:(M.h-h)/2,w,h};setVB(BASE.x,BASE.y,BASE.w)}
let rzT;addEventListener("resize",()=>{clearTimeout(rzT);rzT=setTimeout(()=>{if(!M)return;const z=BASE.w/VB.w;if(z>1.01){const cx=VB.x+VB.w/2,cy=VB.y+VB.h/2;fitBase();setVB(cx-VB.w*(BASE.w/(BASE.w*z))/2,cy-VB.h/z/2,BASE.w/z)}else fitBase()},150)});
function applyVB(){if(GL.on)return;
 svg.setAttribute("viewBox",`${VB.x} ${VB.y} ${VB.w} ${VB.h}`);
 const z=M?BASE.w/VB.w:1;svg.style.setProperty("--z",z);
 const zi=$("zin"),zo=$("zout"),zr=$("zreset");if(zi){zi.disabled=z>=MAXZ-.01;zo.disabled=zr.disabled=z<=1.01}
 mapbox.classList.toggle("zoomed",z>1.01)}
function setVB(x,y,w){
 if(!M)return;w=Math.min(BASE.w,Math.max(BASE.w/MAXZ,w));const h=w*BASE.h/BASE.w;
 VB={x:Math.min(BASE.x+BASE.w-w,Math.max(BASE.x,x)),y:Math.min(BASE.y+BASE.h-h,Math.max(BASE.y,y)),w,h};applyVB()}
function zoomAt(f,px,py){const w=VB.w/f,k=w/VB.w;setVB(px-(px-VB.x)*k,py-(py-VB.y)*k,w)}
function toMap(cx,cy){const r=svg.getBoundingClientRect();return[VB.x+(cx-r.left)/r.width*VB.w,VB.y+(cy-r.top)/r.height*VB.h]}
// If a place is outside the part of the map on screen, slide the view to it (zoom stays the same).
function showMe(n){const p=POLE[n];if(!p||!M)return;const mx=VB.w*.08,my=VB.h*.08;
 if(p[0]<VB.x+mx||p[0]>VB.x+VB.w-mx||p[1]<VB.y+my||p[1]>VB.y+VB.h-my)setVB(p[0]-VB.w/2,p[1]-VB.h/2,VB.w)}
const ptrs=new Map();let drag=null,pinch=null;
// One scroll keeps doing what it started as: a page scroll does not turn into a zoom when the map slides under the mouse.
let whT=0,whOn=false;
function wheelOn(e,on){if(e.timeStamp-whT>200)whOn=on;whT=e.timeStamp;return whOn}
document.addEventListener("wheel",e=>{if(!GL.on)wheelOn(e,svg.contains(e.target))},{passive:true,capture:true});
svg.addEventListener("wheel",e=>{if(!whOn)return;e.preventDefault();const[px,py]=toMap(e.clientX,e.clientY);zoomAt(Math.exp(-e.deltaY*(e.deltaMode?.05:.0015)),px,py)},{passive:false});
svg.addEventListener("pointerdown",e=>{
 if(e.pointerType==="mouse"&&e.button!==0)return;
 ptrs.set(e.pointerId,[e.clientX,e.clientY]);
 if(ptrs.size===1)drag={x:e.clientX,y:e.clientY,vx:VB.x,vy:VB.y,on:false};
 else if(ptrs.size===2){const[a,b]=[...ptrs.values()];pinch={d:Math.hypot(a[0]-b[0],a[1]-b[1])||1,w:VB.w};drag=null;suppress=true}});
svg.addEventListener("pointermove",e=>{
 if(!ptrs.has(e.pointerId))return;ptrs.set(e.pointerId,[e.clientX,e.clientY]);
 if(pinch&&ptrs.size>=2){const[a,b]=[...ptrs.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1])||1,[px,py]=toMap((a[0]+b[0])/2,(a[1]+b[1])/2);zoomAt(VB.w/(pinch.w*pinch.d/d),px,py);return}
 if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
 if(!drag.on){if(Math.hypot(dx,dy)<6||VB.w>=BASE.w-.01)return;drag.on=true;try{svg.setPointerCapture(e.pointerId)}catch(_){}svg.classList.add("panning");peek(null)}
 const r=svg.getBoundingClientRect(),k=VB.w/r.width;setVB(drag.vx-dx*k,drag.vy-dy*k,VB.w)});
const endPtr=e=>{
 if(!ptrs.has(e.pointerId))return;ptrs.delete(e.pointerId);
 if(drag&&drag.on){suppress=true;setTimeout(()=>suppress=false,60)}
 if(ptrs.size<2&&pinch){pinch=null;setTimeout(()=>suppress=false,60)}
 if(!ptrs.size)drag=null;svg.classList.remove("panning")};
svg.addEventListener("pointerup",endPtr);svg.addEventListener("pointercancel",endPtr);
const zoomMid=f=>zoomAt(f,VB.x+VB.w/2,VB.y+VB.h/2);
$("zin").addEventListener("click",()=>GL.on?gZoom(1.5):zoomMid(1.6));$("zout").addEventListener("click",()=>GL.on?gZoom(1/1.5):zoomMid(1/1.6));$("zreset").addEventListener("click",()=>GL.on?gHome():M&&setVB(BASE.x,BASE.y,BASE.w));
svg.addEventListener("click",e=>{if(suppress)return;const g=e.target.closest("[data-name]");if(g)clickC(g.dataset.name)});
// Keyboard: one tab stop on the map; arrows move to the nearest country in that direction.
svg.addEventListener("focusin",e=>{const n=e.target.dataset&&e.target.dataset.name;if(!n||!EL[n]||e.target!==EL[n])return;LIST.forEach(s=>EL[s.name].setAttribute("tabindex",s.name===n?"0":"-1"));showMe(n)});
svg.addEventListener("keydown",e=>{
 if(e.key==="+"||e.key==="="){e.preventDefault();zoomMid(1.6);return}if(e.key==="-"||e.key==="_"){e.preventDefault();zoomMid(1/1.6);return}if(e.key==="0"){e.preventDefault();setVB(BASE.x,BASE.y,BASE.w);return}
 const n=e.target.dataset&&e.target.dataset.name;if(!n||e.target!==EL[n])return;
 if(e.key==="Enter"||e.key===" "){e.preventDefault();clickC(n);return}
 const D={ArrowRight:[1,0],ArrowLeft:[-1,0],ArrowDown:[0,1],ArrowUp:[0,-1]}[e.key];if(!D)return;
 e.preventDefault();let best=null,bs=1e9;
 LIST.forEach(s=>{if(s.name===n)return;const dx=POLE[s.name][0]-POLE[n][0],dy=POLE[s.name][1]-POLE[n][1];const along=dx*D[0]+dy*D[1],perp=Math.abs(dx*D[1]-dy*D[0]);if(along<=0||perp>along*2)return;const sc=along+perp*1.5;if(sc<bs){bs=sc;best=s.name}});
 if(best){raise(best);EL[best].focus()}
});

// ---------- Game state ----------
const panel=$("panel");
let mode="find",queue=[],cur=null,idx=0,tries=0,score=0,done=false,missed=[],answered=false,clue="";
// Choose + Spell: the places finished so far, and the tries and letters of a place the student left before finishing it.
let spelled=new Set(),left={};
// Header boxes: Score, Rounds Finished, and Best Round (rotates through the best score for each mode). Nothing here goes down after a miss.
const PB_KEY="wcc-bestround",RF_KEY="wcc-rounds",MODES={find:"Find It",spell:"Spell It",choose:"Choose + Spell",clue:"Clue Hunt"},PBM=["find","spell","choose","clue"];
let PB={find:0,spell:0,choose:0,clue:0},rounds=0,pbShow="find",pbT;
try{Object.assign(PB,JSON.parse(localStorage.getItem(PB_KEY))||{});rounds=+localStorage.getItem(RF_KEY)||0}catch(e){}
function board(){$("sScore").textContent=score;$("sRounds").textContent=rounds;
 document.querySelectorAll(".pbi").forEach(e=>{e.querySelector("b").textContent=PB[e.dataset.m]});
 $("pbSR").textContent="Best round scores. "+PBM.map(m=>MODES[m]+" "+PB[m]).join(", ")+". Press to show the next mode."}
const reduceM=window.matchMedia("(prefers-reduced-motion: reduce)");
let pbLast=0;
// The Best box stacks all three labels in one spot (so it is always as wide as the widest) and rotates the next one in from the top.
function pbGo(m){if(m===pbShow)return;const old=document.querySelector('.pbi[data-m="'+pbShow+'"]'),nw=document.querySelector('.pbi[data-m="'+m+'"]');
 old.classList.remove("on");old.classList.add("out");
 nw.style.transition="none";nw.classList.remove("out");void nw.offsetWidth;nw.style.transition="";nw.classList.add("on");pbShow=m;pbLast=Date.now()}
function pbNext(){pbGo(PBM[(PBM.indexOf(pbShow)+1)%PBM.length])}
function pbStart(){clearInterval(pbT);if(!reduceM.matches)pbT=setInterval(pbNext,10000)}
function pbSet(m){if(MODES[m]){pbGo(m);pbStart()}}
$("pbBox").addEventListener("click",()=>{if(Date.now()-pbLast<500)return;pbNext();pbStart()});
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
// Round size: 5 to 100, or every place in the current view. The choice is remembered on this device.
const RS_KEY="wcc-roundsize";let RS="25";try{RS=localStorage.getItem(RS_KEY)||"25"}catch(e){}
function roundOpts(){
 const sel=$("roundSize"),n=LIST.length,sizes=[5,10,15,25,50,100].filter(k=>k<n);
 sel.innerHTML=sizes.map(k=>`<option value="${k}">${k}</option>`).join("")+`<option value="all">All ${n}</option>`;
 sel.value=sizes.map(String).includes(RS)||RS==="all"?RS:(sizes.includes(25)?"25":"all");
}
$("roundSize").addEventListener("change",()=>{RS=$("roundSize").value;try{localStorage.setItem(RS_KEY,RS)}catch(e){}newRound()});
function newRound(){
 if(!ready)return;
 resetMap();document.body.classList.toggle("choosing",mode==="choose");done=false;missed=[];spelled=new Set();left={};idx=0;score=0;board();
 roundOpts();
 queue=shuffle(LIST.slice()).slice(0,mode==="choose"||$("roundSize").value==="all"?LIST.length:+$("roundSize").value);
 if(mode==="explore"){explore(null);return}
 ask();
}
async function setCont(c){
 ready=false;done=true;panel.innerHTML=`<h2>Loading the map&hellip;</h2>`;
 try{await loadMap(c);if(c!==$("continent").value)return}catch(e){panel.innerHTML=`<h2>Could not load the map</h2><p class="prompt">Check your connection and choose the continent again.</p>`;return}
 buildMap(c);ready=true;newRound();loadCloseups();
}
const spelling=()=>mode==="spell"||mode==="choose";
function win(){board();progress(true)}
// ---------- Unlocks ----------
// Milestones: a growing number of right answers (any mode; see unlockNeed in data.js), 10 spelled right in a row, and a perfect round of 10 or more.
const SPELL_RUN=10;
let LIB=libLoad(),pending=[];
function lockedFacts(){return FACTS.filter(f=>!isOpen(f,LIB))}
function meter(){
 const left=lockedFacts().length;
 $("libN").textContent=LIB.got.length;
 if(!left){$("meterT").textContent="Every fact unlocked!";$("meter").title="Every fact unlocked!";$("ring").dataset.n="\u2713";$("ring").style.setProperty("--p",100);return}
 const N=unlockNeed(LIB),need=Math.max(1,N-LIB.toward);
 $("meterT").innerHTML=`<b>${need}</b> more right to unlock a fact`;$("ring").dataset.n=need;$("meter").title=$("meterT").textContent;
 $("ring").style.setProperty("--p",Math.min(LIB.toward/N*100,100));
}
// Pick a random locked fact, usually (70%) about a country the student just practiced.
function pickFact(){
 const locked=lockedFacts();if(!locked.length)return null;
 const near=locked.filter(f=>LIB.seen.includes(f.cc));
 const from=near.length&&Math.random()<.7?near:locked;
 return from[Math.floor(Math.random()*from.length)];
}
function grant(why,bonus){const f=pickFact();if(!f)return;LIB.got.push(f.id);pending.push({f,why,bonus})}
function progress(ok){
 if(ok&&cur){
  LIB.seen=[cur.code,...LIB.seen.filter(n=>n!==cur.code)].slice(0,12);
  const N=unlockNeed(LIB);if(++LIB.toward>=N){LIB.toward=0;grant(`You got ${N} answers right.`)}
  if(spelling()&&++LIB.spellRun>=SPELL_RUN){LIB.spellRun=0;grant("",{big:"Bonus!",sub:`${SPELL_RUN} spelled right in a row`})}
  const m=$("meter");m.classList.remove("bump");void m.offsetWidth;m.classList.add("bump");
 }else if(spelling())LIB.spellRun=0;
 libSave(LIB);meter();
}
let lastFocus=null;
function showUnlock(){
 if(document.querySelector(".unlock")||!pending.length)return;
 const {f,why,bonus}=pending.shift(),s=C.find(x=>x.code===f.cc);
 lastFocus=document.activeElement;
 const d=document.createElement("div");d.className="unlock";d.setAttribute("role","dialog");d.setAttribute("aria-modal","true");d.setAttribute("aria-labelledby","ulT");
 d.innerHTML=`<div class="uwrap"><div class="ucard"><div class="rays"></div><h2 id="ulT">New Fact: ${esc(s.name)}</h2>
 <span class="ureg" style="background:var(--band)">${esc(s.cont)}</span>
 <p class="utext">${esc(f.text)}</p><p class="uwhy">${why?esc(why)+" ":""}It's now in your Fact Library (${LIB.got.length} found).</p>
 <div class="row"><button class="btn" type="button" data-close>Keep Playing</button><a class="btn alt" href="library.html#${f.id}">See My Library</a></div></div>${bonus?`<div class="bonusnote" role="note">${esc(bonus.big)}<small>${esc(bonus.sub)}</small></div>`:""}</div>`;
 document.body.appendChild(d);confetti();
 const close=()=>{d.remove();document.removeEventListener("keydown",key);if(lastFocus&&lastFocus.isConnected)lastFocus.focus({preventScroll:true});setTimeout(showUnlock,250)};
 const key=e=>{if(e.key==="Escape")close();if(e.key==="Tab"){const b=[...d.querySelectorAll("button,a")];const i=b.indexOf(document.activeElement);if(e.shiftKey&&i<=0){e.preventDefault();b[b.length-1].focus()}else if(!e.shiftKey&&i===b.length-1){e.preventDefault();b[0].focus()}}};
 d.querySelector("[data-close]").addEventListener("click",close);
 d.addEventListener("click",e=>{if(e.target===d)close()});
 document.addEventListener("keydown",key);
 d.querySelector("[data-close]").focus({preventScroll:true});
}
function confetti(){
 const c=document.createElement("div");c.className="confetti";
 const cols=["#ff5a4e","#ffc93c","#0d5fb8","#16a34a","#9fd3ff","#ff9f7a"];
 c.innerHTML=Array.from({length:70},()=>`<i style="left:${Math.random()*100}%;background:${cols[Math.floor(Math.random()*cols.length)]};animation-delay:${Math.random()*.8}s;animation-duration:${2+Math.random()*1.5}s"></i>`).join("");
 document.body.appendChild(c);setTimeout(()=>c.remove(),4200);
}
// Each time a card opens it shows a random handful of the country's unlocked facts.
const hasFacts=s=>FACTS.some(f=>f.cc===s.code);
function openFacts(s){return FACTS.filter(f=>f.cc===s.code&&isOpen(f,LIB))}
function factList(s,n,these){const f=these||shuffle(openFacts(s)).slice(0,n);return `<ul class="facts">${f.map(x=>`<li>${esc(x.text)}</li>`).join("")}</ul>`}
function lockedNote(s){const k=FACTS.filter(f=>f.cc===s.code&&!isOpen(f,LIB)).length;
 return k?`<p class="locked-note"><svg class="lockico" viewBox="0 0 16 18" width="16" height="18" aria-hidden="true" focusable="false"><path d="M4.5 8V5.5a3.5 3.5 0 0 1 7 0V8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><rect x="1.5" y="8" width="13" height="9" rx="2.5" fill="currentColor"/><circle cx="8" cy="12.3" r="1.4" fill="#fff"/></svg>${k} more ${k===1?"fact":"facts"} about ${esc(s.name)} still locked. Keep playing to unlock them.</p>`:`<p class="locked-note">You have unlocked every ${esc(s.name)} fact!</p>`}
function cardFacts(s,full,these){
 if(!hasFacts(s))return `<p class="locked-note">Facts about ${esc(s.name)} are coming soon.</p>`;
 return `<strong>Facts</strong>${factList(s,full?3:2,these)}${lockedNote(s)}${full&&openFacts(s).length>3?`<button class="btn ghost more-facts" type="button" data-c="${esc(s.code)}">Show Different Facts</button>`:""}`
}
const sqmi=km=>{const v=km*0.386102;return v<10?v.toFixed(1):Math.round(v).toLocaleString("en-US")};
const none='<span class="na">Not listed</span>';
// 3 significant figures: $3.38 trillion, $24.6 billion, $443 billion
const usd=v=>{const t=v>=1e12?[v/1e12,"trillion"]:v>=1e9?[v/1e9,"billion"]:[v/1e6,"million"],n=t[0];return "$"+(n>=100?Math.round(n):n>=10?n.toFixed(1):n.toFixed(2))+" "+t[1]};
function cardTop(s){
 // Government and Independence show a short version (three lines at most); the full Factbook entry is a footnote.
 const notes=[];
 const fnote=(full,label)=>{if(!full)return "";const n=notes.length+1;
  notes.push(full.length>220
   ?`<details class="note"><summary><sup>${n}</sup> <b>${label}</b></summary>${esc(full)}</details>`
   :`<p class="note"><sup>${n}</sup> <b>${label}:</b> ${esc(full)}</p>`);
  return `<sup class="fnb" aria-label="See note ${n}">${n}</sup>`};
 const capMark=fnote(s.capF,"Capital");
 const govMark=s.govX?(()=>{const n=notes.length+1;
  const body=(s.govF?`<p>${esc(s.govF)}</p>`:"")+s.govX.map(x=>`<p><b>${esc(x[0])}:</b> ${esc(x[1])}</p>`).join("");
  notes.push(`<details class="note"><summary><sup>${n}</sup> <b>Government</b></summary>${body}</details>`);
  return `<sup class="fnb" aria-label="See note ${n}">${n}</sup>`})():fnote(s.govF,"Government"),indMark=s.terr?"":fnote(s.indF,"Independence");
 const tag=s.kind||"Territory";
 const last=s.terr?`<div class="chip"><small>${s.kind?"State of":"Territory of"}</small><b>${esc(s.terr.charAt(0).toUpperCase()+s.terr.slice(1))}</b></div>`:`<div class="chip"><small>Independence${indMark}</small><b class="lim">${s.ind?esc(s.ind):none}</b></div>`;
 return `<h3>${esc(s.name)}${s.terr?`<small>${tag}</small>`:""}</h3>
 <div class="chips">
  <div class="chip"><small>Capital${capMark}</small><b class="lim">${s.cap?esc(s.cap):none}</b></div>
  <div class="chip"><small>Biggest City</small><b class="lim">${s.big?esc(s.big):none}</b></div>
  <div class="chip"><small>Population${s.py?` (${s.py})`:""}</small><b>${s.pop?fmt(s.pop):none}</b></div>
  <div class="chip"><small>Currency</small><b class="lim">${s.cur?esc(s.cur):none}</b></div>
  <div class="chip"><small>GDP${s.gy?` (${s.gy})`:""}</small><b>${s.gdp?usd(s.gdp):none}</b></div>
  <div class="chip"><small>GDP / Capita (PPP)</small><b>${s.pc?"$"+fmt(s.pc)+(s.pcy?` <span class="yr">(${s.pcy})</span>`:""):none}</b></div>
  ${s.kind?"":`<div class="chip"><small>Government${govMark}</small><b class="lim">${s.gov?esc(s.gov):none}</b></div>`}
  ${last}
 </div>${notes.join("")}
 <div class="more">Source: CIA World Factbook, World Bank, IMF, GeoNames, UN, and ISO &middot; <a href="sources.html">All sources</a></div>`
}
function card(s,full){return `<div class="fact">${cardTop(s)}${full?cardFacts(s,true):""}</div>`}
function head(title){return `<h2>${title}</h2><div class="prog"><i style="width:${idx/queue.length*100}%"></i></div><div class="tries">${mode==="choose"?`${idx} of ${queue.length} done`:`Question ${Math.min(idx+1,queue.length)} of ${queue.length}`}</div>`}
function makeClue(s){
 const opts=[];
 if(s.pop)opts.push(`About <b>${s.pop>=1e6?(s.pop/1e6).toFixed(1)+" million":fmt(s.pop)}</b> people live there.`);
 if(s.km)opts.push(`Its area is about <b>${sqmi(s.km)} sq mi</b>.`);
 if(s.ind&&/\d{3,4}/.test(s.ind))opts.push(`Independence: <b>${esc(s.ind)}</b>.`);
 const re=new RegExp([s.name,...(s.alts||[])].map(x=>x.replace(/[.*+?^${}()|[\]\\]/g,"\\$&").replace(/ /g,"\\s")).join("|"),"gi");
 // Skip the capital when it is the same as the name (Monaco, Singapore): the clue would be all blank.
 if(s.cap&&/\p{L}/u.test(s.cap.replace(re,"")))opts.push(`Its capital is <b>${esc(s.cap)}</b>.`,`Its capital is <b>${esc(s.cap)}</b>.`);
 return opts[Math.floor(Math.random()*opts.length)].replace(re,"_____");
}
function ask(){
 if(idx>=queue.length){finish();return}
 try{gRelease()}catch(e){}
 cur=queue[idx];tries=0;known=[];answered=false;showZoom();
 if(mode==="find"){
  panel.innerHTML=head("Find It")+`<p class="prompt">Find this country on the map:</p><span class="big">${esc(cur.name)}</span><div class="fb" id="fb"></div><div id="after"></div>`;
 }else if(mode==="clue"){
  clue=makeClue(cur);
  panel.innerHTML=head("Clue Hunt")+`<p class="prompt">Which country is it? Choose it on the map.</p><div class="clue">${clue}</div><div class="fb" id="fb"></div><div id="after"></div>`;
 }else if(mode==="spell"){
  cls(cur.name,"target",true);
  try{gNudge(cur.name)}catch(e){}
  askSpell();
 }else if(mode==="choose"){
  cur=null;showZoom();
  panel.innerHTML=head(MODES.choose)+`<p class="prompt">Choose any country on the map, then spell its name.</p>${idx?`<div class="row"><button class="btn ghost" id="stop" type="button">See Results</button></div>`:""}`;
  if(idx)$("stop").addEventListener("click",finish);
 }
}
// The card for typing a name: Spell It picks the place, and in Choose + Spell the student does.
function askSpell(){
 panel.innerHTML=head(MODES[mode])+`<p class="prompt">Type the name of the country marked in purple.</p>  <form class="spell" id="spellF" autocomplete="off"><label for="ans" class="tries" style="flex-basis:100%">Country name</label><input id="ans" spellcheck="false" autocapitalize="words" autocorrect="off"><button class="btn">Check</button></form>
 <div class="tiles" id="tiles"></div><div class="fb" id="fb"></div><div id="after"></div>`;
 $("spellF").addEventListener("submit",checkSpell);
 setTimeout(()=>$("ans")&&$("ans").focus({preventScroll:true}),30);
}
// Choose + Spell: any place, in any order. A place left partway keeps its tries and its letters. One that is finished opens its card again.
function pick(n){
 if(done)return;
 if(cur&&!answered){if(n===cur.name){$("ans").focus({preventScroll:true});return}cls(cur.name,"target",false)}
 cur=byName[n];idx=spelled.size;peeked=null;
 if(spelled.has(n)){answered=true;after()}
 else{
  ({tries,known}=left[n]||{tries:0,known:[]});answered=false;cls(n,"target",true);askSpell();showZoom();
  if(tries)tiles("")}
 toView(panel)}
// Small screens stack the map and the card, so bring the one that is needed next into view.
function toView(el){if(innerWidth<=900)el.scrollIntoView({block:"start",behavior:reduceM.matches?"auto":"smooth"})}
const lastOne=()=>mode==="choose"?spelled.size>=queue.length:idx+1>=queue.length;
function nextQ(){if(mode==="choose"){idx=spelled.size;ask();if(!done)toView(document.querySelector(".mapbox"))}else{idx++;ask()}}
// Spelling check ignores capitals, accents, hyphens, apostrophes, and a leading "the", and treats St/St./Saint, &/and, and N/S/North/South as the same.
const norm=t=>t.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replace(/&/g," and ").replace(/[-\u2013\u2014]/g," ").replace(/[^a-z ]/g,"").replace(/\bst\b/g,"saint").replace(/\bn\b/g,"north").replace(/\bs\b/g,"south").replace(/^the /,"").replace(/\s+/g," ").trim();
let known=[];   // Spell It: the letters guessed in exactly the right spot so far (index = position in the name)
function tiles(guess){
 // After a wrong guess: one empty box per letter of the name, filled in for every letter that has been in exactly the right place. No other hints.
 const al=[...norm(cur.name)].filter(c=>c!==" "),gl=[...norm(guess)].filter(c=>c!==" ");
 gl.forEach((c,i)=>{if(i<al.length&&al[i]===c)known[i]=c});
 const gaps=new Set();let q=0;[...norm(cur.name)].forEach(c=>{if(c===" ")gaps.add(q);else q++});
 const t=[];
 al.forEach((c,i)=>{if(gaps.has(i))t.push(`<span class="sp"></span>`);t.push(known[i]?`<span class="y">${esc(known[i])}</span>`:`<span class="q"></span>`)});
 const T=$("tiles");T.setAttribute("role","img");
 T.setAttribute("aria-label",`${al.length} letters. `+al.map((c,i)=>`Letter ${i+1}: ${known[i]||"blank"}`).join(". ")+".");
 T.innerHTML=t.join("");
}
function checkSpell(e){
 e.preventDefault();if(answered)return;
 const v=$("ans").value;if(!v.trim())return;
 if([cur.name,...(cur.alts||[])].some(x=>norm(x)===norm(v))){
  const pts=Math.max(10-tries*3,2);score+=pts;win();
  correct(`Yes! ${cur.name} is spelled right. +${pts}`);
 }else{
  tries++;tiles(v);if(mode==="choose")left[cur.name]={tries,known};$("ans").value="";$("ans").focus({preventScroll:true});
  if(tries>=3)reveal("");   // no message: the card that opens already shows the name
  else if(LIMIT_ON)flash("bad");else toast("Try Again!","no",1500);   // over the globe, like the right-answer pop-up; never in the card
 }
}
let ptrT;
function pointAt(name,label,sr){if(LIMIT_ON){flash("bad");if(GL.on)gPoint(name,label,sr,true);return}
 if(GL.on){gPoint(name,label,sr);return}
 const p=$("pointer"),box=document.querySelector(".mapbox");
 if(!PATH[name]){toast(sr,"no",2800);return}
 showMe(name);
 const br=box.getBoundingClientRect(),m=PATH[name].getScreenCTM(),sc=m.a;
 // Aim at the country's best interior point, then walk straight up and straight down to its border.
 const [px,py]=POLE[name],stp=1/sc,d=DOTC[name];
 const edge=dir=>{if(d)return d[1]+dir*d[2];let y=py,n=0;while(inC(name,px,y+dir*stp*2)&&n++<1500&&y>-50&&y<M.h+50&&(!M.countries[LISTCODE[name]].v||(y>M.countries[LISTCODE[name]].v[1]&&y<M.countries[LISTCODE[name]].v[1]+M.countries[LISTCODE[name]].v[3])))y+=dir*stp*2;return y};
 const yTop=edge(-1),yBot=edge(1),LEN=70/sc;
 // Count how much of another country the arrow would lie over, so it comes in from the side with open sea or land.
 const clutter=(y0,dir)=>{let c=0;for(let i=1;i<=14;i++){const y=y0+dir*LEN*i/14;if(LIST.some(t=>t.name!==name&&inC(t.name,px,y)))c++}return c};
 const cTop=clutter(yTop,-1),cBot=clutter(yBot,1);
 const roomT=yTop*m.d+m.f-br.top,roomB=br.height-(yBot*m.d+m.f-br.top);
 const up=roomT>=95&&roomB>=95?cBot<cTop:roomT<95;
 const gap=3/sc,ty=up?yBot+gap:yTop-gap;
 const tp=[px*m.a+ty*m.c+m.e-br.left,px*m.b+ty*m.d+m.f-br.top];
 p.classList.remove("show","up");if(up)p.classList.add("up");
 p.innerHTML=`<span class="bub">${esc(label)}<span class="visually-hidden"> ${esc(sr)}</span></span><svg width="38" height="30" viewBox="0 0 38 30" aria-hidden="true"><path fill="#be123c" d="M4.5 2L19 26.5L33.5 2Z"/><path fill="#1C1B1A" d="M2.6 2.8Q5.6 7.8 7.1 10.3Q8.7 12.7 10.2 15.2Q11.7 17.6 13.3 20.1Q14.8 22.6 16.2 25.1L17.5 27.6A1.5 1.5 0 0 0 19.8 26.4L19.8 26.4Q16.8 21.4 15.3 18.9Q13.9 16.4 12.5 13.8Q11.1 11.3 9.7 8.7Q8.3 6.2 6.9 3.7L5.4 1.2A1.5 1.5 0 0 0 2.6 2.8Z"/><path fill="#1C1B1A" d="M31.9 1.2Q29 6.2 27.6 8.7Q26.3 11.2 24.8 13.7Q23.3 16.1 21.9 18.6Q20.4 21.1 19 23.6L17.5 26.2A1.5 1.5 0 0 0 20.5 27.8L20.5 27.8Q23.4 22.9 24.9 20.4Q26.4 17.9 27.7 15.3Q29.1 12.8 30.5 10.3Q31.9 7.8 33.3 5.3L34.8 2.8A1.5 1.5 0 0 0 31.9 1.2Z"/></svg>`;
 p.style.left=tp[0]+"px";p.style.top=tp[1]+"px";p.style.setProperty("--bx",(Math.max(80,Math.min(br.width-80,tp[0]))-tp[0])+"px");
 p.style.setProperty("--td","2800ms");void p.offsetWidth;p.classList.add("show");
 clearTimeout(ptrT);ptrT=setTimeout(()=>p.classList.remove("show"),2800);
}
let toastT;
function toast(msg,kind,ms){if(LIMIT_ON){flash(kind==="no"?"bad":"good");const f=$("fb");if(f){f.className="fb "+(kind==="no"?"no":"ok");f.textContent=msg}return}ms=ms||1900;const t=$("toast");t.classList.remove("show","no");if(kind)t.classList.add(kind);t.style.setProperty("--td",ms+"ms");t.textContent=msg;void t.offsetWidth;t.classList.add("show");clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove("show"),ms)}
function correct(msg){
 answered=true;spelled.add(cur.name);cls(cur.name,"target",false);cls(cur.name,"got",true);label(cur.name,"\u2713");
 toast(msg);after();
}
function reveal(msg,point){
 answered=true;spelled.add(cur.name);board();missed.push(cur);progress(false);
 LIST.forEach(t=>cls(t.name,"last",false));cls(cur.name,"target",false);cls(cur.name,"miss",true);cls(cur.name,"last",true);label(cur.name,"\u2717");
 if(point){clearTimeout(toastT);$("toast").classList.remove("show");pointAt(cur.name,"It's here!",msg)}else if(msg)toast(msg,"no",2800);else{clearTimeout(toastT);$("toast").classList.remove("show");if(LIMIT_ON)flash("bad")}after();   // an empty message also clears a leftover "Try Again!"
}
// The name moves up next to the button.
function answerCard(s,btn,fb){const ct=cardTop(s),hm=ct.match(/^<h3>[\s\S]*?<\/h3>/),nm=hm?hm[0]:`<h3>${esc(s.name)}</h3>`;
 return `<div class="factbar">${nm}${btn}</div>${fb}<div class="fact">${hm?ct.slice(hm[0].length):ct}</div>`}
function factsCard(s,btn,these){return `<div class="factbar"><h3>${esc(s.name)}</h3>${btn}</div><div class="fact">${cardFacts(s,false,these)}</div>`}
// After an answer: the country's fact card, and a button for the next question.
function after(){
 const fb=$("fb"),last=lastOne();
 peeked=null;showZoom();
 const facts=hasFacts(cur);
 panel.innerHTML=answerCard(cur,facts?`<button class="btn" id="seeFacts" type="button">Facts &rarr;</button>`:`<button class="btn" id="next" type="button">${last?"See Results":"Next"} &rarr;</button>`,fb?fb.outerHTML:"");
 if(facts){$("seeFacts").addEventListener("click",showFacts);$("seeFacts").focus({preventScroll:true})}
 else{$("next").addEventListener("click",nextQ);$("next").focus({preventScroll:true})}
 if(pending.length&&!LIMIT_ON)setTimeout(showUnlock,700);
}
// Step 2: a second card with the country's facts, then on to the next question.
function showFacts(){
 const last=lastOne();
 panel.innerHTML=factsCard(cur,`<button class="btn" id="next" type="button">${last?"See Results":"Next"} &rarr;</button>`);
 $("next").addEventListener("click",nextQ);$("next").focus({preventScroll:true});
}
function clickC(n){
 if(mode==="explore"){explore(n);return}
 if(mode==="choose"){pick(n);return}
 if(mode==="spell"||!cur||answered||done)return;
 if(n===cur.name){const pts=[10,6,3][tries];score+=pts;win();correct(`Correct! That's ${n}. +${pts}`)}
 else{
  tries++;cls(n,"wrong",true);setTimeout(()=>cls(n,"wrong",false),900);
  if(tries>=3)reveal(`${cur.name} is here on the map.`,true);
  else if(LIMIT_ON)flash("bad");else toast(`That's ${n}. ${3-tries} ${3-tries===1?"try":"tries"} left.`,"no",2200)
 }
}
function finish(){
 done=true;cur=null;
 let newPB=false;rounds++;if(MODES[mode]){newPB=PB[mode]>0&&score>PB[mode];if(score>PB[mode])PB[mode]=score;pbGo(mode)}
 try{localStorage.setItem(PB_KEY,JSON.stringify(PB));localStorage.setItem(RF_KEY,rounds)}catch(e){}board();showZoom();
 const total=queue.length,all=mode!=="choose"||spelled.size>=total,right=(all?total:spelled.size)-missed.length;   // Choose + Spell can stop early
 if(all&&!missed.length&&total>=10){grant(`Bonus! A perfect round of ${total}.`);libSave(LIB);meter()}
 panel.innerHTML=`<h2>${all?"Round Complete!":"Your Results"}</h2><div class="prog"><i style="width:${all?100:spelled.size/total*100}%"></i></div>
 <span class="big">${right} of ${total}</span><p class="prompt">You scored <b>${score}</b> points.${newPB?" That is your best round in this mode!":""}</p>
 ${missed.length?`<p><b>Study these:</b> click one to see its fact card.</p><ul class="misslist">${missed.map(s=>`<li><button data-s="${esc(s.name)}">${esc(s.name)}</button></li>`).join("")}</ul><div id="mc"></div>`:`<p class="prompt">${all?"A perfect round. Amazing work!":"You spelled every country you chose."}</p>`}
 <div class="row"><button class="btn" id="again">Play Again</button></div>`;
 panel.querySelectorAll("[data-s]").forEach(b=>b.addEventListener("click",()=>{$("mc").innerHTML=card(byName[b.dataset.s],true)}));
 $("again").addEventListener("click",newRound);$("again").focus({preventScroll:true});
 if(pending.length)setTimeout(showUnlock,900);else if(right/total>=.7)confetti();
}
// Explore has two pages, like the other games: the standard facts first, then the country's facts.
function explore(n,page){
 LIST.forEach(s=>cls(s.name,"sel",false));
 if(!n){showZoom();panel.innerHTML=`<h2>Explore</h2><p class="prompt">Choose any country on the map to open its fact card.</p><div class="clue">Try a country you know first, then one you have never heard of.</div>`;return}
 cls(n,"sel",true);const s=byName[n];
 if(page===2){
  panel.innerHTML=`<div class="factbar"><h2 style="margin:0">Explore</h2><button class="btn" id="expBack" type="button">&larr; Back</button></div><div class="fact"><h3>${esc(s.name)}</h3>${cardFacts(s,true)}</div>`;
  $("expBack").addEventListener("click",()=>explore(n,1));$("expBack").focus({preventScroll:true})}
 else{
  const f=hasFacts(s);
  panel.innerHTML=`<div class="factbar"><h2 style="margin:0">Explore</h2>${f?`<button class="btn" id="expFacts" type="button">Facts &rarr;</button>`:""}</div>`+card(s,false);
  if(f&&page===1)$("expFacts").focus({preventScroll:true});
  if(f)$("expFacts").addEventListener("click",()=>explore(n,2))}
 showZoom();
}
panel.addEventListener("click",e=>{const b=e.target.closest(".more-facts");if(!b)return;const s=C.find(x=>x.code===b.dataset.c);b.closest(".fact").querySelector(".facts").outerHTML=factList(s,3)});
let backTo="";
document.querySelectorAll("nav.modes button").forEach(b=>b.addEventListener("click",()=>{
 const was=mode;mode=b.dataset.mode;pbSet(mode);document.body.classList.toggle("choosing",mode==="choose");document.querySelectorAll("nav.modes button").forEach(x=>x.setAttribute("aria-pressed",x===b));
 $("newRound").textContent=mode==="explore"?"Reset Map":mode==="choose"?"Start Over":"New Round";
 // Choose + Spell is always the whole world. The continent the student was on comes back afterward.
 const sel=$("continent"),go=c=>{sel.value=c;setCont(c)};
 if(mode==="choose"&&was!=="choose"&&sel.value!=="World"){backTo=sel.value;go("World")}
 else if(mode!=="choose"&&backTo){const c=backTo;backTo="";go(c)}
 else newRound();
}));
$("newRound").addEventListener("click",newRound);
$("continent").addEventListener("change",()=>setCont($("continent").value));
// "Limit Popups": no message boxes or arrows over the map. The result shows in the panel and the map background flashes green or red.
// Unlock pop-ups wait until the round ends.
let LIMIT_ON=false;try{LIMIT_ON=localStorage.getItem("wcc-limit")==="1"}catch(e){}
let flT;function flash(k){if(GL.on)gFlash(k);const m=document.querySelector(".mapbox");m.classList.remove("fl-good","fl-bad");m.classList.add("fl-"+k);clearTimeout(flT);flT=setTimeout(()=>m.classList.remove("fl-"+k),750)}
/*GLOBE*/
// What /assets/js/game-fit.js needs to size the game: the map's shape, and every answer card with its longest two facts.
window.GAME_FIT={ratio:()=>0,done(){if(GL.on)gFit();else fitBase();GL.dirty=true},
 cards:()=>{const B='<button class="btn">See Results &rarr;</button>';return C.filter(s=>terrOn||!isTerr(s)).flatMap(s=>[answerCard(s,B,""),factsCard(s,B,FACTS.filter(f=>f.cc===s.code).sort((a,b)=>b.text.length-a.text.length).slice(0,2))])}};
pbStart();board();meter();setCont($("continent").value);
}
