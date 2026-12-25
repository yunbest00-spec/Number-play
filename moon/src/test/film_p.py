# scenes for film.py, second set: hands, waking, phone, music state
async def J(s): return await g.evaluate(s)
SC['door2']=["__G.stalker.sleep()","(()=>{const w=__G.W_().doors.find(w=>!w.d.lift&&!w.d.gate&&w.d.ax==='z'&&w.d.y<1&&!(__G.locks&&__G.locks[w.d.room]));window.dw=w;const d=w.d;at(d.c+1.05,d.p-.25,-Math.PI/2+.1,-.10,d.y);__G.P.cy=-Math.PI/2+.35})()",.5,"__G.onAct()",.7]
SC['srch']=["(()=>{const s=__G.SEARCH.find(s=>s.t==='desk'||s.t==='cabinet')||__G.SEARCH[0];window.sr=s;at(s.fx,s.fz,Math.atan2(s.x-s.fx,s.z-s.fz)+.5,-.15,s.y)})()",.5,"__G.onAct()",1.1]
SC['phone']=["at(20,36.4,Math.PI/2)",.4,"set(0,1,0)",.6,"set(0,0,0);__G.api.phone(true)",.35,.5,"__G.api.phone(false)",.4]
SC['wake']=["at(20,36.4,Math.PI/2)",.2,"__G.rise={t:0};__G.UI.lids()",2.7]
SC['pick']=["at(20,36.4,Math.PI/2)",.2,"(()=>{const G=__G;G.spill('can',{x:20.75,y:0,z:36.5})})()",.3,"__G.onAct()",.9]
SC['jump']=["at(20,36.4,Math.PI/2)",.2,"set(0,1,1)",.7,"__G.api.jump()",1.1,"set(0,0,0)",.5]

SC['armdbg']=["at(20,36.4,Math.PI/2)",.4]
if 'armdbg' in SCN:
    await J("at(20,36.4,Math.PI/2)");await g.evaluate("go(12)")
    for lab,cmd,n in(('idle','0',6),('pick',"__G.spill('can',{x:20.75,y:0,z:36.5})",9),('act','__G.onAct()',6),('+.2','0',6),('+.4','0',6),('+.6','0',6),('+.8','0',8),('+1','0',10)):
        await J(cmd);await g.evaluate("n=>go(n)",n)
        print(lab,await J("(()=>{const G=__G,a=G.me(),q=[8,11].map(i=>{const v=a.b[i].getWorldPosition(new a.root.position.constructor()).sub(a.root.position);const c=Math.cos(a.root.rotation.y),s=Math.sin(a.root.rotation.y);return[+(v.x*c-v.z*s).toFixed(2),+v.y.toFixed(2),+(v.x*s+v.z*c).toFixed(2)]});return JSON.stringify([q,a.mv.c.n,+(a.it||0).toFixed(1),G.feel.f.toFixed(2),!!G.feel.tc,G.P.act.toFixed(2),a.gs&&a.gs.w])})()"))

await J("""()=>{window.V3=__G.cam.position.constructor;window.aim=g=>{const G=__G,P=G.P,v=g.target(new V3()),d=v.sub(new V3(P.p.x,P.p.y+1.3,P.p.z));P.cy=Math.atan2(d.x,d.z);P.cp=Math.atan2(d.y,Math.hypot(d.x,d.z))};
 // stand about D metres from ghost id, where the phone can see it
 window.face=(id,D=3)=>{const G=__G,N=G.N,g=G.ghosts.find(q=>q.id===id);if(!g)return'no ghost';window.gh=g;g.cool=0;g.a.root.visible=true;g.a.root.position.set(g.p.x,g.up?g.p.y+3.87:g.p.y,g.p.z);g.a.root.updateMatrixWorld(true);const T=g.target(new V3());let b=null,bs=1e9;for(let i=0;i<9000;i++){const q=N.randomSpot(Math.random);if(!q||Math.abs(q.y-g.p.y)>.5)continue;const d=Math.hypot(q.x-g.p.x,q.z-g.p.z);if(d>D+2||d<1.3||!g.inside(q,-.4))continue;const a=Math.abs(Math.atan2(Math.sin(Math.atan2(q.x-g.p.x,q.z-g.p.z)-g.r),Math.cos(Math.atan2(q.x-g.p.x,q.z-g.p.z)-g.r)));const s=Math.abs(d-D)+a*.4;if(s<bs&&N.sees({x:q.x,y:q.y+1.3,z:q.z},T,g.box)){bs=s;b=q}}if(!b)return'no place';at(b.x,b.z,0,0,b.y);aim(g);return'ok '+bs.toFixed(2)};
 window.out=(g,d=1.4)=>{const G=__G,N=G.N,P=G.P;let b=null,bd=1e9;for(let i=0;i<4000;i++){const q=N.randomSpot(Math.random);if(!q||Math.abs(q.y-P.p.y)>.3)continue;if(g.inside(q,.2))continue;const e=Math.hypot(q.x-P.p.x,q.z-P.p.z);if(e<bd){bd=e;b=q}}if(b){Object.assign(P.p,b);P.pv=null}return bd}}""")
