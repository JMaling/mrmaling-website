// ---------- Globe: turn it, zoom in until it fills the page behind the cards, and find places on it ----------
// The usual map is still built (hidden) because it holds each place's state (got, miss, target...); the globe draws from it.
const GL={on:false,lon:10,lat:20,z:1,cx:0,cy:0,R0:200,hover:null,kb:false,fine:false,loading:false,flash:null,dirty:true,base:{},marks:{},anim:null,data:null,bbC:{},bbF:{},riC:{},riF:{},cap:1.6,cont:null,good:"#0f7a3a",sea:"#d7efff",ink:"#1B2440",card:"#fff",terr:true};
try{GL.terr=localStorage.getItem("wcc-terrain")!=="0"}catch(e){}
const D2R=Math.PI/180,MAXGZ=40;
// Three canvases: #globe is the flat drawing of the map (shown only if the browser has no WebGL 2); #gwebgl lights it with terrain, ocean depth and a ball shape; #gtop holds the outlines, markers and labels on top.
const gcv=document.createElement("canvas");gcv.id="globe";gcv.setAttribute("aria-hidden","true");document.body.appendChild(gcv);
const gctx=gcv.getContext("2d");
const gwv=document.createElement("canvas");gwv.id="gwebgl";gwv.setAttribute("aria-hidden","true");document.body.appendChild(gwv);
const gtv=document.createElement("canvas");gtv.id="gtop";gtv.setAttribute("aria-hidden","true");document.body.appendChild(gtv);
const gtctx=gtv.getContext("2d");
const CONTV={"World":[10,20,90],"Africa":[17,1,45],"Asia":[86,24,56],"Europe":[14,53,32],"North America":[-98,40,48],"Oceania":[158,-16,52],"South America":[-60,-20,40]};
const gR=()=>GL.R0*GL.z;
function loadScript(src){return new Promise((ok,bad)=>{const s=document.createElement("script");s.src=src;s.onload=ok;s.onerror=bad;document.head.appendChild(s)})}
const gBox=r=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(let i=0;i<r.length;i+=2){const x=r[i],y=r[i+1];if(x<a)a=x;if(x>c)c=x;if(y<b)b=y;if(y>d)d=y}return[a,b,c,d]};
const gAng=(l1,p1,l2,p2)=>{const a=p1*D2R,b=p2*D2R;return Math.acos(Math.max(-1,Math.min(1,Math.sin(a)*Math.sin(b)+Math.cos(a)*Math.cos(b)*Math.cos((l1-l2)*D2R))))};
// A small cap that holds a whole piece (its middle point and how far it reaches), so pieces that cannot be on screen are skipped.
const gCap=b=>{const cl=(b[0]+b[2])/2,cp=(b[1]+b[3])/2;let r=0;for(const q of[[b[0],b[1]],[b[2],b[1]],[b[0],b[3]],[b[2],b[3]],[cl,b[1]],[cl,b[3]],[b[0],cp],[b[2],cp]])r=Math.max(r,gAng(cl,cp,q[0],q[1]));return[cl,cp,r]};
function gIndex(fine){const bb=fine?GL.bbF:GL.bbC,ri=fine?GL.riF:GL.riC;
 for(const [code,e] of Object.entries(GL.data.c)){const rs=fine?(window.GLOBE_FINE[code]||e.r):e.r;bb[code]=rs.map(gBox);ri[code]=bb[code].map(gCap)}}
async function gLoadData(){
 if(GL.data)return;await loadScript("globe/coarse.js?v=20261218-1");GL.data=window.GLOBE;gIndex(false)}
function gLoadFine(){if(GL.fine||GL.loading)return;GL.loading=true;loadScript("globe/fine.js?v=20261218-1").then(()=>{gIndex(true);GL.fine=true;GL.dirty=true}).catch(()=>{GL.loading=false})}
// A marker dot is only shown while the place is too small on screen to see its own shape.
function gDot(code){const e=GL.data.c[code];if(!e.t)return false;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const b of GL.bbC[code]){if(b[0]<x0)x0=b[0];if(b[1]<y0)y0=b[1];if(b[2]>x1)x1=b[2];if(b[3]>y1)y1=b[3]}
 return Math.max(x1-x0,y1-y0)*D2R*gR()<16}
