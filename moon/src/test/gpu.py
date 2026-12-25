import asyncio,sys,json,os
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
# time to draw fixed pictures with a software renderer: python3 gpu.py root port path
ROOT,PT,PATH=sys.argv[1],int(sys.argv[2]),sys.argv[3]
async def main():
    serve(ROOT,PT)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS+['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':891,'height':411},device_scale_factor=1.75,has_touch=True,is_mobile=True);g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        await g.goto(f'http://127.0.0.1:{PT}{PATH}');await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
        await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
        await g.wait_for_function("__G.mode==='play'",timeout=90000)
        r=await g.evaluate("""async()=>{const G=__G,P=G.P,N=G.N,gl=G.R.getContext(),px=new Uint8Array(4),o={};G.UI.fade(0,1);G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;G.caught=()=>{};
          const m=(k,n=7)=>{G.nodraw=0;const a=[];for(let i=0;i<n;i++){const t=performance.now();G.frame(1/60);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);a.push(performance.now()-t)}G.nodraw=1;a.sort((x,y)=>x-y);o[k]=[+a[n>>1].toFixed(0),G.R.info.render.calls,G.R.info.render.triangles]};
          const at=(x,y,z,r,l)=>{Object.assign(P.p,N.snap({x,y,z}));P.cy=P.yaw=r;P.cp=-.04;P.pv=null;P.mode='walk';G.api.light(!!l);G.batt=100;for(let i=0;i<25;i++)G.frame(1/30)};
          G.grace=999;G.stalker.sleep();at(17,0,33,0,0);m('hall');at(17,0,33,0,1);m('hall_lamp');at(8,0,37.5,-1.57,1);m('corridor_lamp');
          G.stalker.wake(N.snap({x:P.p.x-4,y:P.p.y,z:P.p.z}));for(let i=0;i<10;i++)G.frame(1/30);m('him');G.stalker.sleep();const q=G.ghosts[0];Object.assign(P.p,N.snap({x:q.p.x+2.5,y:q.p.y,z:q.p.z+1.6}));P.cy=P.yaw=Math.atan2(q.p.x-P.p.x,q.p.z-P.p.z);G.api.phone(true,1);for(let i=0;i<6;i++)G.frame(1/30);m('phone');o.size=[G.R.domElement.width,G.R.domElement.height];return o}""")
        print(ROOT.split('/')[-1],json.dumps(r));await b.close()
asyncio.run(main())
