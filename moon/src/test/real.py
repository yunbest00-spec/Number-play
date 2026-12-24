import time
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.set.q=0;G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
OFF=%s
for z in (1,2,3):
    await g.evaluate("""z=>{const G=__G,P=G.P;for(const r of G.book)if(r.z===z&&!r.ride){r.done=1;r.img=''}for(const q of G.ghosts){q.done=1;q.st='gone';q.a.root.visible=false}G.stalker.sleep();G.stalker.wk=0;G.lift='open';Object.assign(P.p,{x:13,y:0,z:42})}""",z);t0=time.time()
    if OFF and z==2: await g.context.set_offline(True)
    while time.time()-t0<150:
        await asyncio.sleep(1.0);s=await g.evaluate("[__G.mode,__G.L.ZID,!!__G.ride,document.querySelector('#dlg').classList.contains('s'),document.querySelector('#sub p').textContent]")
        if s[3] and OFF: await snap('off');print('dialog shown');await g.context.set_offline(False);OFF=0;await g.evaluate("document.querySelector('#dlg .btn').click()")
        if s[2] and s[0]=='play': await g.evaluate("""()=>{const G=__G,P=G.P,c=G.ch.cur;if(!c)return;if(!G.phone){document.getElementById('bPhone').dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}));G.setTab('cam')}const q=c.g.a.crew[c.g.a.cur].root.position;P.cy=Math.atan2(q.x,q.z);P.cp=.03;if(c.g.focus>.8)G.shoot()}""")
        if s[1]==z+1 and s[0]=='play': break
    print(z,'->',s,round(time.time()-t0),'s',await g.evaluate("err"));await snap(f'rl{z}')
