import asyncio,sys
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
async def main():
    serve('/tmp/site',8135);bad=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS+['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':891,'height':411},device_scale_factor=1.3,has_touch=True,is_mobile=True);g=await c.new_page()
        g.on('response',lambda r:bad.append((r.status,r.url)) if r.status>=400 else 0);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.type,m.text[:200]) if m.type=='error' else 0)
        await g.goto('http://127.0.0.1:8135/Number-play/');await asyncio.sleep(3)
        print('root sw',await g.evaluate("navigator.serviceWorker.getRegistrations().then(r=>r.map(x=>x.scope))"))
        await g.goto('http://127.0.0.1:8135/Number-play/moon/');await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000);await g.evaluate("__G.manual=1")
        print('controlled by',await g.evaluate("navigator.serviceWorker.controller&&navigator.serviceWorker.controller.scriptURL"))
        await asyncio.sleep(14)
        print('scopes',await g.evaluate("navigator.serviceWorker.getRegistrations().then(r=>r.map(x=>x.scope))"));print('controlled by',await g.evaluate("navigator.serviceWorker.controller&&navigator.serviceWorker.controller.scriptURL"))
        print('cache',await g.evaluate("caches.keys().then(async k=>{const o={};for(const n of k)o[n]=(await (await caches.open(n)).keys()).length;return o})"));print('bad',bad)
        await c.set_offline(True);await g.reload();await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000);await asyncio.sleep(1);await g.screenshot(path='/home/claude/work/of.jpg',type='jpeg');print('offline start ok')
        await g.evaluate("()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.tut=0;G.pick=['g_pool','g_lib','g_pool'].slice(0,0).concat(['g_blink','g_tag']);G.mode='title';G.begin()}")
        r=await g.evaluate("async()=>{let n=0;const t0=performance.now();while(__G.mode!=='tut'&&__G.mode!=='title'&&performance.now()-t0<90000||n<4&&performance.now()-t0<90000){if(__G.pump){const p=__G.pump;p(.05);if(++n===30)document.querySelector('#skip').click()}await new Promise(r=>setTimeout(r,3));if(__G.mode==='tut')break}return[__G.mode,n,err.slice(0,2),!!__G.after]}");print('offline story',r)
        await g.evaluate("()=>{__G.mode='title';__G.pick=['g_mask','g_lock','g_leg'];__G.begin(true)}");await asyncio.sleep(9);print('offline, ghost never loaded:',await g.evaluate("[__G.mode,document.querySelector('#dlg').classList.contains('s')&&document.querySelector('#dlg').textContent]"))
        await b.close()
asyncio.run(main())
