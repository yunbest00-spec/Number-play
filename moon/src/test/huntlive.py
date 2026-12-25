# the music in the running game, in real time: state, loudness at the way out, beats per minute
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.mouse.click(300,150);await asyncio.sleep(1.5)
await g.evaluate("""async()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true);const A=await import('./js/audio.js');window.A_=A;A.unlock();window.H_=await import('./js/hunt.js')}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000);await asyncio.sleep(2)
await g.evaluate("""()=>{const G=__G,r=A_.raw(),an=r.C.createAnalyser();an.fftSize=16384;r.mus.connect(an);window.rms=()=>{const d=new Float32Array(16384);an.getFloatTimeDomainData(d);let s=0;for(const v of d)s+=v*v;return Math.round(200*Math.log10(Math.sqrt(s/16384)+1e-6))/10};G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;G.R.setPixelRatio(.25);window.V3=G.cam.position.constructor;
window.near=(D)=>{const N=G.N,g=G.ghosts.find(q=>q.id==='g_cook');window.gh=g;g.cool=0;g.a.root.visible=true;g.a.root.position.set(g.p.x,g.p.y,g.p.z);g.a.root.updateMatrixWorld(true);const T=g.target(new V3());let b=null,bs=9;for(let i=0;i<6000;i++){const q=N.randomSpot(Math.random);if(!q||Math.abs(q.y-g.p.y)>.5||!g.inside(q,-.4))continue;const d=Math.hypot(q.x-g.p.x,q.z-g.p.z);if(d<1.4)continue;const s=Math.abs(d-D);if(s<bs&&N.sees({x:q.x,y:q.y+1.3,z:q.z},T,g.box)){bs=s;b=q}}Object.assign(G.P.p,b);return g.id+' '+bs.toFixed(2)};window.look=on=>{clearInterval(window.li);if(on)window.li=setInterval(()=>{const v=gh.target(new V3()),P=G.P,d=v.sub(new V3(P.p.x,P.p.y+1.3,P.p.z));P.cy=Math.atan2(d.x,d.z);P.cp=Math.atan2(d.y,Math.hypot(d.x,d.z))},15)}}""")
async def show(n,k=3,d=.5):
    o=[]
    for _ in range(k): await asyncio.sleep(d);o.append(await g.evaluate("[__G.sm,+(__G.sx||0).toFixed(2),rms(),gh.st,+gh.focus.toFixed(2),+gh.wt.toFixed(1)]"))
    print(n,o,flush=True)
print(await g.evaluate("near(3.6)"),await g.evaluate("A_.raw().C.state"))
await show('walk')
await g.evaluate("()=>{const P=__G.P;P.cy=Math.atan2(gh.p.x-P.p.x,gh.p.z-P.p.z)+Math.PI;__G.api.phone(true)}");await show('phone, ghost behind her')
await g.evaluate("look(1)");await show('seen',5,.45)
await g.evaluate("__G.shoot()");await show('taken',4,.5)
await g.evaluate("()=>{look(0);const G=__G;for(let i=0;i<4000;i++){const q=G.N.randomSpot(Math.random);if(q&&!gh.inside(q,1.2)){Object.assign(G.P.p,q);break}}}");await show('out',8,.6)
print(await g.evaluate("err"))
