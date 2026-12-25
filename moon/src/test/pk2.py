# the packed game in real time: caught, waking up, first meeting, picture and goodbye
import time
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("()=>{window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));const w=console.warn;console.warn=(...a)=>{err.push(a.map(String).join(' '));w(...a)}}")
await asyncio.sleep(1.5);await g.evaluate("document.querySelector('#tap').dispatchEvent(new PointerEvent('pointerup',{bubbles:true,cancelable:true}))");await g.wait_for_function("__G.mode==='title'",timeout=60000)
await g.evaluate("()=>{const G=__G;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen={book:1,low:1,duck:2};G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}")
await g.wait_for_function("__G.mode==='play'",timeout=90000);await g.evaluate("()=>{__G.R.setPixelRatio(.3);__G.night.sc=__G.night.ur=1e9;__G.stalker.wk=0}");await asyncio.sleep(1)
async def watch(sec,name):
    t0=time.time();last='';o=[]
    while time.time()-t0<sec:
        s=await g.evaluate("[__G.mode,document.querySelector('#sub p').classList.contains('s')?document.querySelector('#sub p').textContent:'',__G.face?'face':'',document.querySelector('#fade').style.opacity,document.querySelector('#lids').className,__G.rise?'rise':'',document.querySelector('#nm').className?document.querySelector('#nm').textContent:'',document.querySelector('#shotc').className,__G.sm].join('|')")
        if s!=last: o.append((round(time.time()-t0,1),s));last=s
        await asyncio.sleep(.08)
    print('##',name);[print('  ',*x) for x in o]
await g.evaluate("()=>{const G=__G,k=G.stalker,P=G.P;Object.assign(P.p,{x:20,y:0,z:37.6});P.cy=Math.PI/2;k.wake({x:26.4,y:0,z:38.2});k.yaw=-Math.PI/2;k.see=.6;G.grace=0}");await watch(5,'first meeting')
await g.evaluate("()=>{const G=__G;G.caught('saw')}");await watch(18,'caught')
await g.evaluate("""()=>{const G=__G,g=G.ghosts.find(q=>q.id==='g_cook');G.stalker.sleep();G.stalker.wk=0;G.grace=0;g.cool=0;const s=G.N.snap({x:g.p.x+Math.sin(g.r)*3,y:g.p.y,z:g.p.z+Math.cos(g.r)*3});Object.assign(G.P.p,s);window.gg=g;setInterval(()=>{if(!G.phone)return;const h=g.p,P=G.P;P.cy=Math.atan2(h.x-P.p.x,h.z-P.p.z);P.cp=.02},20);G.api.phone(true)}""");await watch(3,'phone')
await g.evaluate("__G.shoot()");await watch(1.2,'shot')
await g.evaluate("()=>{const G=__G;G.api.phone(false);for(let i=0;i<6000;i++){const q=G.N.randomSpot(Math.random);if(q&&!gg.inside(q,1.4)){Object.assign(G.P.p,q);break}}}");await watch(7,'out')
print('errors',await g.evaluate("err"),await g.evaluate("[gg.done,gg.st,__G.mode]"))
