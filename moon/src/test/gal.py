# pictures of every ghost of a zone as the player meets it
import time,math,os
Z=int(os.environ.get('Z','1'));PICK=os.environ['PICK'];PRE=os.environ.get('PRE','g')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;for(const k of Object.keys(G.save.seen||{}))0;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick="""+PICK+""";G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if Z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z)
await g.evaluate("""()=>{__G.UI.fade(0,1);window.go=async(n,dt=1/30)=>{const G=__G;for(let i=0;i<n;i++){G.grace=99;G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0;await new Promise(r=>setTimeout(r,0))}G.nodraw=1}}""")
ids=await g.evaluate("__G.ghosts.map(q=>q.id)");print(ids)
for i,k in enumerate(ids):
    await g.evaluate("""([i,D])=>{const G=__G,P=G.P,q=G.ghosts[i];G.light=1;for(const o of G.ghosts)if(o!==q)o.cool=99;const r=q.r,d=D;let best=null;for(let a=0;a<12;a++){const t=r+(a%2?-1:1)*Math.ceil(a/2)*.45,x=q.p.x+Math.sin(t)*d,z=q.p.z+Math.cos(t)*d;const s=G.N.snap({x,y:q.p.y,z});if(s&&Math.hypot(s.x-x,s.z-z)<.35){best=s;break}}best=best||G.N.snap({x:q.p.x+Math.sin(r)*d,y:q.p.y,z:q.p.z+Math.cos(r)*d});Object.assign(P.p,best);P.cy=P.yaw=Math.atan2(q.p.x-P.p.x,q.p.z-P.p.z);P.cp=q.up?.35:-.02;q.cool=99;G.api.phone(true)}""",[i,2.1])
    await g.evaluate("go(24)");await snap(f'{PRE}{i}a')
    await g.evaluate("i=>{const q=__G.ghosts[i];q.cool=0;q.noticed();}",i);await g.evaluate("go(26)");await snap(f'{PRE}{i}b')
    await g.evaluate("""i=>{const G=__G,P=G.P,q=G.ghosts[i];if(q.asking)G.UI.askEnd();G.caught0=G.caughtN;q.attack(false);G.api.phone(false)}""",i)
    await g.evaluate("""i=>{const G=__G,P=G.P,q=G.ghosts[i];window.keep=setInterval(()=>0,1e6);const a=Math.atan2(P.p.x-q.p.x,P.p.z-q.p.z);const s=G.N.snap({x:q.p.x+Math.sin(a)*3.2,y:q.p.y,z:q.p.z+Math.cos(a)*3.2});if(s)Object.assign(P.p,s);P.cy=P.yaw=Math.atan2(q.p.x-P.p.x,q.p.z-P.p.z);P.cp=-.08}""",i)
    await g.evaluate("go(16)");await snap(f'{PRE}{i}c')
    await g.evaluate("""i=>{const G=__G,q=G.ghosts[i];q.done=1;q.st='gone';q.a.root.visible=false;G.mode='play'}""",i);await g.evaluate("go(4)")
print(await g.evaluate("[__G.mode,err]"))
