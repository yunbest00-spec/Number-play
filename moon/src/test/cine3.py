# the time-stop scenes: two pictures of each of the three shots
import os
Z=int(os.environ.get('Z','1'));PICK=os.environ['PICK']
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick="""+PICK+""";G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if Z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0;await new Promise(r=>setTimeout(r,0))}G.nodraw=1}}""")
for i,k in enumerate(await g.evaluate("__G.ghosts.map(q=>[q.id,!!q.video])")):
    if not k[1]: continue
    await g.evaluate("""i=>{const G=__G,P=G.P,q=G.ghosts[i];const s=G.N.snap({x:q.p.x+Math.sin(q.r)*2.4,y:q.p.y,z:q.p.z+Math.cos(q.r)*2.4});Object.assign(P.p,s);P.cy=P.yaw=Math.atan2(q.p.x-P.p.x,q.p.z-P.p.z);G.api.phone(true);G.playScene(q)}""",i)
    n=0;t=0
    while await g.evaluate("__G.mode==='cine'") and n<26:
        await g.evaluate('n=>go(n)',11 if n<12 else 5);await snap(f'cn_{k[0]}_{n}');n+=1
    print(k[0],n);await g.evaluate("i=>{const G=__G,q=G.ghosts[i];q.done=1;q.st='gone';q.a.root.visible=false;G.UI.askEnd();G.api.phone(false,1);G.mode='play'}",i);await g.evaluate("go(3)")
print(await g.evaluate("err"))
