import sys,os,json,base64,struct;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mh import *
import cv2
from scipy.spatial import cKDTree
rng=np.random.default_rng(7)
BONES=['hips','spine','chest','neck','head','jaw','armL','foreL','handL','armR','foreR','handR','thighL','shinL','footL','thighR','shinR','footR','clavL','clavR']
PAR=[-1,0,1,2,3,4,18,6,7,19,9,10,0,12,13,0,15,16,2,2]
HEADJ=['spine05____head','spine04____head','spine02____head','neck01____head','head____head','jaw____head',
 'upperarm01.L____head','lowerarm01.L____head','wrist.L____head','upperarm01.R____head','lowerarm01.R____head','wrist.R____head',
 'upperleg01.L____head','lowerleg01.L____head','foot.L____head','upperleg01.R____head','lowerleg01.R____head','foot.R____head','clavicle.L____head','clavicle.R____head']
def cl(n):
    s='L' if n.endswith('.L') else 'R'
    while n:
        if n=='root' or n.startswith('pelvis'): return 0
        if n in('spine05','spine04'): return 1
        if n.startswith(('spine','breast')): return 2
        if n.startswith('neck'): return 3
        if n=='jaw': return 5
        if n=='head': return 4
        for a,b in(('upperarm','arm'),('lowerarm','fore'),('wrist','hand'),('upperleg','thigh'),('lowerleg','shin'),('foot','foot'),('clavicle','clav'),('shoulder','clav')):
            if n.startswith(a): return BONES.index(b+s)
        n=BN[n]['parent']
    return 0
