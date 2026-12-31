// Hand-drawn shapes as SVG paths. A port of the School Widgets drawing kit (widget-kit.js) from canvas to SVG.
const INK='#1C1B1A';
let sd=1;const {floor,imul,hypot,PI,cos,sin,max,min,round}=Math;
const rnd=()=>{sd=sd+0x6d2b79f5|0;let t=imul(sd^sd>>>15,1|sd);t=t+imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const lat=Array.from({length:1024},()=>rnd()*2-1),rows=Array.from({length:256},()=>floor(rnd()*1024));
const seed=n=>{sd=1;for(const q of String(n))sd=imul(sd,16777619)^q.charCodeAt(0)};
const noise=(x,y=0)=>{const i=floor(x),j=floor(y),a=rows[j&255]+i,b=rows[j+1&255]+i;let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return(lat[a&1023]*(1-u)+lat[a+1&1023]*u)*(1-v)+(lat[b&1023]*(1-u)+lat[b+1&1023]*u)*v};
const f=n=>String(round(n*10)/10),P=a=>f(a[0])+' '+f(a[1]),mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];
function curve(pts,close,cont){const n=pts.length;let d='';if(!close){d+=(cont?'L':'M')+P(pts[0]);for(let i=1;i<n-1;i++)d+='Q'+P(pts[i])+' '+P(mid(pts[i],pts[i+1]));return d+'L'+P(pts[n-1])}
 d='M'+P(mid(pts[n-1],pts[0]));for(let i=0;i<n;i++)d+='Q'+P(pts[i])+' '+P(mid(pts[i],pts[(i+1)%n]));return d+'Z'}
// the brush: swells and thins by about a third, round ends
function brushD(pts,lw){const s=rnd()*500,a=[],b=[];let run=0;pts.forEach((q,i)=>{const u=pts[max(0,i-1)],v=pts[min(pts.length-1,i+1)],d=hypot(v[0]-u[0],v[1]-u[1])||1,nx=-(v[1]-u[1])/d,ny=(v[0]-u[0])/d;run+=d/2;const h=lw/2*(1+noise(run/24,s)*.34+noise(run/4,s+9)*.07);a.push([q[0]+nx*h,q[1]+ny*h]);b.push([q[0]-nx*h,q[1]-ny*h])});
 const r=f(lw*.47);b.reverse();return curve(a)+`A${r} ${r} 0 0 0 ${P(b[0])}`+curve(b,false,true)+`A${r} ${r} 0 0 0 ${P(a[0])}Z`}
const pth=(d,fill=INK,x='')=>`<path fill="${fill}" d="${d}"${x}/>`;
const brush=(pts,lw,c)=>pth(brushD(pts,lw),c);
const straight=(x1,y1,x2,y2,w=.6,st=6)=>{const n=max(3,round(hypot(x2-x1,y2-y1)/st)),s=rnd()*300,up=Math.abs(x2-x1)<Math.abs(y2-y1);return Array.from({length:n+1},(_,i)=>{const t=i/n,o=noise(i/5*st/4,s)*w;return[x1+(x2-x1)*t+(up?o:0),y1+(y2-y1)*t+(up?0:o)]})};
const line=(x1,y1,x2,y2,lw,w,c)=>brush(straight(x1,y1,x2,y2,w),lw,c);
function boxPts(x,y,w,h,r,wob){const s=rnd()*400,p=[],st=min(9,max(4,h/8)),add=(a,b)=>p.push([a+noise(a/34+s,b/34)*wob,b+noise(a/34,b/34+s)*wob]),side=(a,b,c,d)=>{const n=max(2,round(hypot(c-a,d-b)/st));for(let i=0;i<n;i++)add(a+(c-a)*i/n,b+(d-b)*i/n)},turn=(cx,cy,g)=>{for(let i=0;i<4;i++){const t=g+i/4*PI/2;add(cx+cos(t)*r,cy+sin(t)*r)}};
 side(x+r,y,x+w-r,y);turn(x+w-r,y+r,-PI/2);side(x+w,y+r,x+w,y+h-r);turn(x+w-r,y+h-r,0);side(x+w-r,y+h,x+r,y+h);turn(x+r,y+h-r,PI/2);side(x,y+h-r,x,y+r);turn(x+r,y+r,PI);return p}
let cid=0;
function box(x,y,w,h,r,lw,fill,sdn,inside='',wob=1){seed(sdn);const pts=boxPts(x,y,w,h,r,wob),d=curve(pts.map(([a,b])=>[a+lw*.32,b+lw*.28]),true),[a,b]=pts[0];let o=pth(d,fill);if(inside){const id='c'+sdn+'_'+(cid++);o+=`<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">${inside}</g>`}seed(sdn+1);return o+brush([...pts,[a,b-lw*.1],[a+lw,b-lw*.22]],lw)}
function shelfD(x1,x2,y,lw=5.2,sdn=90){seed(sdn);const s=rnd()*300,n=round((x2-x1)/7),h=lw/2,u=[];for(let i=n;i>=0;i--)u.push([x1+(x2-x1)*i/n,y+h+noise(i/4.5,s)*.95+noise(i,s+7)*.2]);
 return`M${f(x1)} ${f(y-h)}L${f(x2)} ${f(y-h)}Q${P([x2+h*1.25,y-h*.7])} ${P([x2+h*.9,y+h*.35])}Q${P([x2+h*.5,y+h])} ${P(u[0])}`+u.slice(1).map(q=>'L'+P(q)).join('')+`Q${P([x1-h*1.2,y+h*.8])} ${P([x1-h*.95,y-h*.1])}Q${P([x1-h*.6,y-h])} ${P([x1,y-h])}Z`}
const svg=(w,h,inner,x='')=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}"${x}>${inner}</svg>`;
const blob=(cx,cy,rx,ry,n=26,j=.022,k=0)=>Array.from({length:n},(_,i)=>{const t=i/n*PI*2,q=1+(rnd()-.5)*j+k*cos(3*t+rx);return[cx+cos(t)*rx*q,cy+sin(t)*ry*q]});
module.exports={INK,seed,rnd,noise,curve,brushD,brush,pth,straight,line,box,boxPts,shelfD,svg,blob,f,P};
