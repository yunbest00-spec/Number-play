# New Metalgon machines, assembled in true 3D from the painted parts of the first six (kit-bashing), so they share one look.
import sys,json,struct,os;sys.path[:0]=['p3','.']
import cv2,numpy as np
from mesh import tri,poly,bleed
from PIL import Image
SRC={}
def src(n,rec=0):
    k=(n,rec)
    if k in SRC:return SRC[k]
    I=cv2.imread(f'cut/{n}.png',-1);f=I[:,:,:3].astype(np.float32)/255;I[:,:,:3]=(255*np.clip(f**(.78 if n[0]=='e' else .80)*1.06,0,1)).astype(np.uint8)
    if rec: # yellow machine paint -> metalgon purple
        h=cv2.cvtColor(I[:,:,:3],cv2.COLOR_BGR2HSV).astype(np.float32);y=(h[...,0]>8)&(h[...,0]<38)&(h[...,1]>80);h[...,0]=np.where(y,130,h[...,0]);h[...,1]=np.where(y,h[...,1]*.45,h[...,1]*.5);h[...,2]=np.where(y,h[...,2]*.72,h[...,2]);I[:,:,:3]=cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    SRC[k]=I;return I
def calm(b,a=.55): # back sides: no lights, softer
    hs=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);gl=((hs[...,2]>150)&(hs[...,1]>110)).astype(np.uint8);gl=cv2.dilate(gl,np.ones((9,9)));b=cv2.inpaint(b,gl,5,cv2.INPAINT_TELEA);return (cv2.addWeighted(b,a,cv2.GaussianBlur(b,(0,0),7),1-a,0)*.86).astype(np.uint8)
def quad(I,q,w,h): # straighten a four-corner area of the art into a tile
    return cv2.warpPerspective(I[:,:,:3],cv2.getPerspectiveTransform(np.float32(q),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC)
def norms(V,T,weld=None):
    c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);N=np.zeros_like(V)
    for k in range(3):np.add.at(N,T[:,k],c)
    if weld:
        for g in weld:N[g]=N[g].sum(0)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
