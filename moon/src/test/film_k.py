# scenes for film.py, this round: the new ghosts in the phone, crouching, scares
async def J(s): return await g.evaluate(s)
await J("""()=>{window.V3=__G.cam.position.constructor;window.aim=g=>{const G=__G,P=G.P,v=g.target(new V3()),d=v.sub(new V3(P.p.x,P.p.y+1.3,P.p.z));P.cy=Math.atan2(d.x,d.z);P.cp=Math.atan2(d.y,Math.hypot(d.x,d.z))};
 window.mk=async(id,x,z,r=null,y=0)=>{const M=await import('./js/ghosts.js'),G=__G,P=G.P,a=await M.makeGhost(id),q=r??Math.atan2(P.p.x-x,P.p.z-z),g=new M.Ghost(id,a,G,{room:G.L?.roomAt?.(0,x,z)||'lobby',x,z,f:0,r:q,c:[x,z],rad:30},'t');if(window.gh){const i=G.ghosts.indexOf(gh);if(i>=0)G.ghosts.splice(i,1);G.scene.remove(gh.a.root)}for(const o of G.ghosts){o.done||(o.cool=1e9)}G.ghosts.push(g);window.gh=g;g.cool=0;a.root.visible=true;return id};
 window.foe=(x,z,yaw)=>{const k=__G.stalker;k.wake({x,y:0,z});k.yaw=yaw;k.see=.5;__G.grace=0;k.easy=0;k.a.root.position.set(x,0,z)};window.await_=ms=>new Promise(r=>setTimeout(r,ms))}""")
Dd=dict(g_tag=2.4,g_quilt=2.6)
for n in SCN:
    if n.startswith('ph_'):
        i=n[3:];SC[n]=["at(20,36.4,Math.PI/2)",.1,f"mk('{i}',{20+Dd.get(i,2.5)},36.5).then(()=>{{gh.video=0}})","hook=()=>{if(__G.phone)aim(gh)}",.05,"__G.api.phone(true)",1.1,('snap','ph_'+i[2:]+'1'),"gh.wt=9;gh.attack()",.30,('snap','ph_'+i[2:]+'2'),"hook=null;__G.api.phone(false)"]

for n in SCN:
    if n.startswith('cv_'):
        i=n[3:];SC[n]=["at(20,36.4,Math.PI/2)",.1,f"mk('{i}',{20+Dd.get(i,2.5)},36.5)","hook=()=>{if(__G.phone&&__G.mode==='play')aim(gh)}",.05,"__G.api.phone(true)",.5]+[.30]*24+["hook=null"]
await J("""()=>{window.nt=()=>{const n=__G.night;n.jobs=[];n.gap=0;n.last='';n.fl=0;for(const g of __G.ghosts)if(g.loan)g.back();return n}}""")
if any(n.startswith('sc_') for n in SCN):
    print(await J("async()=>{const L=await import('./js/level.js');return JSON.stringify([L.WINS.filter(w=>w[0]===0).map(w=>w.slice(1)),L.DOORS.filter(d=>d.f===0).map(d=>[d.id,d.ax,d.c,d.p,d.w,d.room||''])])}"))
SC['sc_peer']=["at(10.4,34.6,.10,-.04);nt()",.3,"window.fr=nt().peer()",.5,('snap','s1'),.6,('snap','s2'),.6,('snap','s3'),"__G.api.light(true)",.8,('snap','s4'),"__G.api.light(false)",.3]
SC['sc_beam']=["at(20,36.4,Math.PI/2,-.04);nt();__G.api.light(true)",.5,"window.fr=nt().beam()",.20,('snap','s5'),.25,('snap','s6'),.35,.4,"__G.api.light(false)"]
SC['sc_eyes']=["at(20,36.4,Math.PI/2,-.04);nt();__G.api.light(false)",.3,"window.fr=nt().eyes()",.7,('snap','s7'),1.9,('snap','s8'),"__G.api.light(true)",.22,('snap','s9'),.4,"__G.api.light(false)"]
SC['sc_hands']=["at(24.2,37.6,.05,-.02);nt()",.3,"nt().hands();window.fr=(()=>{const g=__G.scene.children[__G.scene.children.length-1];return[g.type,g.children.length]})()",.9,"window.fr=__G.scene.children[__G.scene.children.length-1].children.map(m=>[m.position.x.toFixed(2),m.position.y.toFixed(2),m.position.z.toFixed(2)].join())",1.2,('snap','s10'),1.6,('snap','s11'),.5]
SC['sc_glimpse']=["at(20,36.4,Math.PI/2,-.04);nt();__G.api.light(false)",.3,"window.fr=nt().glimpse()",.42,('snap','s12'),.3,.4]
SC['sc_open']=["(()=>{const w=__G.W_().doors.find(w=>!w.d.lift&&!w.d.gate&&w.d.y<1&&!(__G.locks&&__G.locks[w.d.room]));window.dw=w;const d=w.d,x=d.ax==='x';window.fr=[d.id,d.ax];if(x)at(d.p-.2,d.c+1.1,Math.PI,-.06,d.y);else at(d.c+1.1,d.p-.2,-Math.PI/2,-.06,d.y);const r=Math.random;window.r0=r;Math.random=()=>.05})()",.4,"nt();__G.night.once={};__G.onAct()",.30,('snap','s13'),.20,('snap','s14'),.25,.5,"Math.random=r0"]

if any(n[:2] in('z2','z3') for n in SCN):
    await J("async()=>{const G=__G;await G.ch.c.go("+[n for n in SCN if n[:2] in('z2','z3')][0][1]+");G.UI.fade(0,1);G.mode='play';G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;await go(4)}")
    HF=json.loads(await J("async()=>{const L=await import('./js/level.js'),N=__G.N;return JSON.stringify(L.PROPS.filter(p=>p.t==='half').map(p=>{let b=null;for(const d of[2.6,2.1,1.7])for(const a of[.55,-.55,Math.PI-.55,Math.PI+.55,1.2,-1.2]){if(b)break;const x=p.x+Math.sin(p.r+a)*d,z=p.z+Math.cos(p.r+a)*d,s=N.snap({x,y:p.y,z});if(s&&Math.hypot(s.x-x,s.z-z)<.3&&N.sees({x:s.x,y:s.y+1.3,z:s.z},{x:p.x,y:p.y+1.2,z:p.z}))b=s}return b&&[b.x,b.z,Math.atan2(p.x-b.x,p.z-b.z),p.y]}).filter(Boolean))}"))
    SC['z2']=[];SC['z3']=SC['z2']
    import random as _r
    _r.seed(4);_s=_r.sample(HF,min(9,len(HF)))
    for i,(x,z,r,y) in enumerate(_s): SC['z2']+=[f"at({x},{z},{r},-.16,{y});__G.api.light({'true' if i%2 else 'false'})",.6,('snap',f'zz{i}')]
    print(len(HF));
    if 0: print(await J("async()=>{const N=__G.N,L=await import('./js/level.js');return JSON.stringify([L.ZID,L.PROPS.filter(p=>p.t==='half').map(p=>[p.f,p.x,p.z,+(p.r||0).toFixed(2),p.s]),L.RECTS&&Object.keys(L.NAMES)])}"))
