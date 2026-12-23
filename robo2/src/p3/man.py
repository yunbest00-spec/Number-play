# Sculpted people: smooth bodies from distance fields, faces drawn with vector art, hair from separate locks, two bones per point.
import numpy as np,cv2,struct,json,os,math
import cairocffi as cairo,xatlas,fast_simplification
from skimage.measure import marching_cubes
from scipy.interpolate import PchipInterpolator as PC
from scipy.ndimage import map_coordinates
from PIL import Image
A_=lambda *a:np.array(a,np.float32)
hexc=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def ell(P,c,r):
    r=np.array(r,np.float32);q=(P-np.array(c,np.float32));a=np.linalg.norm(q/r,axis=-1);b=np.linalg.norm(q/(r*r),axis=-1);return a*(a-1)/np.maximum(b,1e-5)
def rot(P,c,ax,deg): # move the space so that a shape at c appears turned
    a=math.radians(-deg);q=P-np.array(c,np.float32);i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax];o=q.copy();o[...,i]=q[...,i]*math.cos(a)-q[...,j]*math.sin(a);o[...,j]=q[...,i]*math.sin(a)+q[...,j]*math.cos(a);return o+np.array(c,np.float32)
def box(P,c,h,r):q=np.abs(P-np.array(c,np.float32))-np.array(h,np.float32)+r;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def catm(pts,n):
    p=np.array(pts,np.float32);m=len(p);t=np.linspace(0,m-1,n)
    if m==2:return p[0]+(p[1]-p[0])*(t[:,None])
    return np.stack([PC(np.arange(m),p[:,k])(t) for k in range(p.shape[1])],1).astype(np.float32)
def tube(P,pts,rs,n=None,sq=None):
    p=np.array(pts,np.float32);r=np.array(rs,np.float32)
    if n:q=catm(np.c_[p,r],n);p,r=q[:,:3],q[:,3]
    if sq is not None:P=P*np.array(sq,np.float32);p=p*np.array(sq,np.float32)
    o=None
    for a,b,ra,rb in zip(p[:-1],p[1:],r[:-1],r[1:]):
        d=b-a;t=np.clip(((P-a)@d)/max(float(d@d),1e-6),0,1);v=np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t);o=v if o is None else np.minimum(o,v)
    return o
# a body turned around the upright axis: rows (y, half width, depth in front, depth behind, middle z)
def loft(P,rows,n=2.3,cap=3.,open0=0,open1=0):
    R=np.array(rows,np.float32);y=np.clip(P[...,1],R[0,0],R[-1,0]);f=lambda k:PC(R[:,0],R[:,k])(y).astype(np.float32);a=f(1);cz=f(4) if R.shape[1]>4 else 0.;z=P[...,2]-cz;b=np.where(z>0,f(2),f(3));m=np.minimum(a,b)
    q=(np.abs(P[...,0]/a)**n+np.abs(z/b)**n)**(1/n);d=(q-1)*m;e=np.maximum(R[0,0]-P[...,1],P[...,1]-R[-1,0]);return smax(d,e,cap)
shell=lambda d,t:np.maximum(d,-(d+t))
def grid(lo,hi,h):
    ax=[np.arange(a,b+h,h,dtype=np.float32) for a,b in zip(lo,hi)];return ax,np.stack(np.meshgrid(*ax,indexing='ij'),-1)
def evalc(f,P,ch=400000):
    s=P.shape[:-1];Q=P.reshape(-1,3);return np.concatenate([f(Q[i:i+ch]) for i in range(0,len(Q),ch)]).reshape(s)
def gradf(f,V,e=.35):
    G=np.stack([evalc(f,V+d)-evalc(f,V-d) for d in np.eye(3,dtype=np.float32)*e],1);return G/np.maximum(np.linalg.norm(G,axis=1,keepdims=True),1e-6)
def mesh(f,lo,hi,h,target):
    ax,G=grid(lo,hi,h);v=evalc(f,G);V,T,_,_=marching_cubes(v,0.,spacing=(h,h,h));V=(V+np.array([a[0] for a in ax])).astype(np.float32)
    for ag in(4,6,8):
        if len(T)>target*1.08:V,T=fast_simplification.simplify(V.astype(np.float32),T.astype(np.int32),target_count=target,agg=ag)
    V=V.astype(np.float32)
    for _ in range(2):V=V-np.clip(evalc(f,V),-h,h)[:,None]*gradf(f,V)*.8
    N=gradf(f,V);c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
    if (c*N[T].mean(1)).sum()<0:T=T[:,::-1]
    return V,T.astype(np.int32),N
def mnorm(V,T,weld=None):
    c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);N=np.zeros_like(V)
    for k in range(3):np.add.at(N,T[:,k],c)
    if weld is not None:
        for g in weld:N[g]=N[g].sum(0)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
