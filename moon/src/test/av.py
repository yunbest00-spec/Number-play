# av.py jobs.json out cols : portraits of the children through avatar.html
import asyncio,sys,json,base64,io
from PIL import Image
from playwright.async_api import async_playwright
exec(open('/home/claude/game/tools/shot.py').read().split('async def main')[0])
async def main():
    serve('/home/claude/game',8127);J=json.load(open(sys.argv[1]));L=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);g=await b.new_page(viewport={'width':900,'height':900});g.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',e))
        await g.goto('http://127.0.0.1:8127/avatar.html');await g.wait_for_function('window.ready',timeout=30000)
        for o in J:
            await g.evaluate('o=>shot(o)',o);d=await g.evaluate("document.querySelector('canvas').toDataURL('image/jpeg',.92)");L.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB'))
        await b.close()
    c=int(sys.argv[3]);w=max(m.width for m in L);h=max(m.height for m in L);o=Image.new('RGB',(w*c,h*-(-len(L)//c)))
    for i,m in enumerate(L):o.paste(m,(i%c*w,i//c*h))
    o.save(f'/home/claude/work/{sys.argv[2]}.jpg',quality=92);print(o.size)
asyncio.run(main())