CL={n:cl(n) for n in BN}
def rot(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def axr(ax,t):
    ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
RELAX,THUMB,SPREAD,THUMB_IN=False,1.,.10,0.
def repose(v,curl=.45):
    """arms down, fingers relaxed"""
    J=joints(v);M={}
    def g(n,R=None,at=None):
        p=BN[n]['parent'];P=M[p] if p else np.eye(4)
        L=np.eye(4)
        if R is not None: o=J[BN[n]['head']];L[:3,:3]=R;L[:3,3]=o-R@o
        M[n]=P@L
    order=[]
    def walk(n):
        order.append(n)
        for k in BN:
            if BN[k]['parent']==n: walk(k)
    walk('root')
    tr=lambda M,p:M[:3,:3]@p+M[:3,3]
    for n in order:
        s=n[-1];sg=1 if s=='L' else -1;R=None
        if n.startswith('upperarm01'):
            d=J[f'lowerarm01.{s}____head']-J[f'upperarm01.{s}____head'];R=rot(d,np.array([sg*.13,-1,-.03]))
        elif n.startswith('lowerarm01'):
            P=M[BN[n]['parent']][:3,:3];d=P@(J[f'wrist.{s}____head']-J[f'lowerarm01.{s}____head']);R=P.T@rot(d,np.array([sg*.06,-1,.16]))@P
        elif n.startswith('finger'):
            k=n[6];w=J[f'wrist.{s}____head']
            pn=np.cross(J[f'metacarpal1.{s}____tail']-w,J[f'metacarpal4.{s}____tail']-w)*sg
            d=J[n+'____tail']-J[n+'____head'];ax=np.cross(d,pn)
            c=curl if np.isscalar(curl) else curl[1 if k=='1' else 0][int(n[8])-1]   # curl may be ((knuckle, middle, tip) of the fingers, the same of the thumb)
            R=axr(ax,-c*(.5 if k=='1' and np.isscalar(curl) else 1)*(1+.12*(int(k)-2) if np.isscalar(curl) or k=='1' else 1+SPREAD*(int(k)-2)))
            if RELAX and n[8]=='1':   # fingers lie side by side, the thumb rests along the palm
                m=J[f'finger3-1.{s}____tail']-J[f'finger3-1.{s}____head'];m/=np.linalg.norm(m);e=d/np.linalg.norm(d);u=pn/np.linalg.norm(pn);c=np.cross(e,m);an=np.arcsin(np.clip(c@u,-1,1));R=axr(u,an*(.72 if k=='1' else .75))@R
                if k=='1': R=axr(np.cross(m,u),.30*THUMB)@R
                if k=='1' and THUMB_IN: R=axr(m,sg*THUMB_IN)@R
        g(n,R)
    X=np.zeros_like(v);S=np.zeros(len(v))
    for b,l in WT.items():
        if not l: continue
        i=np.array([x[0] for x in l]);w=np.array([x[1] for x in l]);X[i]+=w[:,None]*(v[i]@M[b][:3,:3].T+M[b][:3,3]);S[i]+=w
    o=v.copy();ok=S>.01;o[ok]=X[ok]/S[ok,None]
    H=np.array([tr(M[k[:-8]] if 0 else M[k.split('____')[0]],J[k]) for k in HEADJ])
    return o,H
W=np.zeros((len(V),20))
for b,l in WT.items():
    for i,w in l: W[int(i),CL[b]]+=w
S=W.sum(1);W[S>0]/=S[S>0,None]
unw=np.where(S==0)[0]
if len(unw): t=cKDTree(V[S>0]);W[unw]=W[np.where(S>0)[0][t.query(V[unw])[1]]]

class Mesh:
    def __init__(s): s.p=[];s.uv=[];s.w=[];s.c=[];s.t=[];s.n=0;s.nr=[]
    def add(s,p,uv,w,c,t,nr=None):
        p=np.asarray(p,float);n=len(p)
        c=np.broadcast_to(np.asarray(c,float),(n,3)).copy()
        w=np.asarray(w,float)
        if w.ndim==1: w=np.broadcast_to(w,(n,20))
        t=np.asarray(t,int)
        if nr is None: nr=normals(p,t)
        s.p.append(p);s.uv.append(np.asarray(uv,float));s.w.append(w);s.c.append(c);s.t.append(t+s.n);s.nr.append(nr);s.n+=n
def add2(m,p,uv,w,c,t):
    t=np.asarray(t);p=np.asarray(p,float);nr=normals(p,t);m.add(p,uv,w,c,t,nr);m.add(p,uv,w,np.asarray(c)*.55,t[:,::-1],-nr)
class Surf:
    def __init__(s,p,cx,cz): s.p=p;s.cx=cx;s.cz=cz;s.a=np.arctan2(p[:,0]-cx,p[:,2]-cz);s.r=np.hypot(p[:,0]-cx,p[:,2]-cz)
    def __call__(s,y,a,dy=.22,da=.2):
        d=np.abs((s.a-a+np.pi)%(2*np.pi)-np.pi);m=(d<da)&(np.abs(s.p[:,1]-y)<dy);return s.r[m].max() if m.any() else 1.
    def at(s,y,a,o=.05): r=s(y,a)+o;return [s.cx+r*np.sin(a),y,s.cz+r*np.cos(a)]
def cone(m,sf,ya,yb,grow,col,legw,n1=8,n2=48,fold=0,nf=9,gap=0,rag=0,out=.05,uvf=None,wr=.03):
    P=[];Wt=[];an=np.linspace(gap,2*np.pi-gap,n2);R=np.array([sf(ya,a) for a in an]);
    for _ in range(3): R=(np.roll(R,1)+R+np.roll(R,-1))/3 if not gap else np.convolve(np.pad(R,1,'edge'),[1/3]*3,'valid')
    for i in range(n1):
        s=i/(n1-1)
        for j,a in enumerate(an):
            r=R[j]+out+grow*s+fold*s*np.sin(a*nf);y=ya+(yb-ya)*s-rag*np.sin(j*2.3)*s**5
            P.append([sf.cx+r*np.sin(a),y,sf.cz+r*np.cos(a)]);b=s*legw;k=np.clip(.5+np.sin(a)*1.2,0,1);Wt.append(bone('hips')*(1-b)+b*(k*bone('thighL')+(1-k)*bone('thighR')))
    P=np.array(P);q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);t=quads(q)
    P=P+normals(P,t)*(wr*noise3(P,6,3))[:,None]
    if not gap: P[np.arange(n1)*n2+n2-1]=P[np.arange(n1)*n2]
    add2(m,P,uvf(P) if uvf else np.tile(WHITE,(len(P),1)),np.array(Wt),col(P) if callable(col) else np.array(col),t)