class Man:
    # joints: name -> (parent, xyz). seg: name -> (end point, thickness) used for the weights
    def __init__(s,name,H,J,seg,hd,chin):
        s.n=name;s.H=H;s.J=J;s.seg=seg;s.hd=hd;s.chin=chin;s.parts=[];s.ix={k:i for i,k in enumerate(J)};s.sd=[]
    def add(s,name,V,T,N,w,paint=None,sc=1.,uv=None,ao=1.):s.parts.append(dict(n=name,V=V,T=T,N=N,w=w,paint=paint,sc=sc,uv=uv,ao=ao))
    def rigid(s,V,b):i=s.ix[b];return np.tile(np.array([i,i,0],np.uint8),(len(V),1))
    def auto(s,V,bones,p=5.):
        D=[]
        for b in bones:
            a=np.array(s.J[b][1],np.float32);e,r=s.seg[b];e=np.array(e,np.float32);d=e-a;t=np.clip(((V-a)@d)/max(float(d@d),1e-6),0,1);D.append(np.maximum(np.linalg.norm(V-a-t[:,None]*d,axis=1),.6)/r)
        D=np.stack(D,1);W=1/D**p;o=np.argsort(-W,1);i,j=o[:,0],o[:,1] if len(bones)>1 else o[:,0];r=np.arange(len(V));wa,wb=W[r,i],W[r,j];w=wb/(wa+wb) if len(bones)>1 else wa*0;q=np.array([s.ix[b] for b in bones],np.uint8);w=np.where(w<.04,0,w);return np.c_[q[i],q[j],np.round(w*255).astype(np.uint8)]
    # solid made of a distance function. w: bone name or list of bones
    def sdf(s,name,f,lo,hi,target,w,paint,h=1.5,sc=1.,ao=1.,solid=1):
        V,T,N=mesh(f,lo,hi,h,target);s.add(name,V,T,N,s.rigid(V,w) if isinstance(w,str) else s.auto(V,w),paint,sc,None,ao)
        if solid:s.sd.append(f)
        return V
    def save(s,face,hair,out='dist/a/',S=1024):
        FT=S//4;at=np.zeros((S,S,3),np.float32);at[:]=.5
        for i,t in enumerate(face):at[:FT,i*FT:(i+1)*FT]=t
        HW,HH=S//4,S//2;at[FT:FT+HH,:HW]=hair;x0,y0=HW,FT;R=S-HW # baked part: a square to the right of the hair
        B=[p for p in s.parts if p['uv'] is None];lim=1.0
        for q in range(14):
            X=xatlas.Atlas()
            for p in B:X.add_mesh((p['V']*p['sc']).astype(np.float32),p['T'].astype(np.uint32),p['N'].astype(np.float32))
            co=xatlas.ChartOptions();co.max_cost=3.;co.normal_seam_weight=1.;po=xatlas.PackOptions();po.padding=2;po.bilinear=True
            if q==0:po.resolution=R-2
            else:po.texels_per_unit=tpu
            X.generate(co,po)
            if q==0:tpu=X.texels_per_unit*1.04;continue
            if X.width<=R-2 and X.height<=R-2 and X.atlas_count<=1:break
            tpu*=.955
        print(s.n,'texels per unit %.2f'%tpu,'charts',X.chart_count,end=' ')
        # shadows in corners: how soon the way out of the surface is blocked
        ax,G=grid((-145,-6,-102),(145,s.H*1.12,102),2.4);U=None
        for f in s.sd:v=evalc(f,G);U=v if U is None else np.minimum(U,v)
        o=np.array([a[0] for a in ax]);sam=lambda P:map_coordinates(U,((P-o)/2.4).T,order=1,mode='nearest')
        Z=int(os.environ.get('SS','2'));O=S;S=S*Z;cov=np.zeros((S,S),bool);pos=np.zeros((S,S,3),np.float32);nor=np.zeros((S,S,3),np.float32);pid=np.zeros((S,S),np.int16)-1;vb=[];ib=[];base=0;x0*=Z;y0*=Z
        pack=lambda V,N,u,v,w:[struct.pack('<hhhHHbbbBBB',*[int(np.clip(round(float(q)*8),-32767,32767)) for q in p],int(np.clip(a,0,1)*65535),int(np.clip(b,0,1)*65535),*[int(np.clip(q,-1,1)*127) for q in n],*[int(q) for q in k]) for p,n,a,b,k in zip(V,N,u,v,w)]
        for k,p in enumerate(B):
            vm,T,uv=X.get_mesh(k);uv=(uv*np.array([X.width,X.height])+1)*Z+[x0,y0];V=p['V'][vm];N=p['N'][vm];w=p['w'][vm]
            for t in T:
                q=uv[t];a,b=np.floor(q.min(0)-.6).astype(int),np.ceil(q.max(0)+.6).astype(int);xs=np.arange(max(a[0],x0),min(b[0]+1,S));ys=np.arange(max(a[1],y0),min(b[1]+1,S))
                if not len(xs) or not len(ys):continue
                gx,gy=np.meshgrid(xs+.5,ys+.5);e0,e1=q[1]-q[0],q[2]-q[0];dt=e0[0]*e1[1]-e0[1]*e1[0]
                if abs(dt)<1e-9:continue
                px,py=gx-q[0,0],gy-q[0,1];l1=(px*e1[1]-py*e1[0])/dt;l2=(e0[0]*py-e0[1]*px)/dt;tol=.75/max(1.,math.sqrt(abs(dt)));m=(l1>=-tol)&(l2>=-tol)&(l1+l2<=1+tol)
                if not m.any():continue
                yy,xx=ys[np.where(m)[0]],xs[np.where(m)[1]];L=np.stack([1-l1[m]-l2[m],l1[m],l2[m]],1);ins=(L>=-1e-4).all(1);fr=ins|~cov[yy,xx];yy,xx,L,ins=yy[fr],xx[fr],L[fr],ins[fr];pos[yy,xx]=L@V[t];nor[yy,xx]=L@N[t];pid[yy,xx]=k;cov[yy,xx]|=ins
            vb+=pack(V,N,uv[:,0]/S,uv[:,1]/S,w);ib.append(T.astype(np.int64)+base);base+=len(V)
        big=np.zeros((S,S,3),np.float32)
        for k,p in enumerate(B):
            m=pid==k
            if not m.any():continue
            P=pos[m];n=nor[m];n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6);c=np.asarray(p['paint'](P,n),np.float32)
            if c.ndim==1:c=np.tile(c,(len(P),1))
            ao=np.ones(len(P),np.float32)
            for d,q in((4.,.35),(9.,.40),(18.,.30)):ao-=q*np.clip(1-sam(P+n*d)/d,0,1)
            ao=np.clip(ao,0,1);k2=(1-ao)[:,None]*p['ao'];big[m]=np.clip(c*(1-k2*np.array([.50,.56,.42])),0,1)
        hole=pid<0;im=(big*255).astype(np.uint8)
        for _ in range(3*Z+2):
            m=(~hole).astype(np.uint8);d=cv2.dilate(np.where(hole[...,None],0,im),np.ones((3,3)));g=hole&(cv2.dilate(m,np.ones((3,3)))>0);im[g]=d[g];hole=hole&~g
        im[hole]=(128,128,128);im=cv2.resize(im,(O,O),interpolation=cv2.INTER_AREA) if Z>1 else im;q=(at*255).astype(np.uint8);im[:FT]=q[:FT];im[FT:FT+HH,:HW]=q[FT:FT+HH,:HW];S=O
        for p in s.parts:
            if p['uv'] is None:continue
            kind,uv=p['uv'];uv=np.asarray(uv)
            if kind=='face':u=(1+np.clip(uv[:,0],0,1)*(FT-2))/S;v=(1+np.clip(uv[:,1],0,1)*(FT-3))/S
            else:u=(1+np.clip(uv[:,0],0,1)*(HW-2))/S;v=(FT+1+np.clip(uv[:,1],0,1)*(HH-2))/S
            vb+=pack(p['V'],p['N'],u,v,p['w']);ib.append(p['T'].astype(np.int64)+base);base+=len(p['V'])
        ib=np.concatenate(ib).ravel();assert base<65536;f='p3_'+s.n
        open(out+f+'.bin','wb').write(struct.pack('<II',base,len(ib))+b''.join(vb)+ib.astype('<u2').tobytes());Image.fromarray(im).save(out+f+'.webp',quality=88,method=6)
        import fcntl;lk=open('/tmp/p3.lock','w');fcntl.flock(lk,fcntl.LOCK_EX);D=json.load(open('src/p3.json'));bn=[]
        for k,(par,xyz) in s.J.items():q=np.array(xyz,float)-(np.array(s.J[par][1],float) if par else 0);bn.append([k,par or '',*[round(float(v),2) for v in q]])
        D[s.n]=dict(tex=f,H=s.H,kit=1,hum=1,fy=round((FT-.5)/S,5),chin=s.chin,hd=s.hd,box=[s.H*.62,s.H*1.22,s.H*.24],bones=bn,parts=[]);fh=open('src/p3.json','w');json.dump(D,fh,separators=(',',':'));fh.close();fcntl.flock(lk,fcntl.LOCK_UN)
        if os.environ.get('ST'):print({p['n']:(len(p['V']),len(p['T'])) for p in s.parts})
        print('verts',base,'tris',len(ib)//3,os.path.getsize(out+f+'.bin')//1024,'+',os.path.getsize(out+f+'.webp')//1024,'KB')
# ---------------------------------------------------------------- head
def headmesh(M,c):
    hd=M.hd;R=np.array(c['skull'],np.float32);f=lambda k,y:PC(R[:,0],R[:,k])(y).astype(np.float32)
    ys=np.r_[np.linspace(0,.12,7)[:-1],np.linspace(.12,.36,16)[:-1],np.linspace(.36,.56,6)[:-1],np.linspace(.56,.94,7)[:-1],.94,.98,1.];a=np.linspace(-1,1,45);th=np.sign(a)*(np.abs(a)**1.35)*np.pi;V=[]
    for y in ys:
        w,zf,zb,cz,n=[f(k,y) for k in range(1,6)];sx,cx=np.sin(th),np.cos(th);x=w*np.sign(sx)*np.abs(sx)**(2/n);z=cz+np.where(cx>0,zf-cz,cz-zb)*np.sign(cx)*np.abs(cx)**(2/n)
        fr=np.clip(cx,0,1)**2;nz=PC([0,.20,.245,.275,.31,.36,.44,.52,1],np.array([0,0,.62,1,.72,.36,.16,0,0])*c.get('nose',.05))(y);z=z+fr*nz*np.exp(-(x/(.030+.012*(y<.29)))**2)
        z=z-fr*.022*np.exp(-((np.abs(x)-.17)/.10)**2-((y-.40)/.085)**2)+fr*.010*np.exp(-(x/.09)**2-((y-.155)/.05)**2);V.append(np.stack([x,np.full_like(x,y),z],1))
    V=np.concatenate(V).astype(np.float32);C=len(th);T=[]
    for j in range(len(ys)-1):
        for i in range(C-1):o=j*C+i;T+=[(o,o+1,o+C+1),(o,o+C+1,o+C)]
    T=np.array(T);weld=[[j*C,j*C+C-1] for j in range(len(ys))]+[list(range(C)),list(range((len(ys)-1)*C,len(ys)*C))];N=mnorm(V,T,weld);c0=np.array([0,.50,-.02],np.float32);q=(V-c0)/np.array([.41,.52,.44],np.float32);q/=np.linalg.norm(q,axis=1,keepdims=True)
    k=(.62*sm(.02,.16,V[:,1])*sm(-.05,.15,V[:,2]))[:,None];N=N*(1-k)+q*k;N/=np.linalg.norm(N,axis=1,keepdims=True)
    uv=np.c_[(V[:,0]+.5),1-(V[:,1]+.08)/1.0];W=V*hd+[0,M.chin,c.get('hz',0)];M.add('head',W.astype(np.float32),T,N,M.rigid(V,'head'),uv=('face',uv))
    # ears
    for sd in(-1,1) if c.get('ears',1) else():
        u,v=np.meshgrid(np.linspace(0,2*np.pi,13),np.linspace(0,np.pi,9));e=np.stack([np.sin(v)*np.cos(u)*.030,np.cos(v)*.088,np.sin(v)*np.sin(u)*.056],-1).reshape(-1,3);nn=e/np.array([.030,.088,.056])**2;nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6);t=[]
        for j in range(8):
            for i in range(12):o=j*13+i;t+=[(o,o+1,o+14),(o,o+14,o+13)]
        t=np.array(t);ang=math.radians(-14);e=np.stack([e[:,0],e[:,1]*math.cos(ang)-e[:,2]*math.sin(ang),e[:,1]*math.sin(ang)+e[:,2]*math.cos(ang)],1);e+=[sd*(float(f(1,.36))+.010),.37,-.045]
        cr=np.cross(e[t[:,1]]-e[t[:,0]],e[t[:,2]]-e[t[:,0]]);t=t[:,::-1] if (cr*nn[t].mean(1)).sum()<0 else t
        M.add(f'ear{sd}',(e*hd+[0,M.chin,c.get('hz',0)]).astype(np.float32),t,nn.astype(np.float32),M.rigid(e,'head'),uv=('face',np.tile([[.09,.05]],(len(e),1))))
    M.sd.append(lambda P,h=hd,y=M.chin,z=c.get('hz',0):np.minimum(ell(P,(0,y+h*.56,z-h*.03),(h*.41,h*.45,h*.44)),ell(P,(0,y+h*.24,z+h*.09),(h*.31,h*.24,h*.27))))
