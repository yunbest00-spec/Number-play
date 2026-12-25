import json,os
# what one sees when a ghost has caught her: C=3 ZI='{"8":["g_wheel"],...}' AT=[frames]
C=int(os.environ.get('C','3'));ZI=json.loads(os.environ['ZI']);AT=json.loads(os.environ.get('AT','[14,22,30,40]'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""c=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.begin(true,null,c)}""",C)
await g.wait_for_function("__G.mode==='play'",timeout=90000)
for z,ids in ZI.items():
    z=int(z)
    if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",z)
    for k in ids:
        q=await g.evaluate("""id=>{const G=__G,P=G.P,N=G.N,g=G.ghosts.find(q=>q.id===id);if(!g)return 'none';G.UI.fade(0,1);G.mode='play';G.grace=0;G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;for(const q of G.ghosts){q.shown=1;q.put(q.s);q.cool=1e9}const s=N.snap({x:g.s.x,y:g.s.f*3.9,z:g.s.z+3})||N.snap({x:g.s.c[0],y:g.s.f*3.9,z:g.s.c[1]});Object.assign(P.p,s);P.pv=null;P.cy=P.yaw=Math.atan2(g.p.x-P.p.x,g.p.z-P.p.z);P.cp=0;P.mode='walk';for(let i=0;i<6;i++)G.frame(1/30);g.cool=0;g.attack();for(let i=0;i<10;i++)G.frame(1/30);if(G.mode==='play')G.caught(g);return [G.mode,g.st]}""",k);print(k,q)
        t=0
        for i,f in enumerate(AT):
            r=await g.evaluate("""async n=>{const G=__G;for(let i=0;i<n;i++){G.nodraw=i<n-1;G.frame(1/30);await new Promise(r=>setTimeout(r,2))}G.nodraw=1;return [G.mode,G.face?1:0]}""",f-t);t=f;await snap(f'gb_{k}_{i}')
        print('  ',r);await g.evaluate("async()=>{const G=__G;G.nodraw=1;for(let i=0;i<260&&G.mode!=='play';i++){G.frame(1/30);await new Promise(r=>setTimeout(r,14))}}");await g.wait_for_function("__G.mode==='play'",timeout=20000)
print(await g.evaluate("err"))