def normals(p,t):
    n=np.zeros_like(p);a=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]])
    for k in range(3): np.add.at(n,t[:,k],a)
    # weld
    key=np.round(p,4);_,iv=np.unique(key,axis=0,return_inverse=True);iv=iv.ravel();m=np.zeros((iv.max()+1,3));np.add.at(m,iv,n);n=m[iv]
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def bone(k): w=np.zeros(20);w[BONES.index(k)]=1;return w
def quads(q): q=np.asarray(q);return np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])
def subdiv(p,q,attrs):
    e={};P=[*p];A=[[*a] for a in attrs];Q=[]
    def mid(ix):
        k=tuple(sorted(ix))
        if k not in e:
            e[k]=len(P);P.append(np.mean([p[i] for i in ix],0))
            for a,b in zip(A,attrs): a.append(np.mean([b[i] for i in ix],0))
        return e[k]
    for f in q:
        c=mid(tuple(f));m=[mid((f[i],f[(i+1)%4])) for i in range(4)]
        for i in range(4): Q.append([f[i],m[i],c,m[i-1]])
    return np.array(P),np.array(Q),[np.array(a) for a in A]
def smooth(p,q,it,fix=None,l=.5):
    n=len(p);a=np.concatenate([q[:,[i,(i+1)%4]] for i in range(4)]);a=np.concatenate([a,a[:,::-1]])
    d=np.bincount(a[:,0],minlength=n)[:,None].clip(1)
    for _ in range(it):
        s=np.zeros_like(p);np.add.at(s,a[:,0],p[a[:,1]]);r=p+(s/d-p)*l
        if fix is not None: r[fix]=p[fix]
        p=r
    return p
def noise3(p,f,seed=0):
    r=np.random.default_rng(seed);o=np.zeros(len(p))
    for k in range(7):
        d=r.normal(size=3);d/=np.linalg.norm(d);o+=np.sin((p@d)*f*(1+.25*k)+r.uniform(0,6.3))
    return o/7
def border(q):
    from collections import Counter
    c=Counter()
    for f in q:
        for i in range(4): c[tuple(sorted((f[i],f[(i+1)%4])))]+=1
    return np.unique([i for e,n in c.items() if n==1 for i in e])
def garment(v,sel,off,wr=.0,sm=3,seed=0,groups=('helper-tights',),sub=1,shape=None):
    fs=[[i for i,_ in f] for g in groups for f in F[g] if len(f)==4]
    fs=[f for f in fs if all(sel[i] for i in f)]
    ids=np.unique(fs);mp={i:k for k,i in enumerate(ids)};q=np.array([[mp[i] for i in f] for f in fs])
    p=v[ids];w=W[ids]
    n=normals(p,quads(q));o=off(p) if callable(off) else off
    p=p+n*(o if np.isscalar(o) else o[:,None])
    b=border(q);p=smooth(p,q,sm,b)
    if shape: p=shape(p,w)
    for _ in range(sub): p,q,(w,)=subdiv(p,q,[w]);p=smooth(p,q,1,border(q))
    if wr:
        n=normals(p,quads(q));s=p*np.array([.8,2.1,.8]);p=p+n*(wr*(noise3(s,14,seed)*.6+noise3(s,31,seed+1)*.4))[:,None]
    return p,q,w
