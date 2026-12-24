// 달그늘 초등학교, floors 1 and 2. Pure data and geometry rules: shared by the game, the path finder and the light baker.
// metres: x east, z south, y up. One storey is FH high, ceilings hang at CH.
export const FH=3.9,CH=3.2,TOP=19.5;
export const NAMES={lib1:'도서관 1층',hall:'중앙 홀',cwl:'1층 왼쪽 복도',cwr:'1층 오른쪽 복도',nurse:'보건실',wc1:'1층 화장실',sa:'왼쪽 계단',sc:'오른쪽 계단',lift:'엘리베이터',lib2:'도서관 2층',cafe:'식당',br:'2층 홀',cl2:'2층 왼쪽 복도',cr2:'2층 오른쪽 복도',empty:'빈 교실',art:'다목적실 1',wc2:'2층 화장실'};
// room rectangles: floor, id, x0,z0,x1,z1
export const RECTS=[[0,'lib1',0,6,19,27],[0,'hall',4.8,27,34.6,40.2],[0,'hall',34.6,31.4,41.6,40.2],[0,'cwl',8,40.2,11.2,49.2],[0,'cwr',38.4,40.2,41.6,49.2],[0,'nurse',30.4,40.2,38.4,49.2],[0,'wc1',11.2,46.2,18.4,52.2],[0,'sa',14.8,40.2,18.4,46.2],[0,'sc',41.6,35.6,48.8,40.2],[0,'lift',11.2,40.2,14.8,43.8],
 [1,'lib2',0,6,19,27],[1,'lib2',19,8,28,27],[1,'cafe',28,8,48.8,27],[1,'br',4.8,27,41.6,40.2],[1,'cl2',8,40.2,11.2,49.2],[1,'cr2',38.4,40.2,41.6,49.2],[1,'empty',0,40.2,8,49.2],[1,'art',30.4,40.2,38.4,49.2],[1,'wc2',11.2,46.2,18.4,52.2],[1,'sa',14.8,40.2,18.4,46.2],[1,'sc',41.6,35.6,48.8,40.2]];
export const roomAt=(f,x,z)=>{for(const r of RECTS)if(r[0]===f&&x>=r[2]&&x<r[4]&&z>=r[3]&&z<r[5])return r[1];return null};
export const floorOf=y=>y>FH*.55?1:0;
export const roomOf=p=>roomAt(floorOf(p.y),p.x,p.z);
const LIBV=[0,6,10,20],VOID=[11.2,27,19.4,35.6],WOOD=[19.4,27,28,35.6],ATR=[11.2,27,28,35.6];
export const HOLES=[LIBV,VOID,WOOD];
const inR=(r,x,z,e=0)=>x>=r[0]-e&&x<=r[2]+e&&z>=r[1]-e&&z<=r[3]+e;
// U shaped stairs. origin = middle of the entrance edge, dir: 0 = runs south (+z), 1 = runs east (+x); flight 1 on the local +x side
export const USTAIR=[{id:'sa',ox:16.6,oz:40.2,dir:0,w:3.6,d:6,s:1,e:4.8},{id:'sc',ox:41.6,oz:37.9,dir:1,w:4.6,d:7.2,s:1,e:5.7}];
const loc=(t,x,z)=>t.dir?[t.oz-z,x-t.ox]:[x-t.ox,z-t.oz];      // -> local x (flight side), local z (depth)
const wor=(t,a,b)=>t.dir?[t.ox+b,t.oz-a]:[t.ox+a,t.oz+b];
const uRect=(t,a0,b0,a1,b1)=>{const p=wor(t,a0,b0),q=wor(t,a1,b1);return[Math.min(p[0],q[0]),Math.min(p[1],q[1]),Math.max(p[0],q[0]),Math.max(p[1],q[1])]};
// walkable surfaces: [layer, rect, height(x,z)]
export const SURF=[];
for(const r of RECTS)if(r[0]===0&&r[1]!=='sa'&&r[1]!=='sc')for(const a of cut(r.slice(2),WOOD))SURF.push([0,a,()=>0]);
for(const r of RECTS)if(r[0]===1&&r[1]!=='sa'&&r[1]!=='sc'){let L=[r.slice(2)];for(const h of HOLES)L=L.flatMap(a=>cut(a,h));for(const a of L)SURF.push([1,a,()=>FH])}
SURF.push([0,WOOD,(x,z)=>FH*Math.min(1,Math.max(0,(35.6-z)/8.6))]);
for(const t of USTAIR){const w=t.w/2,H=FH/2,k=(b)=>Math.min(1,Math.max(0,(b-1)/(t.e-1)));
 SURF.push([0,uRect(t,-w,0,w,1),()=>0],[0,uRect(t,0,1,w,t.e),(x,z)=>H*k(loc(t,x,z)[1])],[0,uRect(t,-w,t.e,w,t.d),()=>H],[1,uRect(t,-w,1,0,t.e),(x,z)=>FH-H*k(loc(t,x,z)[1])],[1,uRect(t,-w,0,w,1),()=>FH])}
