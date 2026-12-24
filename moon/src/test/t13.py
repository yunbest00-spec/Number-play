await g.wait_for_function("window.__G&&__G.mode==='title'",timeout=120000)
await g.evaluate("()=>{__G.nodraw=1;__G.pick=['g_pool','g_face','g_blink']}")
await g.click('#tStart');await asyncio.sleep(.3);await g.screenshot(path='/home/claude/work/w0.jpg',type='jpeg')
await g.evaluate("()=>[...document.querySelectorAll('#dlg button')].find(b=>b.textContent==='시작').click()")
import time
async def shotwhen(txt,name,delay):
    t=time.time()
    while time.time()-t<60:
        s=await g.evaluate("document.querySelector('#sub p').textContent")
        if txt in s: break
        await asyncio.sleep(.08)
    await asyncio.sleep(delay);await g.evaluate("()=>{__G.nodraw=0}");await asyncio.sleep(.9);await snap(name);await g.evaluate("()=>{__G.nodraw=1}")
await shotwhen('12월 24일','w1',1.5);await shotwhen('분실물','w2',1.2);await shotwhen('그거 하자','w3',1.2);await shotwhen('동그라미','w4',1.6);await shotwhen('누가 움직였어','w5',1.2);await shotwhen('저 혼자','w6',1.0)
await shotwhen('사라졌다','w7',.5)
await g.wait_for_function("__G.mode==='tut'",timeout=60000)
print(await g.evaluate("[__G.mode,__G.hist]"))
await g.evaluate("()=>{__G.manual=1;window.run=(n,dt=1/30)=>{__G.nodraw=1;for(let i=0;i<n-1;i++)__G.frame(dt);__G.nodraw=0;__G.frame(dt)}}")
await g.evaluate("()=>{const G=__G;G.In.y=1;run(45);G.In.y=0;run(3);G.turn(400,0);run(3);G.In.soft=1;G.In.y=1;run(60);G.In.soft=0;G.In.y=0;run(4);const o=G.HIDE.find(h=>h.t==='locker'&&h.y<1&&h.x>11&&h.x<12);Object.assign(G.P.p,{x:o.fx,y:0,z:o.fz-.3});G.P.cy=0;run(6);G.onAct();run(20);G.onAct();run(20);G.api.light(true);run(6);Object.assign(G.P.p,{x:11,y:0,z:38.3});G.P.cy=Math.PI;G.P.cp=.02;run(40);G.api.phone(true);run(20)}");await snap('w8')
await g.go_back();await asyncio.sleep(.4);print('back',await g.evaluate("[__G.paused,__G.mode,__G.hist]"));await snap('w9')
await g.go_back();await asyncio.sleep(.4);print('back',await g.evaluate("[__G.paused,__G.mode,__G.hist]"))