// Detailed outlines only once zoomed in; the plainer ones are plenty (and much faster) for the whole-world view.
const gMoving=()=>!!(GL.tgt||GL.anim||(gDrag&&gDrag.on));
const gUseFine=()=>GL.fine&&GL.z>5&&!gMoving();
const gRings=code=>gUseFine()?(window.GLOBE_FINE[code]||GL.data.c[code].r):GL.data.c[code].r;
const gBB=code=>(gUseFine()?GL.bbF:GL.bbC)[code];
const gRI=code=>(gUseFine()?GL.riF:GL.riC)[code];
// How far from the middle of the view anything on screen can be, as an angle on the globe.
function gCapAngle(){const W=innerWidth,H=innerHeight,R=gR(),d=Math.max(Math.hypot(GL.cx,GL.cy),Math.hypot(W-GL.cx,GL.cy),Math.hypot(GL.cx,H-GL.cy),Math.hypot(W-GL.cx,H-GL.cy));return d>=R?1.6:Math.asin(d/R)+.03}
// Adds a place's pieces to the current path, skipping pieces that are off screen or on the far side.
function gPath(ctx,code){const rs=gRings(code),ri=gRI(code),L=GL.lon,P=GL.lat,cap=GL.cap;let any=false;
 for(let i=0;i<rs.length;i++){const q=ri[i];if(gAng(L,P,q[0],q[1])-q[2]>=cap)continue;if(gRing(ctx,rs[i]))any=true}return any}
function gProj(lon,lat){const R=gR(),l=(lon-GL.lon)*D2R,p=lat*D2R,p0=GL.lat*D2R,cp=Math.cos(p),sp=Math.sin(p),c0=Math.cos(p0),s0=Math.sin(p0),cl=Math.cos(l);return[GL.cx+R*cp*Math.sin(l),GL.cy-R*(c0*sp-s0*cp*cl),s0*sp+c0*cp*cl]}
function gInv(px,py){const R=gR(),x=px-GL.cx,y=GL.cy-py,rho=Math.hypot(x,y);if(rho>R)return null;if(rho<1e-6)return[GL.lon,GL.lat];
 const c=Math.asin(rho/R),p0=GL.lat*D2R,lat=Math.asin(Math.cos(c)*Math.sin(p0)+y*Math.sin(c)*Math.cos(p0)/rho),lon=GL.lon+Math.atan2(x*Math.sin(c),rho*Math.cos(p0)*Math.cos(c)-y*Math.sin(p0)*Math.sin(c))/D2R;
 return[((lon+540)%360)-180,lat/D2R]}
// Adds one outline to the current path. Points on the far side are slid out to the edge of the globe, so shapes that cross the horizon still fill neatly.
const gBuf=[];
function gRing(ctx,ring){
 const R=gR(),p0=GL.lat*D2R,c0=Math.cos(p0),s0=Math.sin(p0),cx=GL.cx,cy=GL.cy,L0=GL.lon;let any=false,n=0;
 for(let i=0;i<ring.length;i+=2){const l=(ring[i]-L0)*D2R,p=ring[i+1]*D2R,cp=Math.cos(p),sp=Math.sin(p),cl=Math.cos(l);
  let x=R*cp*Math.sin(l),y=R*(c0*sp-s0*cp*cl);
  if(s0*sp+c0*cp*cl<0){const h=Math.hypot(x,y)||1;x=x/h*R;y=y/h*R}else any=true;
  gBuf[n++]=cx+x;gBuf[n++]=cy-y}
 if(!any)return false;
 ctx.moveTo(gBuf[0],gBuf[1]);for(let i=2;i<n;i+=2)ctx.lineTo(gBuf[i],gBuf[i+1]);ctx.closePath();return true}
function gFill(n){const c=EL[n]&&EL[n].classList;if(!c)return"#d9d4c8";
 if(c.contains("wrong"))return"#334155";if(c.contains("target")||c.contains("sel"))return"#8b2cf5";
 if(c.contains("miss"))return c.contains("last")?"#ffc93c":"#e11d48";if(c.contains("got"))return GL.good;if(mode==="choose")return"#fff";return GL.base[n]||"#9bd"}
// The key sits at the bottom of the window: the map area takes whatever room is left between the controls and the key.
function gFit(){const mb=mapbox,lg=$("legend");if(!GL.on||!mb||!lg)return;
 if(innerWidth<=900){mb.style.height="";return}
 // Sized for the top of the page, with the site header showing; the key is pinned to the bottom of the screen.
 const bar=lg.closest(".legend-bar")||lg,top=mb.getBoundingClientRect().top+scrollY;
 mb.style.height=Math.max(320,Math.round(innerHeight-top-bar.offsetHeight-8))+"px";GL.dirty=true}
