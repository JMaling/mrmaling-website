// Sizes both map games to the window. The card beside the map keeps one width on every large screen,
// and the map gets the rest, as tall as it can be without running off the bottom of the screen.
// Each game sets window.GAME_FIT.done(), which runs after a resize.
(function(){
const G=window.GAME_FIT,root=document.documentElement,main=document.getElementById("main");if(!G)return;
const GAP=22,SIDE=36;
function fit(){
 const set=(k,v)=>v===null?root.style.removeProperty(k):root.style.setProperty(k,v);
 if(innerWidth<=900){["--gw","--mapw","--maph"].forEach(k=>set(k,null));G.done();return}
 const W=root.clientWidth-SIDE,inner=Math.min(W,1300-SIDE);
 // The card: its share of a 1300px page. Short screens give it a little more, so its text wraps less.
 const [gap,share]=innerHeight>900?[22,2.75]:innerWidth>=1180?[16,2.35]:[18,2.6],card=Math.round((inner-gap)/share);
 const y=main.getBoundingClientRect().top+scrollY+parseFloat(getComputedStyle(main).paddingTop),H=innerHeight-y-8;
 // Only an extra-wide screen has space left over past this; the game is centered in it.
 const mapW=Math.floor(Math.min(W-GAP-card,H*2.3)),lg=main.querySelector(".legend");
 set("--mapw",mapW+"px");set("--gw",mapW+GAP+card+SIDE+"px");
 set("--maph",Math.max(260,Math.floor(H-(lg?lg.offsetHeight:0)))+"px");
 G.done()}
let t;addEventListener("resize",()=>{clearTimeout(t);t=setTimeout(fit,120)});
window.fitGame=fit;fit();if(document.fonts)document.fonts.ready.then(fit);addEventListener("load",fit);
})();
