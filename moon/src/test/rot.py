await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
cdp=await g.context.new_cdp_session(g)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));
G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick=['g_pool','g_face','g_blink'];G.begin(true);window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt);G.nodraw=1}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
async def touch(t,pts): await cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
async def mid(sel): return await g.evaluate("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.left+b.width/2,b.top+b.height/2]}",sel)
print('class',await g.evaluate("document.documentElement.className"));await g.evaluate("run(40)")
jx,jy=await mid('#joy');print('joy',jx,jy)
# landscape up = physical right when the page is turned by 90 degrees
await touch('touchStart',[(1,jx,jy)]);await touch('touchMove',[(1,jx+55,jy)]);print('stick',await g.evaluate("[__G.In.x.toFixed(2),__G.In.y.toFixed(2)]"))
a=await g.evaluate("[__G.P.p.x,__G.P.p.z]");await g.evaluate("run(40)");b=await g.evaluate("[__G.P.p.x,__G.P.p.z]");print('walked',((a[0]-b[0])**2+(a[1]-b[1])**2)**.5)
c0=await g.evaluate("[__G.P.cy,__G.P.cp]")
await touch('touchStart',[(1,jx+55,jy),(2,200,560)]);await touch('touchMove',[(1,jx+55,jy),(2,200,600)]);await touch('touchMove',[(1,jx+55,jy),(2,200,640)]);c1=await g.evaluate("[__G.P.cy,__G.P.cp]");print('view turned',c1[0]-c0[0],c1[1]-c0[1])
await touch('touchEnd',[]);await g.evaluate("run(6)");await snap('y0')
for k in('wire','pin','seq'):
    await g.evaluate("k=>{window.res=null;__G.UI.puzzle(k,60,'문이 잠겨 있다').then(v=>res=v)}",k);await asyncio.sleep(.6);await snap('y_'+k)
    if k=='wire':
        q=await g.evaluate("(()=>{const m={};for(const b of document.querySelectorAll('#puz .wire button')){const r=b.getBoundingClientRect();(m[b.dataset.v]=m[b.dataset.v]||[]).push([r.left+r.width/2,r.top+r.height/2])}return Object.values(m)})()")
        for a,b in q:
            for x,y in(a,b): await touch('touchStart',[(7,x,y)]);await asyncio.sleep(.04);await touch('touchEnd',[]);await asyncio.sleep(.06)
        await asyncio.sleep(.2);await snap('y_wire2');await asyncio.sleep(.5);print('wire solved',await g.evaluate("res"))
    else: await g.evaluate("__G.UI.solving().end(true)");await asyncio.sleep(.5)
print(await g.evaluate("err"))
