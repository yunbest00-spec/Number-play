import json
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({glare:0},{get:(t,k)=>k==='glare'?t[k]:1,set:(t,k,v)=>{t[k]=v;return true}});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
r=await g.evaluate("""async()=>{const G=__G,P=G.P,N=G.N,k=G.stalker,o=[];G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;const wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
 // px,pz = child, hx,hz = he; view = where she looks (0 = at him), yaw = where he looks relative to her (0 = at her, PI = away)
 const T=(name,px,pz,hx,hz,view,yaw,lamp,sec=3,mode='walk')=>{G.mode='play';G.grace=0;k.sleep();k.wake(N.snap({x:hx,y:0,z:hz}));Object.assign(P.p,N.snap({x:px,y:0,z:pz}));P.pv=null;P.mode=mode;P.hide=null;G.In.low=mode==='crouch'?1:0;const to=Math.atan2(k.p.x-P.p.x,k.p.z-P.p.z);P.cy=P.yaw=to+view;P.cp=-.05;G.batt=100;G.api.light(false);k.easy=0;k.fu=0;k.see=0;k.gl=0;k.lit=0;k.path=[];k.wait=99;const y0=wrap(to+Math.PI+yaw);k.yaw=y0;let t=0,when=null,seen=null,gm=0,q0={...k.p};G.api.light(!!lamp);
  while(t<sec){if(k.st==='patrol'){k.wait=99;k.yaw=y0}P.cy=P.yaw=to+view;G.nodraw=1;G.frame(1/30);t+=1/30;gm=Math.max(gm,k.gv||0);if(when==null&&k.st==='check')when=+t.toFixed(2);if(seen==null&&k.st==='chase'){seen=+t.toFixed(2);break}if(G.mode!=='play')break}
  o.push([name,'dist '+Math.hypot(q0.x-px,q0.z-pz).toFixed(1),'notices '+when,'chase '+seen,'max '+gm.toFixed(2),k.st,N.sees({x:px,y:1.2,z:pz},{x:hx,y:1.4,z:hz})?'clear':'wall'])};
 const H=[17,34];
 T('beam on his back, 7 m',17,38.6,9.6,38.6,0,Math.PI,1);T('same, lamp off',17,38.6,9.6,38.6,0,Math.PI,0);T('beam on his back, 13 m',23,38.6,10,38.6,0,Math.PI,1);T('lamp off 13 m, he looks at her',23,38.6,10,38.6,0,0,0);T('lamp on, she looks away, his back',17,38.6,9.6,38.6,Math.PI,Math.PI,1);T('lamp on, she looks away, he looks at her 7 m',17,38.6,9.6,38.6,Math.PI,0,1);T('lamp on, looks away, he looks 19 m',29,38.6,10,38.6,Math.PI,0,1,4);T('patch: he looks at a wall she lights',14,38.6,10,38.6,1.9,2.2,1,4);
 return o}""")
for l in r: print(l)
print(await g.evaluate("[document.getElementById('bLight').className,__G.save.seen.glare]"))
