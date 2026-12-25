import json,io
from PIL import Image
import numpy as np
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
out={}
VW={1:[('hall',20,36.4,1.57),('corr',34,37,1.57),('lib',10,20.6,-2.4),('lib2',14,12,.4)],2:[('a',20,36.4,1.57),('b',34,37,1.57),('c',10,20.6,-2.4)],3:[('a',20,36.4,1.57),('b',34,37,1.57),('c',44,37,-1.57)]}
for z in VW:
    if z>1: await g.evaluate("z=>__G.ch.c.go(z)",z)
    for n,x,zz,r in VW[z]:
        for l in (0,1):
            q=await g.evaluate("""async([z,x,zz,r,l])=>{const G=__G;G.UI.fade(0,1);G.mode='play';G.night.sc=G.night.ur=1e9;G.stalker.sleep();G.stalker.wk=0;for(const q of G.ghosts)q.cool=1e9;const y=G.P.y0??G.P.p.y;Object.assign(G.P.p,G.N.snap({x,y:G.P.p.y,z:zz}));G.P.cy=G.P.yaw=r;G.P.cp=0;G.P.pv=null;G.api.light(!!l);for(let i=0;i<14;i++){G.nodraw=1;G.frame(1/30);await 0}G.nodraw=0;G.frame(1/30);return document.querySelector('canvas').toDataURL('image/jpeg',.9)}""",[z,x,zz,r,l])
            import base64
            m=np.asarray(Image.open(io.BytesIO(base64.b64decode(q.split(',')[1]))).convert('L')).astype(float);out[f'{z}{n}{l}']=round(m.mean(),1)
print(json.dumps(out))
