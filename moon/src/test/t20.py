await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.save.named=1;G.manual=1;G.save.intro=1;G.save.tut=1;window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt)};window.gh=id=>G.ghosts.find(g=>g.id===id);
window.stand=(q,D)=>{const N=G.N;for(let k=0;k<20;k++){const a=q.r+(k%2?1:-1)*Math.ceil(k/2)*.35,c=N.snap({x:q.p.x+Math.sin(a)*D,y:q.p.y,z:q.p.z+Math.cos(a)*D});if(c&&Math.abs(c.y-q.p.y)<.3&&N.sees({x:c.x,y:c.y+1.3,z:c.z},{x:q.p.x,y:q.p.y+1.4,z:q.p.z},q.box)){Object.assign(G.P.p,c);G.P.cy=Math.atan2(q.p.x-c.x,q.p.z-c.z);G.P.cp=.0;return true}}return false}}""")
n=0
for ids in (['g_blink','g_mask','g_lib'],['g_leg','g_plaster','g_face']):
    await g.evaluate("(p)=>{__G.pick=p;__G.mode='title';return __G.begin(true)}",ids);await asyncio.sleep(1.5)
    for k in ids:
        ok=await g.evaluate("(k)=>{const G=__G,q=gh(k);G.grace=1e9;q.shown=1;const o=stand(q,k==='g_lib'?4.4:2.7);if(k==='g_lib')G.P.cp=.32;if(!G.phone)G.api.phone(true);run(k==='g_blink'?24:34);G.UI.sub('');return [o,q.st,q.key]}",k);print(k,ok);await snap(f'x{n}');n+=1
        await g.evaluate("(k)=>{const q=gh(k);q.put(q.s);q.done=1;q.a.root.visible=false}",k)