def neckmesh(M,y0,y1,r0,r1,z0=-3,z1=-1,b='neck'):
    V=[];T=[];a=np.linspace(0,2*np.pi,15);R=5
    for j in range(R):q=j/(R-1);r=r0+(r1-r0)*q;V.append(np.stack([np.sin(a)*r,np.full_like(a,y0+(y1-y0)*q),np.cos(a)*r*.95+z0+(z1-z0)*q],1))
    for j in range(R-1):
        for i in range(14):o=j*15+i;T+=[(o,o+1,o+16),(o,o+16,o+15)]
    V=np.concatenate(V).astype(np.float32);T=np.array(T);N=mnorm(V,T,[[j*15,j*15+14] for j in range(R)]);uv=np.c_[np.full(len(V),.09),np.where(V[:,1]>y0+(y1-y0)*.35,.13,.05)];M.add('neck',V,T,N,M.auto(V,['chest','neck','head']),uv=('face',uv))
    M.sd.append(lambda P:tube(P,[(0,y0,z0),(0,y1,z1)],[r0,r1]))
# ---------------------------------------------------------------- hair
class Hair:
    def __init__(s,M,c,seed=1):
        s.M=M;s.C=np.array([0,.55,-.035],np.float32);s.R=np.array(c.get('hr',(.425,.475,.475)),np.float32);s.z=c.get('hz',0);s.V=[];s.T=[];s.N=[];s.UV=[];s.W=[];s.b=0;s.r=np.random.RandomState(seed);s.L=[]
    def pt(s,az,el,off):
        a,e=math.radians(az),math.radians(el);d=np.array([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)],np.float32);return s.C+d*(s.R+off)
    def put(s,V,T,N,UV,w):s.V.append(V);s.T.append(np.array(T)+s.b);s.N.append(N);s.UV.append(UV);s.W.append(w);s.b+=len(V)
    # one lock: control points as (azimuth, elevation, distance from the head) or ('p',x,y,z), width, thickness
    def lock(s,pts,w,th=.05,n=10,root=.55,tip=.0,peak=.40,wt=None,tw=0,dk=0):
        P=catm([s.pt(*p) if p[0]!='p' else np.array(p[1:],np.float32) for p in pts],n);t=np.linspace(0,1,n);wd=w*np.where(t<peak,root+(1-root)*np.sin(t/peak*np.pi/2),tip+(1-tip)*np.cos((t-peak)/(1-peak)*np.pi/2).clip(0)**.80);tk=th*np.where(t<peak,.75+.25*t/peak,np.cos((t-peak)/(1-peak)*np.pi/2).clip(0)**.65)
        D=np.gradient(P,axis=0);D/=np.maximum(np.linalg.norm(D,axis=1,keepdims=True),1e-6);O=(P-s.C)/(s.R*s.R);O/=np.linalg.norm(O,axis=1,keepdims=True);O=O-(O*D).sum(1,keepdims=True)*D;O/=np.maximum(np.linalg.norm(O,axis=1,keepdims=True),1e-6);S=np.cross(D,O)
        if tw:a=np.radians(tw)*t;S,O=S*np.cos(a)[:,None]+O*np.sin(a)[:,None],O*np.cos(a)[:,None]-S*np.sin(a)[:,None]
        prof=[(-1,0),(-.62,.66),(0,1.),(.62,.66),(1,0),(0,-.42)];K=len(prof);V=[];NN=[];UV=[];u0=s.r.rand()*.36+.5*dk
        for i in range(n):
            for k in range(K+1):
                a,b=prof[k%K];p=P[i]+S[i]*a*wd[i]*.5+O[i]*b*tk[i];V.append(p);nr=S[i]*a*.62+O[i]*(b*.6+.35 if b>=0 else -.8);q=(p-s.C)/(s.R*s.R)*.2;nr=nr/max(np.linalg.norm(nr),1e-6)
                sp=q/max(np.linalg.norm(q),1e-6);nr=nr*.74+(sp*.46 if b>=0 else 0);NN.append(nr/max(np.linalg.norm(nr),1e-6));UV.append((u0+.13*(a*.5+.5),1-np.clip((p[1]+.75)/1.90,0,1)))
        T=[]
        for i in range(n-1):
            for k in range(K):o=i*(K+1)+k;T+=[(o,o+K+1,o+K+2),(o,o+K+2,o+1)]
        V=np.array(V,np.float32);T=np.array(T);N=np.array(NN,np.float32);c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
        if (c*N[T].mean(1)).sum()<0:T=T[:,::-1]
        s.put(V,T,N,np.array(UV,np.float32),wt(t,P).repeat(K+1,0) if wt else None);s.L.append((P,wd));return P
    # the smooth layer below the locks. low(azimuth) = how far down it reaches
    def cap(s,low,off=.012):
        A,B=37,13;V=[];T=[]
        for j in range(B):
            for i in range(A):az=-180+360*i/(A-1);V.append(s.pt(az,90-(90-low(az))*j/(B-1),off-(.03 if j==B-1 else 0)))
        for j in range(B-1):
            for i in range(A-1):o=j*A+i;T+=[(o,o+A,o+A+1),(o,o+A+1,o+1)]
        V=np.array(V,np.float32);T=np.array(T);N=(V-s.C)/(s.R*s.R);N/=np.linalg.norm(N,axis=1,keepdims=True);c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
        if (c*N[T].mean(1)).sum()<0:T=T[:,::-1]
        s.put(V,T,N,np.c_[np.tile(np.abs(np.linspace(-1,1,A)),B)*.47+.52,1-np.clip((V[:,1]+.75)/1.90,0,1)],None)
    def done(s):
        M=s.M;V=np.concatenate(s.V)*M.hd+[0,M.chin,s.z];h=M.ix['head'];W=np.concatenate([w if w is not None else np.tile(np.array([h,h,0],np.uint8),(len(v),1)) for w,v in zip(s.W,s.V)]).astype(np.uint8);M.add('hair',V.astype(np.float32),np.concatenate(s.T),np.concatenate(s.N),W,uv=('hair',np.concatenate(s.UV)))
    # what the fringe hides of the face, seen from the front: used for its shadow
    def mask(s,Z,yr,dy=.045,dx=.018):
        m=np.zeros((Z,Z),np.uint8);px=lambda p:[(p[0]+.5+dx)*Z,(1-(p[1]-dy+.08))*Z]
        for P,w in s.L:
            f=P[:,2]>.08
            if f.sum()<3:continue
            D=np.gradient(P[:,:2],axis=0);D/=np.maximum(np.linalg.norm(D,axis=1,keepdims=True),1e-6);S=np.stack([-D[:,1],D[:,0]],1);L=np.c_[P[:,:2]+S*w[:,None]*.5,P[:,2]][f];R=np.c_[P[:,:2]-S*w[:,None]*.5,P[:,2]][f];cv2.fillPoly(m,[np.array([px(q) for q in L]+[px(q) for q in R[::-1]],np.int32)],255,cv2.LINE_AA)
        return m.astype(np.float32)/255
