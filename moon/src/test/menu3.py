import time
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("()=>{const G=__G;window.err=[];addEventListener('error',e=>err.push(e.message));addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));G.manual=1;G.save.named=1;G.UI.first(0)}")
await g.evaluate("()=>{__G.title&&__G.title();__G.nodraw=0;for(let i=0;i<40;i++){__G.nodraw=i<39;__G.frame(1/30)}__G.nodraw=0}")
await snap('mn0');print(await g.evaluate("[__G.mode,err]"))
await g.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>/꾸미기/.test(b.textContent));b&&(b.onclick?b.onclick():b.click());}")
await asyncio.sleep(1.5)
for i in range(3):
    await g.evaluate("()=>{for(let i=0;i<30;i++){__G.nodraw=i<29;__G.frame(1/30)}__G.nodraw=0}");await snap(f'mn{i+1}')
print(await g.evaluate("[__G.mode,err]"))
await g.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>/신발/.test(b.textContent));b&&(b.onclick?b.onclick():b.click());for(let i=0;i<60;i++){__G.nodraw=i<59;__G.frame(1/30)}__G.nodraw=0}");await snap('mn3')
