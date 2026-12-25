# the packed game in real time: menu -> chapter page -> chapter n -> its opening -> play. C=chapter
import time,os
C=int(os.environ.get('C','2'))
bad=[];g.on('requestfailed',lambda r:bad.append(r.url[-60:]));g.on('response',lambda r:bad.append(f'{r.status} '+r.url[-60:]) if r.status>=400 else 0)
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("()=>{window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));__G.save.named=1;__G.save.tut=1;__G.save.intro=1;__G.save.cl={1:{t:600,c:3},2:{t:600,c:3},3:{t:600,c:3}};}")
await asyncio.sleep(1.2);await g.evaluate("document.querySelector('#tap').dispatchEvent(new PointerEvent('pointerup',{bubbles:true,cancelable:true}))");await g.wait_for_function("__G.mode==='title'",timeout=60000);await asyncio.sleep(1.2);await g.evaluate("__G.R.setPixelRatio(.5)")
await g.evaluate("document.querySelector('[data-k=start]').click()");await asyncio.sleep(.8);await snap('pc0');print(await g.evaluate("[...document.querySelectorAll('#chap .ch')].map(b=>b.innerText.replace(/\\n+/g,' / ')+(b.className.includes('no')?' (closed)':''))"))
t0=time.time();await g.evaluate("c=>document.querySelectorAll('#chap .ch')[c-1].click()",C)
await g.wait_for_function("__G.mode==='cine'",timeout=90000);print('opening after',round(time.time()-t0,1));await g.evaluate("__G.R.setPixelRatio(.5)")
o=[];last='';t0=time.time()
while time.time()-t0<float(os.environ.get('T','60')):
    s=await g.evaluate("[__G.mode,document.querySelector('#sub p').classList.contains('s')?document.querySelector('#sub p').textContent:'',document.querySelector('#call')&&document.querySelector('#call').className.includes('s')?'call':''].join('|')")
    if s!=last: o.append((round(time.time()-t0,1),s));last=s
    if s.startswith('play'): break
    await asyncio.sleep(.12)
for t,s in o: print(f'{t:6} {s}')
await asyncio.sleep(2);await snap('pc1')
r=await g.evaluate("performance.getEntriesByType('resource').map(e=>e.name.replace(/.*\\/moon\\//,'').replace(/\\?.*/,''))");print(len(r),'files',[x for x in r if 'snd' in x or 'atlas' in x or 'lm' in x])
print(await g.evaluate("[__G.mode,__G.L.ZID,err]"),bad[:6])