ids=await J("__G.ghosts.map(g=>g.id+':'+g.room)");print(ids)
GH=os.environ.get('GH','g_cook')
SC['shot1']=["window.fr=face('"+GH+"',3.6);console.log(fr)","hook=()=>{if(__G.phone&&gh.st!=='gone')aim(gh)}",.2,"__G.api.phone(true)",1.7,"__G.shoot()",.5,"hook=null;__G.api.phone(false)",.5,"out(gh)",3.2]
if any(n.startswith('bye_') for n in SCN):
    await J("async()=>{const M=await import('./js/ghosts.js');window.mk=async id=>{const G=__G,a=await M.makeGhost(id),P=G.P,g=new M.Ghost(id,a,G,{room:'lounge',x:P.p.x+1.5,z:P.p.z+1,f:0,r:0,c:[P.p.x+1.5,P.p.z+1],rad:3},'t');window.gx=g;a.root.visible=true;return id};window.bye1=()=>{__G.stalker.sleep();__G.bye(gx)}}")
    for n in SCN:
        if n.startswith('bye_'): SC[n]=["at(20,36.4,Math.PI/2)",.1,"window.pr=mk('"+n[4:]+"').then(bye1)",.45,.6,.5,.45,.35]
await J("""()=>{window.foe=(x,z,yaw)=>{const k=__G.stalker;k.wake({x,y:0,z});k.yaw=yaw;k.see=.5;__G.grace=0;k.easy=0;k.a.root.position.set(x,0,z)}}""")
SC['meet']=["at(20,36.4,Math.PI/2,-.06)",.3,"__G.save.seen={};foe(29,36.6,-Math.PI/2)",2.9,"set(0,-1,1)",1.6]
SC['spot']=["at(20,36.4,Math.PI/2,-.06)",.3,"__G.save.seen={jang:1};__G.stalker.lc=-99;foe(28,36.6,-Math.PI/2)",.2,.9,"__G.P.cy=-Math.PI/2;set(0,1,1)",3.2]
SC['peek']=["at(20,36.4,Math.PI/2,-.02)",.2,"(()=>{const k=__G.stalker;foe(23.2,37.2,Math.PI);__G.grace=99;k.st='peek';k.at={x:23.2,z:36,y:0};k.wait=9;k.todo=[]})()",1.6]
SC["meetL"]=["at(20,37.6,Math.PI/2,-.06)",.3,"__G.save.seen={};foe(26.4,38.4,-Math.PI/2)",.55,('snap','ma0'),.45,('snap','ma1'),.35,('snap','ma2'),.4,('snap','ma3'),.3,('snap','ma4')]
SC['heroL']=["at(20,37.6,Math.PI/2,-.06)",.6,('snap','ma5'),"__G.light=true",.4,('snap','ma6'),"__G.light=false;__G.P.cy=Math.PI/2+2.2",.12,('snap','ma7')]
if 'hairw' in SCN:
    await J("at(20,37.6,Math.PI/2,-.06)");await J("__G.save.seen={jang:1};__G.stalker.lc=99;foe(26.4,38.4,-Math.PI/2)");await g.evaluate("go(8)")
    await J("""()=>{const G=__G;window.lampL=null;G.scene.traverse(o=>{if(o.isSpotLight&&o.angle>.7)window.lampL=o});window.W_=null}""")
    im=[]
    for n,cmd in(('base','0'),('norim',"(async()=>{const w=await import('./js/world.js');w.rim.value.set(0,0,0)})()"),('nolamp',"window.li=lampL.intensity;lampL.intensity=0"),('noshadow',"lampL.intensity=li;lampL.castShadow=false")):
        await J(cmd);await J("__G.nodraw=0;__G.R.render(__G.scene,__G.cam)");b=await g.screenshot(type='jpeg',quality=92,timeout=90000);i=Image.open(io.BytesIO(b)).crop((430,250,690,540)).resize((520,580));ImageDraw.Draw(i).text((6,3),n,font=FN,fill=(255,220,90));im.append(i)
    o=Image.new('RGB',(2080,580))
    for k,i in enumerate(im):o.paste(i,(k*520,0))
    o.save('/home/claude/work/pk3.jpg',quality=90)
    SC['hairw']=[.05]
