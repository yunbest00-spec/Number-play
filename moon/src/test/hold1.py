# holding one's breath with a real finger, in the packed game and in real time
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.set.q=0;G.begin(true)}")
await g.wait_for_function("__G.mode==='play'",timeout=120000);await asyncio.sleep(1.5)
cdp=await g.context.new_cdp_session(g)
async def touch(t,pts): await cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
setup="""()=>{const G=__G,s=G.stalker,o=G.HIDE.filter(o=>o.t==='locker'&&o.y<1)[0];if(G.P.hide)G.leave();G.P.act=0;Object.assign(G.P.p,{x:o.fx,y:o.y,z:o.fz});G.enter(o);G.grace=0;if(s.st==='off'){s.wake(s.stand(o));s.wk=0}Object.assign(s.p,s.stand(o));s.st='search';s.wait=0;s.path=[];s.todo=[o];s.home={...s.p};s.t=0;s.span=20;s.fu=0}"""
for keep in (1,0):
    await g.evaluate(setup);await g.wait_for_function("document.querySelector('.hb')&&document.querySelector('#ask').classList.contains('h')",timeout=20000)
    b=await g.evaluate("()=>{const r=document.querySelector('.hb').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}")
    await touch('touchStart',[(3,b[0],b[1])]);await asyncio.sleep(1.4);print('pressed',await g.evaluate("[document.querySelector('.hb').className,document.querySelector('.hb i').style.width]"))
    if keep: await asyncio.sleep(12)
    await touch('touchEnd',[]);await asyncio.sleep(4);print('kept' if keep else 'let go',await g.evaluate("[__G.mode,!!__G.P.hide,__G.stalker.st,document.querySelector('#sub p').textContent]"))
    await snap(f'hold{keep}')
await g.wait_for_function("__G.mode==='play'",timeout=60000);print(await g.evaluate("[document.querySelector('#sub p').textContent,err]"))