addEventListener("resize",()=>gFit());if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>gFit());
function gCenter(){const b=mapbox.getBoundingClientRect();GL.cx=b.left+b.width/2;GL.cy=b.top+b.height/2;GL.R0=Math.max(60,Math.min(b.width,b.height)/2-4)}
// ---- the lighting pass (WebGL 2): terrain shading on land, ocean depth, and a ball shape, applied to the flat drawing of the map ----
const GS={ok:false,gl:null,u:{},t:[],w:0,h:0,ready:0};
const GVS=`#version 300 es
void main(){vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0.,1.);}`;
const GFS=`#version 300 es
precision highp float;
uniform vec2 uC;uniform float uR,uLon0,uLat0,uW,uH,uTerr;uniform vec3 uSea;
uniform sampler2D uMap,uRelief,uDepth;
out vec4 o;
const float PI=3.14159265;
void main(){
 vec2 p=(gl_FragCoord.xy-uC)/uR;float rho=length(p),rr=min(rho,.9999);
 vec4 m=texture(uMap,vec2(gl_FragCoord.x/uW,1.-gl_FragCoord.y/uH));
 float a=m.a;vec3 land=m.rgb/max(a,.001),sea=uSea;
 if(uTerr>.5){
  float c=asin(rr),sc=sin(c),cc=cos(c),sl0=sin(uLat0),cl0=cos(uLat0);
  float lat=asin(clamp(cc*sl0+p.y/max(rho,1e-5)*sc*cl0,-1.,1.));
  float dl=atan(p.x*sc,rr*cl0*cc-p.y*sl0*sc);
  vec2 uv=vec2((uLon0+dl)/(2.*PI)+.5,.5-lat/PI);
  vec2 gx=clamp(dFdx(uv),-vec2(.02),vec2(.02)),gy=clamp(dFdy(uv),-vec2(.02),vec2(.02));
  float rel=textureGrad(uRelief,uv,gx,gy).r,dep=textureGrad(uDepth,uv,gx,gy).r;
  float s=clamp((rel-.8)*2.4,-1.,1.);
  land*=1.+(s<0.?s*.62:s*.26)*.6;
  sea=mix(uSea*vec3(.66,.8,.93),uSea,smoothstep(0.,1.,clamp((dep-.27)/.2,0.,1.)));
 }
 vec3 col=mix(sea,land,a);
 col=mix(col,vec3(1.),.13*(1.-smoothstep(.1,.9,length(p-vec2(-.35,.4)))));
 col=mix(col,vec3(.106,.141,.251),.2*smoothstep(.6,1.,rho));
 float edge=rho>1.?0.:smoothstep(1.,1.-2.2/uR,rho);
 o=vec4(col*edge,edge);
}`;
const gHex=h=>{const m=/^#?([0-9a-f]{6})/i.exec(h||"");const n=m?parseInt(m[1],16):0xd7efff;return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]};
function gsTex(unit,url){const g=GS.gl,im=new Image();im.onload=()=>{if(!GS.ok)return;
 g.activeTexture(g.TEXTURE0+unit);g.bindTexture(g.TEXTURE_2D,GS.t[unit]);g.pixelStorei(g.UNPACK_ALIGNMENT,1);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
 g.texImage2D(g.TEXTURE_2D,0,g.R8,g.RED,g.UNSIGNED_BYTE,im);if(g.getError())g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);
 g.generateMipmap(g.TEXTURE_2D);GS.ready++;GL.dirty=true};im.src=url}
function gsInit(){
 try{
  const g=gwv.getContext("webgl2",{antialias:false,alpha:true,premultipliedAlpha:true,powerPreference:"high-performance"});
  if(!g)return false;
  const sh=(t,src)=>{const x=g.createShader(t);g.shaderSource(x,src);g.compileShader(x);if(!g.getShaderParameter(x,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(x));return x};
  const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,GVS));g.attachShader(pr,sh(g.FRAGMENT_SHADER,GFS));g.linkProgram(pr);
  if(!g.getProgramParameter(pr,g.LINK_STATUS))throw new Error(g.getProgramInfoLog(pr));
  g.useProgram(pr);g.bindVertexArray(g.createVertexArray());
  GS.gl=g;GS.u={};for(const n of["uC","uR","uLon0","uLat0","uW","uH","uTerr","uSea","uMap","uRelief","uDepth"])GS.u[n]=g.getUniformLocation(pr,n);
  const an=g.getExtension("EXT_texture_filter_anisotropic");
  const mk=(unit,mip)=>{const t=g.createTexture();g.activeTexture(g.TEXTURE0+unit);g.bindTexture(g.TEXTURE_2D,t);
   g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,mip?g.REPEAT:g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);
   g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,mip?g.LINEAR_MIPMAP_LINEAR:g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);
   if(mip&&an)g.texParameterf(g.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,g.getParameter(an.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));return t};
  GS.t=[mk(0,false),mk(1,true),mk(2,true)];
  g.uniform1i(GS.u.uMap,0);g.uniform1i(GS.u.uRelief,1);g.uniform1i(GS.u.uDepth,2);
  GS.w=GS.h=0;GS.ready=0;GS.ok=true;
  gsTex(1,"globe/relief.jpg?v=20261218-1");gsTex(2,"globe/depth.jpg?v=20261218-1");
  return true}
 catch(e){GS.ok=false;return false}}
