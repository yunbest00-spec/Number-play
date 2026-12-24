# motion of a real person -> the skeleton of the game
import numpy as np,re
from bvh import load
H=np.array([[-0.0,0.7683,0.0113],[-0.0,0.8241,-0.019],[-0.0,0.9465,-0.0054],[-0.0,1.2227,0.0062],[0.0,1.3158,0.0464],[0.0,1.3212,0.0487],[0.1194,1.1366,0.0139],[0.1459,0.9333,0.0078],[0.1578,0.7341,0.0397],[-0.1194,1.1366,0.0139],[-0.1459,0.9333,0.0078],[-0.1578,0.7341,0.0397],[0.067,0.7558,0.0113],[0.1042,0.4114,0.0424],[0.1412,0.0676,0.014],[-0.067,0.7558,0.0113],[-0.1042,0.4114,0.0424],[-0.1412,0.0676,0.014],[0.0172,1.1654,0.0288],[-0.0172,1.1654,0.0288]])
PAR=[-1,0,1,2,3,4,18,6,7,19,9,10,0,12,13,0,15,16,2,2]
LEG=np.linalg.norm(H[13]-H[12])+np.linalg.norm(H[14]-H[13])
def arc(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def quat(R):
    m=R;t=np.trace(m,axis1=-2,axis2=-1);q=np.empty(m.shape[:-2]+(4,))
    x=np.sqrt(np.maximum(0,1+m[...,0,0]-m[...,1,1]-m[...,2,2]))/2;y=np.sqrt(np.maximum(0,1-m[...,0,0]+m[...,1,1]-m[...,2,2]))/2;z=np.sqrt(np.maximum(0,1-m[...,0,0]-m[...,1,1]+m[...,2,2]))/2;w=np.sqrt(np.maximum(0,1+t))/2
    x=np.copysign(x,m[...,2,1]-m[...,1,2]);y=np.copysign(y,m[...,0,2]-m[...,2,0]);z=np.copysign(z,m[...,1,0]-m[...,0,1]);q=np.stack([x,y,z,w],-1);return q/np.linalg.norm(q,axis=-1,keepdims=True)
def mat(q):
    x,y,z,w=np.moveaxis(q,-1,0);return np.stack([np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],-1),np.stack([2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],-1),np.stack([2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1)],-2)
def ry(a):
    c,s=np.cos(a),np.sin(a);o=np.zeros_like(c);l=np.ones_like(c);return np.stack([np.stack([c,o,s],-1),np.stack([o,l,o],-1),np.stack([-s,o,c],-1)],-2)
def smooth(x,k):
    if k<2:return x
    w=np.hanning(k+2)[1:-1];w/=w.sum();p=k//2
    pad=[(p,k-1-p)]+[(0,0)]*(x.ndim-1);y=np.pad(x,pad,'edge') if x.ndim==1 else np.pad(x,pad,'edge');return np.apply_along_axis(lambda v:np.convolve(v,w,'valid'),0,y)
SRC={0:['Hips'],1:['LowerBack','Spine'],2:['Spine1'],3:['Neck','Neck1'],4:['Head'],18:['LeftShoulder'],6:['LeftArm'],7:['LeftForeArm'],8:['LeftHand'],19:['RightShoulder'],9:['RightArm'],10:['RightForeArm'],11:['RightHand'],12:['LeftUpLeg'],13:['LeftLeg'],14:['LeftFoot'],15:['RightUpLeg'],16:['RightLeg'],17:['RightFoot']}
CH={6:7,7:8,9:10,10:11,12:13,13:14,15:16,16:17}
def nmean(q):
    r=q[0]
    for x in q[1:]:
        x=np.where((r*x).sum(-1,keepdims=True)<0,-x,x);r=r+x
    return r/np.linalg.norm(r,axis=-1,keepdims=True)
def retarget(name,yawk=31,flip=False,by='hips'):
    d=load(name);N=d['names'];R=d['R'].astype(np.float64);P=d['P'].astype(np.float64);T=R[0];D=np.einsum('njab,jcb->njac',R[1:],T);P0=P[0];P=P[1:];n=len(P)
    W=np.tile(np.eye(3),(n,20,1,1))
    for j,s in SRC.items():
        m=mat(nmean([quat(D[:,N.index(x)]) for x in s])) if len(s)>1 else D[:,N.index(s[0])]
        if j in CH:
            a=N.index(s[0]);b=N.index(SRC[CH[j]][0]);q=arc(H[CH[j]]-H[j],P0[b]-P0[a])
        elif j in(8,11):a=N.index(s[0]);b=N.index('LeftHandIndex1' if j==8 else 'RightHandIndex1');q=arc(H[j]-H[j-1],np.array([1.,0,0]) if j==8 else np.array([-1.,0,0]))
        else:q=np.eye(3)
        W[:,j]=m@q
    W[:,5]=W[:,4]
    hip=P[:,0];leg=np.linalg.norm(d['off'][N.index('LeftLeg')])+np.linalg.norm(d['off'][N.index('LeftFoot')]);k=LEG/leg
    fwd=W[:,0,:,2] if by=='hips' else P[:,N.index('Neck')]-P[:,0];yaw=np.unwrap(np.arctan2(fwd[:,0],fwd[:,2]));ys=smooth(yaw,min(yawk,n|1))
    # floor: the lowest the toes come
    toes=np.minimum(P[:,N.index('LeftToeBase'),1],P[:,N.index('RightToeBase'),1]);fl=np.percentile(toes,2)
    out=dict(name=name,W=W,hip=(hip-[0,fl,0])*k,yaw=ys,k=k,n=n,src=P,N=N,fl=fl)
    for i,s in((0,'Left'),(1,'Right')):out['ank%d'%i]=(P[:,N.index(s+'Foot')]-[0,fl,0])*k;out['toe%d'%i]=(P[:,N.index(s+'ToeBase')]-[0,fl,0])*k
    return out
def contacts(o,run=False):
    """frames where each foot carries weight"""
    C=[]
    for i in(0,1):
        a,t=o['ank%d'%i],o['toe%d'%i];va=np.r_[0,np.hypot(*np.diff(a[:,[0,2]],axis=0).T)]*30;vt=np.r_[0,np.hypot(*np.diff(t[:,[0,2]],axis=0).T)]*30;sp=np.median(np.hypot(*np.diff(o['hip'][:,[0,2]],axis=0).T))*30
        th=max(.22,.42*sp);c=((np.minimum(va,vt)<th)&(np.minimum(a[:,1]-np.percentile(a[:,1],3),t[:,1]-np.percentile(t[:,1],3)+.0)<.07))
        # remove blinks
        for lim,val in((3,True),(3,False)):
            e=np.flatnonzero(np.diff(np.r_[-1,c.astype(int),-1]));
            for s,f in zip(e[:-1],e[1:]):
                if f-s<lim and c[s]!=val and s>0 and f<len(c):c[s:f]=val
        C.append(c)
    return C
def strikes(c):return np.flatnonzero(c[1:]&~c[:-1])+1
def lifts(c):return np.flatnonzero(~c[1:]&c[:-1])+1
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        o=retarget(n);C=contacts(o);print(n,'k %.2f'%o['k'],'L',strikes(C[0])[:14],'R',strikes(C[1])[:14],'duty %.2f %.2f'%(C[0].mean(),C[1].mean()),'yaw rate max %.0f'%np.degrees(np.abs(np.diff(o['yaw'])).max()*30))