# atlas: 1024x1024, head island in left half, garment print right-top, eye right-bottom
def huv(uv): x=(uv[:,0]*1400-895)/500*.5;y=((1-uv[:,1])*1400-250)/945;return np.stack([x,y],1)
WHITE=(.98,.98)
def rnd(im,p,c,**k): cv2.fillPoly(im,[np.int32(np.array(p)*16)],c,cv2.LINE_AA,4)
def face_tex(skin,hair,lip,brow=1.,blush=.12,dark=0.,hl=1085,seed=1,style=None,arch=6.5):
    H,Wd=1890,1000  # 2 px per uv unit
    r=np.random.default_rng(seed);im=np.ones((H,Wd,3))*np.array(skin)
    X,Y=np.meshgrid(np.arange(Wd)/2+895,np.arange(H)/2+250)
    dy=np.abs(Y-723);s=np.array(skin)
    def g(cx,cy,sx,sy): return np.exp(-((X-cx)/sx)**2-((dy-cy)/sy)**2)
    def mix(m,c):
        nonlocal im; m=np.clip(m,0,1)[...,None];im=im*(1-m)+np.array(c)*m
    n=cv2.resize(r.normal(size=(H//4,Wd//4)),(Wd,H),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(r.normal(size=(60,32)),(Wd,H),interpolation=cv2.INTER_CUBIC)
    im*=1+.014*n[...,None]+.018*n2[...,None]
    mix(g(1222,64,26,26)*blush*2.4,s*[1.03,.76,.72]); mix(g(1226,0,15,15)*blush*1.5,s*[1.0,.78,.73]); mix(g(1190,199,26,20)*blush*1.6,s*[1.,.76,.72])
    # lids: opening is an ellipse 6.5 x 17 units around (1171.5, 50.5)
    e=((X-1171.5)/6.6)**2+((dy-50.5)/17.5)**2
    mix(np.exp(-((e-3.2)/3.0)**2)*(.20+dark),s*[.66,.50,.48]); mix(g(1190,48,5,17)*(.14+dark),s*[.66,.50,.52])
    mix(np.clip((1.15-e)*4,0,1),s*[.74,.50,.47])
    up=np.clip((1173.5-X)/3,0,1); mix(np.exp(-((np.sqrt(e)-1.08)/.17)**2)*up*.96,[.045,.03,.028]); mix(np.exp(-((np.sqrt(e)-1.06)/.12)**2)*(1-up)*.30,s*[.35,.26,.25])
    mix(np.exp(-((np.sqrt(e)-1.95)/.10)**2)*np.clip((1168-X)/4,0,1)*np.clip((66-dy)/14,0,1)*.42,s*[.52,.38,.36])
    mix(g(1234,10.5,3.6,4.6)*.75,s*.28)
    # lips: slit at x=1272, half width 22
    u=np.clip(dy/22.5,0,1.2);k=np.clip(1-u**2,0,1); hu=16.5*k**.75*(1-.22*np.exp(-(dy/4.2)**2));hl_=18.5*k**.62
    m=np.clip((hu-(1272-X))/2.6,0,1)*(X<=1272)+np.clip((hl_-(X-1272))/3.4,0,1)*(X>1272); m*=np.clip((22.5-dy)/3,0,1)
    L=np.array(lip);mix(m*.80,L); mix(m*np.exp(-((X-1281)/4)**2-(dy/11)**2)*.35,np.clip(L*1.28+.06,0,1)); mix(np.exp(-((X-1272)/1.5)**2)*np.clip((23.5-dy)/4,0,1)*.92,L*.24); mix(g(1297,0,4.5,13)*.22,s*[.7,.56,.52])
    # brows
    t=(dy-13)/47; c=1143+(6.5-arch)*.5-arch*np.sin(np.clip(t,0,1)*2.35); wdt=4.3*(1-.72*np.clip(t,0,1)**1.4)
    st=.70+.30*np.sin(Y*2.1+X*1.1+n*1.6)
    mix(((t>-.05)&(t<1))*np.exp(-((X-c)/wdt)**2)*np.clip((t+.05)*6,0,1)*np.clip((1-t)*4,0,1)*st*brow*.88,np.array(hair)*.8)
    # scalp
    d=(hl-X)-((dy/88)**2.6)*20*(X>1040)+n2*2.5
    edge=np.clip(d/16,0,1); side=np.clip((dy-148)/22,0,1)*np.clip((1172+(dy-150)*.55-X)/18,0,1); nape=np.clip((dy-222)/14,0,1)*np.clip((1235-X)/20,0,1)
    hm=np.maximum(np.maximum(edge,side),nape); ear=((X-1187)/38)**2+((dy-199)/25)**2; hm=np.where(ear<1.15,0,hm)
    st=1+.18*np.sin(X*3+Y*1.7+4*n)
    if style!='bald': im=im*(1-hm[...,None])+np.array(hair)*hm[...,None]*st[...,None]
    return np.clip(im,0,1),X,dy
def eye_tex(iris,white=(.9,.88,.86),pup=.42):
    n=256;y,x=np.mgrid[0:n,0:n]/(n/2)-1;r=np.hypot(x,y);a=np.arctan2(y,x);im=np.ones((n,n,3))*np.array(white)
    im*=1-.25*np.clip(r-.5,0,1)[...,None]; ri=.52
    i=np.array(iris)*(.7+.5*(.5+.5*np.sin(a*37+r*9))*np.clip(r/ri,0,1))[...,None]
    m=np.clip((ri-r)*30,0,1)[...,None];im=im*(1-m)+i*m; m=np.clip(1-np.abs(r-ri)/.05,0,1)[...,None]*.8;im=im*(1-m)
    m=np.clip((ri*pup-r)*30,0,1)[...,None];im=im*(1-m)+.01*m
    m=np.exp(-(((x+.17)**2+(y+.2)**2)/.006))[...,None];im=im+m*1.1;return np.clip(im,0,1)
def atlas(face,garm,eye):
    A=np.ones((1024,1024,3));A[:,:512]=cv2.resize(face,(512,1024),interpolation=cv2.INTER_AREA)
    if garm is not None: A[:512,512:]=garm
    A[512:768,512:768]=eye;return A
def grow_head(v,k,H=None):
    J=joints(v);c=J['head____head'];w=(W[:,4]+W[:,5]+.45*W[:,3])[:,None];return v+(v-c)*w*k
def clamp_arm(p,w,H,dist,short=False):
    for s in 'LR':
        a,b=(H[BONES.index('arm'+s)],H[BONES.index('fore'+s)]) if short else (H[BONES.index('fore'+s)],H[BONES.index('hand'+s)])
        d=b-a;L=np.linalg.norm(d);d=d/L;m=w[:,[BONES.index(k+s) for k in('arm','fore','hand')]].sum(1)>.5;t=(p-a)@d;i=m&(t>L-dist);p[i]-=d*(t[i]-(L-dist))[:,None]
    return p
def body_part(m,v,sel,col,uvhead=False):
    fs=[f for f in F['body'] if all(sel[i] for i,_ in f)]
    k={};P=[];U=[];Wt=[];q=[]
    for f in fs:
        r=[]
        for i,t in f:
            key=(i,t) if uvhead else (i,0)
            if key not in k: k[key]=len(P);P.append(v[i]);Wt.append(W[i]);U.append(VT[t])
            r.append(k[key])
        q.append(r)
    P=np.array(P);U=np.array(U)
    uv=huv(U) if uvhead else np.tile(WHITE,(len(P),1))
    c=col(P) if callable(col) else np.tile(np.array(col,float),(len(P),1))
    if uvhead:
        px,py=U[:,0]*1400,(1-U[:,1])*1400;o=(px<890)|(py>1200);uv[o]=WHITE;c=c.copy();sk=np.array(getattr(m,'skin',(.6,.6,.6)));c[o]=[.10,.03,.03];c[o&(px<890)&(px>215)]=sk*.93
        if hasattr(m,'shirt'): c[(px<890)&(px>215)&(P[:,1]<m.shirt[0])]=m.shirt[1];c[o&(px<=215)]=sk*[.62,.46,.42]
    m.add(P,uv,np.array(Wt),c,quads(q));return P
def eyes(m,v):
    for s,sg in(('l',1),('r',-1)):
        idx=np.unique([i for f in F[f'helper-{s}-eye'] for i,_ in f]);c=v[idx].mean(0);r=np.ptp(v[idx][:,1])/2
        th=np.linspace(0,1.45,9);ph=np.linspace(0,2*np.pi,17)
        P=[];U=[]
        for a in th:
            for b in ph: P.append(c+r*1.0*np.array([np.sin(a)*np.cos(b)-.03*sg,np.sin(a)*np.sin(b),np.cos(a)*1.0]));k=np.sin(a)*.98;U.append([.5+.125+.125*k*np.cos(b)*.99,.5+.125-.125*k*np.sin(b)*.99])
        q=[[i*17+j,(i+1)*17+j,(i+1)*17+j+1,i*17+j+1] for i in range(8) for j in range(16)]
        m.add(P,U,bone('head'),(1,1,1),quads(q))
def box(m,c,s,w,col,R=None,bev=.25,uv=WHITE):
    # rounded box via superellipsoid
    a=np.linspace(-np.pi/2,np.pi/2,9);b=np.linspace(-np.pi,np.pi,17);e=bev
    f=lambda x:np.sign(x)*np.abs(x)**e
    P=np.array([[f(np.cos(i))*f(np.cos(j)),f(np.sin(i)),f(np.cos(i))*f(np.sin(j))] for i in a for j in b])*np.array(s)/2
    q=np.array([[i*17+j,(i+1)*17+j,(i+1)*17+j+1,i*17+j+1] for i in range(8) for j in range(16)])
    if R is not None: P=P@np.asarray(R).T
    m.add(P+np.array(c),np.tile(uv,(len(P),1)),w,col,quads(q))
def tube(m,pts,r,w,col,n=8,closed=False,uv=WHITE):
    pts=np.array(pts,float);P=[];r=np.broadcast_to(r,len(pts))
    for i,p in enumerate(pts):
        d=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)];d/=np.linalg.norm(d);u=np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0]);u/=np.linalg.norm(u);t=np.cross(d,u)
        for k in range(n): a=2*np.pi*k/n;P.append(p+r[i]*(np.cos(a)*u+np.sin(a)*t))
    q=[[i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k] for i in range(len(pts)-1) for k in range(n)]
    q+= [[0,k,k+1 if k+1<n else 0,0] for k in range(1,n-1)] if 0 else []
    t=quads(q);L=(len(pts)-1)*n
    caps=[[0,k+1,k] for k in range(1,n-1)]+[[L,L+k,L+k+1] for k in range(1,n-1)]
    m.add(P,np.tile(uv,(len(P),1)),w,col,np.concatenate([t,caps]))