gwv.addEventListener("webglcontextlost",e=>{e.preventDefault();GS.ok=false;document.body.classList.remove("gl-ok");GL.dirty=true});
gwv.addEventListener("webglcontextrestored",()=>{if(gsInit())document.body.classList.add("gl-ok");GL.dirty=true});
function gsRender(pw,ph){const g=GS.gl,u=GS.u;
 g.viewport(0,0,pw,ph);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);
 g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,GS.t[0]);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
 if(GS.w!==gcv.width||GS.h!==gcv.height){g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,gcv);GS.w=gcv.width;GS.h=gcv.height}else g.texSubImage2D(g.TEXTURE_2D,0,0,0,g.RGBA,g.UNSIGNED_BYTE,gcv);
 const d=pw/innerWidth,sc=gHex(GL.flash||GL.sea);
 g.uniform2f(u.uC,GL.cx*d,ph-GL.cy*d);g.uniform1f(u.uR,gR()*d);g.uniform1f(u.uLon0,GL.lon*D2R);g.uniform1f(u.uLat0,GL.lat*D2R);g.uniform1f(u.uW,pw);g.uniform1f(u.uH,ph);
 g.uniform1f(u.uTerr,GL.terr&&GS.ready>=2?1:0);g.uniform3f(u.uSea,sc[0],sc[1],sc[2]);
 g.drawArrays(g.TRIANGLES,0,3)}
