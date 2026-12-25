# the card at the end of a chapter and the step into the next one (packed). C=chapter that has just ended
import time,os
C=int(os.environ.get('C','1'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""c=>{window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));const G=__G;G.UI.first(0);G.save.named=1;G.save.tut=1;G.save.intro=1;for(let i=1;i<c;i++)G.save.cl[i]={n:1,t:700};G.R.setPixelRatio(.5);G.begin(true,null,c)}""",C)
await g.wait_for_function("__G.mode==='play'",timeout=90000);await g.evaluate("()=>{const G=__G;G.time=754;for(const r of G.book){r.done=1;r.img='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='}G.ch.c.fin()}")
await asyncio.sleep(1.6);await snap('fn0');print(await g.evaluate("[__G.mode,document.querySelector('#fin').innerText.replace(/\\n+/g,' / '),__G.save.last,JSON.stringify(__G.save.cl)]"))
b=await g.evaluate("[...document.querySelectorAll('#fin button')].map(b=>b.innerText)");print(b)
n=[i for i,x in enumerate(b) if '챕터' in x]
if n:
    await g.evaluate("i=>document.querySelectorAll('#fin button')[i].click()",n[0]);t0=time.time();await g.wait_for_function("__G.mode==='cine'||__G.mode==='play'",timeout=90000);print('next after',round(time.time()-t0,1),await g.evaluate("[__G.mode,__G.cn,err]"))
else:
    await g.evaluate("()=>{[...document.querySelectorAll('#fin button')].find(b=>b.innerText.includes('메뉴')).click()}");await g.wait_for_function("__G.mode==='title'",timeout=60000);print('title',await g.evaluate("err"))