def hair(m,v,style,col,count=190,seed=3):
    """ribbons grown from the scalp"""
    r=np.random.default_rng(seed)
    fs=[f for f in F['body'] if all(W[i,4]>.9 for i,_ in f)]
    ids=np.unique([i for f in fs for i,_ in f]);hp=v[ids]
    top=hp[:,1].max();c=np.array([0,top-1.0*np.ptp(hp[:,1])*.42,hp[:,2].mean()-.0])
    d=hp-c;R=np.linalg.norm(d,axis=1);tr=cKDTree(d/R[:,None])
    def rad(p):
        q=p-c;l=np.linalg.norm(q);dd,ii=tr.query(q/l,k=4);return (R[ii]*(1/(dd+.02))).sum()/(1/(dd+.02)).sum(),l,q/l
    U={}
    for f in fs:
        for i,t in f: U[i]=VT[t]
    px=np.array([[U[i][0]*1400,(1-U[i][1])*1400] for i in ids]);dy=np.abs(px[:,1]-723)
    HL=style.get('hl',1085)
    mask=(px[:,0]<HL-2-((dy/88)**2.6)*20*(px[:,0]>1040))|((dy>150)&(px[:,0]<1160+(dy-150)*.5)&(((px[:,0]-1187)/38)**2+((dy-199)/25)**2>1.3))|((dy>224)&(px[:,0]<1230))
    mask&=(px[:,0]>897)&(px[:,1]>250)&(px[:,1]<1195);roots=hp[mask];sc=np.ptp(hp[:,1])/2.2
    # even sampling
    pick=[r.integers(len(roots))];dm=np.linalg.norm(roots-roots[pick[0]],axis=1)
    while len(pick)<min(count,len(roots)): k=int(np.argmax(dm*r.uniform(.8,1.2,len(dm))));pick.append(k);dm=np.minimum(dm,np.linalg.norm(roots-roots[k],axis=1))
    crown=np.array([.12*sc,top,c[2]-.35*sc]);tie=c+np.array([0,.42,-1.25])*sc*style.get('tie',1)
    seg=style.get('seg',9)
    for lay in range(style.get('layers',2)):
        for k in pick:
            p=roots[k]+r.normal(size=3)*.05*sc;L=style['len'](p,c,sc,r)*(1-.06*lay);st=L/seg;off=(.035+.05*lay+r.uniform(0,.05))*sc*style.get('vol',1)
            _,_,n=rad(p);g=np.array([0,style.get('g',-1.),0])
            if style['k']=='pony':
                dr=tie-p;
            elif style['k']=='up': dr=n*.5+np.array([0,1.,0])
            else:
                dr=p-crown;dr=dr+np.array([0,-.3*sc,0]);
                if style['k']=='short' and p[2]>c[2]+.4*sc: dr=np.array([.5*np.sign(p[0]+.25*sc),-.25,.9])*sc*.6+dr*.4
                if style['k']=='bob' and p[2]>c[2]-.12*sc and abs(p[0])<.55*sc: dr=np.array([p[0]*.25,-1.2,.25])*sc
            dr-=n*(dr@n);dr/=max(np.linalg.norm(dr),1e-6);pts=[];nn=[]
            for i in range(seg+1):
                rr,l,n=rad(p)
                if style['k']=='pony':
                    dr=tie-p;q=np.linalg.norm(dr);dr=dr-n*(dr@n)*.9;dr/=max(np.linalg.norm(dr),1e-6)
                need=rr+off*(min(1,i/2+.25))
                if l<need or (style['k']!='bob' and style['k'] not in('long','up') ) or i<3: p=c+n*max(need,min(l,need*1.02))
                if style['k'] in('long','bob'):   # keep off the shoulders/face
                    if p[1]<c[1]-.95*sc:
                        zz=style.get('back',-.75)*sc+c[2]
                        if p[2]<c[2]+.35*sc: p[2]=min(p[2],zz+abs(p[0])*.25)
                pts.append(p.copy());nn.append(n.copy())
                if style['k']=='pony' and np.linalg.norm(tie-p)<st*1.1:
                    pts.append(tie+r.normal(size=3)*.06*sc);nn.append(n.copy());break
                dr=dr+g*style.get('grav',.35)+r.normal(size=3)*style.get('mess',.06);dr/=np.linalg.norm(dr);p=p+dr*st
            ribbon(m,pts,nn,style.get('w',.17)*sc*r.uniform(.8,1.25),bone('head'),np.array(col)*r.uniform(.75,1.35),r)
    if style['k']=='pony':
        for k in range(46):
            a=r.uniform(0,6.28);rr=r.uniform(0,.2)*sc;p=tie+np.array([np.cos(a)*rr,np.sin(a)*rr,0]);dr=np.array([np.cos(a)*.35,.35+.2*np.sin(a),-1.]);pts=[];nn=[];L=style['tail']*sc*r.uniform(.8,1.05)
            for i in range(9):
                t=i/8;pts.append(p.copy());nn.append(np.array([np.cos(a),0,np.sin(a)-.4]));dr=dr+np.array([-np.cos(a)*.12,-.55,.1+.12*t]);dr/=np.linalg.norm(dr);p=p+dr*L/8;
                if p[2]>tie[2]-.25*sc: p[2]=tie[2]-.25*sc
            ribbon(m,pts,nn,.2*sc,bone('head')*.75+bone('chest')*.0+bone('neck')*.25,np.array(col)*r.uniform(.75,1.35),r)
    return c,sc,tie
