# pictures of the end of chapter 4: AT='[t,...]' seconds since the scene began; the last picture is taken by itself. FROM=finale|epilogue
import os,json,time
OUT='/home/claude/work/sc';os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT): os.remove(OUT+'/'+f)
AT=json.loads(os.environ['AT']);D0,D1=[float(v) for v in os.environ.get("DRAW","1e9,1e9").split(",")];SEX=os.environ.get('SEX','girl')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""async sex=>{const G=__G;if(sex==='boy'){const u=await import('./js/ui.js');G.save.look=JSON.parse(JSON.stringify(u.DEF.boy));G.me()&&G.remake&&await G.remake()}G.UI.first(0);G.save.named=1;G.save.all=1;G.save.tut=1;G.save.intro=1;G.manual=1;G.nodraw=1;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.begin(true,null,4)}""",SEX)
await g.wait_for_function("__G.mode==='play'",timeout=120000)
await g.evaluate(f"window.DRAW0={D0};window.DRAW1={D1}")
await g.evaluate("""async()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;await G.ch.c.go(12);G.mode='play';for(const q of G.ghosts)q.done=1;for(const r of G.book)r.done=1;G.book[7].done=0;G.ch.ev.sea=1;for(let i=0;i<40&&!G.ch.sea;i++)await new Promise(r=>setTimeout(r,200));G.ch.sea.show();G.lift='gate';Object.assign(G.P.p,{x:0,y:0,z:8.6});
const T=[];let now=0,id=1e6;const st=window.setTimeout;window.setTimeout=(f,ms,...a)=>{T.push({t:now+(ms||0),f:()=>f(...a),i:++id});return id};window.clearTimeout=i=>{const k=T.findIndex(q=>q.i===i);if(k>=0)T.splice(k,1)};window.real=st;const V=new(G.scene.position.constructor)(),P=G.P;
window.adv=async(n,dt,draw)=>{for(let i=0;i<n;i++){window.ct=(window.ctt||0);window.ctt=ct+dt;G.nodraw=!(draw&&i===n-1||ctt>DRAW0&&ctt<DRAW1);now+=dt*1000;for(const q of T.filter(q=>q.t<=now)){T.splice(T.indexOf(q),1);q.f()}if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);
 if(G.ride&&G.mode==='play'){const g=G.ch.cur&&G.ch.cur.g;window.rtt_=(window.rtt_||0)+dt;if(!G.phone&&rtt_>1.6&&g&&!g.done&&!window.up1&&(window.up1=1))G.api.phone(true);if(G.phone&&g){g.target(V);P.cy=Math.atan2(V.x-P.p.x,V.z-P.p.z);P.cp=Math.atan2(V.y-(P.p.y+1.3),Math.hypot(V.x-P.p.x,V.z-P.p.z));window.hm_=window.hm_||hum(Math.random);hm_(G.trial,dt)}}
 await new Promise(r=>st(r,0));let k=0;while(!G.pump&&G.mode==='cine'&&k++<400&&!T.length)await new Promise(r=>st(r,5))}G.nodraw=1}}""")
await g.add_script_tag(path='/home/claude/work/hum.js')
t=0.;w0=time.time()
for i,a in enumerate(AT):
    n=max(1,round((a-t)/.05));await g.evaluate(f"adv({n},.05,1)");t+=n*.05
    s=await g.evaluate("[__G.mode,__G.L.ZID,__G.ride?1:0,document.querySelector('#sub p').classList.contains('s')?document.querySelector('#sub p').textContent:'',JSON.stringify(err)]")
    await asyncio.sleep(.05);await g.screenshot(path=f'{OUT}/{i:03d}.jpg',type='jpeg',quality=86,timeout=90000);print(i,round(t,1),s,flush=True)
    if s[0]=='fin' or s[4]!='[]': break
print('took',round(time.time()-w0))
await asyncio.sleep(float(os.environ.get('WAIT','0')));await snap('p4z')
d=await g.evaluate("()=>{const c=[...document.querySelectorAll('#ui canvas')].find(c=>c.width>300);return c?c.toDataURL('image/jpeg',.92):''}")
if d:
    import base64;open('/home/claude/work/pic4.jpg','wb').write(base64.b64decode(d.split(',')[1]))
