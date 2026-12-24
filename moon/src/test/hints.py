await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen={book:1};G.pick=['g_pool','g_leg','g_curtain','g_mask','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.wk=0;G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;G.frame(dt);await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}G.nodraw=1};window.now_=()=>[G.mode,document.querySelector('#sub p').textContent,document.querySelector('#bLow').className,document.querySelector('#bJump').className,JSON.stringify(G.save.seen)]}""")
await g.evaluate("go(10)");print('start',await g.evaluate("now_()"))
await g.evaluate("""()=>{const G=__G,P=G.P,s=G.stalker;G.grace=0;for(let i=0;i<900;i++){const q=G.N.randomSpot(Math.random);if(!q||Math.abs(q.y-P.p.y)>.1)continue;const d=Math.hypot(q.x-P.p.x,q.z-P.p.z);if(d<8||d>12)continue;s.wake(q);s.yaw=Math.atan2(q.x-P.p.x,q.z-P.p.z);s.wait=9;if(s.open(false))break}}""")
await g.evaluate("go(3)");print('near',await g.evaluate("now_()"));await g.evaluate("go(1)");await snap('hn0')
async def caught(js,n):
    await g.evaluate(js)
    for i in range(120):
        await g.evaluate("go(2)");await asyncio.sleep(.03)
        if await g.evaluate("__G.mode==='play'"): break
    a=await g.evaluate("now_()");await asyncio.sleep(3.9);await g.evaluate("go(2)");print(n,a[1],'->',await g.evaluate("now_()"));await snap('hn'+str(len(n)%7+1))
await caught("()=>{__G.stalker.sleep();__G.caught('saw')}",'saw standing')
await caught("()=>{__G.api.duck(1);__G.caught('saw')}",'saw crouched')
await caught("()=>{__G.caught(__G.ghosts[1])}",'ghost standing 2')
await caught("()=>{__G.caught(__G.ghosts[1])}",'ghost standing 3')
await caught("()=>{__G.caught(__G.ghosts[0])}",'pool')
print(await g.evaluate("err"))
