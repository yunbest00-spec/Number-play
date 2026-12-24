import asyncio,sys,json,base64
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
SCRIPT=open(sys.argv[1]).read();W,H=(int(v) for v in(sys.argv[2].split('x') if len(sys.argv)>2 else('780','360')))
async def main():
    serve('/tmp/site',8133)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS+['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=float(__import__('os').environ.get('DPR','1')),has_touch=True,is_mobile=True);g=await c.new_page()
        g.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'swiftshader' not in m.text.lower() else 0);g.on('pageerror',lambda e:print('ERR',str(e)[:600],(e.stack or '')[:500]))
        await g.goto('http://127.0.0.1:8133/Number-play/moon/')
        async def snap(n): await g.screenshot(path=f'/home/claude/work/{n}.jpg',type='jpeg',quality=88,timeout=90000)
        ns={'g':g,'snap':snap,'asyncio':asyncio,'json':json};exec('async def run():\n'+'\n'.join('    '+l for l in SCRIPT.split('\n')),ns);await ns['run']();await b.close()
asyncio.run(main())
