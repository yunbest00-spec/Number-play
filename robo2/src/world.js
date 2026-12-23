export const K=.6,H=Math.SQRT1_2;
export const uv=(u,v)=>[(u-v)*H,(u+v)*H];
export const toUV=(x,y)=>[(x+y)*H,(y-x)*H];
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.ceil(w));c.height=Math.max(1,Math.ceil(h));return c};
const RES=1.6,CH=480;
export const THEMES={
 snow:{like:'port',road:'#8fa6c4',road2:'#7f97b8',walk:'#b4c8e0',curb:'#e8f4ff',line:'#ffffff',void:['#16304e','#3a6a96'],low:'sea',glow:'150,225,255',glow2:'255,230,170',grade:['rgba(150,215,255,.16)','rgba(20,50,100,.26)'],b:['#5a7ca4','#6d8db4','#4c6a94'],win:['#ffe6a3','#c8f4ff'],hB:[90,200],sign:['눈꽃산장','스키장','제설본부','미끄럼주의']},
 storm:{like:'alien',road:'#3a4368',road2:'#323a5e',walk:'#4c578a',curb:'#ffe14a',line:'#ffe14a',void:['#0c1430','#33407a'],low:'space',glow:'255,225,90',glow2:'120,170,255',grade:['rgba(120,140,255,.12)','rgba(8,12,50,.32)'],b:['#39447a','#2f3a6c','#4a5590'],win:['#fff1a0','#a8d0ff'],hB:[160,340],sign:['번개주의','발전실','고압선','탑 입구']},
 desert:{like:'road',road:'#9a7a52',road2:'#8c6d48',walk:'#b8956a',curb:'#e0c08a',line:'#f3dca0',void:['#5a3a20','#a8743c'],low:'park',lowc:['#a87c48','#94683a','#b98c56'],glow:'255,210,120',glow2:'255,140,80',grade:['rgba(255,200,110,.14)','rgba(90,40,10,.26)'],b:['#a07a50','#8a6440','#b08a5c'],win:['#ffe6a3','#5a3a20'],hB:[70,170],sign:['오아시스','발전소','모래조심','낙타길']},
 volcano:{like:'plant',road:'#40302e',road2:'#362826',walk:'#54393a',curb:'#ff7a3a',line:'#ff9a4a',void:['#4a0c06','#b8380e'],low:'lava',glow:'255,90,30',glow2:'255,200,80',grade:['rgba(255,90,30,.18)','rgba(70,8,10,.30)'],b:['#4a3232','#5a3a34','#3c2a30'],win:['#ff9a3a','#ff5a2a'],hB:[110,260],sign:['화산연구소','대피소','용암주의','열기조심']},
 core:{like:'alien',road:'#26304a',road2:'#1f2840',walk:'#38466a',curb:'#5affea',line:'#5affea',void:['#04060f','#12203c'],low:'space',glow:'90,255,234',glow2:'255,80,140',grade:['rgba(90,255,234,.10)','rgba(4,8,30,.34)'],b:['#26365a','#1f2c4c','#34466e'],win:['#5affea','#ff5a9a'],hB:[180,360],sign:['✦','⌬','⟁']},
 city:{road:'#3b4058',road2:'#343950',walk:'#565b78',curb:'#8b90ad',line:'#e9e2c8',void:['#1b1a36','#2c2250'],low:'park',glow:'255,170,90',glow2:'90,190,255',grade:['rgba(255,140,80,.10)','rgba(40,20,110,.26)'],b:['#4a4a78','#3d4e7e','#5a456f','#38567a','#6a4a62'],win:['#ffd98a','#ffbf6b','#9fe8ff','#fff1c9'],hB:[150,330],sign:['별빛마트','로봇정비','빵굽는집','하늘서점','치킨왕국','꽃과나무','24시편의']},
 road:{road:'#373c47',road2:'#303540',walk:'#4c515e',curb:'#a9a27c',line:'#f6c945',void:['#101a30','#1c3050'],low:'citylow',glow:'255,205,110',glow2:'255,90,80',grade:['rgba(80,140,255,.10)','rgba(8,14,50,.30)'],b:['#39506e','#2f4a66','#445a74'],win:['#ffe6a3','#b8e4ff'],hB:[60,150],sign:['1km 터널','휴게소','세종 방면','안전운전']},
 port:{road:'#505a62',road2:'#475159',walk:'#5f6a72',curb:'#d0b04a',line:'#f3d35a',void:['#0c3448','#0f5470'],low:'sea',glow:'120,230,255',glow2:'255,190,90',grade:['rgba(90,220,230,.10)','rgba(6,40,70,.24)'],b:['#7a4a3c','#3c6c80','#7a6a3a','#4b5f56'],win:['#ffe6a3','#8ff'],hB:[90,190],sign:['제3부두','냉동창고','수산시장','출입통제']},
 plant:{road:'#453f42',road2:'#3b3639',walk:'#58494a',curb:'#c9803a',line:'#ffb03a',void:['#3a0f0c','#8a2a0e'],low:'lava',glow:'255,120,50',glow2:'255,210,90',grade:['rgba(255,120,40,.14)','rgba(60,10,20,.26)'],b:['#5b4a4a','#4a4d5b','#6a5040'],win:['#ffb45a','#ff7a3a'],hB:[140,280],sign:['고온주의','제철소','동력실','위험구역']},
 alien:{road:'#3a3154',road2:'#322a4a',walk:'#4b3c70',curb:'#b05cff',line:'#c56bff',void:['#0d0720','#2a1050'],low:'space',glow:'200,90,255',glow2:'90,255,190',grade:['rgba(190,80,255,.12)','rgba(20,6,60,.28)'],b:['#3f2c66','#2f2a5e','#54307a'],win:['#ff6bff','#8affc8'],hB:[160,340],sign:['✦','⌬','⟁']},
};
let noise;function noiseTile(){if(noise)return noise;const c=noise=cv(256,256),g=c.getContext('2d'),r=rng(7);
  for(let i=0;i<2600;i++){g.fillStyle=r()<.5?`rgba(255,255,255,${r()*.07})`:`rgba(0,0,0,${r()*.13})`;const s=1+r()*2.4;g.fillRect(r()*256,r()*256,s,s)}
  for(let i=0;i<14;i++){const x=r()*256,y=r()*256,R=20+r()*50,q=g.createRadialGradient(x,y,0,x,y,R);const w=r()<.5;q.addColorStop(0,w?'rgba(255,255,255,.035)':'rgba(0,0,0,.09)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,256,256)}return c}
const shade=(hex,f)=>{const n=parseInt(hex.slice(1),16);const g=x=>Math.max(0,Math.min(255,Math.round(f<0?x*(1+f):x+(255-x)*f)));return`rgb(${g(n>>16)},${g(n>>8&255)},${g(n&255)})`};
export class World{
  constructor(theme,areas,seed){this.t=THEMES[theme];this.name=theme;this.like=THEMES[theme].like||theme;this.W=800;this.areaL=980;this.L=areas*this.areaL+120;this.ch=new Map();this.seed=seed;this.r=rng(seed);const r=this.r;
    this.deco=[];
    for(let u=60;u<this.L;u+=46+r()*70){const k=r();const v=30+r()*(this.W-60);this.deco.push({u,v,k:k<.34?'crack':k<.5?'puddle':k<.62?'manhole':k<.8?'patch':'scorch',s:.7+r()*.9,a:r()*6.3,q:Math.floor(r()*1e6)})}
    this.lamps=[];for(let u=120;u<this.L+200;u+=330)this.lamps.push(u);
    this.bld=[];let u=-420;let i=0;while(u<this.L+500){const du=150+r()*130,dv=130+r()*60;this.bld.push(this.mkBld(u,-46-dv,du-14,dv,this.t.hB[0]+r()*(this.t.hB[1]-this.t.hB[0]),i++));u+=du}
  }
  ground(g){const t=this.t,W=this.W,r=rng(this.seed+5);const L0=-900,L1=this.L+900;
    // g is in uv space here
    const p=g.createPattern(noiseTile(),'repeat');
    const rect=(u,v,a,b,c,n=1)=>{g.fillStyle=c;g.fillRect(u,v,a,b);if(n){g.fillStyle=p;g.fillRect(u,v,a,b)}};
    rect(L0,-900,L1-L0,860,t.void[0],0);
    rect(L0,-300,L1-L0,300,t.walk);
    // paving seams on the walk
    g.strokeStyle='rgba(0,0,0,.22)';g.lineWidth=1.5;g.beginPath();for(let u=L0;u<L1;u+=44){g.moveTo(u,-46);g.lineTo(u,0)}g.moveTo(L0,-23);g.lineTo(L1,-23);g.stroke();
    rect(L0,0,L1-L0,W,t.road);
    const q=g.createLinearGradient(0,0,0,W);q.addColorStop(0,'rgba(0,0,0,.35)');q.addColorStop(.12,'rgba(0,0,0,0)');q.addColorStop(.8,'rgba(255,255,255,.03)');q.addColorStop(1,'rgba(0,0,0,.25)');g.fillStyle=q;g.fillRect(L0,0,L1-L0,W);
    // slabs / lanes
    if(this.like==='alien'){g.lineWidth=2;for(let u=L0;u<L1;u+=112)for(let v=0;v<W;v+=112){const off=((u/112)&1)*56;g.strokeStyle='rgba(190,90,255,.20)';hex(g,u,v+off,60);if(r()<.12){g.fillStyle='rgba(200,90,255,.16)';g.fill()}}}
    else if(this.like==='port'||this.like==='plant'){g.strokeStyle='rgba(0,0,0,.28)';g.lineWidth=3;g.beginPath();for(let u=L0;u<L1;u+=140){g.moveTo(u,0);g.lineTo(u,W)}for(let v=140;v<W;v+=140){g.moveTo(L0,v);g.lineTo(L1,v)}g.stroke();
      g.strokeStyle='rgba(255,255,255,.06)';g.lineWidth=1.5;g.beginPath();for(let u=L0+3;u<L1;u+=140){g.moveTo(u,0);g.lineTo(u,W)}g.stroke();
      for(let u=-840;u<L1;u+=26){g.fillStyle=(u/26&1)?'#1d1d1f':t.line;g.beginPath();for(const v of[8,W-22]){g.moveTo(u,v);g.lineTo(u+26,v);g.lineTo(u+16,v+13);g.lineTo(u-10,v+13)}g.globalAlpha=.75;g.fill();g.globalAlpha=1}}
    else{g.fillStyle=t.line;g.globalAlpha=.82;g.fillRect(L0,16,L1-L0,5);g.fillRect(L0,W-22,L1-L0,5);
      for(let u=L0;u<L1;u+=120){g.fillRect(u,W/3-3,62,6);g.fillRect(u,W*2/3-3,62,6)}
      if(this.like==='city')for(let a=this.areaL;a<this.L;a+=this.areaL)for(let v=30;v<W-30;v+=36)g.fillRect(a-105,v,74,19);
      if(this.like==='road')for(let u=300;u<L1;u+=620){for(const v of[W/6,W/2,W*5/6]){g.beginPath();g.moveTo(u+56,v);g.lineTo(u+22,v-16);g.lineTo(u+22,v-5);g.lineTo(u-40,v-5);g.lineTo(u-40,v+5);g.lineTo(u+22,v+5);g.lineTo(u+22,v+16);g.fill()}}
      g.globalAlpha=1}
    for(const d of this.deco){g.save();g.translate(d.u,d.v);g.rotate(d.a);g.scale(d.s,d.s);const z=rng(d.q);
      if(d.k==='crack'){g.strokeStyle='rgba(0,0,0,.5)';g.lineWidth=2.4;for(let j=0;j<4;j++){g.beginPath();g.moveTo(0,0);let x=0,y=0,a=j*1.6+z();for(let i=0;i<5;i++){a+=(z()-.5)*1.1;x+=Math.cos(a)*13;y+=Math.sin(a)*13;g.lineTo(x,y)}g.stroke()}
        if(this.like==='plant'||this.like==='alien'){g.strokeStyle=`rgba(${t.glow},.8)`;g.lineWidth=1.1;g.stroke()}}
      else if(d.k==='puddle'){const G=g.createRadialGradient(0,0,4,0,0,52);G.addColorStop(0,`rgba(${t.glow2},.30)`);G.addColorStop(.8,`rgba(${t.glow2},.13)`);G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.beginPath();for(let i=0;i<=12;i++){const a=i/12*6.283,R=44+8*Math.sin(a*3+d.q);g.lineTo(Math.cos(a)*R,Math.sin(a)*R*.72)}g.fill();g.strokeStyle='rgba(255,255,255,.16)';g.lineWidth=2;g.beginPath();g.moveTo(-22,-6);g.lineTo(8,-12);g.stroke()}
      else if(d.k==='manhole'){g.fillStyle='#24262f';g.beginPath();g.arc(0,0,17,0,7);g.fill();g.strokeStyle='#6d7280';g.lineWidth=2.5;g.stroke();g.lineWidth=2;g.beginPath();for(let i=-10;i<=10;i+=5){g.moveTo(i,-11);g.lineTo(i,11)}g.stroke()}
      else if(d.k==='patch'){g.fillStyle='rgba(0,0,0,.17)';g.fillRect(-42,-26,84,52);g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=2;g.strokeRect(-42,-26,84,52)}
      else{const G=g.createRadialGradient(0,0,3,0,0,48);G.addColorStop(0,'rgba(0,0,0,.55)');G.addColorStop(.6,'rgba(0,0,0,.26)');G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(-50,-50,100,100)}
      g.restore()}
    rect(L0,-7,L1-L0,9,t.curb,0);g.fillStyle='rgba(0,0,0,.4)';g.fillRect(L0,2,L1-L0,4);
    // light pools
    g.globalCompositeOperation='lighter';for(const u of this.lamps){const G=g.createRadialGradient(u,60,8,u,60,210);G.addColorStop(0,`rgba(${t.glow},.34)`);G.addColorStop(.5,`rgba(${t.glow},.12)`);G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(u-210,-150,420,420)}
    for(const b of this.bld){if(!b.neon)continue;const cu=b.u+b.du/2;const G=g.createRadialGradient(cu,-10,5,cu,-10,120);G.addColorStop(0,`rgba(${b.neon},.30)`);G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(cu-120,-130,240,240)}
    g.globalCompositeOperation='source-over';
    // lower side
    rect(L0,W,L1-L0,44,t.walk);g.fillStyle=t.curb;g.fillRect(L0,W-1,L1-L0,8);
    const G=g.createLinearGradient(0,W+44,0,W+520);G.addColorStop(0,t.void[1]);G.addColorStop(1,t.void[0]);g.fillStyle=G;g.fillRect(L0,W+44,L1-L0,1400);
    g.fillStyle='rgba(0,0,0,.5)';g.fillRect(L0,W+44,L1-L0,26);
    const low=t.low;
    if(low==='sea'){for(let i=0;i<900;i++){g.fillStyle=`rgba(170,240,255,${.05+r()*.16})`;g.fillRect(L0+r()*(L1-L0),W+80+r()*900,20+r()*60,2+r()*3)}}
    else if(low==='lava'){for(let i=0;i<520;i++){const s=8+r()*30;g.fillStyle=r()<.5?`rgba(255,${120+r()*90|0},40,${.15+r()*.4})`:'rgba(30,6,4,.45)';g.beginPath();g.ellipse(L0+r()*(L1-L0),W+90+r()*800,s*1.8,s*.8,r()*3,0,7);g.fill()}}
    else if(low==='space'){for(let i=0;i<900;i++){g.fillStyle=`rgba(${r()<.3?'200,120,255':'255,255,255'},${r()*.7})`;const s=1+r()*3;g.fillRect(L0+r()*(L1-L0),W+70+r()*1000,s,s)}}
    else if(low==='park'){for(let i=0;i<900;i++){const u=L0+r()*(L1-L0),v=W+76+r()*700,s=7+r()*12;g.fillStyle=(t.lowc||['#2e3f63','#2a3a5a','#38406b'])[r()*3|0];g.beginPath();g.arc(u,v,s,0,7);g.fill();g.fillStyle='rgba(140,170,255,.10)';g.beginPath();g.arc(u-s*.25,v-s*.25,s*.6,0,7);g.fill()}for(let i=0;i<120;i++){g.fillStyle='rgba(255,220,150,.6)';g.fillRect(L0+r()*(L1-L0),W+100+r()*700,4,4)}}
    else{for(let i=0;i<700;i++){g.fillStyle=`rgba(${r()<.7?'255,215,140':'140,200,255'},${.25+r()*.5})`;const s=3+r()*4;g.fillRect(L0+Math.round(r()*(L1-L0)/36)*36,W+90+Math.round(r()*30)*30,s,s)}}
  }
  chunk(ix,iy){const k=ix+','+iy;let c=this.ch.get(k);if(c){c.used=performance.now();return c}
    c=cv(CH*RES+2,CH*RES+2);const g=c.getContext('2d');g.scale(RES,RES);g.translate(-ix*CH,-iy*CH);g.transform(H,H*K,-H,H*K,0,0);this.ground(g);c.used=performance.now();this.ch.set(k,c);
    if(this.ch.size>20){let o=null,ok;for(const[q,x]of this.ch)if(!o||x.used<o.used){o=x;ok=q}this.ch.delete(ok)}return c}
  drawGround(g,x0,y0,x1,y1){for(let j=Math.floor(y0/CH);j<=Math.floor(y1/CH);j++)for(let i=Math.floor(x0/CH);i<=Math.floor(x1/CH);i++)g.drawImage(this.chunk(i,j),i*CH,j*CH,CH+2/RES,CH+2/RES)}
  warm(x0,y0,x1,y1){let n=0;for(let j=Math.floor(y0/CH);j<=Math.floor(y1/CH);j++)for(let i=Math.floor(x0/CH);i<=Math.floor(x1/CH);i++){if(!this.ch.has(i+','+j)){if(n++)return;this.chunk(i,j)}}}
  mkBld(u,v,du,dv,h,i){const t=this.t,r=this.r,col=t.b[r()*t.b.length|0],w=(du+dv)*H,hh=(du+dv)*H*K;const c=cv((w+20)*RES,(h+hh+70)*RES),g=c.getContext('2d');g.scale(RES,RES);g.translate(10+dv*H,h+60); // origin at corner (u,v) ground
    const P=(a,b,z=0)=>[(a-b)*H,(a+b)*H*K-z];const quad=(...q)=>{g.beginPath();q.forEach(p=>g.lineTo(...p));g.closePath()};
    const neon=r()<.62?(r()<.5?t.glow:t.glow2):null;
    // faces
    const f1=g.createLinearGradient(0,-h,0,hh);f1.addColorStop(0,shade(col,.10));f1.addColorStop(1,shade(col,-.45));
    const f2=g.createLinearGradient(0,-h,0,hh);f2.addColorStop(0,shade(col,-.28));f2.addColorStop(1,shade(col,-.66));
    quad(P(0,dv),P(du,dv),P(du,dv,h),P(0,dv,h));g.fillStyle=f1;g.fill();quad(P(du,dv),P(du,0),P(du,0,h),P(du,dv,h));g.fillStyle=f2;g.fill();
    quad(P(0,0,h),P(du,0,h),P(du,dv,h),P(0,dv,h));g.fillStyle=shade(col,-.2);g.fill();quad(P(8,8,h),P(du-8,8,h),P(du-8,dv-8,h),P(8,dv-8,h));g.fillStyle=shade(col,-.42);g.fill();
    const face=(ax,ay,len,fn)=>{g.save();const[x,y]=P(ax,ay);g.transform(ax===0?H:H,ax===0?H*K:-H*K,0,1,x,y);fn(len);g.restore()};
    const style=r()*3|0;const wins=(len,dk)=>{const x0=12,cw=style===0?20:style===1?30:15,chh=style===2?17:24;for(let y=-h+18;y<-58;y+=chh)for(let x=x0;x<len-cw+2;x+=cw){const on=r()<(dk?.3:.44);g.fillStyle=on?t.win[r()*t.win.length|0]:'rgba(8,10,28,.55)';g.globalAlpha=on?(dk?.5:.88):.9;g.fillRect(x,y,cw-7,chh-9);if(on){g.globalAlpha=.25;g.fillStyle='#fff';g.fillRect(x,y,cw-7,3)}}g.globalAlpha=1;g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=2;g.beginPath();for(let y=-h+14+chh*4;y<-58;y+=chh*4){g.moveTo(0,y);g.lineTo(len,y)}g.stroke()};
    face(0,dv,du,l=>{wins(l,0);// shop front
      g.fillStyle='rgba(6,8,22,.75)';g.fillRect(8,-46,l-16,44);const sh=neon||t.glow;const G=g.createLinearGradient(0,-40,0,0);G.addColorStop(0,`rgba(${sh},.75)`);G.addColorStop(1,`rgba(${sh},.25)`);g.fillStyle=G;for(let x=14;x<l-30;x+=34)g.fillRect(x,-40,28,36);
      if(neon){const s=t.sign[(i*5+3)%t.sign.length];g.fillStyle='rgba(10,8,30,.92)';g.fillRect(12,-68,Math.min(l-24,30+s.length*20),22);g.font='17px DoHyeon,sans-serif';g.textBaseline='middle';g.shadowColor=`rgb(${neon})`;g.shadowBlur=9*RES;g.fillStyle='#fff';g.fillText(s,22,-56);g.fillText(s,22,-56);g.shadowBlur=0;g.strokeStyle=`rgba(${neon},.9)`;g.lineWidth=1.6;g.strokeRect(12,-68,Math.min(l-24,30+s.length*20),22)}
      if(r()<.35){const x=30+r()*(l-80),y=-h+40+r()*(h-150);const G=g.createRadialGradient(x,y,3,x,y,34);G.addColorStop(0,'#000');G.addColorStop(.55,'rgba(12,6,10,.95)');G.addColorStop(.72,'rgba(255,110,40,.6)');G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.beginPath();for(let k=0;k<=14;k++){const a=k/14*6.283,R=22+r()*14;g.lineTo(x+Math.cos(a)*R,y+Math.sin(a)*R)}g.fill();this.fires=this.fires||[];const[wx,wy]=uv(u+x,v+dv);this.fires.push([wx,wy,-y])}});
    face(du,dv,dv,l=>wins(l,1));
    // edges + roof gear
    g.strokeStyle='rgba(255,255,255,.22)';g.lineWidth=1.6;g.beginPath();g.moveTo(...P(0,dv,h));g.lineTo(...P(du,dv,h));g.lineTo(...P(du,0,h));g.moveTo(...P(du,dv,h));g.lineTo(...P(du,dv,0));g.stroke();
    if(neon&&r()<.6){g.strokeStyle=`rgba(${neon},.9)`;g.shadowColor=`rgb(${neon})`;g.shadowBlur=8*RES;g.lineWidth=2.2;g.beginPath();g.moveTo(...P(0,dv,h-6));g.lineTo(...P(du,dv,h-6));g.lineTo(...P(du,0,h-6));g.stroke();g.shadowBlur=0}
    for(let k=0;k<3;k++){const a=18+r()*(du-60),b=16+r()*(dv-50),z=10+r()*16;isoBox(g,P,a,b,30,24,h,z,shade(col,-.05),shade(col,-.3),shade(col,-.55))}
    return{u,v,du,dv,h,c,ox:10+dv*H,oy:h+60,neon,x0:(u-v-dv)*H-10,y0:(u+v)*H*K-h-60,w:w+20,hh:h+hh+70}}
  drawBld(g,x0,y0,x1,y1){for(const b of this.bld){if(b.x0>x1||b.x0+b.w<x0||b.y0>y1||b.y0+b.hh<y0)continue;g.drawImage(b.c,b.x0,b.y0,b.w+1/RES,b.hh+1/RES)}}
  drawLamps(g,x0,x1,time){const t=this.t;for(const u of this.lamps){const[x,y]=uv(u,-16);if(x<x0-80||x>x1+80)continue;const sy=y*K;g.strokeStyle='#20222e';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(x,sy);g.lineTo(x,sy-138);g.quadraticCurveTo(x,sy-150,x-14,sy-148+6);g.stroke();g.strokeStyle='#5c6078';g.lineWidth=1.6;g.stroke();
      g.globalCompositeOperation='lighter';const G=g.createRadialGradient(x-16,sy-138,1,x-16,sy-138,46);G.addColorStop(0,'rgba(255,255,255,.95)');G.addColorStop(.18,`rgba(${t.glow},.6)`);G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(x-64,sy-186,96,96);g.globalCompositeOperation='source-over'}}
  drawRail(g,x0,x1){const W=this.W+16,t=this.t;g.lineCap='butt';const u0=Math.floor((x0/H+W-60)/60)*60,u1=(x1/H+W)+60;g.strokeStyle='#23253180';g.lineWidth=5;g.beginPath();for(let u=u0;u<u1;u+=60){const[x,y]=uv(u,W);g.moveTo(x,y*K);g.lineTo(x,y*K-20)}g.strokeStyle='#2b2e3d';g.stroke();for(const[z,c,w]of[[20,shade(t.curb.length===7?t.curb:'#999999',-.1),5],[11,'#3b3f52',3.5]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();const a=uv(u0,W),b=uv(u1,W);g.moveTo(a[0],a[1]*K-z);g.lineTo(b[0],b[1]*K-z);g.stroke()}}
  gateU(i){return(i+1)*this.areaL}
  drawGate(g,i,time,k){const u=this.gateU(i),a=uv(u,-10),b=uv(u,this.W+10),h=96*k,t=this.t;if(k<=0)return;g.save();g.globalCompositeOperation='lighter';const y0=a[1]*K,y1=b[1]*K;
      g.beginPath();g.moveTo(a[0],y0);g.lineTo(b[0],y1);g.lineTo(b[0],y1-h);g.lineTo(a[0],y0-h);g.closePath();const G=g.createLinearGradient(0,y0-h,0,y1);G.addColorStop(0,'rgba(255,40,90,.05)');G.addColorStop(1,'rgba(255,60,110,.5)');g.fillStyle=G;g.fill();g.strokeStyle='rgba(255,120,160,.55)';g.lineWidth=1.6;
      for(let q=0;q<5;q++){const z=((q/5+time*.35)%1)*h;g.globalAlpha=1-z/h;g.beginPath();g.moveTo(a[0],y0-z);g.lineTo(b[0],y1-z);g.stroke()}g.globalAlpha=1;g.lineWidth=4;g.strokeStyle='rgba(255,90,130,.9)';g.beginPath();g.moveTo(a[0],y0);g.lineTo(b[0],y1);g.stroke();g.restore()}
}
function hex(g,x,y,r){g.beginPath();for(let i=0;i<6;i++)g.lineTo(x+Math.cos(i*Math.PI/3)*r,y+Math.sin(i*Math.PI/3)*r);g.closePath();g.stroke()}
function isoBox(g,P,a,b,w,d,z,h,ct,cl,cr){const q=(...p)=>{g.beginPath();p.forEach(e=>g.lineTo(...e));g.closePath();g.fill()};g.fillStyle=cl;q(P(a,b+d,z),P(a+w,b+d,z),P(a+w,b+d,z+h),P(a,b+d,z+h));g.fillStyle=cr;q(P(a+w,b+d,z),P(a+w,b,z),P(a+w,b,z+h),P(a+w,b+d,z+h));g.fillStyle=ct;q(P(a,b,z+h),P(a+w,b,z+h),P(a+w,b+d,z+h),P(a,b+d,z+h))}
// ---- destructible props, pre-rendered. anchor = ground centre
const PC={};
export function propSprite(kind,col){const k=kind+col;if(PC[k])return PC[k];const c=cv(190*2,170*2),g=c.getContext('2d');g.scale(2,2);g.translate(95,120);const P=(a,b,z=0)=>[(a-b)*H,(a+b)*H*K-z];const B=(a,b,w,d,z,h,c2)=>isoBox(g,P,a,b,w,d,z,h,shade(c2,.22),shade(c2,-.12),shade(c2,-.42));
  g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.ellipse(0,4,kind==='car'?62:kind==='box'?60:30,kind==='car'?30:kind==='box'?30:16,0,0,7);g.fill();
  if(kind==='crate'){B(-20,-20,40,40,0,38,col);g.strokeStyle='rgba(0,0,0,.4)';g.lineWidth=2;const l=(p,q)=>{g.beginPath();g.moveTo(...p);g.lineTo(...q);g.stroke()};l(P(-17,20,3),P(17,20,35));l(P(17,20,3),P(-17,20,35));l(P(20,17,3),P(20,-17,35));g.fillStyle='rgba(255,220,120,.9)';g.fillRect(-3,-36+12*0-14,6,6)}
  else if(kind==='drum'){const e=(y,c3)=>{g.fillStyle=c3;g.beginPath();g.ellipse(0,y,17,9,0,0,7);g.fill()};const G=g.createLinearGradient(-17,0,17,0);G.addColorStop(0,shade(col,-.3));G.addColorStop(.35,shade(col,.3));G.addColorStop(1,shade(col,-.55));g.fillStyle=G;g.beginPath();g.ellipse(0,2,17,9,0,0,Math.PI);g.lineTo(-17,-40);g.ellipse(0,-40,17,9,0,Math.PI,0,true);g.fill();e(-40,shade(col,.1));e(-40,'rgba(0,0,0,.25)');g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=2.4;for(const y of[-12,-26]){g.beginPath();g.ellipse(0,y,17,9,0,0,Math.PI);g.stroke()}g.fillStyle='#ffd23c';g.beginPath();g.moveTo(0,-26);g.lineTo(9,-9);g.lineTo(-9,-9);g.fill();g.fillStyle='#222';g.fillRect(-1.2,-21,2.4,7);g.fillRect(-1.2,-12.6,2.4,2)}
  else if(kind==='box'){B(-55,-22,110,44,0,46,col);g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=2.4;for(let a=-49;a<55;a+=9){g.beginPath();g.moveTo(...P(a,22,4));g.lineTo(...P(a,22,42));g.stroke()}g.strokeStyle='rgba(255,255,255,.25)';g.lineWidth=1.4;g.beginPath();g.moveTo(...P(-55,22,46));g.lineTo(...P(55,22,46));g.lineTo(...P(55,-22,46));g.stroke();g.lineWidth=3;g.strokeStyle='rgba(0,0,0,.4)';for(const b of[-9,9]){g.beginPath();g.moveTo(...P(55,b,4));g.lineTo(...P(55,b,42));g.stroke()}}
  else if(kind==='car'){for(const[a,b]of[[-32,21],[30,21]]){const[x,y]=P(a,b,7);g.fillStyle='#14151c';g.beginPath();g.ellipse(x,y,9,10,.3,0,7);g.fill();g.fillStyle='#9aa3b5';g.beginPath();g.ellipse(x,y,4,5,.3,0,7);g.fill()}B(-50,-21,100,42,7,15,col);const T=[[-28,-17],[24,-17],[24,17],[-28,17]],t=[[-20,-14],[13,-14],[13,14],[-20,14]];const q=(c3,...p)=>{g.fillStyle=c3;g.beginPath();p.forEach(e=>g.lineTo(...e));g.closePath();g.fill()};q('#1b2438',P(...T[3],22),P(...T[2],22),P(...t[2],38),P(...t[3],38));q('#2f4766',P(...T[2],22),P(...T[1],22),P(...t[1],38),P(...t[2],38));q(shade(col,.28),P(...t[0],38),P(...t[1],38),P(...t[2],38),P(...t[3],38));g.fillStyle='rgba(180,220,255,.5)';g.beginPath();[P(20,16,24),P(20,2,24),P(13,2,36),P(13,13,36)].forEach(e=>g.lineTo(...e));g.fill();for(const b of[-14,12]){const[x,y]=P(50,b,14);g.fillStyle='#fff3c0';g.beginPath();g.ellipse(x,y,4,3,0,0,7);g.fill()}g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=1.3;g.beginPath();g.moveTo(...P(-50,21,22));g.lineTo(...P(50,21,22));g.lineTo(...P(50,-21,22));g.stroke()}
  else if(kind==='cone'){g.fillStyle='#ff6a2b';g.beginPath();g.moveTo(0,-30);g.lineTo(11,0);g.ellipse(0,0,11,6,0,0,Math.PI);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(-5,-15);g.lineTo(5,-15);g.lineTo(7,-8);g.lineTo(-7,-8);g.fill()}
  else if(kind==='egg'){const G=g.createRadialGradient(-6,-26,2,0,-18,30);G.addColorStop(0,'#fff');G.addColorStop(.25,col);G.addColorStop(1,'#1a0b34');g.fillStyle=G;g.beginPath();g.ellipse(0,-18,21,28,0,0,7);g.fill();g.strokeStyle='rgba(255,140,255,.7)';g.lineWidth=2;g.stroke()}
  return PC[k]=c}
export const drawProp=(g,k,col,x,y,sh=0)=>g.drawImage(propSprite(k,col),x-95+sh,y-120,190,170);
