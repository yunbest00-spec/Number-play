import os,time,json
# pictures of a scene of chapters 2-4 at given moments: C=chapter W=js that starts it (after a silent start of the chapter), AT='[t,...]'
OUT='/home/claude/work/sc';os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT): os.remove(OUT+'/'+f)
AT=json.loads(os.environ['AT']);SEX=os.environ.get('SEX','girl');C=int(os.environ.get('C','2'));W=os.environ.get('W','')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""async sex=>{const G=__G;if(sex==='boy'){const u=await import('./js/ui.js');G.save.look=JSON.parse(JSON.stringify(u.DEF.boy));G.me()&&G.remake&&await G.remake()}G.UI.first(0);G.save.named=1;G.save.all=1;G.save.tut=1;G.save.intro=1;G.manual=1;G.nodraw=1;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));
 window.near=(id,D=3.2)=>{const G=__G,P=G.P,N=G.N,g=G.ghosts.find(q=>q.id===id);for(const q of G.ghosts)q.put(q.s);let b=null,bd=9;const tx=g.p.x,tz=g.p.z;for(let a=0;a<32;a++)for(const d of[D,D*.8,D*1.2,D*.65]){const w=g.r+a/32*6.283,x=tx+Math.sin(w)*d,z=tz+Math.cos(w)*d,s=N.snap({x,y:g.s.f*3.9,z});if(!s||Math.hypot(s.x-x,s.z-z)>.4||Math.abs(s.y-(g.s.f*3.9))>.4)continue;const c=Math.min(a,32-a)*.12+Math.abs(d-D)*.8+(N.sees({x:s.x,y:s.y+1.4,z:s.z},{x:tx,y:g.s.f*3.9+1.2,z:tz})?0:2.5);if(c<bd){bd=c;b=s}}if(b){Object.assign(P.p,b);P.cy=P.yaw=Math.atan2(tx-b.x,tz-b.z)}return g};
 window.adv=async(n,dt)=>{for(let i=0;i<n;i++){let k=0;while(!__G.pump){await new Promise(r=>setTimeout(r,4));if(++k>4500||err.length||__G.mode!=='cine')return false}const p=__G.pump;p(dt);await new Promise(r=>setTimeout(r,0))}return true}}""",SEX)
if not W: await g.evaluate("c=>{__G.begin(false,null,c)}",C)
else:
    await g.evaluate("c=>{__G.begin(true,null,c)}",C);await g.wait_for_function("__G.mode==='play'",timeout=120000)
    await g.evaluate("async()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;"+W+"}")
await g.wait_for_function("__G.mode==='cine'",timeout=120000)
t=0.;w0=time.time()
for i,a in enumerate(AT):
    n=round((a-t)/.05)
    if n>0:
        ok=await g.evaluate(f"adv({n},.05)");t+=n*.05
        if not ok: print('stopped at',round(t,2),await g.evaluate("[__G.mode,JSON.stringify(err)]"));break
    await g.evaluate("()=>{__G.nodraw=0;__G.UI.fade(0,1)}");await g.evaluate("adv(1,.01)");t+=.01;await asyncio.sleep(.05);await g.screenshot(path=f'{OUT}/{i:03d}.jpg',type='jpeg',quality=88,timeout=90000);await g.evaluate("()=>{__G.nodraw=1}")
    print(i,round(t,2),await g.evaluate("document.querySelector('#sub p').classList.contains('s')?document.querySelector('#sub p').textContent:''"),flush=True)
print('took',round(time.time()-w0),await g.evaluate("[__G.mode,JSON.stringify(err)]"))
