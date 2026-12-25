import json,os
# the time-stop films: C=3 ZI='{"8":["g_wheel"],...}' EV=seconds between pictures N=pictures
C=int(os.environ.get('C','3'));ZI=json.loads(os.environ['ZI']);EV=float(os.environ.get('EV','.8'));NP=int(os.environ.get('N','9'));DD=json.loads(os.environ.get('DD','{}'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""c=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen={book:1,low:1,duck:2,glare:1};G.begin(true,null,c)}""",C)
await g.wait_for_function("__G.mode==='play'",timeout=90000)
for z,ids in ZI.items():
    z=int(z)
    if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",z)
    for k in ids:
        q=await g.evaluate("""async([id,D])=>{const G=__G,P=G.P,N=G.N,g=G.ghosts.find(q=>q.id===id);G.UI.fade(0,1);G.mode='play';G.lift=null;G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;G.batt=100;for(const q of G.ghosts){q.put(q.s);q.cool=q===g?0:1e9}g.shown=0;delete G.save.seen[id];let b=null,bd=9;const tx=g.p.x,tz=g.p.z;for(let a=0;a<32;a++)for(const d of[D,D*.8,D*1.2,D*.65]){const w=g.r+a/32*6.283,x=tx+Math.sin(w)*d,z=tz+Math.cos(w)*d,s=N.snap({x,y:g.s.f*3.9,z});if(!s||Math.hypot(s.x-x,s.z-z)>.4||Math.abs(s.y-(g.s.f*3.9))>.4)continue;const c=Math.min(a,32-a)*.12+Math.abs(d-D)*.8+(N.sees({x:s.x,y:s.y+1.4,z:s.z},{x:tx,y:g.s.f*3.9+1.2,z:tz},g.box)?0:2.5);if(c<bd){bd=c;b=s}}if(!b)return 'no place';Object.assign(P.p,b);P.cy=P.yaw=Math.atan2(tx-b.x,tz-b.z);P.cp=-.06;P.pv=null;P.mode='walk';G.api.light(false);G.UI.sub('');G.api.phone(true,1);window.gg=g;let n=0;const V=new(G.scene.position.constructor)();while(G.mode!=='cine'&&n++<160){g.target(V);P.cy=Math.atan2(V.x-P.p.x,V.z-P.p.z);P.cp=Math.atan2(V.y-(P.p.y+1.3),Math.hypot(V.x-P.p.x,V.z-P.p.z));G.nodraw=1;G.frame(1/30);await 0}return [G.mode,n,g.st]}""",[k,DD.get(k,3.2)]);print(k,q)
        for i in range(NP):
            r=await g.evaluate("""async n=>{const G=__G;for(let i=0;i<n;i++){G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(1/30)}else G.frame(1/30);await new Promise(r=>setTimeout(r,0));if(G.mode!=='cine')break}G.nodraw=1;return [G.mode,err.length]}""",round(EV*30))
            await snap(f'vd_{k}_{i}')
            if r[0]!='cine': break
        print('  ended',i,r);await g.evaluate("async()=>{const G=__G;G.nodraw=1;for(let i=0;i<500&&G.mode==='cine';i++){if(G.pump){const p=G.pump;p(1/30)}else G.frame(1/30);await new Promise(r=>setTimeout(r,0))}G.api.phone(false,1);G.mode='play';if(G.face)G.face=null}")
print(await g.evaluate("err"))
