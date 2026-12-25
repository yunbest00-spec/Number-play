import json,os
# four pictures for the page that explains how a ghost is dealt with: shape, veil, ring, way out
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_lib','g_blink','g_curtain','g_leg','g_lift','g_plaster','g_blink','g_runner'];G.begin(true,null,1)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("async()=>{const G=__G;await G.ch.c.go(2);G.NIGHT={...G.NIGHT};for(const k in G.NIGHT)G.NIGHT[k]*=1.5}")
K=os.environ.get('K','g_curtain');X=json.loads(os.environ.get('X','[41.6,0,12.6]'))
print(await g.evaluate("""([k,X])=>{const G=__G,P=G.P,N=G.N,g=G.ghosts.find(q=>q.id===k);window.g_=g;N.locked.clear();G.locks={};G.UI.fade(0,1);G.mode='play';G.night.sc=G.night.ur=1e9;G.night.tick=()=>{};G.ch.tick=()=>{};G.stalker.sleep();G.stalker.wk=0;G.batt=86;for(const q of G.ghosts){q.shown=1;q.put(q.s);q.cool=q===g?0:1e9}const s=N.snap({x:X[0],y:X[1],z:X[2]});Object.assign(P.p,s);P.cy=P.yaw=Math.atan2(g.p.x-s.x,g.p.z-s.z);P.cp=-.02;G.UI.sub('');
 window.go=async(n,aim,q)=>{for(let i=0;i<n;i++){G.nodraw=q||i<n-1?1:0;if(aim){const o=G.cam.position.clone();g.target(o);P.cy=P.yaw=Math.atan2(o.x-P.p.x,o.z-P.p.z);P.cp=Math.atan2(o.y-P.p.y-1.3,Math.hypot(o.x-P.p.x,o.z-P.p.z))}G.frame(1/30);await 0;await new Promise(r=>setTimeout(r,8))}G.nodraw=1};return JSON.stringify(s)}""",[K,X]))
await g.evaluate("async()=>{await go(100,1,1);__G.UI.sub('');await new Promise(r=>setTimeout(r,500));await go(2,1)}");await snap('how_1')
await g.evaluate("async()=>{const G=__G;G.api.phone(true,1);G.setTab('cam');g_.rt=2.2;let n=0;while(g_.rv<1.0&&n++<120)await go(1,1,1);await new Promise(r=>setTimeout(r,500));await go(1,1)}");await snap('how_2')
await g.evaluate("async()=>{const G=__G;g_.askClap=()=>{g_.still=6;g_.wait(6)};let n=0;while(g_.st==='idle'&&n++<200)await go(1,1,1);n=0;while(g_.focus<.86&&n++<200)await go(1,1,1);await go(1,1)}");await snap('how_3');print(await g.evaluate("[g_.st,g_.focus,g_.wt]"))
await g.evaluate("async()=>{const G=__G;G.shoot();await go(3,1);let n=0;while(G.phone&&n++<60)await go(1,0,1);G.In.y=1;G.In.run=1;for(let i=0;i<26;i++){G.P.cy=G.way?G.way.a:G.P.cy;await go(1,0,1)}G.UI.sub('');await new Promise(r=>setTimeout(r,500));await go(1,0)}");await snap('how_4');print(await g.evaluate("[g_.st,document.getElementById('way').textContent]"))