// ---- drawing ----
// Outlines, markers and labels go on top, so the terrain shading never tints them.
function gOverlay(oc,hi,R,zz,W,H){
 oc.save();oc.beginPath();oc.arc(GL.cx,GL.cy,R,0,6.2832);oc.clip();oc.lineJoin="round";
 for(const [code] of hi){oc.beginPath();gPath(oc,code);oc.strokeStyle=GL.ink;oc.lineWidth=2.4;oc.stroke()}
 // markers for tiny places and check marks
 for(const s of LIST){const code=LISTCODE[s.name],e=GL.data.c[code];if(!e)continue;const p=gProj(e.a[0],e.a[1]);if(p[2]<.04)continue;
  if(p[0]<-40||p[0]>W+40||p[1]<-40||p[1]>H+40)continue;
  if(gDot(code)){const c=EL[s.name].classList,hot=c.contains("target")||c.contains("sel")||GL.hover===s.name;
   oc.beginPath();oc.arc(p[0],p[1],hot?8:6,0,6.2832);oc.fillStyle=gFill(s.name);oc.fill();oc.strokeStyle=hot||c.contains("last")||mode==="choose"?GL.ink:"#fff";oc.lineWidth=hot?2.4:1.6;oc.stroke()}
  const m=GL.marks[s.name];if(m&&!gDot(code)&&R>110&&p[2]>.3){oc.font='800 '+Math.round(Math.min(30,16+zz*2))+'px "Atkinson Hyperlegible",sans-serif';oc.textAlign="center";oc.textBaseline="middle";oc.lineWidth=3;oc.strokeStyle="#0008";oc.fillStyle="#fff";oc.strokeText(m,p[0],p[1]);oc.fillText(m,p[0],p[1])}}
 if(GL.kb){oc.strokeStyle=GL.ink;oc.lineWidth=3;oc.beginPath();oc.arc(GL.cx,GL.cy,14,0,6.2832);oc.moveTo(GL.cx-22,GL.cy);oc.lineTo(GL.cx-8,GL.cy);oc.moveTo(GL.cx+8,GL.cy);oc.lineTo(GL.cx+22,GL.cy);oc.moveTo(GL.cx,GL.cy-22);oc.lineTo(GL.cx,GL.cy-8);oc.moveTo(GL.cx,GL.cy+8);oc.lineTo(GL.cx,GL.cy+22);oc.stroke()}
 oc.restore();
 if(R<Math.hypot(W,H)){oc.beginPath();oc.arc(GL.cx,GL.cy,R,0,6.2832);oc.strokeStyle=GL.ink;oc.lineWidth=2;oc.stroke()}
}
function gDraw(){
 const dpr=Math.min(2,window.devicePixelRatio||1),W=innerWidth,H=innerHeight,pw=Math.round(W*dpr),ph=Math.round(H*dpr);
 // While moving, the flat map is drawn a little smaller and the graphics card smooths it up; it sharpens again when the globe stops.
 const q=GS.ok&&gMoving()?GL.mq:1,mw=Math.round(pw*q),mh=Math.round(ph*q);
 for(const c of GS.ok?[gwv,gtv]:[])if(c.width!==pw||c.height!==ph){c.width=pw;c.height=ph;c.style.width=W+"px";c.style.height=H+"px"}
 if(gcv.width!==mw||gcv.height!==mh){gcv.width=mw;gcv.height=mh;gcv.style.width=W+"px";gcv.style.height=H+"px"}
 const ctx=gctx;ctx.setTransform(dpr*q,0,0,dpr*q,0,0);ctx.clearRect(0,0,W,H);
 const oc=GS.ok?gtctx:ctx;if(GS.ok){oc.setTransform(dpr,0,0,dpr,0,0);oc.clearRect(0,0,W,H)}
 if(!GL.data||!GL.byCode)return;gCenter();const R=gR(),zz=GL.z;GL.cap=gCapAngle();
 if(zz>3.5)gLoadFine();
 ctx.save();ctx.beginPath();ctx.arc(GL.cx,GL.cy,R,0,6.2832);if(!GS.ok){ctx.fillStyle=GL.flash||GL.sea;ctx.fill()}ctx.clip();
 ctx.lineJoin="round";
 // land that is not a place in the game
 ctx.fillStyle="#d9d4c8";ctx.beginPath();for(const r of GL.data.x)gRing(ctx,r);ctx.fill();
 const inList=GL.inList,hi=[];
 for(const code in GL.data.c){
  const s=GL.byCode[code],n=s&&s.name,on=!!(n&&inList.has(n));
  ctx.beginPath();if(!gPath(ctx,code))continue;
  ctx.fillStyle=on?gFill(n):"#d9d4c8";ctx.fill();if(on||!(GS.ok&&gMoving())){ctx.strokeStyle=!on?"#ffffffb0":mode==="choose"?GL.ink:"#ffffffe6";ctx.lineWidth=on?1.1:.8;ctx.stroke()}
  if(on){const c=EL[n].classList;if(c.contains("target")||c.contains("sel")||c.contains("wrong")||c.contains("last")||GL.hover===n)hi.push([code,n])}
 }
 if(!GS.ok){ // no WebGL 2: the ball shape is a soft gradient, light from the upper left
  const g=ctx.createRadialGradient(GL.cx-R*.35,GL.cy-R*.4,R*.1,GL.cx,GL.cy,R);g.addColorStop(0,"#ffffff22");g.addColorStop(.6,"#00000000");g.addColorStop(1,"#1b244033");
  ctx.fillStyle=g;ctx.beginPath();ctx.arc(GL.cx,GL.cy,R,0,6.2832);ctx.fill()}
 ctx.restore();
 gOverlay(oc,hi,R,zz,W,H);
 if(GS.ok)gsRender(pw,ph);
}
// The view eases toward where the student's hand (or wheel) is asking it to go, and glides on after a flick.
const gTarget=()=>GL.tgt||(GL.tgt={lon:GL.lon,lat:GL.lat,z:GL.z});
function gStep(now){const t=GL.tgt;if(!t){GL.st=0;return false}
 const dt=Math.min(64,Math.max(1,now-(GL.st||now-16)));GL.st=now;
 if(GL.vel){t.lon+=GL.vel.l*dt;t.lat=Math.max(-89,Math.min(89,t.lat+GL.vel.p*dt));const d=Math.exp(-dt/320);GL.vel.l*=d;GL.vel.p*=d;if(Math.hypot(GL.vel.l,GL.vel.p)<.003)GL.vel=null}
 const a=1-Math.exp(-dt/(reduceMotion?18:60));
 GL.lon+=(t.lon-GL.lon)*a;GL.lat+=(t.lat-GL.lat)*a;GL.z*=Math.exp(Math.log(t.z/GL.z)*a);
 if(!GL.vel&&!(gDrag&&gDrag.on)&&Math.abs(t.lon-GL.lon)<.003&&Math.abs(t.lat-GL.lat)<.003&&Math.abs(Math.log(t.z/GL.z))<.001){GL.lon=t.lon;GL.lat=t.lat;GL.z=t.z;GL.tgt=null;GL.st=0;GL.dirty=true}
 gUi();return true}
