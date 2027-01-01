#!/usr/bin/env node
// Draws the site's hand-drawn art. Every shape uses a fixed seed, so the same
// code always draws the same line and a rebuild changes nothing.
//
//   node tools/hand/build.js
//
// 1. Writes public/assets/hand/*.svg: outlines, lines, the page background, the
//    map and globe on Home, and the icons.
// 2. Redraws the shelves of books inside <!-- books:SHELF --> ... <!-- /books -->
//    on Home and on the grammar shelf pages. Books come from the topic list on
//    Home, and tools/posters/content.js holds the letter on each spine. A
//    shelf with more than nine books gets a second row.
const fs = require("fs"), path = require("path"), K = require("./kit.js");
const {INK,seed,rnd,noise,curve,brush,pth,straight,line,box,svg,blob,f}=K;
const R=path.join(__dirname,'..','..')+'/',PUB=R+'public/',OUT=PUB+'assets/hand/';
fs.mkdirSync(OUT,{recursive:true});
const W=(n,s)=>fs.writeFileSync(OUT+n,s),rd=n=>fs.readFileSync(PUB+n,'utf8');
const Y='#FFE45C',PAL={blue:'#7DB6FF',red:'#FF8F88',green:'#86D673',purple:'#C09CFF',orange:'#FFB04D',teal:'#6FD3DB',yellow:Y};
// ---- frames and lines: stretched by CSS border-image, so they fit any width ----
seed(90);W('shelf.svg',svg(300,10,line(4,5,296,5,3.6,.55)));W('list.svg',svg(280,250,box(4,4,271,241,10,2.8,'#fff',88,'',.9)));
seed(31);W('rule.svg',svg(1000,10,line(5,5,995,5,3.8,1)));W('rule2.svg',fs.readFileSync(OUT+'rule.svg','utf8').replace('<svg ','<svg preserveAspectRatio="none" '));
seed(44);W('thin.svg',svg(1000,8,line(4,4,996,4,1.9,.9)));
seed(61);W('under.svg',svg(120,10,line(5,5,115,4.4,4.4,1)));
const snip=(x,y,w,h,j)=>{const k=[[x,y],[x+w,y],[x+w,y+h],[x,y+h]].map(([a,b])=>[a+(rnd()-.5)*j*2,b+(rnd()-.5)*j*2]);let d='';k.forEach(([ax,ay],i)=>{const[bx,by]=k[(i+1)%4],n=Math.max(1,Math.round(Math.hypot(bx-ax,by-ay)/24));if(!i)d+=`M${f(ax)} ${f(ay)}`;for(let q=1;q<=n;q++){const t=q/n,o=q<n?(rnd()-.5)*j*1.3:0,fl=i%2===0;d+=`L${f(ax+(bx-ax)*t+(fl?0:o))} ${f(ay+(by-ay)*t+(fl?o:0))}`}});return d+'Z'};
// header highlights: ruler-straight edges, each stroke tilted a little its own way [left top, right top, left lean, right lean]
const stripOf=(n,cols,tl)=>W(''+n+'.svg',svg(1400,20,cols.map((c,i)=>{const [a,b,l,r]=tl[i],x=i*280;return pth(`M${x-(i?3:0)+l} ${a}L${x+280+(i<4?3:0)+r} ${b}L${x+280+(i<4?3:0)-r} 20L${x-(i?3:0)-l} 20Z`,PAL[c])}).join('')).replace('<svg ','<svg preserveAspectRatio="none" '));
const TL=[[5.6,3,0,3],[2.6,5.4,-3,-2],[5.8,3.4,2,3],[2.4,4.8,-2,2],[5.2,2.8,-3,0]];stripOf('strip',['blue','red','green','purple','orange'],TL);stripOf('strip2',['purple','orange','blue','green','red'],[[2.6,5.2,0,-2],[5.6,3,3,2],[2.8,5.6,-2,-3],[5.4,2.6,2,3],[3,5.2,-3,0]]);stripOf('strip3',['green','purple','red','orange','blue'],[[5.2,2.6,0,3],[5.6,3.2,-2,2],[2.6,5.4,3,-2],[5.4,3,2,3],[2.8,5,-3,0]]);
W('paper-s.svg',svg(900,300,box(5,5,888,288,14,4,'#fff',511,'',1.6)));
W('paper.svg',svg(900,900,box(5,5,888,888,14,4,'#fff',502,'',1.6)));
// outline only: laid over a poster's edges, so the picture runs right up to the line
W('frame.svg',svg(900,900,box(5,5,888,888,14,4,'none',502,'',1.6)));
W('box'+'.svg',svg(260,64,box(4,4,251,55,10,3.4,'#fff',23,'',.9)));
W('box-main.svg',svg(260,64,pth(curve((seed(7),K.boxPts(8,8,248,52,9,.6)),true))+box(3.5,3.5,248,51,9,3,Y,41,'',.9)));
{const card=(n,w,h,fill,sd,lw=3)=>W(''+n+'.svg',svg(w,h,pth(curve((seed(sd),K.boxPts(9,9,w-13,h-13,12,.7)),true))+box(4,4,w-13,h-13,12,lw,fill,sd+30,'',1)));
card('card',420,280,'#fff',610);card('card2',420,280,'#fff',655);card('fact',320,220,'#FFEDD6',700);card('fact2',320,220,'#FFEDD6',745);[['blue','#D6E7FF'],['red','#FFDCD8'],['green','#D9F2D1'],['purple','#E9DEFF'],['orange','#FFE6C6'],['yellow','#FFF4B8'],['plain','#fff']].forEach(([n,c],i)=>W('tile-'+n+'.svg',svg(230,76,box(4,4,221,67,8,2.3,c,820+i*17,'',.75))));{const pop=(n,w,h,fill,sd,lw,dx)=>W(''+n+'.svg',svg(w,h,pth(curve((seed(sd),K.boxPts(4+dx,4+dx,w-9-dx,h-9-dx,11,.7)),true))+box(4,4,w-9-dx,h-9-dx,11,lw,fill,sd+9,'',1)));
pop('pop-ok',320,70,'#0f7a3a',900,3.4,5);pop('pop-no',320,70,'#be123c',920,3.4,5);pop('pop-bub',200,58,'#be123c',940,3.4,4);pop('pop-card',560,440,'#fff',960,4,7);pop('pop-note',190,100,'#ffe45c',980,3,5)}
[['blue','#D6E7FF'],['red','#FFDCD8'],['green','#D9F2D1'],['purple','#E9DEFF'],['orange','#FFE6C6'],['yellow','#FFF4B8'],['lock','#fff']].forEach(([n,c],i)=>W('fc-'+n+'.svg',svg(300,270,box(4,4,291,261,12,3,c,1200+i*23,'',1))));
W('note.svg',svg(340,130,box(4,4,331,121,8,2.2,'#FFE0B8',790,'',.8)))}
W('box-ink.svg',svg(260,64,box(4,4,251,55,10,3.4,INK,27,'',.9)));
W('box-sq.svg',svg(64,64,box(4,4,55,55,10,3.2,'#fff',29,'',.8)));
W('pill.svg',svg(260,22,box(3,3,253,15,7.2,2.6,'#fff',300,'',.6)));
seed(12);const corner=(x,y,a,b)=>brush([...straight(x,y+b*26,x,y,.5),...straight(x,y,x+a*26,y,.5)],2.4);
W('corners.svg',svg(176,228,corner(5,5,1,1)+corner(171,5,-1,1)+corner(171,223,-1,-1)+corner(5,223,1,-1)));
// ---- the ground: the site's circles, redrawn so the tile has no cut edge ----
seed(700);W('ground.svg',svg(1440,1500,[[90,330,250,300,'blue',.36],[1420,265,190,240,'yellow',.5],[1480,690,300,270,'red',.3],[-10,860,220,220,'green',.36],[1400,1110,260,230,'orange',.36],[30,1310,270,170,'purple',.32],[740,1380,230,95,'blue',.24]].map(([x,y,a,b,c,o])=>pth(curve(blob(x,y,a,b,30,.02,.03),true),PAL[c],` fill-opacity="${o}"`)).join('')));
// ---- books ----
const lab=(t,x,y,s)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Bricolage Grotesque,sans-serif" font-weight="800" font-size="${s}" fill="${INK}">${t}</text>`;
function book(x,y,w,h,fill,t,sdn){const b=(k,lw)=>line(x-1,y+k,x+w+1,y+k,lw,.7);
 return box(x+1.1,y+1.2,w-2.2,h-2.4,4.2,2.6,fill,sdn,`<path fill="${INK}" fill-opacity=".17" d="M${x-2} ${y+h-12}h${w+6}v14h-${w+6}z"/><path fill="#fff" fill-opacity=".6" d="M${x+4.7} ${y+5}h2.2v${h-21}h-2.2z"/><path fill="#fff" d="M${x-2} ${y+19}h${w+6}v25h-${w+6}z"/>`+(seed(sdn+5),b(19,1.5)+b(44,1.5)+b(11.5,1.4)+b(h-17.5,1.4)+b(h-13,1.4)),.6)+(t?lab(t,x+w/2+.6,y+37.5,17):'')}
