import time,os
# Z=8,9 C=3 N=6 ONLY= : how often a slow person gets the picture, and gets out with it
Z=[int(v) for v in os.environ['Z'].split(',')];C=int(os.environ.get('C','1'));NN=int(os.environ.get('N','6'));ONLY=os.environ.get('ONLY','');PICK=os.environ.get('PICK','null');LV=os.environ.get('LV','')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""([c,pick,lv])=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));
G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.all=1;if(lv!=='')G.save.set.lv=+lv;G.save.seen=new Proxy({},{get:()=>9,set:()=>true});G.pick=JSON.parse(pick);G.begin(true,null,c);
window.one=async dt=>{if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0};
const T=[];let now=0,id=1e6;const st=window.setTimeout;window.vt=0;window.setTimeout=(f,ms,...a)=>{if(!window.vt)return st(f,ms,...a);T.push({t:now+(ms||0),f:()=>f(...a),i:++id});return id};const ct=window.clearTimeout;window.clearTimeout=i=>{const k=T.findIndex(q=>q.i===i);k>=0?T.splice(k,1):ct(i)};
const mc=new MessageChannel();let rs=null;mc.port1.onmessage=()=>{const r=rs;rs=null;r&&r()};const yld=()=>new Promise(r=>{rs=r;mc.port2.postMessage(0)});
window.adv2=async(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n;i++){now+=dt*1000;for(const q of T.filter(q=>q.t<=now)){T.splice(T.indexOf(q),1);q.f()}await one(dt);await yld()}}}""",[C,PICK,LV])
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if LV!='': await g.evaluate("async k=>{(await import('./js/ease.js')).setLevel(k)}",int(LV))
await g.add_script_tag(path='/home/claude/work/nov.js')
R={}
for z in Z:
    if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("async z=>{window.vt=0;__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",z)
    await g.evaluate("()=>{window.vt=1;__G.ch.tick=()=>{};__G.night.tick=()=>{};__G.ch.cleared=()=>{}}")
    ids=await g.evaluate("__G.ghosts.map(g=>g.id)")
    for i,k in enumerate(ids):
        if (ONLY and k not in ONLY.split(',')) or k in('g_lift','g_last'): continue
        t0=time.time();out=[]
        for s in range(NN):
            try: r=await asyncio.wait_for(g.evaluate("([i,s,o])=>nov(i,s,o)",[i,s+1,{**json.loads(os.environ.get('OPT','{}')),'c':C}]),100)
            except Exception as e: r={'id':k,'res':'ERR '+str(e)[:200]}
            out.append(r)
        if os.environ.get('TRACE'):
            for q in await g.evaluate("(window.tr||[]).splice(0)"): print('    ',q)
        R[k]=out;n=len(out);ph=sum(1 for r in out if r.get('shot') is not None);sv=sum(1 for r in out if r.get('res','none')=='saved')
        att=[r['att'] for r in out if r.get('att') is not None];sh=[r['shot'] for r in out if r.get('shot') is not None]
        print(f"{z:2d} {k:10s} photo {ph}/{n} saved {sv}/{n}  shot after {sum(sh)/len(sh) if sh else 0:4.1f}s  attack after {min(att) if att else 0:4.1f}..{max(att) if att else 0:4.1f}s  {' '.join(r.get('res','none')[:40] for r in out)}  ({time.time()-t0:.0f}s)",flush=True)
tot=sum(len(v) for v in R.values());print('TOTAL photo',sum(1 for v in R.values() for r in v if r.get('shot') is not None),'saved',sum(1 for v in R.values() for r in v if r.get('res','none')=='saved'),'of',tot,await g.evaluate("err.slice(0,3)"))
json.dump(R,open('/home/claude/work/'+os.environ.get('OUT','nov.json'),'w'))
