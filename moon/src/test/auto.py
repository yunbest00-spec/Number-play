# the sharpness follows the speed: a page whose clock is driven by hand
import asyncio
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
async def main():
    serve('/home/claude/game',8177)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS+['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':891,'height':411},device_scale_factor=2.625,has_touch=True,is_mobile=True);g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        await g.goto('http://127.0.0.1:8177/index.html');await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
        await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.set.q=-1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
        await g.wait_for_function("__G.mode==='play'",timeout=90000)
        print(await g.evaluate("""async()=>{const G=__G,o=[];G.stalker.sleep();G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;G.caught=()=>{};G.grace=1e6;G.nodraw=1;
          let cb=null;const old=window.requestAnimationFrame;await new Promise(r=>old(()=>{window.requestAnimationFrame=f=>{cb=f;return 1};old(r)}));await new Promise(r=>old(r));G.manual=0;let now=performance.now();const pr=()=>G.R.getPixelRatio().toFixed(2);
          const run=(name,fps,sec,ev)=>{const seq=[pr()];let n=0;for(let t=0;t<sec;t+=1/fps){let d=1000/fps*(1+.06*Math.sin(n*1.7));if(ev&&n%ev[0]===ev[0]-1)d+=ev[1];n++;now+=d;const f=cb;f&&f(now);const q=pr();if(q!==seq[seq.length-1].slice(0,4))seq.push(q+'@'+t.toFixed(0)+'s')}o.push(name+': '+seq.join(' -> ')+'  shown '+G.fps)};
          run('60 fps',60,30);run('35 fps',35,20);run('60 fps, a stop of 0.9 s every 4 s',60,30,[240,900]);run('60 fps, short stops of 90 ms',60,30,[20,90]);run('22 fps',22,40);run('15 fps',15,40);run('60 fps again',60,150);run('40 fps',40,60);
          return o.join('\\n')}"""));await b.close()
asyncio.run(main())
