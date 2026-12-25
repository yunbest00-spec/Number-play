import os
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
for z in (4,):
    await g.evaluate("async z=>{__G.api.light(false);__G.mode='load';await __G.ch.c.go(z);__G.mode='play';__G.UI.fade(0,1);__G.stalker.sleep();__G.stalker.wk=0;__G.night.sc=__G.night.ur=1e9;for(const q of __G.ghosts)q.cool=1e9;if(z===4)Object.assign(__G.P.p,{x:0,y:0,z:9});else Object.assign(__G.P.p,__G.N.snap({x:20,y:0,z:37.6}));__G.P.cy=z===4?0:1.57}",z)
    await g.evaluate("()=>{for(let i=0;i<50;i++)__G.frame(1/30)}");await snap(f'z{z}_0');
    await g.evaluate("()=>{__G.api.light(true);for(let i=0;i<20;i++)__G.frame(1/30)}");await snap(f'z{z}_1')
await g.evaluate("()=>{__G.mode='x'}")
print(await g.evaluate("err"))
