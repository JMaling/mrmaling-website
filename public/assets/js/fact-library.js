/* My Fact Library, shared by Fifty States and World Countries. Each state or
   country is a pile of cards: the newest facts first, then a last card that
   says how many are still locked. "Stack All My Facts" puts every open fact in
   one stack, and the same button splits them again. The page's data.js holds
   the facts, and LIB_CFG on the page says how they sort into piles. */
{
const $=id=>document.getElementById(id),L=libLoad();
const CFG=LIB_CFG;
const CATS={history:"orange",government:"orange",geography:"blue","geographic features":"blue",nature:"green","rare plants & animals":"green","common plants & animals":"green",culture:"purple","religions, cultures & holidays":"purple",economy:"yellow","top exports":"yellow",people:"red",science:"red","inventions & achievements":"red"};
const LOCK='<svg class="lockbig" viewBox="0 0 40 46" width="40" height="46" aria-hidden="true"><path d="M10.5 21C9 9.5 13.5 4 20.5 4 27.5 4 31 10 29.6 21" fill="none" stroke="currentColor" stroke-width="4.2" stroke-linecap="round"/><path d="M5 21.5Q20 19.8 35.4 21.3 36.5 31 35 42 20 43.6 5.3 42.2 3.8 32 5 21.5Z" fill="currentColor"/><path d="M20 28.5V34.5" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>';
const ARR=d=>`<svg viewBox="0 0 14 22" width="14" height="22" aria-hidden="true"><path d="${d<0?"M11 2.5Q6.5 6.8 3 11 6.8 15 11 19.5":"M3 2.5Q7.5 6.8 11 11 7.2 15 3 19.5"}" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const cap=c=>c.replace(/(^|[ (])(?!and |of |the |in |to |a )([a-z])/g,(_,a,b)=>a+b.toUpperCase());
const places=CFG.places(L),pname=new Map(places.map(p=>[p.key,p.name])),facts=FACTS.filter(f=>pname.has(CFG.key(f)));
const rank=f=>{const i=L.got.indexOf(f.id);return i<0?1e6:-i},newest=(a,b)=>rank(a)-rank(b);   // newest first, then the free ones
const open=facts.filter(f=>isOpen(f,L)).sort(newest),total=facts.filter(f=>!f.free).length;
$("foundN").textContent=`${L.got.length} of ${total} Facts Unlocked`;
$("foundBar").style.width=L.got.length/total*100+"%";
const by=new Map(places.map(p=>[p.key,{open:[],locked:0}]));
facts.forEach(f=>{if(!isOpen(f,L))by.get(CFG.key(f)).locked++});open.forEach(f=>by.get(CFG.key(f)).open.push(f));
const regs=[...new Set(places.map(p=>p.reg))];regs.sort((a,b)=>CFG.regs?CFG.regs.indexOf(a)-CFG.regs.indexOf(b):a.localeCompare(b));
$("fReg").innerHTML=`<option value="">${CFG.allRegs}</option>`+regs.map(r=>`<option>${esc(r)}</option>`).join("");
let piles=new Map(),all=false,at=new Map();
const face=(c,p)=>c.f?`<div class="fcard k-${CATS[(c.f.cat||"").toLowerCase()]||"blue"}"><b class="pl">${esc(pname.get(CFG.key(c.f)))}</b><p>${esc(c.f.text)}</p><span class="ct">${esc(cap(c.f.cat||"Fact"))}</span></div>`
 :`<div class="fcard k-lock"><b class="pl">${esc(p.name)}</b><p>${LOCK}<strong>${c.n}</strong> ${c.n===1?"fact":"facts"} still locked</p></div>`;
const count=p=>`<span class="n">${p.i+1} of ${p.cards.length}</span>`;
function pile(p){const n=p.cards.length;return `<section class="pile" data-p="${esc(p.id)}" data-more="${Math.min(2,n-1)}" aria-label="${esc(p.name)}"><div class="deck">${face(p.cards[p.i],p)}</div><div class="turn"${n<2?" hidden":""}><button type="button" data-d="-1" aria-label="Previous card, ${esc(p.name)}">${ARR(-1)}</button>${count(p)}<button type="button" data-d="1" aria-label="Next card, ${esc(p.name)}">${ARR(1)}</button></div></section>`}
function render(){
 const q=$("fq").value.trim().toLowerCase(),rg=$("fReg").value,hit=f=>f.text.toLowerCase().includes(q)||(f.cat||"").toLowerCase().includes(q);
 piles=new Map();let out="",found=0,locked=0;const stack=[];
 regs.filter(r=>!rg||r===rg).forEach(r=>{let row="";
  places.filter(p=>p.reg===r).forEach(p=>{const b=by.get(p.key),name=!q||p.name.toLowerCase().includes(q),os=name?b.open:b.open.filter(hit),lock=name?b.locked:0;
   locked+=lock;stack.push(...os);found+=os.length;
   const cards=os.map(f=>({f}));if(lock)cards.push({n:lock});if(!cards.length)return;
   const o={id:p.key,name:p.name,cards,i:Math.min(at.get(p.key)||0,cards.length-1)};piles.set(o.id,o);if(!all)row+=pile(o)});
  if(row)out+=`<section class="reg"><h2>${esc(r)}</h2><div class="piles">${row}</div></section>`});
 if(all){const cards=stack.sort(newest).map(f=>({f}));if(locked)cards.push({n:locked});piles=new Map();
  if(cards.length){const o={id:"*",name:rg||CFG.everyone,cards,i:Math.min(at.get("*")||0,cards.length-1)};piles.set("*",o);out=`<div class="onepile">${pile(o)}</div>`}}
 $("list").innerHTML=out||'<p class="empty">No facts match. Try a shorter word.</p>';
 $("count").textContent=q?`${found} ${found===1?"fact":"facts"} found`:"";
 $("mode").textContent=all?CFG.split:"Stack All My Facts";
}
function turn(el,d){const p=piles.get(el.dataset.p),n=p.cards.length;if(n<2)return;p.i=(p.i+d+n)%n;at.set(p.id,p.i);
 const k=el.querySelector(".deck");k.innerHTML=face(p.cards[p.i],p);k.firstElementChild.classList.add(d>0?"in":"back");el.querySelector(".n").textContent=`${p.i+1} of ${n}`;
 $("say").textContent=k.innerText}
$("list").addEventListener("click",e=>{const el=e.target.closest(".pile");if(!el)return;const b=e.target.closest("[data-d]");if(b)turn(el,+b.dataset.d);else if(e.target.closest(".deck")&&!String(getSelection()))turn(el,1)});
$("list").addEventListener("keydown",e=>{const el=e.target.closest(".pile"),d={ArrowRight:1,ArrowLeft:-1}[e.key];if(el&&d){e.preventDefault();turn(el,d)}});
$("mode").addEventListener("click",()=>{all=!all;render()});
$("fq").addEventListener("input",()=>{at.clear();render()});$("fReg").addEventListener("input",()=>{at.delete("*");render()});
$("reset").addEventListener("click",()=>{if(confirm("Erase every fact you have unlocked on this device? This can't be undone.")){try{localStorage.removeItem(LIB_KEY)}catch(e){}location.reload()}});
const want=decodeURIComponent(location.hash.slice(1)),wf=open.find(f=>f.id===want);
if(wf)at.set(CFG.key(wf),by.get(CFG.key(wf)).open.indexOf(wf));
render();
if(wf){const el=[...document.querySelectorAll(".pile")].find(x=>x.dataset.p===CFG.key(wf));el.classList.add("here");requestAnimationFrame(()=>el.scrollIntoView({block:"center"}))}
}
