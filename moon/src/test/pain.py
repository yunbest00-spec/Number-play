import json,os
# every ghost torn away in pain: pictures at the moments of T
Z=[int(v) for v in os.environ['Z'].split(',')];C=int(os.environ.get('C','1'));IDS=json.loads(os.environ.get('PICK','null'));ONLY=os.environ.get('ONLY','');TM=json.loads(os.environ.get('T','[0.25,0.6,1.0,1.4,1.75,2.15]'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""([c,ids])=>{const G=__G;window.err=[];const w=console.warn;console.warn=(...a)=>{if(a[0]==='bye')err.push(String(a[1]&&a[1].stack));w(...a)};addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=ids;G.begin(true,null,c)}""",[C,IDS])
await g.wait_for_function("__G.mode==='play'",timeout=90000)
for z in Z:
    if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("z=>__G.ch.c.go(z)",z)
    for i,k in enumerate(await g.evaluate("__G.ghosts.map(g=>g.id)")):
        if ONLY and k not in ONLY.split(','): continue
        r=await g.evaluate("""async i=>{const G=__G,P=G.P,N=G.N,g=G.ghosts[i];document.querySelector('#shotc')&&(document.querySelector('#shotc').style.display='none');G.UI.fade(0,1);G.mode='play';G.lift=null;G.stalker.sleep();G.ch.tick=()=>{};G.night.tick=()=>{};G.ch.cleared=()=>{};let b=null;for(const D of[3.4,2.8,4.2,2.2])for(let a=0;a<16&&!b;a++){const w=g.r+a*.39,x=g.p.x+Math.sin(w)*D,z=g.p.z+Math.cos(w)*D,s=N.snap({x,y:g.s.f*3.9,z});if(s&&Math.hypot(s.x-x,s.z-z)<.4)b=s}if(b)Object.assign(P.p,b);P.cy=P.yaw=Math.atan2(g.p.x-P.p.x,g.p.z-P.p.z);window.gi=i;const ride=g.ride;g.ride=0;g.img=g.img||'';g.shotRoom=g.room;G.shots=0;g.save();g.ride=ride;await new Promise(r=>setTimeout(r,5));window.tt=0;
          window.adv=async(to)=>{while(tt<to){let k=0;while(!G.pump){await new Promise(r=>setTimeout(r,3));if(G.mode!=='cine'||++k>800)return'end '+tt.toFixed(2)+G.mode}const d=Math.min(1/30,to-tt)||.01;tt+=d;G.nodraw=tt<to-1e-6?1:0;const p=G.pump;p(d);await new Promise(r=>setTimeout(r,0))}G.nodraw=1;return''};return G.mode}""",i)
        o=[]
        for n,t in enumerate(TM): o.append(await g.evaluate('t=>adv(t)',t));await snap(f'pn_{k}_{n}')
        o.append(await g.evaluate('adv(9)'));print(k,r,o,await g.evaluate("err.splice(0)"),flush=True)
        await g.evaluate("()=>{__G.UI.askEnd&&__G.UI.askEnd();__G.mode='play'}")