export function cut(a,h){const[x0,z0,x1,z1]=a,[p,q,r,s]=h;if(p>=x1-1e-6||r<=x0+1e-6||q>=z1-1e-6||s<=z0+1e-6)return[a];const o=[];if(q>z0)o.push([x0,z0,x1,q]);if(s<z1)o.push([x0,s,x1,z1]);const c=Math.max(z0,q),d=Math.min(z1,s);if(p>x0)o.push([x0,c,p,d]);if(r<x1)o.push([r,c,x1,d]);return o}
/** highest ground not more than a step above y; -1 when there is none */
export function ground(x,z,y,up=.5){let b=-1;for(const[,r,f]of SURF)if(inR(r,x,z,.001)){const h=f(x,z);if(h<=y+up&&h>b)b=h}return b}
// ---- doors: sliding. ax 'x' = the wall runs along x at z=c
const D=(id,f,room,ax,c,p,w=1.3,o={})=>({id,f,room,ax,c,p,w,y:f*FH,...o});
export const DOORS=[D('n1',0,'nurse','z',38.4,42.1,1.4),D('n2',0,'nurse','z',38.4,47.3,1.4),D('w1',0,'wc1','z',11.2,47.7,1.3),D('lf',0,'lift','x',40.2,13,1.6,{lift:1}),
 D('lb',1,'lib2','x',27,8,2.2),D('c1',1,'cafe','x',27,31,2.2),D('c2',1,'cafe','x',27,38.6,2.2),D('e1',1,'empty','z',8,42.1,1.4),D('e2',1,'empty','z',8,47.3,1.4),D('w2',1,'wc2','z',11.2,47.7,1.3),D('a1',1,'art','z',38.4,42.1,1.4),D('a2',1,'art','z',38.4,47.3,1.4)];
// painted-on doors of rooms that stay closed: f,ax,c,p,w,facing side
export const DUMMY=[[0,'z',8,42.1,1.4,1],[0,'z',8,47.3,1.4,1],[0,'z',41.6,43,1.3,-1],[0,'z',41.6,47.6,1.3,-1],[0,'z',34.6,29.2,1.2,-1],[1,'z',41.6,43,1.3,-1],[1,'z',41.6,47.6,1.3,-1],[1,'x',8,36,1.7,1],[1,'x',40.2,13,1.6,-1,'lift'],[1,'x',8,21.4,1.3,1]];
export const SHUT=[[0,'x',49.2,9.6,3.2,-1],[0,'x',49.2,40,3.2,-1],[1,'x',49.2,9.6,3.2,-1],[1,'x',49.2,40,3.2,-1]];
// wide openings: f,ax,c,centre,width,top
export const OPEN=[[0,'x',40.2,9.6,3.0,2.75],[0,'x',40.2,40,3.0,2.75],[1,'x',40.2,9.6,3.0,2.75],[1,'x',40.2,40,3.0,2.75],[0,'x',27,11.9,13,2.75],[0,'x',40.2,16.6,3.4,2.75],[0,'z',41.6,37.9,4.4,2.75],[1,'x',27,19.6,16.6,2.85],[1,'x',40.2,16.6,3.4,2.75],[1,'z',41.6,37.9,4.4,2.75]];
// windows: f,ax,c,from,to,sill,top,kind (ext = night outside, int = corridor glass, gate = locked glass door)
export const WINS=[];const win=(f,ax,c,s,y0,y1,k='ext')=>{for(const[a,b]of s)WINS.push([f,ax,c,a,b,y0,y1,k])};
const L6=[[.7,6],[6.6,12],[12.6,18.3]],X0=[[6.7,13],[13.6,20],[20.6,26.3]];
win(0,'x',6,L6,1.15,2.95);win(0,'z',0,X0,1.15,2.95);win(0,'z',19,[[8,13.5],[14.5,20],[21,26.3]],1.15,2.95);win(1,'x',6,L6,.9,2.75);win(1,'z',0,X0,.9,2.75);
win(0,'z',4.8,[[31.2,35.6]],.02,2.75,'gate');win(0,'z',4.8,[[27.9,30.6],[36.3,39.7]],.75,2.75);win(1,'z',4.8,[[27.7,33.2],[34,39.7]],.9,2.8);
win(0,'x',27,[[28.5,34.2]],.9,2.9);win(0,'x',40.2,[[18.9,22.1],[26.7,29.9]],.5,2.75);win(0,'x',40.2,[[22.7,26.1]],.02,2.75,'gate');
win(0,'z',30.4,[[41,44.4],[45.2,48.6]],.95,2.6);win(0,'z',18.4,[[47.4,51]],1.75,2.6);win(0,'z',18.4,[[45,45.9]],2.3,3.85);win(0,'z',48.8,[[36.2,39.6]],2.5,3.85);
win(1,'z',41.6,[[27.8,34.8]],.9,2.8);win(1,'x',40.2,[[18.9,24],[24.8,29.9]],.9,2.8);win(1,'z',0,[[41,44.4],[45.2,48.6]],.95,2.6);win(1,'z',30.4,[[41,44.4],[45.2,48.6]],.95,2.6);win(1,'z',48.8,[[9,14.4],[15,20.4],[21,26.4]],.9,2.7);win(1,'x',27,[[42.4,48]],.9,2.7);win(1,'z',18.4,[[47.4,51]],1.75,2.6);
win(0,'z',38.4,[[43.3,46.1]],1.2,2.3,'int');win(1,'z',8,[[43.3,46.1]],1.2,2.3,'int');win(1,'z',38.4,[[43.3,46.1]],1.2,2.3,'int');win(1,'x',27,[[32.7,36.9]],1,2.4,'int');win(1,'z',28,[[12,17],[19.5,24]],1,2.5,'int');win(0,'x',31.4,[[35.4,38.6]],1,2.3,'dark');
// ---- walls: f,ax,c,a,b
export const WALLS=[[0,'x',6,0,19],[0,'x',27,0,34.6],[0,'x',31.4,34.6,41.6],[0,'x',35.6,41.6,48.8],[0,'x',40.2,4.8,48.8],[0,'x',43.8,11.2,14.8],[0,'x',46.2,11.2,18.4],[0,'x',49.2,8,11.2],[0,'x',49.2,30.4,41.6],[0,'x',52.2,11.2,18.4],
 [0,'z',0,6,27],[0,'z',4.8,27,40.2],[0,'z',8,40.2,49.2],[0,'z',11.2,40.2,52.2],[0,'z',14.8,40.2,46.2],[0,'z',18.4,40.2,52.2],[0,'z',19,6,27],[0,'z',30.4,40.2,49.2],[0,'z',34.6,27,31.4],[0,'z',38.4,40.2,49.2],[0,'z',41.6,31.4,49.2],[0,'z',48.8,35.6,40.2],
 [1,'x',6,0,19],[1,'x',8,19,48.8],[1,'x',27,0,48.8],[1,'x',35.6,41.6,48.8],[1,'x',40.2,0,48.8],[1,'x',46.2,11.2,18.4],[1,'x',49.2,0,11.2],[1,'x',49.2,30.4,41.6],[1,'x',52.2,11.2,18.4],
 [1,'z',0,6,27],[1,'z',0,40.2,49.2],[1,'z',4.8,27,40.2],[1,'z',8,40.2,49.2],[1,'z',11.2,40.2,52.2],[1,'z',14.8,40.2,46.2],[1,'z',18.4,40.2,52.2],[1,'z',19,6,8],[1,'z',28,8,27],[1,'z',30.4,40.2,49.2],[1,'z',38.4,40.2,49.2],[1,'z',41.6,27,49.2],[1,'z',48.8,8,27],[1,'z',48.8,35.6,40.2]].map(([f,ax,c,a,b])=>({f,ax,c,a,b}));