def hairtile(col,W,H,dark=.62,hi=.40,seed=3,ring=.86,ring2=None):
    c=hexc(col);r=np.random.RandomState(seed);u=np.linspace(0,1,W,dtype=np.float32);y=(1-np.linspace(0,1,H,dtype=np.float32))*1.90-.75
    n1=cv2.GaussianBlur(r.rand(1,W).astype(np.float32),(0,0),2.2)[0];n1=(n1-n1.min())/(n1.max()-n1.min());n2=cv2.GaussianBlur(r.rand(1,W).astype(np.float32),(0,0),5)[0];n2=(n2-n2.min())/(n2.max()-n2.min())
    Y=y[:,None];k=1.03-.20*sm(.95,1.12,Y)-.16*sm(.35,-.2,Y)-.06*sm(-.2,-.7,Y);t=np.ones((H,W,3),np.float32)*c*np.repeat(k,W,1)[...,None];st=np.clip((n1-.62)*3.2,0,1)[None,:,None]*.20;t=t*(1-st)+t*t*dark*st;lt=np.clip((n2-.6)*2.6,0,1)[None,:,None]*.12;t=t+lt*(1-t)*np.clip(c*1.5+.1,0,1)
    zz=ring+.035*(n2-.5)+.012*np.sin(u*2*np.pi*13)+.010*np.sin(u*2*np.pi*31+1);w=.030+.020*n1;b=np.clip(1-np.abs(Y-zz[None])/w[None],0,1);b=sm(0,.45,b)*hi;hc=np.clip(c*1.25+.30,0,1);t=t*(1-b[...,None])+hc*b[...,None]
    if ring2 is not None:b=np.clip(1-np.abs(Y-ring2-.03*(n2-.5))/w[None]/.8,0,1);b=sm(0,.5,b)*hi*.6;t=t*(1-b[...,None])+hc*b[...,None]
    t[:,W//2:]=t[:,W//2:]*np.array([.86,.83,.89],np.float32)
    return np.clip(t,0,1)
# ---------------------------------------------------------------- face art, in head units: x 0 = middle, y 0 = chin
class Art:
    def __init__(s,Z=1024):
        s.Z=Z;s.f=cairo.ImageSurface(cairo.FORMAT_ARGB32,Z,Z);s.c=cairo.Context(s.f);s.c.scale(Z,-Z);s.c.translate(.5,-.92);s.c.set_line_cap(1);s.c.set_line_join(1)
    def poly(s,p,close=1):
        c=s.c;p=[tuple(map(float,q)) for q in p];n=len(p);c.new_path();c.move_to(*p[0])
        for i in range(n if close else n-1):
            a=p[i-1] if close or i>0 else p[0];b=p[i];d=p[(i+1)%n];e=p[(i+2)%n] if close or i+2<n else p[-1];c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])
    def fill(s,col,a=1):s.c.set_source_rgba(*[float(v) for v in col],a);s.c.fill()
    def line(s,p,w,col,a=1):s.poly(p,0);s.c.set_line_width(w);s.c.set_source_rgba(*[float(v) for v in col],a);s.c.stroke()
    # a brush stroke: width along the way
    def brush(s,p,ws,col,a=1,n=26):
        P=catm([(*q,0) for q in p],n)[:,:2];w=PC(np.linspace(0,1,len(ws)),ws)(np.linspace(0,1,n));D=np.gradient(P,axis=0);D/=np.maximum(np.linalg.norm(D,axis=1,keepdims=True),1e-9);S=np.stack([-D[:,1],D[:,0]],1)*w[:,None]*.5;q=np.r_[P+S,(P-S)[::-1]];c=s.c;c.new_path();c.move_to(*map(float,q[0]));[c.line_to(*map(float,v)) for v in q[1:]];c.close_path();s.fill(col,a)
    def oval(s,x,y,rx,ry,col=None,a=1,rot=0):
        c=s.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*math.pi);c.restore()
        if col is not None:s.fill(col,a)
    def soft(s,x,y,rx,ry,col,a):
        c=s.c;c.save();c.translate(x,y);c.scale(rx,ry);g=cairo.RadialGradient(0,0,0,0,0,1);g.add_color_stop_rgba(0,*map(float,col),a);g.add_color_stop_rgba(.5,*map(float,col),a*.62);g.add_color_stop_rgba(1,*map(float,col),0);c.set_source(g);c.new_path();c.arc(0,0,1,0,2*math.pi);c.fill();c.restore()
    def img(s):b=np.frombuffer(s.f.get_data(),np.uint8).reshape(s.Z,s.Z,4).astype(np.float32)/255;return b[...,2::-1].copy()
