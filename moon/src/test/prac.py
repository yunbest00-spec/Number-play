# practice shot with the games, a scream in the middle of a game, the bag
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message+' '+(e.error&&e.error.stack)));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.all=1;G.save.tut=0;G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_blink','g_runner'];G.begin(false,null,1)}""")
await g.add_script_tag(path='/home/claude/work/hum.js')
await g.evaluate("""()=>{const G=__G,st=window.setTimeout;window.go=async n=>{for(let i=0;i<n;i++){if(G.pump){const p=G.pump;p(1/30)}else G.frame(1/30);await new Promise(r=>st(r,0))}}}""")
for i in range(200):
    if await g.evaluate("__G.mode==='tut'"): break
    await g.evaluate("()=>{const s=document.getElementById('skip');if(s.style.display!=='none'&&__G.mode==='cine')s.click()}");await g.evaluate("go(5)");await asyncio.sleep(.1)
print(await g.evaluate("[__G.mode,__G.ti]"))
await g.evaluate("""async()=>{const G=__G,P=G.P;G.ti=9;G.UI.fade(0,1);Object.assign(P.p,{x:8.0,y:0,z:20});P.cy=P.yaw=Math.PI/2+.12;P.cp=0;G.api.phone(true,1);G.setTab('cam');await go(45);G.nodraw=0;await go(1);G.nodraw=1}""");await asyncio.sleep(.3);await snap('pr0')
print(await g.evaluate("""async()=>{const G=__G,h=hum(Math.random);let n=0;while(n++<700&&!G.noteDone){h(G.trial,1/30);await go(1)}return[n,G.noteDone,G.ti,err]}"""))
await g.evaluate("""async()=>{const G=__G,P=G.P;G.api.phone(false,1);G.ti=99;await go(3);const g=G.ghosts.find(q=>q.id==='g_cook');window.g_=g;G.night.tick=()=>{};G.ch.tick=()=>{};G.stalker.sleep();G.stalker.wk=0;G.paused=0;G.save.seen=new Proxy({},{get:()=>9,set:()=>true});for(const q of G.ghosts){q.shown=1;q.cool=q===g?0:1e9}G.tightF=.6;G.kinds=['order','ring','ring'];g.put(g.s);const s=G.N.snap({x:g.p.x+.4,y:g.s.f*3.9,z:g.p.z+3.9});Object.assign(P.p,s);P.cy=P.yaw=Math.atan2(g.p.x-s.x,g.p.z-s.z);G.api.phone(true,1);G.setTab('cam');let n=0;while(n++<400&&!(G.trial&&!G.trial.off))await go(1);G.trial.boos=[[0,.1]];await go(10);G.nodraw=0;await go(1);G.nodraw=1}""");await snap('pr1')
await g.evaluate("""async()=>{const G=__G;await go(3);G.nodraw=0;await go(2);G.nodraw=1}""");await snap('pr2')
await g.evaluate("""async()=>{const G=__G;G.api.phone(false,1);g_.put(g_.s);g_.cool=1e9;G.bag=['batt','can','chalk','ball','clock'];await go(20);document.getElementById('bBag').dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}));G.nodraw=0;await go(2)}""");await asyncio.sleep(.3);await snap('pr3');print(await g.evaluate("[__G.mode,err]"))