// the part of 2F x 41.6..48.8, z=40.2 belongs to closed toilets, faces there are skipped because no room is found
const holesOf=w=>[...DOORS.filter(d=>d.f===w.f&&d.ax===w.ax&&Math.abs(d.c-w.c)<.01).map(d=>({a:d.p-d.w/2,b:d.p+d.w/2,y0:0,y1:2.25,k:'door'})),...OPEN.filter(o=>o[0]===w.f&&o[1]===w.ax&&Math.abs(o[2]-w.c)<.01).map(o=>({a:o[3]-o[4]/2,b:o[3]+o[4]/2,y0:0,y1:o[5],k:'open'})),...WINS.filter(o=>o[0]===w.f&&o[1]===w.ax&&Math.abs(o[2]-w.c)<.01&&o[7]!=='dark').map(o=>({a:o[3],b:o[4],y0:o[5],y1:o[6],k:o[7]}))].filter(g=>g.b>w.a&&g.a<w.b).sort((a,b)=>a.a-b.a);
// ---- furniture. P(floor,type,x,z,rot,options). rot 0 looks south (+z), PI north, PI/2 east, -PI/2 west
export const PROPS=[];const N=Math.PI,E=Math.PI/2,Wt=-Math.PI/2,P=(f,t,x,z,r=0,o={})=>PROPS.push({f,t,x,z,r,y:f*FH,...o});
let seed=5;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
P(0,'gstairs',23.7,31.3);for(const t of USTAIR)P(0,'ustair',t.ox,t.oz,t.dir?E:0,{u:t});
// 1F library
for(let i=0;i<4;i++){P(0,'wbook',11.9+i*1.95,9.3,E,{w:3.6,k:i});P(0,'wbook',11.9+i*1.95,13.9,E,{w:3.6,k:i+4})}
P(0,'curve',6.6,24.3,0,{R:2.7,s:0});P(0,'low',.42,13.4,E,{w:12.6});for(let i=0;i<5;i++)P(0,'cseat',2.4+i*1.5,6.11,0,{c:i});for(let i=0;i<3;i++)P(0,'cseat',.11,21.3+i*1.5,E,{c:i+1});
P(0,'otable',4.2,10.6,0);P(0,'otable',7.2,13.6,.3);P(0,'otable',3.9,17.0,-.2);for(const[x,z]of[[3,10],[5.5,11.2],[6,13.2],[8.5,13.9],[2.8,17.4],[5.1,16.4]])P(0,'stool',x,z);
P(0,'counter',16.2,23.6,Wt,{search:1});P(0,'pillar',10,13);P(0,'pillar',10,20);P(0,'pillar',18.75,26.75);P(0,'locker',18.55,17.2,Wt,{hide:1});P(0,'cart',13.6,17.6,.5);P(0,'plant',.6,26.4);P(0,'bin',18.4,20.5);
// 1F hall
P(0,'pillar',11.0,35.9);P(0,'pillar',28.35,35.9);P(0,'pillar',34.6,35.9);P(0,'pillar',5.05,27.25);P(0,'trophy',6.4,39.85,N);P(0,'vend',5.32,30.2,E);P(0,'sofa',31.3,27.6,0);P(0,'sofa',29.0,30.4,E);P(0,'rtable',31.2,29.6);P(0,'plant',34.1,27.6);P(0,'plant',5.35,39.6);P(0,'notice',33.4,40.07,N,{n:0});P(0,'notice',36.2,40.07,N,{n:1});P(0,'poster',7.6,40.07,N,{n:3});P(0,'locker',41.2,33.6,Wt,{hide:1});P(0,'locker',29.95,39.85,N,{hide:1});P(0,'desk',36.6,32.0,0,{search:1});P(0,'chair',37.4,32.1,.4);P(0,'ext',30.65,39.95,N);P(0,'bench',12.6,38.0,N);P(0,'bench',21,38.4,0);P(0,'plaque',13,40.08,N);P(0,'locker',11.6,39.85,N,{hide:1});
// nurse
for(let k=0;k<3;k++)P(0,'bed',31.62,41.7+k*2.5,E,{hide:k===2?1:0,k});for(let k=0;k<2;k++)P(0,'curtain',31.7,42.95+k*2.5,E);P(0,'cabinet',37.95,44.7,Wt,{search:1});P(0,'desk',35.9,48.4,N,{search:1});P(0,'chair',35.9,47.8,0);P(0,'scale',34.0,40.65,0);P(0,'locker',33.4,48.85,N,{hide:1});P(0,'cabinet',35.6,40.6,0);
// toilets on both floors
for(const f of[0,1]){for(let k=0;k<4;k++)P(f,'stall',17.65-k*1.48,51.12,N,{hide:k!==2,k});P(f,'sinks',15.6,46.55,0);P(f,'bucket',11.75,51.7);P(f,'mop',11.6,51.2)}
// wing corridors
P(0,'locker',8.4,44.7,E,{hide:1});P(0,'bench',10.85,44.4,Wt);P(0,'ext',10.95,42.2,Wt);P(0,'locker',41.25,45.4,Wt,{hide:1});P(0,'plant',38.85,48.7);P(0,'cubby',41.2,41.3,Wt,{c:1,search:1});
P(1,'locker',10.85,44.2,Wt,{hide:1});P(1,'fount',8.4,44.7,E);P(1,'cubby',41.25,45.0,Wt,{c:0,search:1});P(1,'cubby',41.25,45.85,Wt,{c:2});P(1,'locker',38.75,48.7,E,{hide:1});P(1,'ext',10.95,48.8,Wt);
// 2F library
for(let i=0;i<3;i++){P(1,'wbook',21.2+i*2.35,10.7,E,{w:3.2,k:i});P(1,'wbook',21.2+i*2.35,15.0,E,{w:3.2,k:i+3})}
P(1,'curve',14.6,23.6,.0,{R:2.6,s:1});P(1,'otable',14.6,23.4,.2);P(1,'otable',22.6,20.6,0);P(1,'otable',25.4,23.4,.4);for(const[x,z]of[[21.4,20.2],[23.7,21.1],[24.4,24],[26.4,22.9]])P(1,'stool',x,z);P(1,'counter',13.6,8.6,0,{search:1});P(1,'low',14.4,6.42,0,{w:8.4});P(1,'low',27.55,18,Wt,{w:3.4});P(1,'locker',19.55,8.35,0,{hide:1});P(1,'locker',.45,21.2,E,{hide:1});P(1,'low',5.2,26.6,N,{w:4.6});P(1,'pillar',10.3,20.3);P(1,'pillar',19,8.3);P(1,'pillar',18.8,26.75);P(1,'pillar',10.3,13);
P(1,'rail',10.05,13,E,{w:14});P(1,'rail',5,20.05,0,{w:10});P(1,'rail',15.3,26.95,0,{w:8.2});P(1,'cart',17.6,14.2,1.2);
// 2F bridge and lounge
P(1,'rail',11.15,31.3,E,{w:8.6});P(1,'rail',19.6,35.65,0,{w:16.8});P(1,'rail',28.05,31.3,E,{w:8.6});P(1,'rail',19.4,31.3,E,{w:8.6});
P(1,'pillar',11.0,35.9);P(1,'pillar',28.35,35.9);P(1,'pillar',34.6,35.9);P(1,'sofa',41.1,31.2,Wt);P(1,'rtable',39.4,31.2);P(1,'sofa',34.8,34.6,N);P(1,'plant',41.2,27.6);P(1,'plant',28.6,27.5);P(1,'locker',35.2,27.4,0,{hide:1});P(1,'bench',21,39.8,N);P(1,'bench',26,39.8,N);P(1,'notice',33.4,40.07,N,{n:2});P(1,'trophy',36.4,39.85,N);P(1,'locker',5.25,39.6,E,{hide:1});P(1,'plant',5.3,28.0);P(1,'notice',6.4,40.07,N,{n:4});P(1,'ext',30.0,39.95,N);
// cafeteria
for(let i=0;i<3;i++)for(let j=0;j<4;j++)if(!(i===1&&(j===1||j===2))&&!(i===2&&j===0))P(1,'lunch',32.4+i*6,11.4+j*4.1,0);
P(1,'servery',41.6,9.3,0,{w:6});P(1,'hatch',41.6,8.1,0);P(1,'trays',33.0,8.6,0,{search:1});P(1,'locker',48.35,26.2,Wt,{hide:1});P(1,'locker',28.5,9.2,E,{hide:1});P(1,'bin',29.0,26.3);P(1,'bin',29.7,26.3);P(1,'clock',28.1,18.2,E);P(1,'notice',30.6,8.07,0,{n:5});
// empty classroom (the class of the opening scene), desks around the pen game
P(1,'board',4,40.32,0);P(1,'podium',1.6,41.2,0,{search:1});P(1,'clock',7.0,40.3,0);P(1,'desk',3.55,44.7,0,{ring:1});P(1,'desk',4.25,44.7,0,{ring:1});P(1,'chair',3.55,44.05,0);P(1,'chair',4.25,44.05,0);P(1,'chair',3.55,45.35,N);P(1,'chair',4.25,45.35,N);
for(const[x,z]of[[1.1,42.8],[1.1,44.6],[1.1,46.4],[6.9,43.0],[6.6,45.7],[2.4,47.2],[5.3,47.3]]){P(1,'desk',x,z,(rnd()-.5)*.3,{search:rnd()>.6?1:0});if(rnd()>.25)P(1,'chair',x+(rnd()-.5)*.2,z+.62,N+(rnd()-.5)*.5)}
for(let k=0;k<7;k++)P(1,'cubby',1.0+k*.82,48.93,N,{c:k%3,search:k===2?1:0});P(1,'locker',7.1,48.8,N,{hide:1});
// multipurpose room used as the art store
for(let i=0;i<2;i++)for(let j=0;j<2;j++){P(1,'table',32.7+i*3.1,42.7+j*2.9,0);P(1,'stool',32.2+i*3.1,43.55+j*2.9);P(1,'stool',33.3+i*3.1,41.9+j*2.9)}
P(1,'easel',31.1,41.0,.7);P(1,'easel',31.0,44.6,1.3);P(1,'easel',37.5,44.7,-1.5);P(1,'bust',31.0,47.5,1.2);P(1,'bust',31.0,48.5,.9);P(1,'bust',37.8,40.9,-.8);P(1,'shelf',34.5,48.92,N,{w:3,search:1});P(1,'locker',37.2,48.85,N,{hide:1});
// signs: text, floor, x,z, rot
export const SIGNS=[['보건실',0,38.4,42.1,E],['화장실',0,11.2,46.7,Wt],['행정실',0,8,42.1,E],['경비실',0,36.9,31.4,0],['도서관',0,8.2,27,0],['화장실',0,41.6,42.2,Wt],['도서관',1,8,27,0],['식당',1,31,27,0],['식당',1,38.6,27,0],['1학년',1,8,42.1,E],['화장실',1,11.2,46.7,Wt],['다목적실',1,38.4,42.1,E],['화장실',1,41.6,42.2,Wt]];
// save points, a small desk each: room, floor, x,z of the desk, r = where the writer stands, name, [width of the lit wall, distance to it]. Outside every haunt
export const SAVES=[['lib1',0,10,20.57,0,'1층 도서관',[.6,.265]],['hall',0,28.35,36.47,0,'중앙 홀',[.6,.265]],['hall',0,5.17,37.7,E,'현관 앞',[2.3,.26]],['cwr',0,40.3,48.82,N,'1층 오른쪽 복도',[2.3,.2]],['lib2',1,1.95,26.63,N,'2층 도서관',[2.3,.26]],['br',1,23.4,39.83,N,'2층 난간 앞',[2.3,.26]],['cl2',1,10.84,41.9,Wt,'2층 왼쪽 복도',[2.3,.26]],['cafe',1,28.37,22.2,E,'식당',[2.3,.26]]];
// lamps for the baker, drawn as small glowing things: x,y,z, colour, power, kind, rot
const G=[.1,1,.45],R=[1,.1,.05];
export const LAMPS=[[16.6,2.55,39.95,G,8,'exit',N],[41.35,2.55,37.9,G,8,'exit',Wt],[9.6,2.55,40.0,G,6,'exit',N],[5.1,2.95,33.4,G,8,'exit',E],[16.6,6.45,39.95,G,8,'exit',N],[41.35,6.45,37.9,G,8,'exit',Wt],[24.4,2.95,39.95,G,6,'exit',N],
 [5.95,1.3,30.2,[.45,.75,1],11,'vend'],[13,1.35,39.8,[1,.72,.4],5,'lift'],[16.0,1.45,23.6,[1,.62,.25],7,'desk'],[14.6,6.1,23.4,[1,.70,.38],10,'pend'],[41.6,5.15,8.7,[1,.55,.22],14,'hatch'],[14.6,2.75,49.2,[.65,.85,.75],5.5,'tube'],[14.6,6.65,49.2,[.55,.8,.75],3.2,'tube'],[36.0,2.6,47.5,[.75,.9,1],3.2,'tube'],
 [8.2,1.75,41.1,R,3,'alarm',E],[41.4,1.75,44.2,R,3,'alarm',Wt],[8.2,5.65,48.6,R,3,'alarm',E],[41.4,5.65,46.9,R,3,'alarm',Wt],[29.4,5.65,27.15,R,3,'alarm',0],[18.8,1.75,22.6,R,2.4,'alarm',Wt],[13,2.95,42,[1,.82,.62],5,'cab'],[37.2,6.75,20,[.55,.72,.95],7,'tube'],[31.05,6.45,26.75,G,7,'exit',N],[19.6,18.6,31.3,[.62,.80,1.12],420,'moon']];
