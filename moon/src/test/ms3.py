import json
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
print(await g.evaluate("""async()=>{const G=__G,o={};G.UI.fade(0,1);G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;const gl=G.R.getContext(),px=new Uint8Array(4);const go=async n=>{for(let i=0;i<n;i++){G.nodraw=1;G.frame(1/30);await 0}},ms=()=>{const t=[];for(let i=0;i<9;i++){const a=performance.now();G.R.render(G.scene,G.cam);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);t.push(performance.now()-a)}t.sort((a,b)=>a-b);return +t[4].toFixed(0)};
 const x=20,z=36.4,r=1.57;Object.assign(G.P.p,G.N.snap({x,y:0,z}));G.P.cy=G.P.yaw=r;G.P.pv=null;G.api.light(true);await go(12);G.nodraw=0;G.frame(1/30);
 o.all=ms();const sk=[],pr=[],wl=[];G.scene.traverse(q=>{if(q.isSkinnedMesh&&q.visible)sk.push(q)});G.W.root.traverse(q=>{if(q.isMesh&&q.visible){if(G.W.mats[q.name])wl.push(q);else pr.push(q)}});
 const off=(l,n)=>{l.forEach(q=>q.visible=false);o['no_'+n]=ms();l.forEach(q=>q.visible=true)};off(sk,'kids');off(wl,'walls');off(pr,'props');const sh=[];G.scene.traverse(q=>{if(q.isLight&&q.castShadow){sh.push(q);q.castShadow=false}});o.noshadow=ms();
 return JSON.stringify(o)}"""))
