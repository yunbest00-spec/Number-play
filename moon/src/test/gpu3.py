import asyncio,sys,json,os
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
# drawing cost of places in the later chapters: python3 gpu3.py root port path
ROOT,PT,PATH=sys.argv[1],int(sys.argv[2]),sys.argv[3]
PL=json.loads(os.environ.get('PL','[[1,17,0,33,0],[5,15,0,34,3.14],[6,13,0,38.6,1.57],[7,16.6,3.9,38.4,0],[8,17,0,30.5,0.6],[10,8,0,38.4,1.57],[11,0,0,3,0],[11,8,0,20,1.2],[12,0,0,3,0],[12,0,0,24,0.4]]'))
async def main():
    serve(ROOT,PT)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS+['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':891,'height':411},device_scale_factor=1.75,has_touch=True,is_mobile=True);g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        await g.goto(f'http://127.0.0.1:{PT}{PATH}');await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
        await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.all=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true})}""")
        ch=0
        for z,x,y,zz,r in PL:
            C=1 if z<5 else 2 if z<8 else 3 if z<11 else 4
            if C!=ch: await g.evaluate("c=>{__G.UI.first(0);__G.mode='title';__G.begin(true,null,c)}",C);await g.wait_for_function("__G.mode==='play'",timeout=90000);ch=C
            if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",z)
            q=await g.evaluate("""([x,y,z,r])=>{const G=__G,P=G.P,N=G.N,gl=G.R.getContext(),px=new Uint8Array(4),o=[];G.UI.fade(0,1);G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;G.caught=()=>{};G.grace=999;G.stalker.sleep();G.stalker.wk=0;
             for(const l of[0,1]){Object.assign(P.p,N.snap({x,y,z})||P.p);P.cy=P.yaw=r;P.cp=-.04;P.pv=null;P.mode='walk';G.api.light(!!l);G.batt=100;for(let i=0;i<25;i++)G.frame(1/30);G.nodraw=0;const a=[];for(let i=0;i<6;i++){const t=performance.now();G.frame(1/60);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);a.push(performance.now()-t)}G.nodraw=1;a.sort((x,y)=>x-y);o.push([+a[2].toFixed(0),G.R.info.render.calls,Math.round(G.R.info.render.triangles/1000)])}return o}""",[x,y,zz,r]);print(z,[x,zz],'off',q[0],'lamp',q[1],flush=True)
        await b.close()
asyncio.run(main())