SC['caughtS']=["at(20,37.6,Math.PI/2,-.06)",.2,"__G.save.seen={jang:1};foe(21.2,37.8,-Math.PI/2);__G.P.p.x=20;void __G.caught('saw')",1.75,"await_(1400)",1.2]
SC['caughtG']=["window.fr=face('g_cook',2.2)",.2,"void __G.caught(gh)",1.75,"await_(1400)",.6]
await J("window.await_=ms=>new Promise(r=>setTimeout(r,ms))")
SC['cgL']=["window.fr=face('g_cook',2.2)",.2,"void __G.caught(gh)",.2,('snap','mb0'),.35,('snap','mb1')]
SC['stills']=["at(20,37.6,Math.PI/2,-.06)","__G.light=true",.8,('snap','me0'),"__G.light=false;(()=>{const o=__G.HIDE.find(q=>q.t==='locker'&&q.y<1);__G.enter(o);window.ho=o})()",1.2,"(()=>{const o=ho,k=__G.stalker;foe(o.fx+Math.sin(o.r)*1.1,o.fz+Math.cos(o.r)*1.1,o.r+Math.PI);__G.grace=99;k.st='peek';k.at=o;k.wait=9;k.todo=[]})()",.7,('snap','me1'),"__G.stalker.sleep();__G.leave();at(20,37.6,Math.PI/2,-.06);__G.save.seen={jang:1};__G.stalker.lc=__G.t0;foe(25.5,37.9,-Math.PI/2);__G.P.cy=-Math.PI/2;set(0,1,1)",.95,"__G.feel.gl=.7;__G.feel.gw=3",.35,('snap','me2')]
SC['cr']=["__G.stalker.sleep();at(20,36.4,Math.PI/2,-.02)","__G.api.duck(1)",1.0,"(()=>{const k=__G.stalker;foe(24.0,37.2,-Math.PI/2);__G.grace=99;k.st='patrol';k.wait=9})()",.6,('snap','me3')]
SC['pkA']=["(()=>{const o=__G.HIDE.find(q=>q.t==='locker'&&q.y<1);__G.enter(o);window.ho=o})()",1.2,"(()=>{const o=ho,k=__G.stalker;foe(o.fx,o.fz,o.r+Math.PI);const s=k.stand(o);k.p.x=s.x;k.p.z=s.z;__G.grace=99;k.st='peek';k.at=o;k.wait=9;k.todo=[]})()",1.1,('snap','me1'),"__G.stalker.sleep();__G.leave();(()=>{const o=__G.HIDE.find(q=>['table','lunch','bed','otable'].includes(q.t));window.ho=o;__G.P.p.y=o.y;__G.enter(o)})()",.8,"(()=>{const o=ho,k=__G.stalker;foe(o.fx,o.fz,Math.atan2(o.x-o.fx,o.z-o.fz));k.p.y=o.y;const s=k.stand(o);k.p.x=s.x;k.p.z=s.z;__G.P.cy=Math.atan2(k.p.x-__G.P.p.x,k.p.z-__G.P.p.z);__G.grace=99;k.st='peek';k.at=o;k.wait=9;k.todo=[];window.fr=o.t})()",1.1,('snap','me0')]
SC['pk']=["(()=>{const o=__G.HIDE.find(q=>q.t==='locker'&&q.y<1);__G.enter(o);window.ho=o})()",1.2,"(()=>{const o=ho,k=__G.stalker;foe(o.fx+Math.sin(o.r)*.7,o.fz+Math.cos(o.r)*.7,o.r+Math.PI);__G.grace=99;k.st='peek';k.at=o;k.wait=9;k.todo=[]})()",.9,('snap','me1'),"__G.stalker.sleep();__G.leave();at(12,36.4,Math.PI/2,.02)","__G.light=true",1.2,('snap','me0')]
SC['card']=["window.fr=face('g_cook',3.0)","hook=()=>{if(__G.phone&&gh.st!=='gone')aim(gh)}",.1,"__G.api.phone(true)",1.0,('snap','mg0'),"__G.shoot()","go(1)","go(1)","go(1)",.35,('snap','mg1'),"hook=null;__G.api.phone(false)",.3,('snap','mg2'),"out(gh)",.75,('snap','mg3'),.55,('snap','mg4'),1.3,.55,('snap','mg5')]
SC['wk']=["at(20,37.6,Math.PI/2,-.06)",.1,"__G.save.seen={jang:1,duck:2,book:1};__G.pt=0;foe(21.2,37.8,-Math.PI/2);__G.P.p.x=20;void __G.caught('saw')",1.7,"await_(1500)",.75,('snap','mh0'),.45,('snap','mh1'),.35,('snap','mh2'),.4,('snap','mh3')]