class Head:
    """smooth radius lookup around the skull"""
    def __init__(s,v):
        fs=[f for f in F['body'] if all(W[i,4]>.9 for i,_ in f)];s.ids=np.unique([i for f in fs for i,_ in f]);hp=v[s.ids];s.hp=hp
        s.c=np.array([0,hp[:,1].max()-np.ptp(hp[:,1])*.42,hp[:,2].mean()]);d=hp-s.c;s.R=np.linalg.norm(d,axis=1);s.t=cKDTree(d/s.R[:,None]);s.sc=np.ptp(hp[:,1])/2.2
        U={}
        for f in fs:
            for i,t in f: U[i]=VT[t]
        s.px=np.array([[U[i][0]*1400,(1-U[i][1])*1400] for i in s.ids])
    def rad(s,p):
        q=p-s.c;l=np.linalg.norm(q);dd,ii=s.t.query(q/l,k=5);k=1/(dd+.02);return (s.R[ii]*k).sum()/k.sum(),l,q/l
    def uvpos(s,x,dy):  # point on the face at texture position
        d=np.hypot(s.px[:,0]-x,s.px[:,1]-723-dy);i=np.argsort(d)[:4];k=1/(d[i]+.5);return (s.hp[i]*k[:,None]).sum(0)/k.sum()
