import json,os
V=json.load(open(os.environ['VIEWS']))
PRE=os.environ.get('PRE','k')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
z0=1
for v in V:
    z=v.get('z',z0)
    if z!=z0: await g.evaluate("z=>__G.ch.c.go(z)",z);z0=z
    q=await g.evaluate("""async v=>{const G=__G,P=G.P;G.UI.fade(0,1);G.mode='play';G.lift=null;G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;G.tale=v.full?1:0;for(const q of G.ghosts)q.cool=1e9;if(v.js)await (0,eval)('(async(G,P)=>{'+v.js+'})')(G,P);if(v.p){const s=G.N.snap({x:v.p[0],y:v.p[1],z:v.p[2]});if(s)Object.assign(P.p,s)}P.cy=P.yaw=v.r||0;P.cp=v.c||0;P.pv=null;P.mode='walk';P.sp=0;G.api.light(!!v.l);G.UI.show('hud',0);G.UI.sub('');const n=v.f||12;for(let i=0;i<n;i++){G.nodraw=1;G.frame(1/30);await 0}G.nodraw=0;const t=performance.now();
      if(v.cam){G.nodraw=1;G.frame(1/30);G.nodraw=0;const me=G.me();const vis=me.root.visible;if(!v.me)me.root.visible=false;G.cam.up.set(0,1,0);G.cam.position.set(...v.cam);G.cam.lookAt(...v.at);G.cam.fov=v.fov||70;G.cam.updateProjectionMatrix();if(v.l){}G.R.render(G.scene,G.cam);me.root.visible=vis}else G.frame(1/30);
      return JSON.stringify([+P.p.x.toFixed(2),+P.p.y.toFixed(2),+P.p.z.toFixed(2),Math.round(performance.now()-t),G.R.info.render.calls,G.R.info.render.triangles])}""",v)
    print(v['n'],q);await snap(PRE+v['n'])