const SZ=[[28,77],[26,71],[27,74],[28,73],[27,79],[26,72],[28,77],[27,70]];
// Shelves, their colors and the letter on each spine come from tools/posters/content.js.
const SHELVES=require('../posters/content.js');
const marks=Object.fromEntries(SHELVES.map(s=>[s.slug,s.topics.map(t=>t.letter)])),COLOR=Object.fromEntries(SHELVES.map(s=>[s.slug,s.color]));
function books(slug,c,T){const m=marks[slug],per=m.length>9?Math.ceil(m.length/2):m.length,two=per<m.length;let x=4,o='',W=0,Y0=0;m.forEach((t,i)=>{if(i===per){x=4;Y0=97}const [w,h]=SZ[(i*3+slug.length)%8];o+=`<a class="bk" href="${T[i].href}" tabindex="-1"><title>${T[i].name}</title><rect x="${x-.7}" y="${Y0+86-h}" width="${w+1.4}" height="${h}" fill="#fff" fill-opacity="0"/><g class="lift">${book(x,Y0+86-h,w,h,`var(--c,${PAL[c]})`,t,100+slug.length*50+i*13)}</g></a>`;x+=w+1.5;W=Math.max(W,x)});if(two){seed(91);o+=line(0,88.5,W+4,88.5,3.6,.55)}return svg(Math.ceil(W+4),two?184:87,o,' class="books" aria-hidden="true"').replace(/ width="\d+" height="\d+"/,` style="width:${W+4}px"`)}
// ---- the map and globe on Home ----
const reg=(()=>{const s=rd('resources/fifty-states/data.js'),o={};for(const m of s.matchAll(/^\["([^"]+)", "[A-Z]{2}",.*?"(Northeast|Midwest|South|West)",\[/gm))o[m[1]]=m[2];return o})();
const RC={Northeast:'#ff9f7a',Midwest:'#ffd65c',South:'#8fdc9b',West:'#9fd3ff'};
const PATHS=JSON.parse(fs.readFileSync(R+'tools/fifty-states/paths.json'));
const thin=(p,t)=>{const o=[p[0]];for(const q of p){const l=o[o.length-1];if(Math.hypot(q[0]-l[0],q[1]-l[1])>=t)o.push(q)}return o};
function usa(){const k=.4;let under='',over='';for(const n in PATHS){const d=PATHS[n].split('Z').filter(Boolean).map(s=>thin([...s.matchAll(/(-?[\d.]+),(-?[\d.]+)/g)].map(m=>[+m[1]*k,+m[2]*k]),1.5)).filter(p=>p.length>3).map(p=>'M'+p.map(q=>f(q[0])+' '+f(q[1])).join('L')+'Z').join('');if(!d)continue;under+=d;over+=pth(d,RC[reg[n]]||'#9fd3ff')}
 return svg(440,250,`<g transform="translate(1.1 .9)"><path d="${under}" fill="${INK}" stroke="${INK}" stroke-width="5.6" stroke-linejoin="round"/></g><path d="${under}" fill="${INK}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/><g stroke="${INK}" stroke-width=".9" stroke-linejoin="round">${over}</g>`,' class="art" aria-hidden="true"').replace('viewBox="0 0 440 250" width="440" height="250"','viewBox="4 3 388 245"')}
function globe(){const w={};new Function('window',rd('resources/world-countries/globe/coarse.js'))(w);const C=new Function(rd('resources/world-countries/data.js')+';return C')(),cont={};C.forEach(c=>cont[c.code]=c.cont);
 const CC={Asia:'#ff9f7a',Europe:'#ffd65c',Africa:'#8fdc9b','North America':'#9fd3ff','South America':'#d4b6ff',Oceania:'#ffc46b'};
 const r=88,cx=120,cy=102,L0=12*Math.PI/180,B0=14*Math.PI/180;let by={};
 for(const k in w.GLOBE.c){const co=cont[k];if(!CC[co])continue;for(const ring of w.GLOBE.c[k].r){const p=[];let vis=0;for(let i=0;i<ring.length;i+=2){const l=ring[i]*Math.PI/180-L0,b=ring[i+1]*Math.PI/180,z=Math.sin(B0)*Math.sin(b)+Math.cos(B0)*Math.cos(b)*Math.cos(l);let X=Math.cos(b)*Math.sin(l),Yy=Math.cos(B0)*Math.sin(b)-Math.sin(B0)*Math.cos(b)*Math.cos(l);if(z<0){const m=Math.hypot(X,Yy)||1;X/=m;Yy/=m}else vis++;p.push([cx+X*r,cy-Yy*r])}if(!vis)continue;const q=thin(p,1.3);if(q.length<4)continue;(by[co]??=[]).push('M'+q.map(a=>f(a[0])+' '+f(a[1])).join('L')+'Z')}}
 const all=Object.values(by).flat().join('');
 seed(5);const circ=(R,a,b,n=64)=>Array.from({length:n+1},(_,i)=>{const t=a+(b-a)*i/n,q=R+noise(i/5,3)*.9;return[cx+Math.cos(t)*q,cy+Math.sin(t)*q]});
 const stand=brush(circ(r+13,-1.25,1.95),5)+line(cx,cy+r+12,cx,cy+r+30,6,.4)+brush([[cx-40,cy+r+36],[cx-22,cy+r+31],[cx,cy+r+29],[cx+22,cy+r+31],[cx+40,cy+r+36]],7);
 return svg(240,230,stand+pth(curve(circ(r,0,Math.PI*2).slice(0,-1),true),'#d7efff')+`<clipPath id="gl"><circle cx="${cx}" cy="${cy}" r="${r}"/></clipPath><g clip-path="url(#gl)"><path d="${all}" transform="translate(.6 .5)" fill="${INK}" stroke="${INK}" stroke-width="3.4" stroke-linejoin="round"/><g stroke="${INK}" stroke-width=".55">${Object.entries(by).map(([c,d])=>pth(d.join(''),CC[c])).join('')}</g></g>`+brush(circ(r,-2,-2+Math.PI*2+.08),4.6),' class="art" aria-hidden="true"')}
W('usa.svg',usa());W('globe.svg',globe());
function lens(){seed(3);const p=Array.from({length:19},(_,i)=>{const t=i/18*Math.PI*2.08;return[10+Math.cos(t)*6.6,10+Math.sin(t)*6.6]});return svg(24,24,brush(p,2.7)+line(15,15,21.5,21.5,3.4,.2),' aria-hidden="true"')}
function arrow(){seed(8);return svg(22,16,line(1.8,8,19,8,2.7,.4)+brush([[12.5,2],[16,5],[19.6,8],[16,11],[12.3,14]],2.7),' class="arrow" aria-hidden="true"')}
W('lens.svg',lens());W('arrow.svg',arrow());
// ---- put the books into the pages ----
const home=rd('index.html'),esc=t=>t.replace(/\s+/g,' ').trim();
const topics=slug=>[...home.matchAll(new RegExp('<li><a href="/reference/'+slug+'/(?:([\\w-]+)/|#([\\w-]+))"><span class="mk">([^<]+)<','g'))].map(m=>({id:m[2]||m[1],href:m[1]?`/reference/${slug}/${m[1]}/`:`/reference/${slug}/#${m[2]}`,name:esc(m[3])}));
for(const p of ['index.html',...Object.keys(COLOR).map(s=>'reference/'+s+'/index.html')]){
 const a=rd(p),b=a.replace(/<!-- books:([\w-]+) -->[\s\S]*?<!-- \/books -->/g,(_,slug)=>{const T=topics(slug);if(T.length!==marks[slug].length)throw new Error(slug+': '+T.length+' topics on Home but '+marks[slug].length+' letters in tools/posters/content.js');return `<!-- books:${slug} -->${books(slug,COLOR[slug],T)}<!-- /books -->`});
 if(a!==b)fs.writeFileSync(PUB+p,b)}
console.log('hand: drawn');
