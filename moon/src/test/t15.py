await g.wait_for_function("window.__G&&__G.mode==='title'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.manual=1;G.save.intro=1;G.save.tut=1;window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt)};window.gh=id=>G.ghosts.find(g=>g.id===id)}""")
n=0
for ids in (['g_pool','g_face','g_tag'],['g_lib','g_mask','g_leg']):
    await g.evaluate("(p)=>{__G.pick=p;__G.mode='title';return __G.begin(true)}",ids);await asyncio.sleep(1.5)
    for k in ids:
        if k in('g_mask','g_leg'): continue
        await g.evaluate("""(k)=>{const G=__G,q=gh(k);G.grace=1e9;Object.assign(G.P.p,{x:q.p.x+Math.sin(q.r)*3,y:q.p.y,z:q.p.z+Math.cos(q.r)*3});G.P.cy=q.r+Math.PI;G.P.cp=0;q.shown=1;G.api.phone(true);run(6);G.UI.sub('');G.manual=0;G.nodraw=1;window.done=0;G.playScene(q).then(()=>{window.done=1;G.manual=1})}""",k)
        L=await g.evaluate("(k)=>gh(k).scene().map(s=>s[0])",k);T=sum(L);print(k,L)
        for f in (.2,.55,.85):
            await asyncio.sleep(max(.05,T*(.33 if f>.2 else .2)-.4));await g.evaluate("()=>{__G.nodraw=0}");await asyncio.sleep(.55);await snap(f'x{n}');n+=1;await g.evaluate("()=>{__G.nodraw=1}")
        for _ in range(60):
            if await g.evaluate("window.done"): break
            await asyncio.sleep(.25)
        await g.evaluate("()=>{__G.nodraw=0;__G.api.phone(false);run(3)}")
