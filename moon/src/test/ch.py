# plays the chapter's scenes with a hand-driven clock. PLAN: list of [js to run, frames, every n-th picture]
import time,math,os
Z=int(os.environ.get('Z','2'));PRE=os.environ.get('PRE','c');PLAN=json.loads(os.environ['PLAN']);PICK=os.environ.get('PICK',"['g_pool','g_face','g_curtain','g_mask','g_lift','g_plaster','g_tag','g_runner']")
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));
G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick="""+PICK+""";G.save.look.sex='"""+os.environ.get('SEX','girl')+"""';G.begin(true);
window.one=async dt=>{if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0};
// the clock of setTimeout follows the hand-driven one
const T=[];let now=0,id=1e6;const st=window.setTimeout;window.vt=0;window.setTimeout=(f,ms,...a)=>{if(!window.vt)return st(f,ms,...a);T.push({t:now+(ms||0),f:()=>f(...a),i:++id});return id};const ct=window.clearTimeout;window.clearTimeout=i=>{const k=T.findIndex(q=>q.i===i);k>=0?T.splice(k,1):ct(i)};
window.adv=async(n,dt=1/30,draw=1)=>{G.nodraw=1;for(let i=0;i<n;i++){if(i===n-1&&draw)G.nodraw=0;now+=dt*1000;for(const q of T.filter(q=>q.t<=now)){T.splice(T.indexOf(q),1);q.f()}await one(dt);await new Promise(r=>st(r,0))}G.nodraw=1}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if os.environ.get('SEX')=='boy': await g.evaluate("async()=>{const G=__G,m=await import('./js/ui.js').catch(()=>null);G.save.look=JSON.parse(JSON.stringify(m.DEF.boy));await G.remake()}")
if Z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z)
await g.evaluate("()=>{window.vt=1;const f=document.querySelector('#fade');__G.UI.fade(0,1)}")
k=0
for js,n,ev in PLAN:
    if js: await g.evaluate('()=>{const G=__G,P=G.P;'+js+'}')
    d=0
    while d<n:
        s=min(ev,n-d);await g.evaluate("s=>adv(s)",s);d+=s;await snap(f'{PRE}{k}');k+=1
    print(k,await g.evaluate("[__G.mode,__G.lift,__G.L.ZID,__G.ghosts.map(g=>[g.id,g.room,g.st,+g.focus.toFixed(2)]),document.querySelector('#sub p').textContent,err]"))
open('/home/claude/work/n.txt','w').write(str(k))
