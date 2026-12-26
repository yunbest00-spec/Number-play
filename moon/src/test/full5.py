# plays the chapter's scenes with a hand-driven clock. PLAN: list of [js to run, frames, every n-th picture]
import time,math,os
Z=int(os.environ.get('Z','2'));PRE=os.environ.get('PRE','c');PICK=os.environ.get('PICK',"['g_pool','g_face','g_curtain','g_mask','g_lift','g_plaster','g_tag','g_runner']" if os.environ.get('C','1')=='1' else 'null')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));
G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick="""+PICK+""";G.save.look.sex='"""+os.environ.get('SEX','girl')+"""';G.save.all=1;G.begin(true,null,"""+os.environ.get('C','1')+""");
window.one=async dt=>{if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0};
// the clock of setTimeout follows the hand-driven one
const T=[];let now=0,id=1e6;const st=window.setTimeout;window.vt=0;window.setTimeout=(f,ms,...a)=>{if(!window.vt)return st(f,ms,...a);T.push({t:now+(ms||0),f:()=>f(...a),i:++id});return id};const ct=window.clearTimeout;window.clearTimeout=i=>{const k=T.findIndex(q=>q.i===i);k>=0?T.splice(k,1):ct(i)};
window.adv=async(n,dt=1/30,draw=1)=>{G.nodraw=1;for(let i=0;i<n;i++){if(i===n-1&&draw)G.nodraw=0;now+=dt*1000;for(const q of T.filter(q=>q.t<=now)){T.splice(T.indexOf(q),1);q.f()}await one(dt);await new Promise(r=>st(r,0))}G.nodraw=1}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.add_script_tag(path='/home/claude/work/hum.js');await g.add_script_tag(path='/home/claude/work/'+os.environ.get('BOT','bot2')+'.js');await g.add_script_tag(path='/home/claude/work/ways.js')
if os.environ.get('SEX')=='boy': await g.evaluate("async()=>{const G=__G,m=await import('./js/ui.js').catch(()=>null);G.save.look=JSON.parse(JSON.stringify(m.DEF.boy));await G.remake()}")
if Z!=await g.evaluate('__G.L.ZID'): await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play';const s=__G.N.randomSpot(Math.random,a=>Math.hypot(a.x-__G.P.p.x,a.z-__G.P.p.z)>20);__G.stalker.wake(s)}",Z)
await g.evaluate("()=>{window.vt=1;const f=document.querySelector('#fade');__G.UI.fade(0,1)}")

t0=time.time();T=int(os.environ.get('T','270'))
await g.evaluate("o=>{const NAME_='"+os.environ.get('BOT','bot2')+"';window.fin_=0;window[NAME_](o).then(()=>window.fin_=1,e=>{blog.push('BOT '+e.stack);window.fin_=2})}",json.loads(os.environ.get('OPT','{"grace":1}')))
n=0
while time.time()-t0<T and not await g.evaluate("window.fin_"):
    await asyncio.sleep(3);L=await g.evaluate("[blog,err]")
    for l in L[0][n:]: print(l,flush=True)
    n=len(L[0])
    if L[1]: print('ERR',L[1][:3]);break
L=await g.evaluate("[blog,err,window.fin_,__G.mode,__G.time]")
for l in L[0][n:]: print(l)
print(L[1],L[2],L[3],round(time.time()-t0));await g.evaluate("__G.nodraw=0");await snap('fin')
