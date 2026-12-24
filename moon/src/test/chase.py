# strips of ghosts hunting in the real game, seen from behind the hero (V=3) or by the eye (V=1)
import os
Z=int(os.environ.get('Z','1'));PICK=os.environ['PICK'];PRE=os.environ.get('PRE','h');ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None;D0=float(os.environ.get('D','5'));N=int(os.environ.get('N','6'));STEP=int(os.environ.get('STEP','9'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick="""+PICK+""";G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if Z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.caught1=G.caught;G.caught=()=>{};window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.grace=99;G.batt=100;G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0;await new Promise(r=>setTimeout(r,0))}G.nodraw=1}}""")
ids=await g.evaluate("__G.ghosts.map(q=>q.id)")
for i,k in enumerate(ids):
    if ONLY and k not in ONLY: continue
    await g.evaluate("""([i,D])=>{const G=__G,P=G.P,q=G.ghosts[i];G.light=1;for(const o of G.ghosts)if(o!==q)o.cool=99;let best=null,bd=9;for(let a=0;a<16;a++){const t=q.r+(a%2?-1:1)*Math.ceil(a/2)*.4;for(const d of[D,D-1,D-2]){const x=q.p.x+Math.sin(t)*d,z=q.p.z+Math.cos(t)*d,s=G.N.snap({x,y:q.p.y,z});if(s&&Math.hypot(s.x-x,s.z-z)<.35&&G.N.straight(s,{x:q.p.x+Math.sin(t)*.8,y:q.p.y,z:q.p.z+Math.cos(t)*.8})&&q.inside(s,-.6)){const e=(D-d)+a*.05;if(e<bd){bd=e;best=s}}}}best=best||G.N.snap({x:q.p.x+Math.sin(q.r)*2,y:q.p.y,z:q.p.z+Math.cos(q.r)*2});Object.assign(P.p,best);P.cy=P.yaw=Math.atan2(q.p.x-P.p.x,q.p.z-P.p.z);P.cp=-.05;P.pv=null}""",[i,D0])
    await g.evaluate("go(3)")
    await g.evaluate("""i=>{const G=__G,q=G.ghosts[i];q.st='aware';if(q.a.part&&q.a.part.mask)q.a.part.mask.visible=false;q.attack(false);}""",i)
    await g.evaluate("go(24)")
    for n in range(N):
        await g.evaluate("n=>go(n)",STEP);await snap(f'{PRE}_{k}_{n}')
    if os.environ.get('CLOSE'):
        await g.evaluate("i=>{const G=__G,q=G.ghosts[i];q.attack(false);G.caught1(q)}",i)
        for n,c in enumerate((2,5,6,7,6)): await g.evaluate('n=>go(n)',c);await snap(f'{PRE}c_{k}_{n}')
        await g.evaluate("async()=>{for(let i=0;i<60&&__G.mode!=='play';i++){await go(2);await new Promise(r=>setTimeout(r,50))}__G.UI.fade(0,1)}")
    print(k,await g.evaluate("i=>{const q=__G.ghosts[i];return[q.st,+q.v.toFixed(2),+q.dist().toFixed(2),__G.mode]}",i))
    await g.evaluate("""i=>{const G=__G,q=G.ghosts[i];q.done=1;q.st='gone';q.a.root.visible=false;G.mode='play';G.UI.sub('')}""",i);await g.evaluate("go(2)")
if os.environ.get('SAW'):
    await g.evaluate("()=>{const G=__G;G.mode='play';G.stalker.wake({x:G.P.p.x+Math.sin(G.P.cy)*1.4,y:G.P.p.y,z:G.P.p.z+Math.cos(G.P.cy)*1.4});G.caught1('saw')}")
    for n,c in enumerate((2,5,6,7,6)): await g.evaluate('n=>go(n)',c);await snap(f'{PRE}c_saw_{n}')
print(await g.evaluate("[__G.mode,err]"))
