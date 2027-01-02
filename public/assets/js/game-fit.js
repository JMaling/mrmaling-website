// Sizes both map games to the window. The map and the card together fill its width, and the card's
// text grows until the tallest answer card would reach the bottom of the screen.
// Each game sets window.GAME_FIT: ratio() is the map's width / height (0 for the globe, which fills any shape),
// cards() lists the html of every answer card, and done() runs after a resize.
(function(){
const G=window.GAME_FIT,root=document.documentElement,main=document.getElementById("main");if(!G)return;
const GAP=22,SIDE=36,MAXUI=2;let was="";
// The heights of the cards at a given text scale, in a hidden copy that is the same width as the real one.
function heights(list,width,ui){
 const box=document.createElement("div");box.setAttribute("aria-hidden","true");box.inert=true;
 box.style.cssText=`position:absolute;left:0;top:0;width:${width}px;visibility:hidden;pointer-events:none;height:0;overflow:hidden`;
 box.innerHTML=list.map(c=>`<div class="panel" style="zoom:${ui}">${c.replace(/ id="[^"]*"/g,"")}</div>`).join("");
 document.body.appendChild(box);
 const h=[...box.children].map(e=>e.getBoundingClientRect().height);
 box.remove();return h}
function fit(){
 const set=(k,v)=>v===null?root.style.removeProperty(k):root.style.setProperty(k,v);
 if(innerWidth<=900){was="";["--gw","--mapw","--ui"].forEach(k=>set(k,null));G.done();return}
 const W=root.clientWidth-SIDE,y=main.getBoundingClientRect().top+scrollY+parseFloat(getComputedStyle(main).paddingTop),H=innerHeight-y-8;
 const lg=main.querySelector(".legend"),r=G.ratio(),mapH=Math.max(260,H-(lg?lg.offsetHeight:0));
 let mapW=r?Math.min(W*.62,mapH*r):W*.56;
 // The cards are only measured again when something that changes their size has changed.
 const all=G.cards(),now=[W,H,mapW,all.length,document.fonts?document.fonts.status:""].join();if(now===was){G.done();return}was=now;
 // Only the tallest few cards can decide the size, so after one look at all of them the rest are left out.
 const top=(w,ui)=>{const h=heights(all,w,ui);return all.map((c,i)=>[c,h[i]]).sort((a,b)=>b[1]-a[1]).slice(0,10)};
 let tall=top(W-GAP-mapW,1).map(x=>x[0]);
 const room=(w,ui)=>Math.max(...heights(tall,w,ui))<=H;
 // On a short screen a wider card is a shorter one, so the map gives up a little width when that helps.
 for(let k=0;k<4&&mapW>W*.5&&!room(W-GAP-mapW,1);k++)mapW=Math.max(W*.5,mapW-W*.04);
 // Past this width only an extra-wide screen has space left over; the game is centered in it.
 const side=Math.min(W-GAP-mapW,Math.max(760,H*1.3));
 let ui=1;
 if(room(side,1)){
  let lo=1,hi=Math.min(MAXUI,Math.max(1,side/430));
  for(let i=0;i<5;i++){const m=(lo+hi)/2;if(room(side,m))lo=m;else hi=m}
  // Larger text can make a different card the tallest one, so the answer is checked against every card.
  for(ui=lo;ui>1;ui=Math.max(1,ui-.03))if(top(side,ui)[0][1]<=H)break}
 set("--mapw",Math.floor(mapW)+"px");set("--gw",Math.ceil(mapW+GAP+side+SIDE)+"px");set("--ui",ui.toFixed(3));
 G.done()}
let t;addEventListener("resize",()=>{clearTimeout(t);t=setTimeout(fit,120)});
window.fitGame=fit;fit();if(document.fonts)document.fonts.ready.then(fit);addEventListener("load",fit);
})();
