# standing against crouched: every rule by itself, in the real game
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.wk=0;G.night.sc=G.night.ur=1e9;window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){G.batt=100;G.nodraw=i<n-1;G.frame(dt);await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}G.nodraw=1};
 window.low=v=>{if(!!G.In.low!==!!v)G.api.duck(v)};window.sub=()=>document.querySelector('#sub p').textContent}""")
# D the ghosts
import os
await g.evaluate("""p=>{const G=__G;G.save.slots=[];G.pick=p;G.begin(true)}""",json.loads(os.environ.get('PICKS','["g_pool","g_lib","g_curtain","g_mask","g_lift","g_plaster","g_leg","g_runner"]')))
await asyncio.sleep(.5);await g.wait_for_function("__G.mode==='play'",timeout=90000)
for z in json.loads(os.environ.get('ZS','[1,2,3,4]')):
    if z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",z)
    await g.evaluate("()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9}")
    for how in('stand','low','jump'):
        r=await g.evaluate("""async how=>{const G=__G,P=G.P,N=G.N,out={};for(const q of G.ghosts){if(q.ride||how==='jump'&&q.id!=='g_pool')continue;for(const o of G.ghosts)if(o!==q)o.cool=99;const w=G.caught;let hit=0;const ev=[];const t={v:0};G.caught=by=>{if(!hit){hit=1;ev.push('caught '+(G.t0-t.v).toFixed(1))}};G.grace=0;let s=null;for(let a=0;a<16&&!s;a++)for(const d of[4,3,2.4]){const x=q.p.x+Math.sin(q.r+a*.4)*d,zz=q.p.z+Math.cos(q.r+a*.4)*d,k=N.snap({x,y:q.p.y,z:zz});if(k&&Math.hypot(k.x-x,k.z-zz)<.35&&q.inside(k,-.6)){s=k;break}}if(!s){out[q.id]='no spot';G.caught=w;continue}
   Object.assign(P.p,s);P.vy=0;P.air=false;G.In.x=G.In.y=0;window.low(how==='low');q.st='aware';q.attack(false);t.v=G.t0;let m=0;for(let i=0;i<420&&!hit;i++){const d=q.dist();if(how==='jump'&&d<1.25&&!(P.leap>G.t0)&&!(q.miss>0))G.api.leap();await go(1);if((q.miss||0)>m){m=q.miss;ev.push('over '+(G.t0-t.v).toFixed(1)+' d'+q.dist().toFixed(2)+(P.air?' air':''))}if(q.past>0&&q.past<.05)ev.push('passed d'+q.dist().toFixed(1))}
   out[q.id]=ev.join(', ')||'nothing '+q.st+' d'+q.dist().toFixed(1);window.low(0);G.caught=w;q.st='idle';q.put(q.s);q.cool=99}return out}""",how)
        for k,v in r.items(): print('D',how.ljust(5),k.ljust(9),v)
print(await g.evaluate("[__G.mode,err]"))
