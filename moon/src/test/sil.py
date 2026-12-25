import json,os
# the white shapes: with the naked eye, through the phone before and after they show themselves. Z=1 C=1 ONLY= PICK= D=distance STEPS=["eye","veil","show","know"]
Z=[int(v) for v in os.environ['Z'].split(',')];C=int(os.environ.get('C','1'));D=float(os.environ.get('D','4.4'));IDS=json.loads(os.environ.get('PICK','null'));ONLY=os.environ.get('ONLY','');STEPS=json.loads(os.environ.get('STEPS','["eye","veil","show","know"]'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""([c,ids])=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=ids;G.begin(true,null,c)}""",[C,IDS])
await g.wait_for_function("__G.mode==='play'",timeout=90000)
for z in Z:
    if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("z=>__G.ch.c.go(z)",z)
    n=await g.evaluate("__G.ghosts.map(g=>g.id)")
    for i,k in enumerate(n):
        if ONLY and k not in ONLY.split(','): continue
        q=await g.evaluate("""async([i,D])=>{const G=__G,P=G.P,N=G.N,g=G.ghosts[i];G.UI.fade(0,1);G.mode='play';G.lift=null;G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;G.batt=100;G.ch.tick=()=>{};G.night.tick=()=>{};for(const q of G.ghosts){q.shown=1;q.put(q.s);q.cool=q===g?0:1e9}let b=null,bd=9;const tx=g.p.x,tz=g.p.z;for(let a=0;a<32;a++)for(const d of[D,D*.8,D*1.2,D*.65]){const w=g.r+a/32*6.283,x=tx+Math.sin(w)*d,z=tz+Math.cos(w)*d,s=N.snap({x,y:g.s.f*3.9,z});if(!s||Math.hypot(s.x-x,s.z-z)>.4||Math.abs(s.y-(g.s.f*3.9))>.4)continue;const c=Math.min(a,32-a)*.12+Math.abs(d-D)*.8+(N.sees({x:s.x,y:s.y+1.4,z:s.z},{x:tx,y:g.s.f*3.9+1.2,z:tz})?0:2.5);if(c<bd){bd=c;b=s}}if(!b)return 'no place';Object.assign(P.p,b);P.cy=P.yaw=Math.atan2(tx-b.x,tz-b.z);P.cp=(g.def.up?.40:-.06);P.pv=null;P.mode='walk';G.api.light(false);G.UI.sub('');window.gi=i;
          window.go=async(n,d,q)=>{for(let i=0;i<n;i++){G.nodraw=q||i<n-1?1:0;const g=G.ghosts[gi],o=G.cam.position.clone();if(d){g.target(o);P.cy=P.yaw=Math.atan2(o.x-P.p.x,o.z-P.p.z);if(d>1)P.cp=Math.atan2(o.y-P.p.y-1.3,Math.hypot(o.x-P.p.x,o.z-P.p.z))}G.frame(1/30);await 0}G.nodraw=1};return JSON.stringify([g.id,g.room,+b.x.toFixed(1),+b.z.toFixed(1),bd.toFixed(1)])}""",[i,D]);print(k,q)
        for st in STEPS:
            r=await g.evaluate("""async st=>{const G=__G,g=G.ghosts[gi];if(st==='eye'){await go(70,1)}
              if(st==='veil'){G.api.phone(true,1);G.setTab('cam');g.rt=2;let n=0;while(g.rv<.9&&n++<120)await go(1,2,1);await go(1,2)}
              if(st==='show'){let n=0;while(g.st==='idle'&&n++<120)await go(1,2,1);await go(9,2)}
              if(st==='know'){let n=0;while(g.st==='aware'&&g.blind>0&&n++<150)await go(1,2,1);await go(22,2)}
              return JSON.stringify([st,G.mode,g.st,(g.rv||0).toFixed(2),(g.blind||0).toFixed(2),g.wt.toFixed(1),[g.wx,g.wy].map(v=>v==null?v:v.toFixed(2)),g.dist().toFixed(1)])}""",st);await snap(f'sil_{k}_{st}');print('  ',r)
        await g.evaluate("()=>{const G=__G;G.api.phone(false,1);G.mode='play';if(G.face)G.face=null}")
