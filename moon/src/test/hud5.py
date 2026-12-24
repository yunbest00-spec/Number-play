import os
PRE=os.environ.get('PRE','hd')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_pool','g_leg','g_curtain','g_mask','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.wk=0;G.stalker.sleep();G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;G.frame(dt);await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}G.nodraw=1};
 window.lap=()=>{const q=s=>{const e=document.querySelector(s);if(!e||getComputedStyle(e).display==='none')return null;const r=e.getBoundingClientRect();return r.width?[r.left,r.top,r.right,r.bottom]:null},L=['#sub p','#cover','#ear','#goal','#clock','#skip','#bLow','#bSoft','#bRun','#bJump','#bAct','#bBag','#bLight','#bPhone','#batt','#joy'],o=[];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=q(L[i]),b=q(L[j]);if(!a||!b)continue;const w=Math.min(a[2],b[2])-Math.max(a[0],b[0]),h=Math.min(a[3],b[3])-Math.max(a[1],b[1]);if(w>1&&h>1){let rd=L[i][1]==='b'&&L[j][1]==='b'&&L[i]!=='#batt'&&L[j]!=='#batt';if(rd){const ca=[(a[0]+a[2])/2,(a[1]+a[3])/2],cb=[(b[0]+b[2])/2,(b[1]+b[3])/2];if(Math.hypot(ca[0]-cb[0],ca[1]-cb[1])>=(a[2]-a[0]+b[2]-b[0])/2-1)continue}o.push(L[i]+' '+L[j]+' '+w.toFixed(0)+'x'+h.toFixed(0))}}return o}}""")
await g.evaluate("()=>{const G=__G;G.api.duck(1);G.UI.cover(2);G.UI.cover_=G.UI.cover;G.UI.cover=()=>{};G.UI.sub('찍었다! <b>방 밖으로</b> 나가야 저장된다. 잡히면 사라진다')}")
await g.evaluate("go(30)");await snap(PRE+'0');print('long line',await g.evaluate("lap()"))
await g.evaluate("()=>{const G=__G;G.UI.sub('숨기만 해서는 저장되지 않는다. 틈을 봐서 <b>방 밖으로</b> 나가자');G.UI.cls('bLow','hot',1);G.UI.ear('<b>톱장승이 소리를 들었다</b>',1)}")
await g.evaluate("go(3)");await snap(PRE+'1');print('ear',await g.evaluate("lap()"))
await g.evaluate("()=>{const G=__G;G.UI.ear('',0);G.UI.cls('bLow','hot',0);G.api.phone(true);G.setTab('album')}")
await g.evaluate("go(20)");await asyncio.sleep(.4);await g.evaluate("go(2)");await snap(PRE+'2')
print(await g.evaluate("[...document.querySelectorAll('#album *')].filter(e=>e.children.length===0&&e.scrollWidth>e.clientWidth+1).map(e=>e.textContent.slice(0,30))"),await g.evaluate("err"))
