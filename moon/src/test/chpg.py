# the menu of somebody who began chapter 1 but has not finished it
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("()=>{window.err=[];addEventListener('error',e=>err.push(e.message));__G.save.named=1;__G.save.tut=1;__G.save.intro=1;__G.save.cl={};__G.save.all=0}")
await asyncio.sleep(1.0);await g.evaluate("document.querySelector('#tap').dispatchEvent(new PointerEvent('pointerup',{bubbles:true,cancelable:true}))");await g.wait_for_function("__G.mode==='title'",timeout=60000);await asyncio.sleep(1.2);await g.evaluate("__G.R.setPixelRatio(.5)")
print(await g.evaluate("[...document.querySelectorAll('#title .mb')].map(b=>b.innerText.replace(/\\n+/g,' / '))"))
await g.evaluate("document.querySelector('[data-k=start]').click()");await asyncio.sleep(.9);await snap('pg0');print(await g.evaluate("[...document.querySelectorAll('#chap button')].map(b=>b.innerText.replace(/\\n+/g,' / ')+' ['+b.className+']')"))
await g.evaluate("document.querySelector('#chap .all').click()");await asyncio.sleep(.4);await snap('pg1');await g.evaluate("document.querySelector('#chap .all').click()");await asyncio.sleep(.4);await snap('pg2');print(await g.evaluate("[[...document.querySelectorAll('#chap button')].map(b=>b.className),err]"))