def face(c,ex,hm=None,Z=1024,out=256):
    if c.get('art'):A=Art(Z);c['art'](A,ex);return np.clip(cv2.resize(A.img(),(out,out),interpolation=cv2.INTER_AREA),0,1)
    A=Art(Z);C=A.c;sk=hexc(c['skin']);sh=sk*np.array([.90,.74,.72]);ln=hexc(c.get('line','#5a2c28'));lash=hexc(c.get('lash','#1d141c'));fe=c.get('fem',0);mir=[-1,1]
    C.save();C.identity_matrix();C.set_source_rgb(*map(float,sk));C.paint();C.restore()
    # plain patches for the ears and the neck, in the corner that the hair hides
    A.c.rectangle(-.5,.86,.16,.06);A.fill(sk*.97);A.c.rectangle(-.5,.765,.16,.075);A.fill(sh*.96)
    for q in mir:A.soft(q*.44,.40,.12,.5,sh,.42)
    A.soft(0,-.02,.30,.10,sh,.5)
    if hm is not None:pass
    ey=c.get('ey',.405);exx=c.get('ex',.172);ew=c.get('ew',.090);eh=c.get('eh',.098);br=c.get('brow',.030);bl=c.get('blush',.20)
    for q in mir:A.soft(q*.245,ey-.135,.095,.050,(1,.45,.40),bl)
    # nose
    ny=c.get('ny',.262);A.brush([(.004,ny+.016),(.016,ny-.004),(.002,ny-.012)],[.001,.007,.002],ln,.75);A.soft(-.004,ny+.022,.014,.014,(1,1,1),.55)
    for q in mir:
        C.save();C.translate(q*exx,ey);C.scale(q,1) # outer corner is on the positive side
        w,h=ew,eh;closed=ex==1;sad=ex==3;top=h*(.96 if not sad else .86)
        up=[(-w*1.00,h*.02),(-w*.72,top*.66),(-w*.12,top),(w*.50,top*.84),(w*.93,top*.34),(w*1.04,-h*.10)]
        if ex==2:up=[(-w*1.0,-h*.02),(-w*.74,top*.54),(-w*.12,top*.90),(w*.50,top*.84),(w*.93,top*.40),(w*1.04,-h*.08)]
        lo=[(w*.86,-h*.62),(w*.35,-h*.93),(-w*.22,-h*.95),(-w*.76,-h*.62)]
        if closed:
            cv=[(-w*1.02,-h*.34),(-w*.55,-h*.66),(0,-h*.76),(w*.55,-h*.66),(w*1.10,-h*.22)];A.soft(0,-h*.1,w*1.1,h*.8,sh,.30);A.brush(cv,[.004,.014,.019,.018,.006],lash)
            for t in((.62,-.62,1.0,-1.0),(.92,-.42,1.32,-.62))if fe else((.80,-.52,1.12,-.76),):A.brush([(w*t[0],h*t[1]),(w*t[2],h*t[3])],[.010,.002],lash)
            A.brush([(-w*.7,h*.12),(0,h*.02),(w*.8,h*.16)],[.001,.005,.001],ln,.55)
        else:
            A.poly(up+lo);A.fill((.985,.985,1.));C.save();A.poly(up+lo);C.clip()
            ir=hexc(c['iris']);ix,iy,rx,ry=c.get('ix',-.006),-h*.02,w*.70,h*(.90 if not ex==2 else .82);A.oval(ix,iy,rx*1.07,ry*1.05,ir*.30)
            g=cairo.LinearGradient(0,iy+ry,0,iy-ry);d0,d1,d2=ir*.34,ir*.95,np.clip(ir*1.25+.22,0,1);[g.add_color_stop_rgba(p,*map(float,v),1) for p,v in((0,d0),(.42,ir*.70),(.70,d1),(1,d2))];A.oval(ix,iy,rx*.95,ry*.94);C.set_source(g);C.fill()
            A.oval(ix,iy+h*.02,rx*.42,ry*.46,ir*.10);A.soft(ix,iy-ry*.62,rx*.72,ry*.42,np.clip(ir*1.4+.38,0,1),.75)
            for k in range(9):
                a=math.pi*(1.15+.70*k/8);A.line([(ix+math.cos(a)*rx*.52,iy+math.sin(a)*ry*.54),(ix+math.cos(a)*rx*.84,iy+math.sin(a)*ry*.84)],.0035,np.clip(ir*1.5+.3,0,1),.55)
            A.poly([(-w*1.2,h*1.3),(w*1.3,h*1.3),(w*1.2,h*.10),(w*.5,h*.50),(-w*.1,h*.60),(-w*.75,h*.34),(-w*1.2,-h*.10)]);A.fill((.16,.12,.30),.34);C.restore()
            # lights sit on the same side of both eyes
            hx=-q;A.oval(ix+hx*rx*.36,iy+ry*.44,w*.215,h*.225,(1,1,1));A.oval(ix-hx*rx*.42,iy-ry*.44,w*.105,h*.105,(1,1,1),.92)
            lw=c.get('lw',.021);A.brush([(-w*1.06,-h*.06),*up[1:-1],(w*1.10,-h*.14)],[.004,lw*.72,lw,lw*1.12,lw*1.15,.005],lash);A.brush([up[3],up[4],(w*(1.24 if fe else 1.12),-h*(.02 if fe else .10))],[lw*.7,lw*.95,.002],lash)
            if fe:A.brush([(w*.70,top*.66),(w*1.02,top*.72),(w*1.30,top*.86)],[lw*.7,lw*.45,.001],lash);A.brush([(w*.86,top*.40),(w*1.16,top*.36),(w*1.40,top*.40)],[lw*.7,lw*.4,.001],lash)
            A.brush([(w*.98,-h*.40),(w*.62,-h*.80),(w*.10,-h*.99),(-w*.30,-h*.97)],[.003,.0075,.005,.001],lash,.85);A.brush([(-w*.66,top*.98),(-w*.05,top*1.22),(w*.62,top*1.06),(w*1.0,top*.62)],[.001,.0055,.006,.001],ln,.62)
        # eyebrow
        b0,b1,b2=((h*1.62,h*1.92,h*1.52),(h*1.55,h*1.82,h*1.50),(h*1.34,h*1.80,h*1.86),(h*1.98,h*1.92,h*1.42))[ex];bc=hexc(c['browc']);y=c.get('by',0);A.brush([(-w*.92,b0+y),(w*.10,b1+y),(w*1.12,b2+y)],[br*.72,br,br*.16],bc);C.restore()
    my=c.get('my',.150);mw=c.get('mw',.060);lip=hexc(c.get('lip','#a8433c'))
    if ex==0:A.brush([(-mw,my+.012),(-mw*.45,my-.006),(0,my-.010),(mw*.45,my-.006),(mw,my+.012)],[.002,.0095,.0105,.0095,.002],lip);A.brush([(-mw*.32,my-.034),(mw*.32,my-.034)],[.001,.006,.001],sh,.8)
    elif ex==1:A.brush([(-mw*.55,my),(0,my-.004),(mw*.55,my)],[.002,.009,.002],lip)
    elif ex==2:
        mw=mw*c.get('mo',1.22);q=[(-mw*.95,my+.018),(0,my+.012),(mw*.95,my+.018),(mw*.62,my-.036),(0,my-.056),(-mw*.62,my-.036)];A.poly(q);A.fill((.45,.10,.12));C.save();A.poly(q);C.clip();C.rectangle(-.1,my-.002,.2,.05);A.fill((1,1,1));A.oval(0,my-.062,mw*.55,.030,(.95,.46,.44));C.restore();A.poly(q);C.set_line_width(.0075);C.set_source_rgba(*map(float,lip*.72),1);C.stroke()
    else:A.brush([(-mw*.62,my-.014),(-mw*.2,my+.004),(mw*.22,my+.002),(mw*.62,my-.014)],[.002,.0095,.0095,.002],lip);A.brush([(-mw*.25,my-.032),(mw*.25,my-.032)],[.001,.006,.001],sh,.8)
    if c.get('extra'):c['extra'](A,ex)
    t=A.img()
    if hm is not None:
        m=cv2.GaussianBlur(hm,(0,0),Z*.0022)[...,None];keep=(t.max(-1,keepdims=True)>.99)*0;t=t*(1-m)+t*np.array([.88,.72,.74],np.float32)*m
    return np.clip(cv2.resize(t,(out,out),interpolation=cv2.INTER_AREA),0,1)
