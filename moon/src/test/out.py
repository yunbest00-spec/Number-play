import json
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await asyncio.sleep(1.5);await g.evaluate("()=>{const G=__G;G.manual=1;for(let i=0;i<3;i++)G.frame(1/30)}");await snap('o0')
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("z=>__G.ch.c.go(z)",4)
print(await g.evaluate("(()=>{const G=__G;return JSON.stringify([G.mode,G.P.p,G.P.yaw])})()"))
i=1
for x,z,r,p,l in [(0,3,0,-.05,0),(0,12,3.14,-.18,1),(14,16,2.4,-.12,1),(-14,10,-2.6,-.12,0),(26,20,-2.2,-.14,1)]:
    q=await g.evaluate("""async([x,z,r,p,l])=>{const G=__G;G.UI.fade(0,1);G.mode='play';G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;for(const q of G.ghosts)q.cool=1e9;Object.assign(G.P.p,G.N.snap({x,y:0,z}));G.P.cy=G.P.yaw=r;G.P.cp=p;G.P.pv=null;G.api.light(!!l);for(let i=0;i<14;i++){G.nodraw=1;G.frame(1/30);await 0}G.nodraw=0;G.frame(1/30);return JSON.stringify([G.P.p.x,G.P.p.z])}""",[x,z,r,p,l]);print(q);await snap(f'o{i}');i+=1
