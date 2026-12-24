# standing against crouched: every rule by itself, in the real game
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.wk=0;G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;G.frame(dt);await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}G.nodraw=1};
 window.low=v=>{if(!!G.In.low!==!!v)G.api.duck(v)};window.sub=()=>document.querySelector('#sub p').textContent}""")
# A how far he sees her in the open: the long corridor of the ground floor
r=await g.evaluate("""async()=>{const G=__G,P=G.P,s=G.stalker,N=G.N,out={};s.wake({x:20,y:0,z:36.6});s.easy=0;s.fu=0;G.grace=0;
 // the longest straight line of free floor
 let best=[0];for(let z=8;z<52;z+=.4)for(let x=1;x<48;x+=1){for(const[dx,dz]of[[1,0],[0,1]]){let l=0;while(l<22){const q={x:x+dx*l,y:0,z:z+dz*l},t=N.snap(q);if(!t||Math.hypot(t.x-q.x,t.z-q.z)>.3||Math.abs(t.y)>.1)break;l+=.4}if(l>best[0])best=[l,x,z,dx,dz]}}
 const[l,x,z,dx,dz]=best;out.line=best.map(v=>+v.toFixed(1));const far=(low,flat,lit,st)=>{G.light=lit;P.mode=low?'crouch':'walk';P.flat=flat;s.st=st||'patrol';s.p={x,y:0,z};s.yaw=Math.atan2(dx,dz);let m=0;for(let d=1;d<l;d+=.2){Object.assign(P.p,{x:x+dx*d,y:0,z:z+dz*d});if(s.sight()>0)m=d}return+m.toFixed(1)};
 for(const[n,a]of Object.entries({standDark:[0,0,0],standLit:[0,0,1],lowDark:[1,1,0],lowWalkDark:[1,0,0],lowLit:[1,1,1],chaseStand:[0,0,0,'chase'],chaseLow:[1,1,0,'chase']}))out[n]=far(...a);
 P.mode='walk';s.st='patrol';G.light=1;return out}""")
print('A sight',r)
# B right behind a piece of low furniture, he on the other side of it
r=await g.evaluate("""()=>{const G=__G,P=G.P,s=G.stalker,N=G.N,out={};s.st='patrol';G.light=0;
 for(const b of N.BOX){const h=b.y1-b.y0;if(b.k==='wall'||h<.44||h>1.45)continue;const key=h.toFixed(2);for(let i=0;i<8;i++){const a=i*.785,cx=(b.x0+b.x1)/2,cz=(b.z0+b.z1)/2,s1=Math.sin(a),c1=Math.cos(a),hx=(b.x1-b.x0)/2+.36,hz=(b.z1-b.z0)/2+.36,k=Math.min(hx/Math.max(1e-6,Math.abs(s1)),hz/Math.max(1e-6,Math.abs(c1)));const q={x:cx-s1*k,y:b.y0,z:cz-c1*k},t=N.snap(q);if(!t||Math.hypot(t.x-q.x,t.z-q.z)>.25||Math.abs(t.y-q.y)>.1)continue;
  for(const D of[2,3,4.5,6]){const m={x:q.x+s1*(D+k),y:b.y0,z:q.z+c1*(D+k)};const u=N.snap(m);if(!u||Math.hypot(u.x-m.x,u.z-m.z)>.4)continue;Object.assign(P.p,{x:q.x,y:t.y,z:q.z});s.p={x:m.x,y:t.y,z:m.z};P.flat=1;if(!s.open(false))continue;const o=out[key]=out[key]||{};const e=o[D]=o[D]||[0,0];e[1]++;if(!s.open(true))e[0]++}}}
 return Object.fromEntries(Object.entries(out).sort().map(([k,v])=>[k,Object.entries(v).map(([d,e])=>d+'m '+e[0]+'/'+e[1]).join('  ')]))}""")
for k,v in r.items(): print('B behind furniture',k,'m high: hidden',v)
# C the saw
for low in(0,1,2):
    r=await g.evaluate("""async low=>{const G=__G,P=G.P,s=G.stalker,N=G.N,ev=[];const w=G.caught;let hit=0;G.caught=by=>{hit=hit||G.t0;ev.push('caught '+(by==='saw'?by:by.id)+' at '+(G.t0-t).toFixed(2))};G.grace=0;s.easy=0;s.over=0;s.reel=0;
  const q=N.snap({x:20,y:0,z:36.6})||N.randomSpot(Math.random);Object.assign(P.p,q);P.cy=P.yaw=0;G.In.x=G.In.y=0;window.low(low);const f=[0,1,2,3,4,5,6,7].map(i=>({x:q.x+Math.sin(i*.785)*3,y:q.y,z:q.z+Math.cos(i*.785)*3})).find(p=>N.straight(p,q));s.wake(f);s.st='chase';s.last={...P.p};s.lt=G.t0*1000;s.yaw=Math.atan2(q.x-f.x,q.z-f.z);const t=G.t0;let over=0;
  for(let i=0;i<150&&!hit;i++){await go(1);if(s.reel>0&&!over){over=G.t0;ev.push('over at '+(G.t0-t).toFixed(2)+' d '+Math.hypot(s.p.x-P.p.x,s.p.z-P.p.z).toFixed(2)+' '+sub());if(low===2){window.low(0);G.In.run=1;let bx=0,bd=0;for(let a=0;a<16;a++){const v={x:P.p.x+Math.sin(a*.393)*7,y:P.p.y,z:P.p.z+Math.cos(a*.393)*7};if(N.straight(P.p,v)){const e=Math.hypot(v.x-s.p.x,v.z-s.p.z);if(e>bd){bd=e;bx=a*.393}}}P.cy=bx;G.In.y=1}}}
  if(!hit)ev.push('free, d '+Math.hypot(s.p.x-P.p.x,s.p.z-P.p.z).toFixed(1)+' st '+s.st);G.caught=w;G.In.y=G.In.run=0;window.low(0);s.sleep();return ev}""",low)
    print('C saw',['standing','down, stays','down, then runs'][low],r)
print(await g.evaluate("[__G.mode,err]"))
