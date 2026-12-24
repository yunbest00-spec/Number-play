import time,math,os
Z=int(os.environ.get('Z','2'));VW=json.loads(os.environ.get('VIEWS','[]'));PRE=os.environ.get('PRE','z')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));
G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick=['g_pool','g_face','g_curtain','g_mask','g_lift','g_plaster','g_tag','g_runner'];G.begin(true);
window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt);G.nodraw=1}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("run(5)");print('zone 1 ok',await g.evaluate("[__G.L.ZID,__G.ghosts.map(g=>[g.id,g.room]),err]"))
if Z>1:
    t0=time.time();await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z);print('zone',Z,round(time.time()-t0,1),'s',await g.evaluate("[__G.L.ZID,__G.ghosts.map(g=>[g.id,g.room]),Object.keys(__G.locks),err]"))
await g.evaluate("()=>{const f=document.querySelector('#fade');f.style.transition='none';f.style.opacity=0}")
for i,(x,y,z,yaw,pitch,ph,li) in enumerate(VW):
    await g.evaluate("([x,y,z,a,b,p,l])=>{const G=__G;for(const g of G.ghosts)g.st='gone';G.stalker.sleep&&G.stalker.sleep();Object.assign(G.P.p,{x,y,z});G.P.cy=G.P.yaw=a;G.P.cp=b;G.P.vy=0;G.phone=!!p;G.tab='cam';G.light=!!l;G.UI.phone(p,'cam');G.batt=100;G.mode='play';G.grace=99;run(25)}",[x,y,z,yaw,pitch,ph,li]);await snap(f'{PRE}{i}')
print(await g.evaluate("[err,__G.R.info.render.calls,__G.R.info.render.triangles,__G.P.p]"))
