# the view out of every new kind of hiding place, with the pursuer standing in front of it (n=2) and without (n=1)
import os
Z=int(os.environ.get('Z','1'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if Z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.grace=99;G.batt=100;G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0;await new Promise(r=>setTimeout(r,0))}G.nodraw=1}}""")
ks=await g.evaluate("[...new Set(__G.HIDE.map(o=>o.t))]");print(Z,len(await g.evaluate("__G.HIDE.map(o=>o.t)")),ks)
await g.evaluate("__G.UI.sub('');__G.UI.goal('')")
for k in ks:
    if k in('locker','stall','bed') and Z>1: continue
    r=await g.evaluate("""k=>{const G=__G,o=G.HIDE.find(o=>o.t===k);if(G.P.hide)G.leave();G.P.act=0;G.P.p.x=o.fx;G.P.p.z=o.fz;G.P.p.y=o.y;G.enter(o);return[o.t,+o.fx.toFixed(1),+o.fz.toFixed(1)]}""",k)
    await g.evaluate("go(3)");await snap(f'hd_{Z}{k}_1')
    await g.evaluate("""k=>{const G=__G,o=G.HIDE.find(o=>o.t===k),s=G.stalker;s.wake({x:o.fx,y:o.y,z:o.fz});s.st='peek';s.at=o;s.wait=99;s.yaw=o.r+Math.PI}""",k)
    await g.evaluate("go(14)");await snap(f'hd_{Z}{k}_2');await g.evaluate("__G.stalker.sleep()")
print(await g.evaluate("[__G.mode,err]"))
