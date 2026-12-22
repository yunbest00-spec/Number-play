# 2D artwork -> inflated, two-sided body-part meshes on a real 3D skeleton
import cv2,numpy as np,json,struct,sys,os
from scipy.spatial import Delaunay
from PIL import Image
SS=1
def poly(sh,p):
    m=np.zeros(sh,np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
def bleed(I,al):
    core=(al>235).astype(np.uint8);near=cv2.dilate(core,np.ones((15,15)))
    return cv2.inpaint(I,((core==0)&(near>0)).astype(np.uint8),3,cv2.INPAINT_TELEA)
def tri(mask,step,D):
    m=cv2.GaussianBlur(mask.astype(np.float32),(0,0),1.6)>.5
    k,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));keep=np.zeros_like(m)
    for j in range(1,k):
        if st[j,4]>max(120,.03*m.sum()):keep|=l==j
    m=keep;F=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))
    P=[];B=0
    cs,_=cv2.findContours(F,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    def samp(cs,s):
        o=[]
        for c in cs:
            c=c[:,0].astype(np.float32)
            if len(c)<12:continue
            seg=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[c,c[:1]],axis=0).T))];n=max(6,int(seg[-1]/s));t=np.linspace(0,seg[-1],n,endpoint=False);cc=np.r_[c,c[:1]]
            o+=list(np.c_[np.interp(t,seg,cc[:,0]),np.interp(t,seg,cc[:,1])])
        return o
    P+=samp(cs,step*.75);B=len(P)
    d=cv2.distanceTransform(cv2.copyMakeBorder(F,1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,5)[1:-1,1:-1]
    for lv,s in((step*.3,1.),(step*.85,1.25),(step*1.7,1.5)):
        c,_=cv2.findContours((d>lv).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);P+=samp(c,step*s)
    ys,xs=np.mgrid[0:F.shape[0]:step*1.9,0:F.shape[1]:step*1.9]
    for y,x in zip(ys.ravel(),xs.ravel()):
        if d[int(y),int(x)]>step*2.4:P.append((x,y))
    P=np.array(P);T=Delaunay(P).simplices;c=P[T].mean(1);ok=F[c[:,1].astype(int).clip(0,F.shape[0]-1),c[:,0].astype(int).clip(0,F.shape[1]-1)]>0
    e=np.array([d[int(round(y)),int(round(x))] if 0<=round(y)<F.shape[0] and 0<=round(x)<F.shape[1] else 0 for x,y in P]);e[:B]=0
    return P,T[ok],e,B
def build(name,front,back,parts,texs,step,lift=1.):
    I=cv2.imread(front,-1);K=cv2.imread(back,-1);h,w=I.shape[:2];A=I[...,3]
    if lift!=1:
        for q in(I,K):f=q[:,:,:3].astype(np.float32)/255;q[:,:,:3]=(255*np.clip(f**lift*1.04,0,1)).astype(np.uint8)
    used=np.zeros((h,w),bool);M={}
    for p in sorted(parts,key=lambda p:-p[5].get('pri',0)):
        m=poly((h,w),p[4])&(A>90)
        g=m&~used;ov=p[5].get('ov',0)
        if ov: g=g|(m&(cv2.dilate(g.astype(np.uint8),np.ones((2*ov+1,)*2))>0))
        if p[5].get('own'):M[p[0]]=m;continue
        M[p[0]]=g;used|=m
    out=[];tiles=[]
    F=bleed(I[:,:,:3],A);BK=bleed(K[:,:,:3],K[...,3])
    for n,bone,pv,end,pl,o in parts:
        m=M[n];ys,xs=np.where(m);pad=14
        # rotate so the bone hangs straight down
        a=0 if end is None else np.degrees(np.arctan2(end[0]-pv[0],end[1]-pv[1]))
        a+=o.get('rot',0)
        R=cv2.getRotationMatrix2D((float(pv[0]),float(pv[1])),-a,1.);R[:,2]+=(400,400)
        S=(w+900,h+900)
        mr=cv2.warpAffine(m.astype(np.float32),R,S)>.5;ys,xs=np.where(mr);y0,y1,x0,x1=ys.min()-pad,ys.max()+pad,xs.min()-pad,xs.max()+pad
        px,py=R@np.array([pv[0],pv[1],1.])
        mk=mr[y0:y1,x0:x1];P,T,d,B=tri(mk,o.get('step',step),o)
        R0=o.get('r',.42)*2*np.percentile(cv2.distanceTransform(mk.astype(np.uint8),cv2.DIST_L2,5),99);q=np.clip(d/R0,0,1);H=np.sqrt(np.clip(1-(1-q)**2,0,1))
        zf=H*o['d'];zb=-H*o.get('b',o['d']);t=(P[:,1]-(py-y0))/max(1,mk.shape[0])
        if 'toe' in o:zf=zf*(.35+o['toe']*np.clip(t,0,1)**1.3)
        if 'crown' in o:
            u=(P[:,0]-mk.shape[1]/2)/(mk.shape[1]/2);zf=zf*(1-o['crown']*u*u)
        X=(P[:,0]-(px-x0))*o.get('sx',1);Y=-(P[:,1]-(py-y0))*o.get('sy',1);z0=o.get('z',0)
        tf=cv2.warpAffine(F,R,S,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[y0:y1,x0:x1];tb=cv2.warpAffine(BK,R,S,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[y0:y1,x0:x1]
        out.append(dict(n=n,bone=bone,P=P,T=T,B=B,X=X,Y=Y,zf=zf+z0,zb=zb+z0,mir=o.get('mir',0)));tiles+=[tf,tf if o.get('own')==1 else tb]
    tiles=[cv2.resize(t,None,fx=texs,fy=texs,interpolation=cv2.INTER_AREA) for t in tiles]
    W=1024;pos=[None]*len(tiles);x=y=rh=0
    for i in sorted(range(len(tiles)),key=lambda i:-tiles[i].shape[0]):
        hh,ww=tiles[i].shape[:2]
        if x+ww>W:x=0;y+=rh;rh=0
        pos[i]=(x,y);x+=ww;rh=max(rh,hh)
    HH=y+rh;at=np.zeros((HH,W,3),np.uint8)
    for i,t in enumerate(tiles):X,Y=pos[i];at[Y:Y+t.shape[0],X:X+t.shape[1]]=t
    vb=bytearray();ib=[];J=[];base=0
    for i,p in enumerate(out):
        i0=len(ib)
        n=len(p['P']);V=[]
        for s,z in((0,p['zf']),(1,p['zb'])):
            tx,ty=pos[2*i+s];U=(p['P'][:,0]*texs+tx)/W;Vv=(p['P'][:,1]*texs+ty)/HH;V.append((np.c_[p['X'],p['Y'],z],U,Vv))
        XYZ=np.r_[V[0][0],V[1][0]];T=np.r_[p['T'],p['T'][:,::-1]+n]
        # orient faces outward
        c=np.cross(XYZ[T[:,1]]-XYZ[T[:,0]],XYZ[T[:,2]]-XYZ[T[:,0]]);wrong=np.r_[c[:len(p['T']),2]<0,c[len(p['T']):,2]>0];T[wrong]=T[wrong][:,::-1];c[wrong]*=-1
        N=np.zeros_like(XYZ)
        for k in range(3):np.add.at(N,T[:,k],c)
        rimn=N[:p['B']]+N[n:n+p['B']];N[:p['B']]=N[n:n+p['B']]=rimn
        N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
        for (x_,y_,z_),u,v,nn in zip(XYZ,np.r_[V[0][1],V[1][1]],np.r_[V[0][2],V[1][2]],N):
            vb+=struct.pack('<hhhHHbbbx',*[int(round(q)) for q in(x_*8,y_*8,z_*8)],int(u*65535),int(v*65535),*[int(q*127) for q in nn]);vb+=b'\0\0'
        ib+=list((T+base).ravel());base+=2*n
        J.append([p['n'],p['bone'],i0,len(ib)-i0,p['mir']])
    assert base<65536
    open(f'dist/a/{name}.bin','wb').write(struct.pack('<II',base,len(ib))+bytes(vb)+struct.pack(f'<{len(ib)}H',*ib))
    Image.fromarray(at[:,:,::-1]).save(f'dist/a/{name}.webp',quality=88,method=6)
    print(name,'verts',base,'tris',len(ib)//3,'tex',at.shape,os.path.getsize(f'dist/a/{name}.bin')//1024,os.path.getsize(f'dist/a/{name}.webp')//1024,'KB');return J