// ---- collision boxes {x0,z0,x1,z1,y0,y1,k}
export const FOOT={desk:[.68,.48,.74],chair:[.4,.4,.8],podium:[.7,.5,1.1],cubby:[.8,.42,1],locker:[.62,.56,1.95],sinks:[4.2,.62,.85],bucket:[.32,.32,.3],bed:[1,2.05,.6],curtain:[.08,2.1,2.1],cabinet:[1.1,.45,1.9],scale:[.4,.4,1.4],table:[1.7,.9,.76],stool:[.34,.34,.48],easel:[.6,.5,1.5],bust:[.4,.4,1.5],shelf:[3,.4,1.9],wbook:[4,.62,1.75],low:[4,.42,.95],rtable:[1.1,1.1,.45],otable:[1.9,1,.72],counter:[2.6,.7,1],trophy:[1.6,.45,1.9],sofa:[1.9,.8,.8],plant:[.45,.45,1.3],vend:[1,.8,1.85],lunch:[3.2,1.5,.76],servery:[4,.8,1],bin:[.5,.5,.8],ext:[.26,.26,.6],bench:[1.7,.42,.45],fount:[1.8,.5,.95],pillar:[.62,.62,3.9],rail:[4,.1,1.15],trays:[1.5,.5,1.2],cart:[.9,.5,1],cseat:[1.2,.9,1.2],stall:[0,0,0]};
export function buildCollision(){
 const B=[],add=(f,x0,z0,x1,z1,h=3.9,k='wall',y=f*FH,o)=>B.push({x0:Math.min(x0,x1),z0:Math.min(z0,z1),x1:Math.max(x0,x1),z1:Math.max(z0,z1),y0:y,y1:y+h,k,...o});
 for(const w of WALLS){let p=w.a;const X=w.ax==='x';for(const g of[...holesOf(w).filter(h=>h.k==='door'||h.k==='open'),{a:w.b,b:w.b}]){if(g.a>p+.01)X?add(w.f,p,w.c-.1,g.a,w.c+.1):add(w.f,w.c-.1,p,w.c+.1,g.a);p=Math.max(p,g.b)}}
 for(const s of SHUT)add(s[0],s[3]-1.7,s[2]-.15,s[3]+1.7,s[2]+.05);
 // the grand stairs: solid sides, open at the bottom only
 add(0,19.3,27,19.5,35.5,4.9);add(0,27.9,27,28.1,35.5,4.9);
 for(const t of USTAIR){const w=t.w/2;const b=(a0,b0,a1,b1,y,h)=>{const r=uRect(t,a0,b0,a1,b1);add(0,...r,h,'wall',y)};b(-w,1,-.0,1.12,0,3.0);b(-.06,1,.06,t.e,0,4.9);b(0,.96,w,1.06,FH,3)}
 for(const[,f,x,z,r]of SAVES){const s=Math.abs(Math.sin(r))>.5,w=s?.21:.31,d=s?.31:.21;add(f,x-w,z-d,x+w,z+d,.76,'prop')}
 for(const p of PROPS){const y=p.y;if(p.t==='stall'){const x=p.x,z=p.z;add(p.f,x-.75,z-.95+.2,x-.70,z+.95,2.1,'prop');if(p.k===3)add(p.f,x-.78-.0,z-.75,x-.73,z+.95,2.1,'prop');if(p.k===0)add(p.f,x+.70,z-.75,x+.75,z+.95,2.1,'prop');add(p.f,x-.3,z+.3,x+.3,z+.95,.5,'prop');continue}
  if(p.t==='curve'){for(let i=0;i<13;i++){const a=Math.PI+.18+i*(Math.PI-.36)/12,q=p.r;const lx=Math.cos(a)*p.R,lz=Math.sin(a)*p.R,x=p.x+lx*Math.cos(q)+lz*Math.sin(q),z=p.z-lx*Math.sin(q)+lz*Math.cos(q);add(p.f,x-.34,z-.34,x+.34,z+.34,.85,'prop')}continue}
  const f=FOOT[p.t];if(!f)continue;const w=p.w||f[0],d=f[1],c=Math.abs(Math.cos(p.r)),s=Math.abs(Math.sin(p.r)),W=w*c+d*s,Dd=w*s+d*c;add(p.f,p.x-W/2,p.z-Dd/2,p.x+W/2,p.z+Dd/2,f[2],p.hide?'hide':'prop',y)}
 return B}
