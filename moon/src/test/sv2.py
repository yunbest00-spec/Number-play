import base64
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
cdp=await g.context.new_cdp_session(g)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick=['g_pool','g_face','g_blink'];G.begin(true);
window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt);G.nodraw=1};
window.stand=(s,q)=>{const p={x:s.x+Math.sin(s.r)*q,y:s.y,z:s.z+Math.cos(s.r)*q};G.N.collide(p);Object.assign(G.P.p,p);G.P.cy=G.P.yaw=s.r+Math.PI;G.P.cp=-.12;run(24)}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("import('./js/saves.js').then(m=>{window.SP=m.spots()})");await asyncio.sleep(.2)
async def touch(t,pts): await cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
async def press(sel):
    x,y=await g.evaluate("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.left+b.width/2,b.top+b.height/2]}",sel);await touch('touchStart',[(5,x,y)]);await asyncio.sleep(.05);await touch('touchEnd',[]);await asyncio.sleep(.05)
async def flow(n,every=.12):
    for i in range(n): await g.evaluate("run(3)");await asyncio.sleep(every)
await g.evaluate("()=>{__G.grace=1e9;stand(SP[6],1.5);__G.UI.sub('')}");await asyncio.sleep(.4);await snap('v0')
await g.evaluate("()=>{__G.batt=57;__G.bag.push('clock');stand(SP[1],.9);__G.UI.sub('')}");await asyncio.sleep(.3);await snap('v1');print('button',await g.evaluate("document.querySelector('#bAct').textContent"))
await press('#bAct');await asyncio.sleep(.1);await flow(6);await snap('v2');await flow(7);await snap('v3')
print('saved',await g.evaluate("__G.save.slots.map(s=>[s.k,s.where||'',s.batt.toFixed(0),s.bag,s.p.x.toFixed(2),s.p.z.toFixed(2)])"),await g.evaluate("[__G.booking,__G.pt]"))
for i in range(40):
    await flow(1,.1)
    if not await g.evaluate("__G.booking"): break
print('closed',await g.evaluate("[__G.booking,__G.mode]"));await flow(3);await snap('v4')
for k in(3,6):
    await g.evaluate("k=>stand(SP[k],.9)",k);await press('#bAct');await asyncio.sleep(.2);await flow(4)
    if k==6: await flow(22);await snap('v5')
    for i in range(60):
        await flow(1,.1)
        if not await g.evaluate("__G.booking"): break
await g.evaluate("run(2)")
await g.evaluate("()=>{__G.tab='map';__G.api.phone(true);run(6)}");await asyncio.sleep(.3);await g.evaluate("run(6)");await snap('v6');await g.evaluate("()=>{__G.api.phone(false);run(3)}")
print('slots',await g.evaluate("__G.save.slots.map(s=>[s.k,s.where||'',s.pt])"))
# caught by the stalker beside the book: wake up at the book, he is far away
await g.evaluate("()=>{const G=__G;G.stalker.wake({x:14,y:0,z:36});stand(SP[2],3);Object.assign(G.stalker.p,{x:G.P.p.x+1,y:0,z:G.P.p.z});window.pp={...G.P.p};G.caught('saw')}")
for i in range(40):
    await g.evaluate("run(2)");await asyncio.sleep(.12)
    if await g.evaluate("__G.mode")=='play': break
await flow(8);await snap('v7')
print('woke',await g.evaluate("[__G.P.p.x.toFixed(2),__G.P.p.y.toFixed(2),__G.P.p.z.toFixed(2),SP[__G.pt].n,'stalker away',Math.hypot(__G.stalker.p.x-__G.P.p.x,__G.stalker.p.z-__G.P.p.z).toFixed(1),__G.caughtN]"))
print('err',await g.evaluate("err"))
