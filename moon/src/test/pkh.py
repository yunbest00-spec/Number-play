# packed version, own clock of the game: the page that explains pictures comes by itself at the first white shape, and the game goes on after it
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.all=1;G.save.seen={};G.kinds=['order','ring'];G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_blink','g_runner'];G.begin(true,null,1)}""")
await g.wait_for_function("__G.mode==='play'",timeout=100000)
print(await g.evaluate("""()=>{const G=__G,P=G.P,g=G.ghosts.find(q=>q.id==='g_cook');window.g_=g;G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;let s=null;for(let a=0;a<40&&!s;a++){const w=a/40*6.28,q=G.N.snap({x:g.p.x+Math.sin(w)*5,y:g.s.f*3.9,z:g.p.z+Math.cos(w)*5});if(q&&Math.hypot(q.x-g.p.x,q.z-g.p.z)>4&&g.inside(q,-.5)&&G.N.sees({x:q.x,y:q.y+1.4,z:q.z},{x:g.p.x,y:g.p.y+1.3,z:g.p.z},g.box))s=q}Object.assign(P.p,s);P.cy=P.yaw=Math.atan2(g.p.x-s.x,g.p.z-s.z);P.cp=-.06;G.grace=0;return[s,G.save.seen.how||0]}"""))
await g.wait_for_function("document.querySelector('#dlg .how')&&getComputedStyle(document.querySelector('#dlg')).display!=='none'",timeout=60000)
await asyncio.sleep(1);await snap('ph0');print('page',await g.evaluate("[__G.paused,__G.save.seen.how,[...document.querySelectorAll('.h4 img')].map(i=>i.naturalWidth+'x'+i.naturalHeight).join()]"))
b=await g.evaluate("()=>{const r=[...document.querySelectorAll('#dlg .btn')].find(b=>b.textContent==='알겠어요').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}")
await g.touchscreen.tap(*b);await asyncio.sleep(1.2);print('after',await g.evaluate("[__G.paused,__G.mode,getComputedStyle(document.querySelector('#dlg')).display]"));await snap('ph1')
await g.evaluate("()=>{const r=document.getElementById('bPhone')||document.getElementById('bCam');window.rr=r&&r.getBoundingClientRect()}")
r=await g.evaluate("window.rr?[rr.x+rr.width/2,rr.y+rr.height/2]:null");print(r)
if r: await g.touchscreen.tap(*r)
await asyncio.sleep(1.5);print('phone',await g.evaluate("[!!__G.phone,__G.tab,g_.st,g_.rv]"));await snap('ph2')

await g.wait_for_function("__G.trial&&__G.trial.kind==='order'",timeout=60000);await snap('ph3')
for i in range(12):
    q=await g.evaluate("()=>{const t=__G.trial,n=t&&t.now();if(!n||!n.tap)return null;const r=n.tap.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2,n.tap.textContent]}")
    if not q: break
    await g.touchscreen.tap(q[0],q[1]);await asyncio.sleep(.12)
print('order',await g.evaluate("[g_.td,g_.st,__G.trial&&__G.trial.wrong]"))
await g.wait_for_function("__G.trial&&__G.trial.kind==='ring'||g_.st!=='aware'",timeout=30000)
r=await g.evaluate("()=>{const r=document.getElementById('shot').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}")
await g.evaluate("()=>{window.pp=0;document.getElementById('shot').addEventListener('pointerdown',()=>pp++);const f=()=>{const t=__G.trial,q=t&&t.now();window.eta=q?q.eta:null;requestAnimationFrame(f)};f()}")
for i in range(400):
    if await g.evaluate("g_.st")!='aware': break
    e=await g.evaluate("eta")
    if e is not None and e<.16: await g.touchscreen.tap(*r);await asyncio.sleep(.2)
    await asyncio.sleep(.01)
print('ring',await g.evaluate("[g_.st,g_.td,pp,!!g_.img]"));await asyncio.sleep(2.5);await snap('ph4');print(await g.evaluate("[!!__G.phone,document.getElementById('way').textContent,err]"))