// ---- lightmapped quads: origin o, edges u,v (metres), material; normal = u x v; r = room rect used to keep samples inside
const FL={lib1:'vinyl',lib2:'vinyl',hall:'terrazzo',br:'terrazzo',cwl:'terrazzo',cwr:'terrazzo',cl2:'terrazzo',cr2:'terrazzo',cafe:'terrazzo',nurse:'vinyl',wc1:'tile',wc2:'tile',empty:'wood',art:'wood',sa:'terrazzo',sc:'terrazzo',lift:'vinyl'};
const WL={wc1:'wtile',wc2:'wtile',hall:'panel',br:'panel',lib1:'panel',lib2:'panel',cafe:'brick',lift:'trim'},CL={lib1:'slat',lib2:'slat',hall:'slat',br:'slat',cafe:'slat'};
const yard=(x,z)=>x>18.4&&x<30.4&&z>40.2&&z<60;
export function buildQuads(){
 const Q=[],q=(o,u,v,m)=>Q.push({o,u,v,m});
 const flat=(r,y,m,up)=>up?q([r[0],y,r[3]],[r[2]-r[0],0,0],[0,0,r[1]-r[3]],m):q([r[0],y,r[1]],[r[2]-r[0],0,0],[0,0,r[3]-r[1]],m);
 for(const[f,id,...r]of RECTS){const y=f*FH;if(id==='sa'||id==='sc'){const t=USTAIR.find(t=>t.id===id),w=t.w/2;if(f===0)flat(uRect(t,-w,0,w,1),0,FL[id],1);else flat(r,FH+CH,'ceil',0);continue}
  let fl=[r],ce=[r];for(const h of HOLES){if(f===1)fl=fl.flatMap(a=>cut(a,h));else ce=ce.flatMap(a=>cut(a,h))}if(f===0)fl=fl.flatMap(a=>cut(a,WOOD));if(f===1)ce=ce.flatMap(a=>cut(a,ATR));
  if(id==='lib1'){flat([0,6,10,27],0,'wood',1);flat([10,6,19,27],0,'vinyl',1)}else for(const a of fl)flat(a,y,FL[id],1);
  for(const a of ce)flat(a,y+CH,CL[id]||'ceil',0)}
 flat([18.4,40.2,30.4,56],-.03,'terrazzo',1);
 const T=.1,vert=(X,s,c,a,b,y0,y1,m)=>{if(b-a<.005||y1-y0<.005)return;const h=[0,y1-y0,0];X?s>0?q([a,y0,c],[b-a,0,0],h,m):q([b,y0,c],[a-b,0,0],h,m):s>0?q([c,y0,b],[0,0,a-b],h,m):q([c,y0,a],[0,0,b-a],h,m)};
 for(const w of WALLS){const X=w.ax==='x',B=w.f*FH,holes=holesOf(w);
  for(const s of[-1,1]){const cs=new Set([w.a,w.b]);const ed=r=>{if(X){cs.add(r[0]);cs.add(r[2])}else{cs.add(r[1]);cs.add(r[3])}};for(const r of RECTS)if(r[0]===w.f)ed(r.slice(2));if(w.f===0)HOLES.forEach(ed);
   const c=[...cs].filter(v=>v>=w.a-.001&&v<=w.b+.001).sort((a,b)=>a-b);
   for(let i=0;i<c.length-1;i++){const a=c[i],b=c[i+1];if(b-a<.02)continue;const m0=(a+b)/2,px=X?m0:w.c+s*.2,pz=X?w.c+s*.2:m0,k=roomAt(w.f,px,pz)||(yard(px,pz)?'yard':null);if(!k)continue;const vo=w.f===0&&(HOLES.some(h=>inR(h,px,pz))||k==='sa'||k==='sc'),H=vo||k==='yard'?FH:CH,m=k==='yard'?'brick':WL[k]||'paint',cc=w.c+s*T;
    let p=a;for(const h of holes.filter(h=>h.b>a&&h.a<b)){const ha=Math.max(a,h.a),hb=Math.min(b,h.b);vert(X,s,cc,p,ha,B,B+H,m);vert(X,s,cc,ha,hb,B,B+h.y0,m);vert(X,s,cc,ha,hb,B+Math.min(h.y1,H),B+H,m);p=hb}vert(X,s,cc,p,b,B,B+H,m)}}
  for(const h of holes){const c0=w.c-T,c1=w.c+T,V=(o,u,v)=>q(o,u,v,'trim'),y0=B+h.y0,H=h.y1-h.y0;
   if(X){V([h.a,y0,c1],[0,0,-2*T],[0,H,0]);V([h.b,y0,c0],[0,0,2*T],[0,H,0]);V([h.a,y0+H,c0],[h.b-h.a,0,0],[0,0,2*T]);if(h.y0>.05)V([h.a,y0,c1],[h.b-h.a,0,0],[0,0,-2*T])}
   else{V([c0,y0,h.a],[2*T,0,0],[0,H,0]);V([c1,y0,h.b],[-2*T,0,0],[0,H,0]);V([c0,y0+H,h.a],[2*T,0,0],[0,0,h.b-h.a]);if(h.y0>.05)V([c0,y0,h.b],[2*T,0,0],[0,0,h.a-h.b])}}}
 // slab edges around the holes, then the light shaft above the hall
 vert(false,-1,10,6,20,CH,FH,'panel');vert(true,-1,20,0,10,CH,FH,'panel');vert(false,1,11.2,27.1,35.6,CH,FH,'panel');vert(true,-1,35.6,11.2,28,CH,FH,'panel');vert(false,-1,28,27.1,35.6,CH,FH,'panel');
 const y=FH+CH;for(let k=0;k<4;k++){const a=k?FH*(k+1)+1.1:y,b=k<3?FH*(k+2)+1.1:TOP,m=k===0?'panel':'paint';for(const[X,s,c,p,r]of[[true,1,27,11.2,28],[true,-1,35.6,11.2,28],[false,1,11.2,27,35.6],[false,-1,28,27,35.6]]){if(k===0)vert(X,s,c,p,r,y,FH*2+1.1,'panel');else{vert(X,s,c,p,r,a,Math.min(TOP,a+2.8),'paint');if(a+2.8<TOP)vert(X,s,c,p,r,a+2.8,Math.min(TOP,b),'panel')}}}
 // stairs: treads and risers in the lightmap, the grand flight in wood
 {const n=24,h=FH/n,d=8.6/n;for(let i=0;i<n;i++){const z=35.6-i*d,y=h*(i+1);q([19.45,y,z],[8.5,0,0],[0,0,-d],'wood');q([19.45,y-h,z],[8.5,0,0],[0,h,0],'wood');q([19.45,0,z-d],[0,0,d],[0,y,0],'panel');q([27.95,0,z],[0,0,-d],[0,y,0],'panel')}}
 for(const t of USTAIR){const w=t.w/2-.1,n=12,h=FH/2/n,d=(t.e-1)/n,ex=t.dir?[0,0,-1]:[1,0,0],ez=t.dir?[1,0,0]:[0,0,1],at=(a,y,b)=>{const p=wor(t,a,b);return[p[0],y,p[1]]},k=(v,s)=>v.map(c=>c*s),M='terrazzo';
  const up=(a0,b0,a1,b1,y,m)=>q(at(a0,y,b0),k(ez,b1-b0),k(ex,a1-a0),m),dn=(a0,b0,a1,b1,y,m)=>q(at(a0,y,b0),k(ex,a1-a0),k(ez,b1-b0),m),front=(a0,a1,b,y0,y1,m)=>q(at(a1,y0,b),k(ex,a0-a1),[0,y1-y0,0],m),back=(a0,a1,b,y0,y1,m)=>q(at(a0,y0,b),k(ex,a1-a0),[0,y1-y0,0],m),right=(a,b0,b1,y0,y1,m)=>q(at(a,y0,b1),k(ez,b0-b1),[0,y1-y0,0],m),left=(a,b0,b1,y0,y1,m)=>q(at(a,y0,b0),k(ez,b1-b0),[0,y1-y0,0],m);
  for(let i=0;i<n;i++){const y=h*(i+1),b=1+i*d;up(.06,b,w,b+d,y,M);front(.06,w,b,y-h,y,M);const Y=FH/2+y,c=t.e-i*d;up(-w,c-d,-.06,c,Y,M);back(-w,-.06,c,Y-h,Y,M)}
  up(-w,t.e,w,t.d-.1,FH/2,M);up(-w,.1,w,1,FH,M);dn(-w,.1,w,1,FH-.3,'ceil');back(.06,w,1,FH-.3,FH,'paint');front(-w,-.06,1,0,FH-.3,'paint');
  right(.06,1,t.e,0,FH+1,'paint');left(-.06,1,t.e,FH/2,FH+1,'paint');back(-.06,.06,t.e,FH/2,FH+1,'trim');front(-.06,.06,1,0,FH+1,'trim');up(-.06,1,.06,t.e,FH+1,'trim');
  {const a=at(.06,FH-.3,1),b=at(.06,FH*1.5-.3,t.e);q(a,k(ex,w-.06),b.map((v,i)=>v-a[i]),'ceil')}back(.06,w,t.e,FH*1.5-.3,FH+CH,'paint')}
 return Q}
// ---- ghosts. spot = fixed haunt; roam = picks one of the free spots every game
export const START=[14.2,0,37.6],LIFT={x:13,z:40.2};
export const SPOTS={nurse:{x:36.6,z:43.2,f:0,r:-1.2,c:[34.4,44.7],rad:6.2,room:'nurse'},wc1:{x:13.3,z:49.4,f:0,r:-1.6,c:[14.6,49],rad:5.2,room:'wc1'},stack:{x:14.8,z:16.6,f:0,r:-2.2,c:[14,14.5],rad:8,room:'lib1'},cwl:{x:9.6,z:47.8,f:0,r:N,c:[9.6,45],rad:6.5,room:'cwl'},cafe:{x:44.6,z:21.4,f:1,r:-2.2,c:[39.5,18],rad:9,room:'cafe'},empty:{x:5.6,z:46.6,f:1,r:-2.6,c:[4,44.7],rad:6.2,room:'empty'},lounge:{x:37.4,z:30.4,f:1,r:-1.2,c:[35.4,33],rad:8,room:'br'},cr2:{x:40.1,z:47.9,f:1,r:N,c:[40,44.5],rad:6.5,room:'cr2'}};
