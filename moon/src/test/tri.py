import os
# every game of skill as it looks: over the phone, and in a hiding place
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message+' '+(e.error&&e.error.stack)));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>9,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_blink','g_runner'];G.begin(true,null,1)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
P=os.environ.get('PRE','tr')
for i,k in enumerate(json.loads(os.environ.get('KINDS','["ring","cross","order","pairs","math"]'))):
    r=await g.evaluate("""async k=>{const G=__G,P=G.P,g=G.ghosts.find(q=>q.id==='g_cook');window.g_=g;G.UI.fade(0,1);G.night.tick=()=>{};G.ch.tick=()=>{};G.stalker.sleep();G.stalker.wk=0;for(const q of G.ghosts){q.shown=1;q.cool=q===g?0:1e9}G.tightF=.62;G.kinds=[k,k,'ring'];if(G.phone)G.api.phone(false,1);g.done=0;g.st='idle';g.put(g.s);G.batt=100;
 const s=G.N.snap({x:g.p.x+.4,y:g.s.f*3.9,z:g.p.z+3.9});Object.assign(P.p,s);P.cy=P.yaw=Math.atan2(g.p.x-s.x,g.p.z-s.z);P.cp=-.05;G.api.phone(true,1);G.setTab('cam');let n=0;while(n++<400&&!(G.trial&&!G.trial.off)){G.frame(1/30);await 0}G.trial.boos=[];for(let j=0;j<17;j++){G.frame(1/30);await 0}G.nodraw=0;G.frame(1/60);G.nodraw=1;return[n,g.st,g.td,G.trial&&G.trial.kind,g.share(),err]}""",k)
    print(k,r);await asyncio.sleep(.35);await snap(f'{P}{i}')
print(await g.evaluate("err"))
