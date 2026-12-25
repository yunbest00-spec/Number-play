import asyncio,sys,json,base64
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
async def main():
    jobs=json.loads(sys.argv[1]);serve('/home/claude/game',8142)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);g=await b.new_page(viewport={'width':1680,'height':1100});g.on('console',lambda m:print(m.type,m.text[:900]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',str(e)[:700]))
        await g.goto('http://127.0.0.1:8142/faces.html');await g.wait_for_function('window.ready',timeout=30000)
        for n,sex,l,t,o in jobs:
            l=l or await g.evaluate('MOODS');await g.evaluate('([a,b,c,d])=>sheet(a,b,c,d)',[sex,l,t,o]);bb=await g.evaluate("(()=>{const c=document.querySelector('canvas');return[c.width,c.height]})()");await g.screenshot(path=f'/home/claude/work/{n}.jpg',type='jpeg',quality=90,clip={'x':0,'y':0,'width':bb[0],'height':bb[1]})
        await b.close()
asyncio.run(main())
