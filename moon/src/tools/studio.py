import asyncio,sys,json
sys.path.insert(0,'/home/claude/game/tools')
from playwright.async_api import async_playwright
import importlib.util
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
async def main():
    serve('/home/claude/game',8124);jobs=json.load(open(sys.argv[1]))
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);g=await b.new_page(viewport={'width':1600,'height':1000},device_scale_factor=1);g.on('console',lambda m:print(m.type,m.text) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',e))
        await g.goto('http://127.0.0.1:8124/studio.html');await g.wait_for_function('window.ready',timeout=30000)
        for n,o in jobs:
            await g.evaluate('o=>shot(o)',o);d=await g.evaluate("document.querySelector('canvas').toDataURL('image/png')")
            import base64;open(f'/home/claude/work/{n}.png','wb').write(base64.b64decode(d.split(',')[1]))
        await b.close()
asyncio.run(main())
