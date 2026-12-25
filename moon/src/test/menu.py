import json
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("()=>{const G=__G;G.save.named=1;G.save.intro=1;G.save.tut=1}")
await asyncio.sleep(1.5)
cdp=await g.context.new_cdp_session(g)
async def tap(x,y):
    await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':1}]});await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
await tap(300,200)
await g.wait_for_function("__G.mode==='title'",timeout=90000)
await asyncio.sleep(12);await snap('m0')
print(await g.evaluate("()=>[...document.querySelectorAll('#title .mb')].map(e=>e.dataset.k).join()"))
await g.evaluate("()=>{const e=[...document.querySelectorAll('#title .mb')].find(e=>/dress|look|wear|cos/.test(e.dataset.k));e.click()}")
await g.wait_for_function("__G.mode==='dress'",timeout=90000);await asyncio.sleep(12);await snap('m1')
await g.evaluate("()=>{__G.dz=1}");await asyncio.sleep(8);await snap('m2')
