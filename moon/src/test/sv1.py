import base64
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
cdp=await g.context.new_cdp_session(g)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick=['g_pool','g_face','g_blink'];G.begin(true);
window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt);G.nodraw=1}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
S=await g.evaluate("import('./js/saves.js').then(m=>m.spots.map(s=>({n:s.n,x:s.x,y:s.y,z:s.z,r:s.r,fx:s.fx,fz:s.fz})))")
for i,s in enumerate(S):
    r=await g.evaluate("""s=>{const G=__G,q=2.0;G.grace=1e9;const p={x:s.x+Math.sin(s.r)*q,y:s.y,z:s.z+Math.cos(s.r)*q};G.N.collide(p);Object.assign(G.P.p,p);G.P.cy=G.P.yaw=s.r+Math.PI;G.P.cp=-.12;run(24);G.UI.sub('');return document.querySelector('#bAct').textContent}""",s)
    await asyncio.sleep(.35);await snap(f'v{i}');print(s['n'],r)
print(await g.evaluate("err"))
