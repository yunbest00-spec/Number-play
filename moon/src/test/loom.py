# down behind a cabinet while he hunts: what happens, with pictures
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>0,set:()=>true});G.save.seen=new Proxy({},{get:(t,k)=>k==='loom'?0:1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;window.log=[];
 window.go=async(n,dt=1/30)=>{const s=G.stalker;for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;G.frame(dt);const k=s.st+(G.looming?'*':'')+' '+document.querySelector('#cover').textContent;if(k!==window.lst){window.lst=k;log.push(G.t0.toFixed(1)+' '+k+' d'+Math.hypot(s.p.x-G.P.p.x,s.p.z-G.P.p.z).toFixed(1)+' see'+s.see.toFixed(2))}await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}G.nodraw=1}}""")
import random
await g.evaluate("""()=>{const G=__G,P=G.P,s=G.stalker;Object.assign(P.p,G.N.snap({x:26.4,y:0,z:38.2}));P.cy=P.yaw=-Math.PI/2;P.cp=-.05;s.wake(G.N.snap({x:17.6,y:0,z:37.4}));s.yaw=Math.PI/2;s.see=1;G.grace=0;s.easy=0}""")
await g.evaluate("go(12)");await snap('lm0')
await g.evaluate("__G.api.duck(1);go(30)");await snap('lm1')
n=2
for i in range(40):
    await g.evaluate("go(8)")
    if await g.evaluate("!!__G.looming") and n<8: await snap(f'lm{n}');n+=1
print(await g.evaluate("log"),await g.evaluate("[__G.mode,err]"),n)
