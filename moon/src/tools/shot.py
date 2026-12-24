import asyncio,sys,json,http.server,threading,functools
from playwright.async_api import async_playwright
def serve(d,port):
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
        def end_headers(s): s.send_header('Cache-Control','no-store');super().end_headers()
    H.extensions_map={**H.extensions_map,'.js':'text/javascript'}
    t=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=d));threading.Thread(target=t.serve_forever,daemon=True).start()
ARGS=['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
    serve('/home/claude/game',8123)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);g=await b.new_page(viewport={'width':1500,'height':820});g.on('console',lambda m:print(m.type,m.text) if m.type in('error',) else 0);g.on('pageerror',lambda e:print('ERR',e))
        await g.goto('http://127.0.0.1:8123/preview.html');await g.wait_for_function('window.ready',timeout=30000)
        for n,*r in json.load(open(sys.argv[1])):
            await g.evaluate('a=>shot(...a)',r);await g.screenshot(path=f'/home/claude/work/{n}.png')
        await b.close()
asyncio.run(main())
