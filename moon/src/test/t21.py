await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.add_script_tag(path='/home/claude/work/bot.js')
await g.evaluate("()=>{__G.UI.first(0);__G.save.named=1;__G.save.intro=1;__G.save.tut=1;__G.manual=1;__G.mode='title'}")
for ids in (['g_pool','g_face','g_mask'],['g_lib','g_leg','g_blink'],['g_plaster','g_lock','g_tag']):
    await g.evaluate("()=>{window.sg=__G.stalker.hear;}")
    try:
        r=await asyncio.wait_for(g.evaluate("ids=>bot(ids,{grace:9})",ids),110)
        print('\n'.join(r))
    except Exception as e: print('FAIL',ids,str(e)[:400]);print(await g.evaluate("[__G.mode,__G.P.p,__G.ghosts.map(g=>g.id+g.st)]"))
    if await g.evaluate("__G.mode")!='play': await asyncio.sleep(14)
    print('mode',await g.evaluate("__G.mode"));print('---')