def fringe(m,v,col,hl=1085,rows=3,n=30,sweep=0.,end=1136,side=1172,w=.12,seed=4,see=.0,lift=.05,span=104):
    """front hair: every lock starts at the hairline and stops at a chosen height on the face"""
    r=np.random.default_rng(seed);h=Head(v);sc=h.sc
    for k in range(rows):
        for j in range(n):
            a=(j+.5+r.uniform(-.35,.35))/n*2-1;dy=a*span;x0=hl-4-k*9-20*(abs(dy)/88)**2.6*0;
            if r.random()<see and k==0: continue
            e=end+(side-end)*np.clip((abs(a)-.55)/.45,0,1)**1.3+r.uniform(-7,5);p0=h.uvpos(x0+18*np.clip((abs(dy)-70)/34,0,1),dy);pe=h.uvpos(e,np.clip(dy*1.02+sweep*(1-.4*abs(a)),-128,128))
            pts=[];nn=[];S=8
            for i in range(S+1):
                t=i/S;p=p0*(1-t)+pe*t;rr,l,nr=h.rad(p);o=(lift+.022*k+.075*np.sin(np.pi*min(1,t*1.15))**.8+(.02 if t>.8 else 0))*sc;q=h.c+nr*(rr+o)+np.array([.012*sc*np.sin(5*t+j),0,0]);pts.append(q);nn.append(nr)
            ribbon(m,pts,nn,w*sc*r.uniform(.8,1.2),bone('head'),np.array(col)*r.uniform(.8,1.3),r)
