# the clock running out, the darkness, the light coming back; the breath in the locker; the lamp of the pursuer
import os
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0;await new Promise(r=>setTimeout(r,0))}G.nodraw=1}}""")
st="[__G.mode,__G.stalker.st,+__G.stalker.fu.toFixed(1),document.querySelector('#sub p').textContent,document.querySelector('#clock').textContent,+__G.night.tl.toFixed(1),__G.ghosts.map(q=>q.key).join()]"
# 1. he patrols, seen from the side
await g.evaluate("""()=>{const G=__G,P=G.P;Object.assign(P.p,{x:12.5,y:0,z:30});P.cy=P.yaw=1.2;P.cp=-.06;P.pv=null;G.grace=99;G.stalker.wake({x:16.5,y:0,z:27.6});G.stalker.yaw=2.4;G.stalker.path=[{x:18.6,y:0,z:24.4}]}""");await g.evaluate("go(20)");await snap('ec0');print(await g.evaluate(st))
await g.evaluate("()=>{const G=__G;G.stalker.path=[];G.stalker.wait=9;G.stalker.yaw=Math.PI+.6;G.stalker.st='patrol'}");await g.evaluate("go(12)");await snap('ec1')
# 2. thirty seconds, ten seconds, over
await g.evaluate("()=>{const G=__G;G.stalker.wake({x:36,y:0,z:42});G.grace=5;G.night.tl=61;Object.assign(G.P.p,{x:15,y:0,z:34});G.P.cy=G.P.yaw=2.6;G.P.pv=null}");await g.evaluate("go(40)");await snap('ec2');print(await g.evaluate(st))
await g.evaluate("()=>{__G.night.tl=30.5}");await g.evaluate("go(30)");await snap('ec3');print(await g.evaluate(st))
await g.evaluate("()=>{__G.night.tl=.6}");await g.evaluate("go(40)");await snap('ec4');print(await g.evaluate(st))
await g.evaluate("()=>{__G.api.light(true)}");await g.evaluate("go(20)");await snap('ec5');print(await g.evaluate(st))
# into a locker near by
await g.evaluate("()=>{const G=__G,o=G.HIDE.filter(o=>o.t==='locker'&&o.y<1).sort((a,b)=>Math.hypot(a.x-G.P.p.x,a.z-G.P.p.z)-Math.hypot(b.x-G.P.p.x,b.z-G.P.p.z))[0];G.api.light(false);Object.assign(G.P.p,{x:o.fx,y:o.y,z:o.fz});G.enter(o);window.lk=o}");await g.evaluate("go(5)")
await g.evaluate("()=>{const G=__G,s=G.stalker,o=lk;Object.assign(s.p,s.stand(o));s.st='search';s.wait=0;s.path=[];s.todo=[o];s.t=0;s.span=20;s.fu=0}");await g.evaluate("go(24)");await snap('ec6');print(await g.evaluate(st),await g.evaluate("[document.querySelector('#ask').className,document.querySelector('#ask').innerText]"))
b=await g.evaluate("()=>{const r=document.querySelector('.hb').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2,r.width,r.height]}");print(b)
await g.evaluate("()=>{const e=(t)=>new PointerEvent(t,{pointerId:7,bubbles:true,cancelable:true});document.querySelector('.hb').dispatchEvent(e('pointerdown'))}");await asyncio.sleep(1.2);await g.evaluate("go(4)");await snap('ec7');await asyncio.sleep(1.6);await g.evaluate("go(6)");print('after hold',await g.evaluate(st),await g.evaluate("document.querySelector('#ask').className"))
await g.evaluate("go(700)");await snap('ec8');print('later',await g.evaluate(st),await g.evaluate("[!!__G.P.hide,__G.night.over]"))
# letting go too early
await g.evaluate("()=>{const G=__G,o=lk;G.mode='play';if(!G.P.hide){Object.assign(G.P.p,{x:o.fx,y:o.y,z:o.fz});G.enter(o)}const s=G.stalker;G.grace=0;Object.assign(s.p,s.stand(o));s.st='search';s.wait=0;s.path=[];s.todo=[o];s.t=0;s.span=20}");await g.evaluate("go(5)");await g.evaluate("()=>{const e=(t)=>new PointerEvent(t,{pointerId:7,bubbles:true,cancelable:true}),b=document.querySelector('.hb');b.dispatchEvent(e('pointerdown'));setTimeout(()=>b.dispatchEvent(e('pointerup')),300)}");await asyncio.sleep(.6);await g.evaluate("go(12)");await snap('ec9');print('let go',await g.evaluate(st))
for i in range(60):
    await g.evaluate("go(2)");await asyncio.sleep(.05)
    if await g.evaluate("__G.mode==='play'"): break
print('back',await g.evaluate(st),await g.evaluate("err"))
