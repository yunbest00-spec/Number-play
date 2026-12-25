import asyncio,sys,json,os
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
# what costs how much: python3 gpu2.py  (the unpacked game)
async def main():
    serve('/home/claude/game',8162)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS+['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':891,'height':411},device_scale_factor=1.75,has_touch=True,is_mobile=True);g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.on('console',lambda m:print(m.type,m.text[:200]) if m.type=='error' else 0)
        await g.goto('http://127.0.0.1:8162/index.html');await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
        await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
        await g.wait_for_function("__G.mode==='play'",timeout=90000)
        r=await g.evaluate("""async tests=>{const T=await import('three');const G=__G,P=G.P,N=G.N,gl=G.R.getContext(),px=new Uint8Array(4),o={};G.UI.fade(0,1);G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;G.caught=()=>{};
          const m=(n=9)=>{G.nodraw=0;const a=[];for(let i=0;i<n;i++){const t=performance.now();G.frame(1/60);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);a.push(performance.now()-t)}G.nodraw=1;a.sort((x,y)=>x-y);return +a[n>>1].toFixed(0)};
          const at=(x,y,z,r,l)=>{Object.assign(P.p,N.snap({x,y,z}));P.cy=P.yaw=r;P.cp=-.04;P.pv=null;P.mode='walk';G.api.light(!!l);G.batt=100;for(let i=0;i<25;i++)G.frame(1/30)};G.grace=999;G.stalker.sleep();at(17,0,33,0,1);const root=G.W_().root,all=[];root.traverse(q=>q.isMesh&&all.push(q));const me=G.me().root;
          o.base=[m(),m()];for(const[k,on,off]of tests){(0,eval)('window.F=async(G,T,root,all,me)=>{'+on+'}');await F(G,T,root,all,me);m(3);o[k]=m();(0,eval)('window.F=async(G,T,root,all,me)=>{'+off+'}');await F(G,T,root,all,me);m(3)}o.base2=m();return o}""",json.load(open(sys.argv[1])))
        for k,v in r.items(): print(k.ljust(26),v)
        await b.close()
asyncio.run(main())