class Kit:
    def __init__(s,name,H,texs=1.,W=512):s.n=name;s.H=H;s.tx=texs;s.W=W;s.tiles=[];s.m={};s.parts=[];s.bones=[]
    def tile(s,img,k=1.):
        k*=s.tx;s.tiles.append(cv2.resize(img,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC) if k!=1 else img);return len(s.tiles)-1,k
    # flat art -> inflated two-sided piece. pv = joint in the art, rot turns the art (deg, clockwise on screen), k = size
    def cut(s,name,art,pl,pv,k=1.,rot=0,d=20,b=None,r=.5,step=9,back=None,z=0,flip=0,tk=1.,bk=1.,sx=1,sy=1):
        I=art if isinstance(art,np.ndarray) else src(art);h,w=I.shape[:2];A=I[...,3];m=(poly((h,w),pl) if pl is not None else np.ones((h,w),bool))&(A>90)
        F=bleed(I[:,:,:3],A);B=calm(F) if back is None else back
        ys,xs=np.where(m);D=int(np.hypot(xs.max()-xs.min(),ys.max()-ys.min()))+120;R=cv2.getRotationMatrix2D((float(pv[0]),float(pv[1])),-rot,1.);R[:,2]+=(D-pv[0],D-pv[1]);S=(2*D,2*D)
        mr=cv2.warpAffine(m.astype(np.float32),R,S)>.5;ys,xs=np.where(mr);pad=8;y0,y1,x0,x1=ys.min()-pad,ys.max()+pad,xs.min()-pad,xs.max()+pad;mk=mr[y0:y1,x0:x1]
        P,T,dd,Bn=tri(mk,step,{});R0=r*2*np.percentile(cv2.distanceTransform(mk.astype(np.uint8),cv2.DIST_L2,5),99);q=np.clip(dd/R0,0,1);H=np.sqrt(np.clip(1-(1-q)**2,0,1))
        b=d if b is None else b;zf=H*d+z;zb=-H*b+z;fx=-1 if flip else 1;X=(P[:,0]-(D-x0))*k*fx*sx;Y=-(P[:,1]-(D-y0))*k*sy
        t=[cv2.warpAffine(q2,R,S,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[y0:y1,x0:x1] for q2 in(F,B)]
        i0,k0=s.tile(t[0],tk);i1,k1=s.tile(t[1],tk*bk);n=len(P)
        V=np.r_[np.c_[X,Y,zf],np.c_[X,Y,zb]];T2=np.r_[T,T[:,::-1]+n];c=np.cross(V[T2[:,1]]-V[T2[:,0]],V[T2[:,2]]-V[T2[:,0]])[:,2];half=len(T);wr=np.r_[c[:half]<0,c[half:]>0];T2[wr]=T2[wr][:,::-1]
        s.m[name]=(V,T2,norms(V,T2,[[i,i+n] for i in range(Bn)]),np.r_[np.full(n,i0),np.full(n,i1)],np.r_[P*k0,P*k1])
    # turned body: prof = [(along 0..1, radius)], tile wraps around `rep` times (mirrored so it never shows a seam)
    def lathe(s,name,img,L,prof,rep=2,seg=16,axis='y',ell=(1,1),caps=(None,None),off=0,tk=1.,v=None):
        i,k0=s.tile(img,tk);th,tw=img.shape[:2];V=[];P=[];T=[]
        for j,(a,r) in enumerate(prof):
            for g in range(seg+1):
                f=g/seg;an=f*2*np.pi;u=(f*rep*2)%2;u=u if u<=1 else 2-u;x,y,z=np.sin(an)*r*ell[0],a*L+off,np.cos(an)*r*ell[1];V.append((x,y,z));P.append((1+u*(tw-3),1+(1-(a if v is None else v[j]))*(th-3)))
        for j in range(len(prof)-1):
            for g in range(seg):o=j*(seg+1)+g;T+=[(o,o+1,o+seg+2),(o,o+seg+2,o+seg+1)]
        ti=[i]*len(V);pk=[k0]*len(V);weld=[[j*(seg+1),j*(seg+1)+seg] for j in range(len(prof))]
        for e,cap in enumerate(caps):
            if cap is None:continue
            a,r=prof[0 if e==0 else -1];ci,ck=s.tile(cap,tk);ch,cw=cap.shape[:2];b=len(V);V.append((0,a*L+off,0));P.append((cw/2,ch/2));ti.append(ci);pk.append(ck)
            for g in range(seg+1):an=g/seg*2*np.pi;V.append((np.sin(an)*r*ell[0],a*L+off,np.cos(an)*r*ell[1]));P.append((cw/2+np.sin(an)*(cw/2-1),ch/2-np.cos(an)*(ch/2-1)*(1 if e else -1)));ti.append(ci);pk.append(ck)
            for g in range(seg):T.append((b,b+1+g,b+2+g) if e else (b,b+2+g,b+1+g))
        V=np.array(V,float);T=np.array(T);N=norms(V,T,weld)
        if axis=='x':V=V[:,[1,2,0]];N=N[:,[1,2,0]]
        if axis=='z':V=V[:,[2,0,1]];N=N[:,[2,0,1]]
        s.m[name]=(V,T,N,np.array(ti),np.array(P)*np.array(pk)[:,None])
    # endless track: tread runs around a rounded loop in the y-z plane, side = picture on both flanks
    def track(s,name,tread,side,w,h,l,rep=6,n=9,tk=1.,x=0):
        i,k0=s.tile(tread,tk);th,tw=tread.shape[:2];r=h/2;pts=[]
        for g in range(n+1):a=np.pi*g/n;pts.append((np.cos(a)*r,l/2-r+np.sin(a)*r))
        for g in range(n+1):a=np.pi+np.pi*g/n;pts.append((np.cos(a)*r,-(l/2-r)+np.sin(a)*r))
        pts=np.array(pts);nx=np.r_[pts,pts[:1]];d=np.r_[0,np.cumsum(np.hypot(*np.diff(nx,axis=0).T))];tot=d[-1]
        cut=sorted(set([*d.tolist(),*[tot*q/(rep*2) for q in range(rep*2+1)]]));V=[];P=[];T=[]
        for q in cut:
            y,z=np.interp(q,d,nx[:,0]),np.interp(q,d,nx[:,1]);u=(q/tot*rep*2)%2;u=u if u<=1 else 2-u
            for e in(0,1):V.append((x+(e-.5)*w,y+r,z));P.append((1+e*(tw-3),1+u*(th-3)))
        for g in range(len(cut)-1):o=g*2;T+=[(o,o+2,o+1),(o+1,o+2,o+3)]
        ti=[i]*len(V);pk=[k0]*len(V);weld=[[0,2*len(cut)-2],[1,2*len(cut)-1]];si,sk=s.tile(side,tk);sh,sw=side.shape[:2]
        for e in(-1,1):
            b=len(V);V.append((x+e*w*.5,r,0));P.append((sw/2,sh/2));ti.append(si);pk.append(sk)
            for y,z in nx:V.append((x+e*w*.5,y+r,z));P.append(((.5+z/l)*(sw-2)+1,(.5-y/h)*(sh-2)+1));ti.append(si);pk.append(sk)
            for g in range(len(nx)-1):T.append((b,b+1+g,b+2+g) if e<0 else (b,b+2+g,b+1+g))
        V=np.array(V,float);T=np.array(T);c=V.mean(0);nn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);out=((V[T].mean(1)-c)*nn).sum(1)<0;T[out]=T[out][:,::-1]
        s.m[name]=(V,T,norms(V,T,weld),np.array(ti),np.array(P)*np.array(pk)[:,None])
    # chamfered block with a picture on each side: tiles for front, back, side, top
    def box(s,name,sz,F,B=None,S=None,U=None,bv=.16,tk=1.,off=(0,0,0),taper=(1,1)):
        B=B if B is not None else calm(F);S=S if S is not None else B;U=U if U is not None else S;hx,hy,hz=[q/2 for q in sz];b=min(hx,hy,hz)*bv*2;V=[];T=[];ti=[];P=[]
        ids={id(q):s.tile(q,tk) for q in(F,B,S,U)}
        for img,ax,sg in((F,2,1),(B,2,-1),(S,0,1),(S,0,-1),(U,1,1),(U,1,-1)):
            i,k0=ids[id(img)];h,w=img.shape[:2];u,v={2:(0,1),0:(2,1),1:(0,2)}[ax];H=[hx,hy,hz];o=len(V)
            for a in(0,1,2,3):
                for c in(0,1,2,3):
                    A=[-1,-1+b/H[u],1-b/H[u],1][a];C=[-1,-1+b/H[v],1-b/H[v],1][c];p=[0,0,0];p[ax]=sg*(H[ax]-(b*.9 if a in(0,3) or c in(0,3) else 0));p[u]=A*(H[u]-(b*.3 if a in(0,3) else 0));p[v]=C*(H[v]-(b*.3 if c in(0,3) else 0));V.append(p);ti.append(i);P.append((((A+1)/2)*(w-2)*k0+1,((1-C)/2)*(h-2)*k0+1))
            for a in range(3):
                for c in range(3):q=o+a*4+c;T+=[(q,q+4,q+5),(q,q+5,q+1)]
        V=np.array(V,float);T=np.array(T);nn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);bad=(V[T].mean(1)*nn).sum(1)<0;T[bad]=T[bad][:,::-1]
        t=(V[:,1]/hy+1)/2;V[:,0]*=1-t*(1-taper[0]);V[:,2]*=1-t*(1-taper[1]);s.m[name]=(V+np.array(off),T,norms(V,T),np.array(ti),np.array(P))
    def bone(s,n,par,x=0,y=0,z=0,ax=0,ay=0,az=0):s.bones.append([n,par,round(x,1),round(y,1),round(z,1)]+([ax,ay,az] if ax or ay or az else []))
    def put(s,part,mesh,bone,mir=0):s.parts.append((part,mesh,bone,mir))
    def save(s,**o):
        W=s.W;pos=[None]*len(s.tiles);x=y=rh=0
        for i in sorted(range(len(s.tiles)),key=lambda i:-s.tiles[i].shape[0]):
            hh,ww=s.tiles[i].shape[:2];assert ww<=W,(s.n,ww)
            if x+ww>W:x=0;y+=rh;rh=0
            pos[i]=(x,y);x+=ww+1;rh=max(rh,hh+1)
        HH=y+rh;at=np.zeros((HH,W,3),np.uint8)
        for i,t in enumerate(s.tiles):X,Y=pos[i];at[Y:Y+t.shape[0],X:X+t.shape[1]]=t
        vb=bytearray();ib=[];base=0;rg={};pa=np.array(pos,float)
        for n,(V,T,N,ti,P) in s.m.items():
            U=(P+pa[ti]);i0=len(ib)
            for (a,b,c),(u,v),nn in zip(V,U,N):vb+=struct.pack('<hhhHHbbbx',*[int(round(q*8)) for q in(a,b,c)],int(np.clip(u/W,0,1)*65535),int(np.clip(v/HH,0,1)*65535),*[int(q*127) for q in nn])+b'\0\0'
            ib+=list((T+base).ravel());base+=len(V);rg[n]=(i0,len(ib)-i0)
        assert base<65536;f='p3_'+s.n;open(f'dist/a/{f}.bin','wb').write(struct.pack('<II',base,len(ib))+bytes(vb)+struct.pack(f'<{len(ib)}H',*ib));Image.fromarray(at[:,:,::-1]).save(f'dist/a/{f}.webp',quality=86,method=6)
        print(s.n,'verts',base,'tris',len(ib)//3,'tex',at.shape,os.path.getsize(f'dist/a/{f}.bin')//1024,os.path.getsize(f'dist/a/{f}.webp')//1024,'KB parts',len(s.parts))
        D=json.load(open('src/p3.json'));D[s.n]=dict(tex=f,H=s.H,bones=s.bones,parts=[[p,b,*rg[m],mir] for p,m,b,mir in s.parts],**o);json.dump(D,open('src/p3.json','w'),separators=(',',':'))
