# the ride with four who are only on the picture: what the eye sees, what the phone sees, the one who looks round, the picture
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.all=1;G.save.seen={how:1,how1:1};G.pick=["g_pool","g_mask","g_curtain","g_leg","g_lift","g_plaster","g_blink","g_runner"];G.begin(true,null,1);
window.one=async dt=>{if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0};
const T=[];let now=0,id=1e6;const st=window.setTimeout;window.vt=0;window.setTimeout=(f,ms,...a)=>{if(!window.vt)return st(f,ms,...a);T.push({t:now+(ms||0),f:()=>f(...a),i:++id});return id};const ct=window.clearTimeout;window.clearTimeout=i=>{const k=T.findIndex(q=>q.i===i);k>=0?T.splice(k,1):ct(i)};
const mc=new MessageChannel();let rs=null;mc.port1.onmessage=()=>{const r=rs;rs=null;r&&r()};const yld=()=>new Promise(r=>{rs=r;mc.port2.postMessage(0)});
window.adv=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.nodraw=i<n-1?1:0;now+=dt*1000;for(const q of T.filter(q=>q.t<=now)){T.splice(T.indexOf(q),1);q.f()}await one(dt);await yld()}G.nodraw=1}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("async()=>{__G.mode='load';await __G.ch.c.go(2);__G.mode='play';__G.UI.fade(0,1)}")
await g.evaluate("""async()=>{const G=__G;window.vt=1;for(const q of G.ghosts){q.cool=1e9}G.stalker.sleep();G.stalker.wk=0;G.lift='open';Object.assign(G.P.p,{x:13,y:0,z:42});G.P.cy=G.P.yaw=Math.PI;await adv(4)}""")
for i in range(60):
    if await g.evaluate("!!__G.ride"): break
    await g.evaluate("adv(12)")
print(await g.evaluate("[__G.ride,__G.mode,__G.ghosts.map(g=>g.id+g.st).join()]"))
await g.evaluate("adv(24)");await asyncio.sleep(.3);await snap('lf0')
await g.evaluate("async()=>{const G=__G;G.api.phone(true,1);G.setTab('cam');await adv(20)}");await asyncio.sleep(.2);await snap('lf1')
await g.evaluate("""async()=>{const G=__G,P=G.P,g=G.ghosts.find(q=>q.id==='g_lift');window.g_=g;let n=0;while(n++<26){const o=G.cam.position.clone();g.target(o);P.cy=P.yaw=Math.atan2(o.x-P.p.x,o.z-P.p.z);P.cp=Math.atan2(o.y-P.p.y-1.32,Math.hypot(o.x-P.p.x,o.z-P.p.z));await adv(1)}await adv(6)}""");await asyncio.sleep(.2);await snap('lf2')
print(await g.evaluate("[g_.st,g_.focus,g_.rv,g_.blind,document.getElementById('ftip').textContent,!!g_.halo&&g_.halo.visible,document.getElementById('goal')&&document.getElementById('goal').textContent]"))
await g.evaluate("""async()=>{const G=__G,P=G.P,g=g_;let n=0;while(n++<200&&g.focus<1&&!g.done){const o=G.cam.position.clone();g.target(o);P.cy=P.yaw=Math.atan2(o.x-P.p.x,o.z-P.p.z);P.cp=Math.atan2(o.y-P.p.y-1.32,Math.hypot(o.x-P.p.x,o.z-P.p.z));await adv(1)}window.nn=n}""");await asyncio.sleep(.2);await snap('lf3');print(await g.evaluate("[nn,g_.focus,g_.st,document.getElementById('ftip').textContent]"))
await g.evaluate("async()=>{const d=e=>document.getElementById(e).dispatchEvent(new PointerEvent('pointerdown',{pointerId:1})),u=e=>document.getElementById(e).dispatchEvent(new PointerEvent('pointerup',{pointerId:1}));d('shot');u('shot');await adv(10)}");await asyncio.sleep(.2);await snap('lf4')
for i in range(40):
    if await g.evaluate("__G.L.ZID===3&&__G.mode==='play'"): break
    await g.evaluate("adv(20)")
await g.evaluate("adv(20)");await snap('lf5');print(await g.evaluate("[__G.L.ZID,__G.mode,__G.ride,__G.book.filter(r=>r.done).map(r=>r.id).join(),err.slice(0,3)]"))
