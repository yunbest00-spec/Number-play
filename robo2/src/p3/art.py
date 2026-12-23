# painted pieces of the five robots as building blocks for new machines
import sys,json;sys.path[:0]=['p3','.']
import cv2,numpy as np,mesh
from mesh import tri,poly,bleed
CAP={};mesh.build=lambda name,front,back,parts,texs,step,lift=1.:(CAP.__setitem__(name[3:],(front,back,parts,texs,step,lift)),[])[1]
_s=open('p3/models.py').read();_i=_s.rindex('json.dump(D');_n={};exec(compile(_s[:_i],'models','exec'),_n);DEF=_n['D'];human=_n['human']
_c={}
def source(k):
    if k in _c:return _c[k]
    front,back,parts,texs,step,lift=CAP[k];I=cv2.imread(front,-1);K=cv2.imread(back,-1);h,w=I.shape[:2];A=I[...,3]
    if lift!=1:
        for q in(I,K):f=q[:,:,:3].astype(np.float32)/255;q[:,:,:3]=(255*np.clip(f**lift*1.04,0,1)).astype(np.uint8)
    used=np.zeros((h,w),bool);M={}
    for p in sorted(parts,key=lambda p:-p[5].get('pri',0)):
        m=poly((h,w),p[4])&(A>90);g=m&~used;ov=p[5].get('ov',0)
        if ov:g=g|(m&(cv2.dilate(g.astype(np.uint8),np.ones((2*ov+1,)*2))>0))
        if p[5].get('own'):M[p[0]]=m;continue
        M[p[0]]=g;used|=m
    _c[k]=(bleed(I[:,:,:3],A),bleed(K[:,:,:3],K[...,3]),M,{p[0]:p for p in parts},step,(h,w),I);return _c[k]
