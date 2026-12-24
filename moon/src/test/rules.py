# the new rules one by one: a picture is only kept when it is carried out; hiding with it is no way out; the clock is saved
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.frame(dt);await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}};window.S_=()=>{const g=G.ghosts[0];return JSON.stringify({mode:G.mode,st:g.st,room:g.key||g.room,done:g.done,rec:[g.rec.done,(g.rec.img||'').length],img:(g.img||'').length,album:G.book.filter(r=>r.done).length,sub:document.querySelector('#sub p').textContent,tl:+G.night.tl.toFixed(1)})};
 window.snapG=()=>{const g=G.ghosts[0],P=G.P,s=G.N.snap({x:g.p.x+Math.sin(g.r)*3,y:g.p.y,z:g.p.z+Math.cos(g.r)*3});Object.assign(P.p,s);g.cool=0;g.st='aware';g.img='data:image/png;base64,AAAA';g.shotRoom=g.room;g.attack(true)}}""")
await g.evaluate("go(30)");print('start    ',await g.evaluate("S_()"))
await g.evaluate("snapG()");await g.evaluate("go(4)");print('shot     ',await g.evaluate("S_()"))
for i in range(80):
    await g.evaluate("go(4)");await asyncio.sleep(.02)
    if await g.evaluate("__G.mode==='play'&&__G.ghosts[0].st==='idle'"): break
print('caught   ',await g.evaluate("S_()"))
# hidden with the picture in the phone
await g.evaluate("()=>{const G=__G;G.grace=0;snapG();const o=G.HIDE.filter(o=>G.L.roomAt(G.ghosts[0].s.f,o.x,o.z)===G.ghosts[0].room&&Math.abs(o.y-G.P.p.y)<1)[0]||G.HIDE.filter(o=>Math.abs(o.y-G.P.p.y)<1&&G.ghosts[0].inside({x:o.fx,y:o.y,z:o.fz},0))[0];window.lk=o;Object.assign(G.P.p,{x:o.fx,y:o.y,z:o.fz});G.enter(o)}")
for t in (30,120,120,60,60,60,60):
    await g.evaluate(f"go({t})");print('hidden   ',await g.evaluate("S_()"),await g.evaluate("[!!__G.P.hide,+__G.ghosts[0].sk.toFixed(1),+Math.hypot(__G.ghosts[0].p.x-lk.fx,__G.ghosts[0].p.z-lk.fz).toFixed(1)]"))
    if await g.evaluate("__G.mode!=='play'"): break
for i in range(80):
    await g.evaluate("go(4)");await asyncio.sleep(.02)
    if await g.evaluate("__G.mode==='play'"): break
print('found    ',await g.evaluate("S_()"))
# out of the room in time
await g.evaluate("()=>{const G=__G;snapG();const o=G.N.randomSpot(Math.random,q=>!G.ghosts[0].inside(q,3));Object.assign(G.P.p,o)}");await g.evaluate("go(6)");print('got out  ',await g.evaluate("S_()"))
await g.evaluate("go(200)");await g.evaluate("()=>{__G.night.tl=77.7}");await g.evaluate("go(2)")
print('saved    ',await g.evaluate("""()=>{const G=__G;G.sn=.01;G.frame(1/30);const s=G.save.slots[0];return JSON.stringify([s.k,s.tl,s.tm,s.g.filter(r=>r.done).length])}"""))
await g.evaluate("()=>{const G=__G;G.begin(false,JSON.parse(JSON.stringify(G.save.slots[0])))}");await asyncio.sleep(1);await g.wait_for_function("__G.mode==='play'",timeout=60000);await g.evaluate("go(3)")
print('loaded   ',await g.evaluate("JSON.stringify([__G.night.tl,__G.night.tm,__G.night.key,document.querySelector('#clock').textContent,__G.book.filter(r=>r.done).length])"),await g.evaluate("err"))
