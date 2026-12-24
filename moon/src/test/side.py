import os
Z=int(os.environ.get('Z','1'));PLAN=json.loads(open(os.environ['PLANF']).read());PRE=os.environ.get('PRE','sd');SEX=os.environ.get('SEX','girl')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick=['g_pool','g_face','g_curtain','g_mask','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
if SEX=='boy': await g.evaluate("async()=>{const G=__G,m=await import('./js/ui.js');G.save.look=JSON.parse(JSON.stringify(m.DEF.boy));await G.remake()}")
if Z>1: await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",Z)
await g.evaluate("""()=>{const G=__G,R=G.R,o=R.render.bind(R);__G.UI.fade(0,1);R.render=(s,c)=>{if(window.sideV&&c===G.cam){const a=window.sideV,p=G.P.p,y=a[3]??.75;c.position.set(p.x+a[0],p.y+a[1],p.z+a[2]);c.lookAt(p.x,p.y+y,p.z);c.fov=a[4]||30;c.updateProjectionMatrix()}o(s,c)};
 const V=G.cam.position.clone();window.rec=[];window.go=(n,dt)=>{for(let i=0;i<n;i++){G.nodraw=i<n-1;G.frame(dt);const m=G.me(),g=m.gait;if(g&&m.root.visible){m.root.updateMatrixWorld(true);const r=[G.P.p.x,G.P.p.y,G.P.p.z,G.P.sp,m.b[0].position.y];for(const[j,b]of[[0,14],[1,17]]){m.b[b].getWorldPosition(V);r.push(V.x,V.y,V.z,g.f[j].sw,g.f[j].pt)}rec.push(r)}}G.nodraw=1}}""")
import numpy as np
k=0
for name,js,inp,n,ev,view in PLAN:
    await g.evaluate("([js,v])=>{const G=__G,P=G.P;window.sideV=v;G.grace=999;eval(js)}",[js,view])
    await g.evaluate("i=>{const I=__G.In||window.In;Object.assign(I,i)}",inp)
    d=0;fs=[]
    while d<n:
        s=min(ev,n-d);await g.evaluate("s=>go(s,1/60)",s);d+=s;f=f'{PRE}_{name}_{len(fs)}';await snap(f);fs.append(f)
    r=np.array(await g.evaluate("()=>{const r=rec;window.rec=[];return r}"))
    if len(r)>5:
        sl=[]
        for q in(5,10):
            fl=(r[:,q+3]==0)&(np.abs(r[:,q+4])<.02);dx=np.hypot(np.diff(r[:,q]),np.diff(r[:,q+2]));m=fl[1:]&fl[:-1];sl.append(round(float(dx[m].max()*1000),1) if m.any() else 0)
        print(name,'pos',r[-1,:3].round(2),'speed',round(float(r[:,3].max()),2),'slip mm',sl,'hip',round(float(r[:,4].min()),3),round(float(r[:,4].max()),3),'hip step mm',round(float(np.abs(np.diff(r[:,4])).max()*1000),1))
    k+=1
print(await g.evaluate("[__G.mode,err]"))