def recol(img,h0,h1,to,sat=1.,val=1.,smin=60):
    # turn one paint colour (hue range, 0..180) into another
    h=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).astype(np.float32);y=(h[...,0]>=h0)&(h[...,0]<=h1)&(h[...,1]>smin);h[...,0]=np.where(y,(h[...,0]-(h0+h1)/2)*.4+to,h[...,0])%180;h[...,1]=np.where(y,np.clip(h[...,1]*sat,0,255),h[...,1]);h[...,2]=np.where(y,np.clip(h[...,2]*val,0,255),h[...,2]);return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def add(K,src,n,name=None,k=1.,tk=1.,paint=None,**ov):
    """painted piece n of robot src -> mesh `name` in kit K. ov overrides the shape options (d,b,r,sx,sy,z,...)"""
    F,B,M,PT,step,(h,w),_=source(src);_,bone,pv,end,pl,o=PT[n];o={**o,**ov};m=M[n];pad=14;name=name or n
    a=(0 if end is None else np.degrees(np.arctan2(end[0]-pv[0],end[1]-pv[1])))+o.get('rot',0)
    R=cv2.getRotationMatrix2D((float(pv[0]),float(pv[1])),-a,1.);R[:,2]+=(400,400);S=(w+900,h+900);mr=cv2.warpAffine(m.astype(np.float32),R,S)>.5;ys,xs=np.where(mr);y0,y1,x0,x1=ys.min()-pad,ys.max()+pad,xs.min()-pad,xs.max()+pad;px,py=R@np.array([pv[0],pv[1],1.])
    mk=mr[y0:y1,x0:x1];P,T,d,Bn=tri(mk,o.get('step',step),o);R0=o.get('r',.42)*2*np.percentile(cv2.distanceTransform(mk.astype(np.uint8),cv2.DIST_L2,5),99);q=np.clip(d/R0,0,1);H=np.sqrt(np.clip(1-(1-q)**2,0,1))
    zf=H*o['d'];zb=-H*o.get('b',o['d']);t=(P[:,1]-(py-y0))/max(1,mk.shape[0])
    if 'toe' in o:zf=zf*(.35+o['toe']*np.clip(t,0,1)**1.3)
    if 'crown' in o:u=(P[:,0]-mk.shape[1]/2)/(mk.shape[1]/2);zf=zf*(1-o['crown']*u*u)
    X=(P[:,0]-(px-x0))*o.get('sx',1)*k;Y=-(P[:,1]-(py-y0))*o.get('sy',1)*k;z0=o.get('z',0);zf=(zf+z0)*k;zb=(zb+z0)*k
    I=[cv2.warpAffine(q2,R,S,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[y0:y1,x0:x1] for q2 in(F,F if o.get('own')==1 else B)]
    if paint:I=[paint(i) for i in I]
    i0,k0=K.tile(I[0],tk);i1,k1=K.tile(I[1],tk);n2=len(P);V=np.r_[np.c_[X,Y,zf],np.c_[X,Y,zb]];T2=np.r_[T,T[:,::-1]+n2];c=np.cross(V[T2[:,1]]-V[T2[:,0]],V[T2[:,2]]-V[T2[:,0]]);wr=np.r_[c[:len(T),2]<0,c[len(T):,2]>0];T2[wr]=T2[wr][:,::-1]
    from kit import norms
    K.m[name]=(V,T2,norms(V,T2,[[i,i+n2] for i in range(Bn)]),np.r_[np.full(n2,i0),np.full(n2,i1)],np.r_[P*k0,P*k1]);return name
def turn(K,n,ax,deg,off=(0,0,0),sc=(1,1,1)):
    # rotate / shift / scale a finished mesh
    V,T,N,ti,P=K.m[n];a=np.radians(deg);c,s=np.cos(a),np.sin(a);R={'x':np.array([[1,0,0],[0,c,-s],[0,s,c]]),'y':np.array([[c,0,s],[0,1,0],[-s,0,c]]),'z':np.array([[c,-s,0],[s,c,0],[0,0,1]])}[ax];V=(V*np.array(sc))@R.T+np.array(off);N=N/np.array(sc);N=N@R.T;N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
    if np.prod(sc)<0:T=T[:,::-1]
    K.m[n]=(V,T,N,ti,P)
def merge(K,name,parts):
    # several meshes (each with its own transform already applied) become one
    Vs,Ts,Ns,ti,Ps=[],[],[],[],[];b=0
    for q in parts:V,T,N,t,P=K.m[q];Vs.append(V);Ts.append(T+b);Ns.append(N);ti.append(t);Ps.append(P);b+=len(V)
    K.m[name]=(np.concatenate(Vs),np.concatenate(Ts),np.concatenate(Ns),np.concatenate(ti),np.concatenate(Ps))
    for q in parts:
        if q!=name:del K.m[q]
def shell(K,name,img,prof,w,th=5,tk=1.,x=0):
    # a bent plate: profile [(z,y)] swept across the width, inner and outer skin
    i,k0=K.tile(img,tk);h,wd=img.shape[:2];p=np.array(prof,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];t=np.gradient(p,axis=0);nn=np.c_[-t[:,1],t[:,0]];nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6);V=[];P=[];T=[]
    for sg in(1,-1):
        b=len(V)
        for (z,y),q,(nz,ny) in zip(p,d,nn):
            for e in(0,1):V.append((x+(e-.5)*w,y+ny*th/2*sg,z+nz*th/2*sg));P.append((1+e*(wd-3),1+q/d[-1]*(h-3)))
        for g in range(len(p)-1):o=b+g*2;T+=[(o,o+2,o+1),(o+1,o+2,o+3)] if sg>0 else [(o,o+1,o+2),(o+1,o+3,o+2)]
    V=np.array(V);T=np.array(T);half=len(T)//2;N0=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);want=np.repeat(np.r_[nn[:-1],-nn[:-1]],2,axis=0);bad=(N0[:,1]*want[:,1]+N0[:,2]*want[:,0])<0;T[bad]=T[bad][:,::-1]
    from kit import norms
    K.m[name]=(V,T,norms(V,T),np.full(len(V),i),np.array(P)*k0)
