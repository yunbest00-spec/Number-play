# pictures: the new button, covered / open, the saw over her head, a ghost carried past
import os
W=os.environ.get('SEX','girl')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
cdp=await g.context.new_cdp_session(g)
async def tap(sel):
    x,y=await g.evaluate("s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.left+b.width/2,b.top+b.height/2]}",sel)
    await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':5}]});await asyncio.sleep(.05);await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await asyncio.sleep(.05)
await g.evaluate("""w=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];if(w==='boy')G.save.look={...G.save.look,g:'boy'};G.begin(true)}""",W)
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.wk=0;G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;G.frame(dt);await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}G.nodraw=1}}""")
# behind a table of the canteen, he comes along the other side
print(await g.evaluate("""RM=>{const G=__G,P=G.P,N=G.N,s=G.stalker;G.light=0;G.grace=0;P.flat=1;let best=null;
 for(const b of N.BOX){if(b.k==='wall'||b.y1-b.y0<.7||b.y1-b.y0>.8||b.x1-b.x0<1&&b.z1-b.z0<1||!RM.includes(G.L.roomAt(b.y0>2?1:0,(b.x0+b.x1)/2,(b.z0+b.z1)/2)))continue;for(let i=0;i<4;i++){const a=i*Math.PI/2,s1=Math.sin(a),c1=Math.cos(a),k=(i%2?(b.x1-b.x0):(b.z1-b.z0))/2+.42,cx=(b.x0+b.x1)/2,cz=(b.z0+b.z1)/2,q={x:cx-s1*k,y:b.y0,z:cz-c1*k},t=N.snap(q);if(!t||Math.hypot(t.x-q.x,t.z-q.z)>.3)continue;for(const D of[5.4,4.8,4.2]){const m={x:q.x+s1*D,y:b.y0,z:q.z+c1*D},u=N.snap(m);if(!u||Math.hypot(u.x-m.x,u.z-m.z)>.3)continue;Object.assign(P.p,{x:q.x,y:t.y,z:q.z});s.p={x:m.x,y:t.y,z:m.z};if(s.open(false)&&!s.open(true)&&!best)best=[q,m,a,b]}}}
 if(!best)return'none';const[q,m,a,b]=best;window.tb=b;Object.assign(P.p,{x:q.x,y:b.y0,z:q.z});P.cy=P.yaw=a;P.cp=-.12;s.wake({x:m.x,y:b.y0,z:m.z});s.yaw=a+Math.PI;s.wait=99;s.st='patrol';s.path=[];s.see=0;s.sight0=s.sight;s.sight=()=>0;P.flat=0;return[q,m]}""",json.loads(os.environ.get('RM','["cafe"]'))))
await g.evaluate("go(24)");await snap('l0')
await tap('#bLow');await g.evaluate("go(30)");await snap('l1');print('down',await g.evaluate("[__G.In.low,__G.P.mode,+__G.P.flat.toFixed(2),document.querySelector('#cover').className,document.querySelector('#cover').textContent]"))
await g.evaluate("()=>{const G=__G,P=G.P;let s=null;for(let i=0;i<40&&!s;i++){const a=i*.7,r=1+i*.06,q=G.N.snap({x:P.p.x+Math.sin(a)*r,y:tb.y0,z:P.p.z+Math.cos(a)*r});if(q){Object.assign(P.p,q);if(G.stalker.open(true)&&G.N.straight(q,G.stalker.p))s=q}}P.cy=P.yaw=Math.atan2(G.stalker.p.x-P.p.x,G.stalker.p.z-P.p.z)}");await g.evaluate("go(24)");await snap('l2');print('open',await g.evaluate("[document.querySelector('#cover').className,document.querySelector('#cover').textContent,Math.hypot(__G.stalker.p.x-__G.P.p.x,__G.stalker.p.z-__G.P.p.z).toFixed(1)]"))
# the saw
await g.evaluate("()=>{const G=__G,s=G.stalker;s.sight=s.sight0;s.wait=0;s.st='chase';s.last={...G.P.p};s.lt=G.t0*1000;s.over=0;G.light=1}")
n=0
for i in range(90):
    await g.evaluate("go(1)")
    if await g.evaluate("__G.stalker.reel>0"): break
for c in (0,3,3,4,6,10):
    if c: await g.evaluate("n=>go(n)",c)
    else: await g.evaluate("go(1)")
    await snap(f'l{3+n}');n+=1
print('saw',await g.evaluate("[__G.mode,__G.stalker.st,+__G.stalker.reel.toFixed(2),err]"))
# run stands her up
await g.evaluate("__G.grace=9");await tap('#bRun');await g.evaluate("go(3)");print('run',await g.evaluate("[__G.In.low,__G.P.mode]"))
await tap('#bLow');await g.evaluate("go(3)");print('low',await g.evaluate("[__G.In.low,__G.P.mode]"));await tap('#bJump');await g.evaluate("go(3)");print('jump',await g.evaluate("[__G.In.low,__G.P.mode,__G.P.air]"))
await tap('#bLow');await g.evaluate("go(3)");await tap('#bSoft');await g.evaluate("go(3)");print('soft',await g.evaluate("[__G.In.low,__G.In.soft,__G.P.mode]"));await tap('#bSoft');await g.evaluate("go(3)");print('soft off',await g.evaluate("[__G.In.low,__G.In.soft,__G.P.mode]"))
# the masked one goes over her
await g.evaluate("""()=>{const G=__G,P=G.P,N=G.N;G.stalker.sleep();G.stalker.wk=0;G.grace=0;const q=G.ghosts.find(o=>o.id==='g_mask');for(const o of G.ghosts)if(o!==q)o.cool=99;let s=null;for(let a=0;a<16&&!s;a++)for(const d of[4,3.2,2.6]){const x=q.p.x+Math.sin(q.r+a*.4)*d,z=q.p.z+Math.cos(q.r+a*.4)*d,k=N.snap({x,y:q.p.y,z});if(k&&Math.hypot(k.x-x,k.z-z)<.35&&N.straight(k,{x:q.p.x+Math.sin(q.r+a*.4)*.9,y:q.p.y,z:q.p.z+Math.cos(q.r+a*.4)*.9})&&q.inside(k,-.6)){s=k;break}}Object.assign(P.p,s);P.cy=P.yaw=Math.atan2(q.p.x-s.x,q.p.z-s.z);P.cp=-.12;G.light=1;window.gq=q;q.st='aware';q.attack(false)}""")
await tap('#bLow')
for i in range(140):
    await g.evaluate("go(1)")
    if await g.evaluate("gq.past>0"): break
for k,c in enumerate((1,3,4,6,10)):
    await g.evaluate("n=>go(n)",c);await snap(f'm{k}')
print('ghost',await g.evaluate("[__G.mode,gq.st,gq.miss,+gq.dist().toFixed(2),err]"))
