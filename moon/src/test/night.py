# every scare and every urgent event of the night, one after the other, with pictures
import os
Z=int(os.environ.get('Z','1'));L_=os.environ.get('L','glimpse,cross,behind,rattle,door,call,face,ring,blackout,cast,stomp,march').split(',')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=PICK_;G.begin(true)}""".replace('PICK_',os.environ.get('PICK','null')))
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if Z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0;await new Promise(r=>setTimeout(r,0))}G.nodraw=1};
 // a long view: the place and direction with the farthest wall
 window.spot=()=>{const P=G.P,N=G.N;let b=null;for(let i=0;i<260;i++){const s=N.randomSpot(Math.random);if(!s||G.ghosts.some(g=>g.inside(s,1)))continue;const a=Math.random()*6.283,m=N.ray({x:s.x,y:s.y+1.2,z:s.z},{x:Math.sin(a),y:0,z:Math.cos(a)},22,true);if(!b||m>b.m)b={s,a,m}}Object.assign(P.p,b.s);P.cy=P.yaw=b.a;P.cp=-.04;P.pv=null;P.hide=null;return[+b.m.toFixed(1),G.L.roomOf(b.s)]}}""")
for k in L_:
    r=0;w=None
    for t in range(14):
        w=await g.evaluate("spot()")
        await g.evaluate("k=>{const G=__G;G.mode='play';G.night.jobs=[];G.grace=0;G.stalker.fu=0;if(k!=='face')G.api.phone(false,1);G.stalker.wake({x:G.N.randomSpot(Math.random).x,y:0,z:30});G.stalker.st='patrol';G.stalker.path=[];for(const g of G.ghosts)if(!g.done){g.loan=null;g.put(g.s);g.cool=60}G.UI.sub('')}",k)
        if k=='face': await g.evaluate("__G.api.phone(true)")
        await g.evaluate("__G.grace=9;go(6)");await g.evaluate("__G.grace=0")
        r=await g.evaluate("k=>__G.night[k]()",k)
        if r: break
    print(k,r,w)
    if not r: continue
    for n,c in enumerate({'glimpse':(8,6,8,10),'cross':(6,6,6,6),'face':(3,4,5,6),'march':(24,30,40,50),'cast':(30,50,30,30),'ring':(10,40,50,60),'blackout':(6,20,60,60),'flashes':(1,3,3,3)}.get(k,(12,20,20,20))):
        await g.evaluate('n=>{__G.stalker.st!=="off"&&0;return go(n)}',c);await snap(f'nt_{k}_{n}')
    print('   ',await g.evaluate("[__G.mode,__G.stalker.st,document.querySelector('#sub p').textContent,document.querySelector('#clock').textContent]"))
    if await g.evaluate("__G.mode!=='play'"):
        await g.evaluate("async()=>{for(let i=0;i<80&&__G.mode!=='play';i++){await go(2);await new Promise(r=>setTimeout(r,50))}__G.UI.fade(0,1)}")
print(await g.evaluate("[__G.mode,err]"))