// While the globe is moving, the flat map is drawn at a fraction of full sharpness. The fraction adapts: if frames take longer than about
// 20 ms it drops (down to 40%), and when there is room it climbs back, so a slow computer trades sharpness for smoothness.
GL.mq=1;GL.lt=0;GL.ema=16;
function gLoop(now){if(!GL.on)return;now=now||performance.now();const sm=gStep(now);
 if(GL.dirty||GL.anim||sm){GL.dirty=false;
  if(gMoving()&&GL.lt&&now-GL.lt<120){GL.ema+=(now-GL.lt-GL.ema)*.25;if(GL.ema>20&&GL.mq>.41)GL.mq=Math.max(.4,GL.mq-.08);else if(GL.ema<13&&GL.mq<1)GL.mq=Math.min(1,GL.mq+.03)}
  GL.lt=now;gDraw()}else GL.lt=0;
 requestAnimationFrame(gLoop)}
setInterval(()=>{if(GL.on)GL.dirty=true},2500);addEventListener("resize",()=>GL.dirty=true);addEventListener("scroll",()=>GL.dirty=true,true);
// ---- moving the view ----
const reduceMotion=matchMedia("(prefers-reduced-motion: reduce)").matches;
function gGo(lon,lat,z,ms,done){
 GL.tgt=null;GL.vel=null;z=Math.max(1,Math.min(MAXGZ,z));
 if(reduceMotion||!ms){GL.lon=lon;GL.lat=lat;GL.z=z;GL.dirty=true;GL.anim=null;done&&done();return}
 let dl=((lon-GL.lon+540)%360)-180;const a={t0:performance.now(),l0:GL.lon,p0:GL.lat,z0:GL.z,dl,dp:lat-GL.lat,lz0:Math.log(GL.z),dz:Math.log(z)-Math.log(GL.z)};
 const step=t=>{if(GL.anim!==a)return;const k=Math.max(0,Math.min(1,(t-a.t0)/ms)),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;
  GL.lon=a.l0+a.dl*e;GL.lat=a.p0+a.dp*e;GL.z=Math.exp(a.lz0+a.dz*e);GL.dirty=true;
  if(k<1)requestAnimationFrame(step);else{GL.anim=null;done&&done()}};
 GL.anim=a;requestAnimationFrame(step)}
function gHome(){const v=CONTV[cont]||CONTV.World;gGo(v[0],v[1],1/Math.sin(Math.min(v[2],89)*D2R),700)}
function gZoom(f){GL.anim=null;GL.rz=false;const t=gTarget();t.z=Math.max(1,Math.min(MAXGZ,t.z*f));GL.dirty=true;gUi()}
function gUi(){const zi=$("zin"),zo=$("zout"),zr=$("zreset");if(!GL.on||!zi)return;const zt=GL.tgt?GL.tgt.z:GL.z;zi.disabled=zt>=MAXGZ-.01;zo.disabled=zt<=1.01;zr.disabled=false}
// ---- finding the place under a point ----
function gInside(lon,lat,r){let ins=false;for(let i=0,j=r.length-2;i<r.length;j=i,i+=2){const xi=r[i],yi=r[i+1],xj=r[j],yj=r[j+1];if((yi>lat)!==(yj>lat)&&lon<(xj-xi)*(lat-yi)/(yj-yi)+xi)ins=!ins}return ins}
function gHit(px,py){
 const p0=gInv(px,py);if(!p0)return null;
 let best=null,bd=14;
 for(const s of LIST){const code=LISTCODE[s.name],e=GL.data.c[code];if(!e||!gDot(code))continue;const p=gProj(e.a[0],e.a[1]);if(p[2]<.04)continue;const d=Math.hypot(p[0]-px,p[1]-py);if(d<bd){bd=d;best=s.name}}
 if(best)return best;
 for(const s of LIST){const code=LISTCODE[s.name],rs=gRings(code),bb=gBB(code);
  for(let i=0;i<rs.length;i++){const b=bb[i];if(p0[0]<b[0]||p0[0]>b[2]||p0[1]<b[1]||p0[1]>b[3])continue;if(gInside(p0[0],p0[1],rs[i]))return s.name}}
 return null}
