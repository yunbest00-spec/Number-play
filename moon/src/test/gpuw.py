import json,os
# what a white shape costs to draw: the same view with it and without it
Z=int(os.environ['Z']);C=int(os.environ.get('C','1'));IDS=json.loads(os.environ.get('PICK','null'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""([c,ids])=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=ids;G.begin(true,null,c)}""",[C,IDS])
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if Z!=await g.evaluate("__G.L.ZID"): await g.evaluate("z=>__G.ch.c.go(z)",Z)
for k in await g.evaluate("__G.ghosts.map(g=>g.id)"):
    print(k,await g.evaluate("""async k=>{const G=__G,P=G.P,N=G.N,g=G.ghosts.find(q=>q.id===k),gl=G.R.getContext(),px=new Uint8Array(4);G.UI.fade(0,1);G.mode='play';G.night.sc=G.night.ur=1e9;G.night.tick=()=>{};G.ch.tick=()=>{};G.stalker.sleep();G.stalker.wk=0;for(const q of G.ghosts)q.put(q.s);let b=null;for(const D of[3.5,4.5,2.6]){for(let a=0;a<32&&!b;a++){const w=g.r+a/32*6.283,x=g.p.x+Math.sin(w)*D,z=g.p.z+Math.cos(w)*D,s=N.snap({x,y:g.s.f*3.9,z});if(s&&Math.hypot(s.x-x,s.z-z)<.4&&N.sees({x:s.x,y:s.y+1.4,z:s.z},{x:g.p.x,y:g.s.f*3.9+1.2,z:g.p.z},g.box))b=s}}if(!b)return 'no place';Object.assign(P.p,b);P.cy=P.yaw=Math.atan2(g.p.x-b.x,g.p.z-b.z);P.cp=-.05;G.api.light(false);
     for(let i=0;i<20;i++){G.nodraw=1;G.frame(1/30);await 0}const run=(on)=>{const T=[];for(let i=0;i<7;i++){G.nodraw=1;G.frame(1/60);G.nodraw=0;if(!on){for(const q of G.ghosts){q.a.root.visible=false;if(q.halo)q.halo.visible=false}}else{g.wx=9;g.white(0,g.dist(),true);g.a.root.visible=true}const t=performance.now();G.R.render(G.scene,G.cam);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);T.push(performance.now()-t)}T.sort((a,b)=>a-b);return T[3]};run(1);const a=run(0),c=run(1),d=run(0),e=run(1);return JSON.stringify({without:Math.round((a+d)/2),with:Math.round((c+e)/2)})}""",k))
