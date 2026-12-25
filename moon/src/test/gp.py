import json,os
# every ghost of a part of the house, seen through the phone where it waits. Z=5,6 IDS='["g_cart",...]' (whole book) T=[frames,...]
Z=[int(v) for v in os.environ['Z'].split(',')];C=int(os.environ.get('C','2'));T=json.loads(os.environ.get('T','[6,30]'));D=float(os.environ.get('D','3.2'));IDS=json.loads(os.environ.get('IDS','null'));ONLY=os.environ.get('ONLY','')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""([c,ids])=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=ids;G.begin(true,null,c)}""",[C,IDS])
await g.wait_for_function("__G.mode==='play'",timeout=90000)
first=True
for z in Z:
    if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("z=>__G.ch.c.go(z)",z)
    n=await g.evaluate("__G.ghosts.map(g=>g.id)")
    for i,k in enumerate(n):
        if ONLY and k not in ONLY.split(','): continue
        q=await g.evaluate("""async([i,D])=>{const G=__G,P=G.P,N=G.N,g=G.ghosts[i];G.UI.fade(0,1);G.mode='play';G.lift=null;G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;G.batt=100;for(const q of G.ghosts){q.shown=1;q.put(q.s);q.cool=q===g?0:1e9}let b=null,bd=9;const tx=g.p.x,tz=g.p.z;for(let a=0;a<32;a++)for(const d of[D,D*.8,D*1.2,D*.65]){const w=g.r+a/32*6.283,x=tx+Math.sin(w)*d,z=tz+Math.cos(w)*d,s=N.snap({x,y:g.p.y>7?0:g.p.y,z});if(!s||Math.hypot(s.x-x,s.z-z)>.4||Math.abs(s.y-(g.s.f*3.9))>.4)continue;const c=Math.min(a,32-a)*.12+Math.abs(d-D)*.8+(N.sees({x:s.x,y:s.y+1.4,z:s.z},{x:tx,y:g.s.f*3.9+1.2,z:tz})?0:2.5);if(c<bd){bd=c;b=s}}if(!b)return 'no place';Object.assign(P.p,b);P.cy=P.yaw=Math.atan2(tx-b.x,tz-b.z);P.cp=(g.def.up?.45:-.04);P.pv=null;P.mode='walk';G.api.light(false);G.UI.sub('');G.api.phone(true,1);window.gi=i;return JSON.stringify([g.id,g.room,+b.x.toFixed(1),+b.z.toFixed(1),bd.toFixed(1)])}""",[i,D]);print(k,q)
        t=0
        for f in T:
            r=await g.evaluate("""async n=>{const G=__G;for(let i=0;i<n;i++){G.nodraw=1;const g=G.ghosts[gi];G.P.cy=G.P.yaw=Math.atan2(g.p.x-G.P.p.x,g.p.z-G.P.p.z);G.frame(1/30);await 0}G.nodraw=0;G.frame(1/30);const g=G.ghosts[gi];return JSON.stringify([G.mode,g.st,+g.focus.toFixed(2),+g.vis.toFixed(2),+g.dist().toFixed(1)])}""",f-t);t=f;await snap(f'gp_{z}_{k}_{f:03d}');print('  ',f,r)
        await g.evaluate("()=>{const G=__G;G.api.phone(false,1);G.mode='play';if(G.face)G.face=null}")