// ---- mouse, touch, keyboard ----
const gPtr=new Map();let gDrag=null,gPinch=null,gSup=false;
const gBg=el=>!el.closest(".panel,.opts,.zctl,.hd,.game-top,footer,#srcLink,.legend,.unlock,.toast,#gkb,button,a,select,input,label,aside,.zoombox,.side");
// Is this spot on the ball itself, and not on the empty page around it?
const gOn=e=>gBg(e.target)&&!!gInv(e.clientX,e.clientY);
document.addEventListener("pointerdown",e=>{if(!GL.on||!gBg(e.target)||(e.pointerType==="mouse"&&e.button!==0))return;
 if(e.pointerType!=="mouse"&&!gPtr.size&&!gOn(e))return;   // a finger that lands beside the globe scrolls the page
 if(e.pointerType==="mouse")e.preventDefault();   // no text selection while grabbing the globe
 gPtr.set(e.pointerId,[e.clientX,e.clientY]);GL.tgt=null;GL.vel=null;
 if(gPtr.size===1)gDrag={x:e.clientX,y:e.clientY,l:GL.lon,p:GL.lat,on:false,id:e.pointerId,s:[]};
 else if(gPtr.size===2){const[a,b]=[...gPtr.values()];gPinch={d:Math.hypot(a[0]-b[0],a[1]-b[1])||1,z:GL.z};gDrag=null;gSup=true}
 GL.anim=null;GL.rz=false});
document.addEventListener("pointermove",e=>{if(!GL.on)return;
 if(!gPtr.has(e.pointerId)){if(e.pointerType==="mouse"&&gBg(e.target)){const tn=performance.now();if(tn-(GL.hvT||0)<50)return;GL.hvT=tn;const n=GL.data?gHit(e.clientX,e.clientY):null;if(n!==GL.hover){GL.hover=n;peek(n);GL.dirty=true}}else if(GL.hover){GL.hover=null;peek(null);GL.dirty=true}return}
 gPtr.set(e.pointerId,[e.clientX,e.clientY]);
 if(gPinch&&gPtr.size>=2){const[a,b]=[...gPtr.values()];GL.tgt=null;GL.z=Math.max(1,Math.min(MAXGZ,gPinch.z*(Math.hypot(a[0]-b[0],a[1]-b[1])||1)/gPinch.d));GL.dirty=true;gUi();return}
 if(!gDrag)return;const dx=e.clientX-gDrag.x,dy=e.clientY-gDrag.y;
 if(!gDrag.on){if(Math.hypot(dx,dy)<6)return;gDrag.on=true;document.body.classList.add("gpan");try{getSelection().removeAllRanges()}catch(_){};peek(null);GL.hover=null}
 // The globe follows the pointer exactly (no easing); a zoom that was still easing in is finished first.
 if(GL.tgt){GL.z=GL.tgt.z;GL.tgt=null}GL.vel=null;
 const k=1/gR()/D2R;GL.lon=gDrag.l-dx*k;GL.lat=Math.max(-89,Math.min(89,gDrag.p+dy*k));GL.dirty=true});
const gEnd=e=>{if(!gPtr.has(e.pointerId))return;gPtr.delete(e.pointerId);
 if(gDrag&&gDrag.on){gSup=true;setTimeout(()=>gSup=false,60);
  gDrag.on=false}
 else if(gDrag&&e.type==="pointerup"&&!gSup){const n=gHit(e.clientX,e.clientY);if(n)clickC(n)}
 if(gPtr.size<2&&gPinch){gPinch=null;setTimeout(()=>gSup=false,60)}
 if(!gPtr.size)gDrag=null;document.body.classList.remove("gpan")};
document.addEventListener("pointerup",gEnd);document.addEventListener("pointercancel",gEnd);
// A finger that lands on the globe moves the globe, and the page stays still.
document.addEventListener("touchmove",e=>{if(GL.on&&gPtr.size&&e.cancelable)e.preventDefault()},{passive:false});
document.addEventListener("wheel",e=>{if(!GL.on||!wheelOn(e,gOn(e)))return;e.preventDefault();gZoom(Math.exp(-e.deltaY*(e.deltaMode?.05:.0015)))},{passive:false});
const gkb=$("gkb");
gkb.addEventListener("focus",()=>{GL.kb=true;GL.dirty=true;gSay()});gkb.addEventListener("blur",()=>{GL.kb=false;GL.dirty=true});
function gSay(){const n=gHit(GL.cx,GL.cy);$("gSR").textContent=n?n:"Open sea, or land that is not part of this round."}
gkb.addEventListener("keydown",e=>{
 const st=14/Math.pow(GL.z,.8);let h=true;GL.anim=null;GL.rz=false;GL.tgt=null;GL.vel=null;
 if(e.key==="ArrowLeft")GL.lon-=st;else if(e.key==="ArrowRight")GL.lon+=st;else if(e.key==="ArrowUp")GL.lat=Math.min(89,GL.lat+st);else if(e.key==="ArrowDown")GL.lat=Math.max(-89,GL.lat-st);
 else if(e.key==="+"||e.key==="=")gZoom(1.4);else if(e.key==="-"||e.key==="_")gZoom(1/1.4);else if(e.key==="0")gHome();
 else if(e.key==="Enter"||e.key===" "){const n=gHit(GL.cx,GL.cy);if(n)clickC(n)}else h=false;
 if(h){e.preventDefault();GL.dirty=true;if(e.key.startsWith("Arrow")||e.key==="0")setTimeout(gSay,50)}});
