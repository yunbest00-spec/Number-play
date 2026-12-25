import time,math
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
cdp=await g.context.new_cdp_session(g)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));
G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=0;G.pick=['g_pool','g_face','g_blink'];G.begin(false);
window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt);G.nodraw=1};window.stat=()=>[G.mode,G.ti,document.querySelector('#goal')?document.querySelector('#goal').textContent:'',G.P.p.x.toFixed(2),G.P.p.z.toFixed(2),err.length]}""")
await g.evaluate("async()=>{let n=0;const t0=performance.now();while(__G.mode!=='tut'&&performance.now()-t0<90000){if(__G.pump){const p=__G.pump;p(.05);if(++n===4)document.querySelector('#skip').click()}await new Promise(r=>setTimeout(r,3))}}")
await g.wait_for_function("__G.mode==='tut'",timeout=9000)
async def touch(t,pts): await cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
async def mid(sel): return await g.evaluate("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.left+b.width/2,b.top+b.height/2]}",sel)
async def press(sel):
    x,y=await mid(sel);await touch('touchStart',[(5,x,y)]);await asyncio.sleep(.05);await touch('touchEnd',[]);await asyncio.sleep(.05)
async def go(n,dt=1/30): await g.evaluate("([n,dt])=>run(n,dt)",[n,dt])
await go(30);print(await g.evaluate("stat()"));await snap('u0')
jx,jy=await mid('#joy')
# 1 walk
await touch('touchStart',[(1,jx,jy)]);await touch('touchMove',[(1,jx,jy-60)]);await go(30);await snap('u1');await go(25);await touch('touchEnd',[]);await go(10);print('1',await g.evaluate("stat()"))
# 2 look
for k in range(4):
    await touch('touchStart',[(2,600,180)])
    for s in range(1,7): await touch('touchMove',[(2,600-s*20,180)])
    await touch('touchEnd',[]);await go(6)
await go(20);await snap('u2');print('2',await g.evaluate("stat()"))
# 3 quiet
bx,by=await mid('#bSoft')
await touch('touchStart',[(3,bx,by)]);await touch('touchStart',[(3,bx,by),(1,jx,jy)]);await touch('touchMove',[(3,bx,by),(1,jx+50,jy)]);await go(30);await snap('u3');await go(40);await touch('touchEnd',[]);await go(10);print('3',await g.evaluate("stat()"))
# 4 down behind the furniture, 5 up again
await g.evaluate("()=>{const G=__G,k=G.N.snap({x:7.4,y:G.P.p.y,z:19.7});Object.assign(G.P.p,k)}");await go(10);await press('#bLow');await go(30);await snap('u3a');print('low',await g.evaluate("[__G.In.low,__G.P.mode,+__G.P.downT.toFixed(2)]"));await go(30);await snap('u3b');print('4',await g.evaluate("stat()"));await press('#bLow');await go(12);await snap('u3c');print('5',await g.evaluate("stat()"))
# 4 locker
await g.evaluate("()=>{const G=__G,h=G.HIDE.map((q,i)=>[Math.hypot(q.x-18.55,q.z-17.2),i,q]).sort((a,b)=>a[0]-b[0])[0];console.log(h[0]);const q=h[2];const s=G.N.snap({x:q.x+Math.sin(q.r)*1.0,y:0,z:q.z+Math.cos(q.r)*1.0});Object.assign(G.P.p,s||{x:17.4,y:0,z:17.2});G.P.cy=G.P.yaw=q.r+Math.PI;G.P.cp=0}")
await go(20);await snap('u4');print('at locker',await g.evaluate("[document.querySelector('#bAct').textContent,document.querySelector('#bAct').className]"))
await press('#bAct');await go(60);await snap('u5');print('4',await g.evaluate("stat()"))
await press('#bAct');await go(50);print('5',await g.evaluate("stat()"))
await press('#bLight');await go(40);await snap('u6');print('6',await g.evaluate("stat()"))
# 7 pillar
await g.evaluate("()=>{const G=__G;Object.assign(G.P.p,{x:7.6,y:0,z:20});G.P.cy=G.P.yaw=Math.PI/2;G.P.cp=.12}")
await go(20);await snap('u7');await press('#bPhone');await go(30);await snap('u8');print('7',await g.evaluate("stat()"))
await go(50);await snap('u9');await press('#shot');await go(40);await snap('u10');print('8',await g.evaluate("stat()"))

await g.evaluate("run(30)");await press('#ptabs [data-t=map]');await go(20);await snap('u9');print('9',await g.evaluate("stat()"))
await press('#pdown');await go(16);await snap('u10');print('after phone',await g.evaluate("stat()"))
await g.evaluate("()=>{const G=__G;Object.assign(G.P.p,{x:10,y:0,z:22.6});G.P.cy=G.P.yaw=Math.PI;G.P.cp=-.12}");await go(20);await snap('u11')
await g.evaluate("()=>{const G=__G;Object.assign(G.P.p,{x:10,y:0,z:21.5})}");await go(12);print('btn',await g.evaluate("document.querySelector('#bAct').textContent"));await press('#bAct')
for i in range(70):
    await go(3);await asyncio.sleep(.08)
    if await g.evaluate("!__G.booking&&__G.mode==='play'"): break
await go(6);await snap('u12');print('10',await g.evaluate("[__G.mode,__G.save.slots.map(s=>[s.k,s.where,s.p.x.toFixed(1),s.p.z.toFixed(1)])]"))
await g.evaluate("import('./js/saves.js').then(m=>{window.SP=m.spots()})");await asyncio.sleep(.2)
for k in(5,7,2):
    await g.evaluate("k=>{const G=__G,s=SP[k];G.grace=1e9;Object.assign(G.P.p,{x:s.fx,y:s.y,z:s.fz});G.P.cy=G.P.yaw=s.r+Math.PI;run(8)}",k);await press('#bAct')
    for i in range(70):
        await go(3);await asyncio.sleep(.08)
        if k==7 and i==16: await snap('u13')
        if not await g.evaluate("__G.booking"): break
await g.evaluate("run(300)")
await g.evaluate("()=>{const G=__G;G.api.pause();[...document.querySelectorAll('#dlg .btn')].find(b=>b.textContent==='저장하고 메뉴로').click()}")
await g.wait_for_function("__G.mode==='title'",timeout=30000);await g.evaluate("run(10)");await g.evaluate("document.querySelector('#title .mb[data-k=load]').click()");await asyncio.sleep(.4);await snap('u14')
print(await g.evaluate("[document.querySelector('#slots .card').scrollHeight,document.querySelector('#slots .card').clientHeight,document.querySelectorAll('#slots .so').length]"))
await g.evaluate("[...document.querySelectorAll('#slots .so')].find(b=>b.textContent.includes('식당')).querySelector('.btn.p').click()")
for i in range(9): await asyncio.sleep(.45);await g.evaluate("run(6)")
await g.wait_for_function("__G.mode==='play'",timeout=90000);await g.evaluate("run(3)");await asyncio.sleep(1.3);await g.evaluate("run(3)");await snap('u15');print('loaded',await g.evaluate("[__G.P.p.x.toFixed(2),__G.P.p.y.toFixed(2),__G.P.p.z.toFixed(2),__G.pt]"),'err',await g.evaluate("err"))