SHADE=[.6,.62]
def ribbon(m,pts,nn,w,wt,col,r):
    pts=np.array(pts);n=len(pts);P=[];U=[];N=[];u0=r.integers(0,4)/4
    for i in range(n):
        d=pts[min(i+1,n-1)]-pts[max(i-1,0)];s=np.cross(d,nn[i]);s/=max(np.linalg.norm(s),1e-6);t=i/(n-1);ww=w*(1-.55*t**3)
        for k,x in enumerate((-.5,0,.5)): P.append(pts[i]+s*ww*x+nn[i]*(ww*.12 if k==1 else 0));U.append([u0+.25*(x+.5),t]);N.append(nn[i]+s*x*.9)
    q=np.array([[i*3+k,i*3+k+1,i*3+k+4,i*3+k+3] for i in range(n-1) for k in range(2)]);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True)
    P=np.array(P);c=np.array(col)[None]*(SHADE[0]+SHADE[1]*np.repeat(np.linspace(0,1,n),3)[:,None]**.7);m.add(P,U,wt,c,quads(q),N)
def pack(name,m,hm,H,scale,tex,ya,extra=None):
    """write binary: positions int16, normals int8, uv uint16, skin idx/weight uint8, colour uint8"""
    out={'name':name,'bones':[],'meshes':[]};blob=b''
    H=(H-[0,ya,0])*scale
    out['bones']=np.round(H,4).tolist()
    for tag,mm in(('body',m),('hair',hm)):
        if mm is None or not mm.p: continue
        p=(np.concatenate(mm.p)-[0,ya,0])*scale;n=np.concatenate(mm.nr);uv=np.concatenate(mm.uv);w=np.concatenate(mm.w);c=np.concatenate(mm.c);t=np.concatenate(mm.t)
        o=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,o,1);ww/=ww.sum(1,keepdims=True);wi=np.round(ww*255).astype(int);wi[:,0]+=255-wi.sum(1)
        a=np.abs(p).max();rec=dict(tag=tag,nv=len(p),ni=int(t.size),sc=float(a),off=len(blob))
        b=(p/a*32767).astype('<i2').tobytes();b+=b'\0'*(-len(b)%4)
        b+=(n*127).astype('i1').tobytes();b+=b'\0'*(-len(b)%4)
        b+=(np.clip(uv,0,1)*65535).astype('<u2').tobytes()+o.astype('u1').tobytes()+wi.astype('u1').tobytes()
        b+=(np.clip(c,0,1)*255).astype('u1').tobytes();b+=b'\0'*(-len(b)%4)
        assert len(p)<65536;b+=t.astype('<u2').tobytes();b+=b'\0'*(-len(b)%4);blob+=b;out['meshes'].append(rec)
    if extra: out.update(extra)
    os.makedirs('../js/ch',exist_ok=True)
    open(f'../js/ch/{name}.js','w').write('export const meta='+json.dumps(out)+';\nexport const data="'+base64.b64encode(blob).decode()+'";\n')
    if tex is not None: cv2.imwrite(f'../img/c_{name}.jpg',(np.clip(tex,0,1)[...,::-1]*255).astype(np.uint8),[1,88])
    print(name,[(x['tag'],x['nv'],x['ni']//3) for x in out['meshes']],len(blob)//1024,'KB')