// ---- the "It's here!" arrow and the green/red flash ----
// How far to zoom in on a place: enough that it is easy to see, never a huge jump.
function gRevealZ(name){
 const code=LISTCODE[name],e=GL.data.c[code],ri=GL.riC[code]||[];let r=0;for(const q of ri)r=Math.max(r,q[2]);
 const b=mapbox.getBoundingClientRect(),want=.4*Math.min(b.width,b.height),need=r>0?want/(2*Math.sin(Math.min(r,1.4))*GL.R0):6;
 return Math.min(e.t?12:8,Math.max(need,GL.z*1.25,1.5))}
// Zoom in a bit on a place and point an arrow at it. quiet = Limit Popups: zoom only, no arrow.
function gPoint(name,label,sr,quiet){
 const e=GL.data.c[LISTCODE[name]];if(!e){if(!quiet)toast(sr,"no",2800);return}
 $("gSR").textContent=sr;
 const show=()=>{if(quiet)return;const p=gProj(e.a[0],e.a[1]),br=mapbox.getBoundingClientRect(),el=$("pointer");
  el.classList.remove("show","up");
  el.innerHTML=`<span class="bub">${esc(label)}<span class="visually-hidden"> ${esc(sr)}</span></span><svg width="38" height="30" viewBox="0 0 38 30" aria-hidden="true"><path d="M4 3 L19 27 L34 3 Z" fill="#be123c" stroke="#1B2440" stroke-width="3" stroke-linejoin="round"/></svg>`;
  el.style.left=(p[0]-br.left)+"px";el.style.top=(p[1]-br.top-(gDot(LISTCODE[name])?9:2))+"px";el.style.setProperty("--bx","0px");el.style.setProperty("--td","2800ms");void el.offsetWidth;el.classList.add("show");
  clearTimeout(ptrT);ptrT=setTimeout(()=>el.classList.remove("show"),2800)};
 gGo(e.a[0],e.a[1],gRevealZ(name),650,show);GL.rz=true}
// The next question starts from the usual view again, unless the student has moved the globe themselves.
function gRelease(){if(GL.rz){GL.rz=false;if(GL.on)gHome()}}
// Spell It: turn the globe toward the marked country and zoom in a little, so it is easy to spot. The next question releases it (gRelease).
function gNudge(name){
 if(!GL.on||!GL.data)return;const e=GL.data.c[LISTCODE[name]];if(!e)return;
 const v=CONTV[cont]||CONTV.World,homeZ=1/Math.sin(Math.min(v[2],89)*D2R);
 gGo(e.a[0],e.a[1],Math.min(MAXGZ,Math.max(homeZ*1.35,1.3)),700);GL.rz=true}
let gFl;function gFlash(k){GL.flash=k==="good"?"#bff0cf":"#ffc9d4";GL.dirty=true;clearTimeout(gFl);gFl=setTimeout(()=>{GL.flash=null;GL.dirty=true},750)}
// ---- switching between the flat map and the globe ----
function gRebuild(){
 GL.byCode={};C.forEach(s=>GL.byCode[s.code]=s);GL.inList=new Set(LIST.map(s=>s.name));GL.base={};GL.marks={};
 LIST.forEach(s=>{const p=EL[s.name]&&EL[s.name].querySelector("path");if(p)GL.base[s.name]=getComputedStyle(p).fill});
 const cs=getComputedStyle(document.documentElement);GL.good=cs.getPropertyValue("--good").trim()||GL.good;GL.sea=cs.getPropertyValue("--sea").trim()||GL.sea;GL.ink=cs.getPropertyValue("--ink").trim()||GL.ink;
 if(GL.cont!==cont){GL.cont=cont;gHome()}gFit();GL.dirty=true;gUi()}
async function setGlobe(on,save){
 if(on){try{await gLoadData()}catch(e){return}
  if(!GS.gl)gsInit();document.body.classList.toggle("gl-ok",GS.ok);
}
 GL.on=on;document.body.classList.toggle("globe-on",on);$("gkb").hidden=!on;
 if(on){GL.cont=null;if(ready&&cont)gRebuild();requestAnimationFrame(gLoop)}else{gctx.clearRect(0,0,gcv.width,gcv.height);if(M)applyVB();$("zin")&&($("zout").disabled=$("zreset").disabled=true)}
 if(!on&&M)fitBase()}
setGlobe(true,false);
