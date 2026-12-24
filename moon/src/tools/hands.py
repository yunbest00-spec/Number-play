"""hands: relaxed for everyday, and a right hand that holds a phone (av/c_grip.js: only the points that differ)"""
import sys,json,base64;sys.argv=['x']
import avatar as AV,chars as CH
import wardrobe as W
from avatar import out
import numpy as np
def parts(curl,spread=.10,thumb=1.,tin=0.):
    AV.CURL=curl;CH.SPREAD=spread;CH.THUMB=thumb;CH.THUMB_IN=tin;f=W.Fit();return f,W.skinparts(f)
f,m=parts(((.34,.56,.34),(.10,.16,.18)));out('c_skin',[('skin',m)],None,None,f.y0,f.k)
p0=(np.concatenate(m.p)-[0,f.y0,0])*f.k;n0=np.concatenate(m.nr)
g,h=parts(((.62,.78,.50),(.06,.30,.42)),.02,1.15,.55);p1=(np.concatenate(h.p)-[0,g.y0,0])*g.k;n1=np.concatenate(h.nr)
i=np.flatnonzero((np.linalg.norm(p1-p0,axis=1)>2e-4)&(p0[:,0]<0));print('points of the holding hand',len(i),'of',len(p0),'furthest %.3f'%np.linalg.norm(p1-p0,axis=1)[i].max())
a=float(np.abs(p1[i]).max());b=lambda x:base64.b64encode(x.tobytes()).decode()
open('../js/av/c_grip.js','w').write('export const grip='+json.dumps(dict(n=len(i),sc=a,i=b(i.astype('<u2')),p=b(np.round(p1[i]/a*32767).astype('<i2')),r=b(np.round(n1[i]*127).astype('i1'))))+';\n')
