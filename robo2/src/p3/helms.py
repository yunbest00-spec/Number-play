# war helmets for the combined robots. Sculpted from distance fields, then every point of the surface is painted:
# corners darken, sharp edges are worn bright, plates have seams, polished metal carries a band of reflected light
import numpy as np,cv2,math,xatlas
from man import mesh,ell,rot,box,smin,smax,sm,catm
A=lambda P:np.concatenate([np.abs(P[...,:1]),P[...,1:]],-1)
def facet(P,F,r=.03):
    d=None;Q=A(P)
    for a,b,c,e in F:
        n=np.array([a,b,c],np.float32);n/=np.linalg.norm(n);q=Q@n-e;d=q if d is None else smax(d,q,r)
    return d
def slab(P,poly,z0,z1,r=.02):
    d=None;p=np.array(poly,np.float32);s=np.sign(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))))
    for i in range(len(p)):
        a,b=p[i-1],p[i];e=b-a;n=np.array([e[1],-e[0]])*s/np.linalg.norm(e);q=(P[...,0]-a[0])*n[0]+(P[...,1]-a[1])*n[1];d=q if d is None else np.maximum(d,q)
    return smax(d,np.maximum(z0-P[...,2],P[...,2]-z1),r)
plate=lambda k,poly,z0,z1,r=.02:(lambda P:slab(np.stack([np.abs(P[...,0]),P[...,1],P[...,2]+k*np.abs(P[...,0])],-1),poly,z0,z1,r))
def blade(pts,w,th,n,m=44,flat=.0): # a forged blade along a curve: a ridge in the middle, thin at both edges, half width w
    q=catm(np.c_[np.array(pts,np.float32),np.array(w,np.float32)],m);n=np.array(n,np.float32);n/=np.linalg.norm(n)
    C=q[:,:3];D=np.gradient(C,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True);U=np.cross(n,D);U/=np.linalg.norm(U,axis=1,keepdims=True);M=np.cross(D,U)
    def f(P):
        Q=A(P).reshape(-1,3).astype(np.float32);best=np.full(len(Q),1e9,np.float32);tt=np.zeros(len(Q),np.float32)
        for i,(a,b) in enumerate(zip(C[:-1],C[1:])):
            d=b-a;t=np.clip(((Q-a)@d)/float(d@d),0,1);v=np.linalg.norm(Q-a-t[:,None]*d,axis=1);k=v<best;best[k]=v[k];tt[k]=i+t[k]
        i=np.minimum(tt.astype(int),len(C)-2);w=(tt-i)[:,None];L=lambda Z:Z[i]*(1-w)+Z[i+1]*w;R=Q-L(C);W=np.maximum(L(q[:,3:4])[:,0],.012);H=np.minimum(th,W*.9);x=np.abs((R*L(U)).sum(1))/W;y=np.abs((R*L(M)).sum(1))/H
        return np.maximum((x+y*(1-flat*.5)-1)*H*.72,np.abs((R*L(D)).sum(1))-.012).reshape(P.shape[:-1])
    return f
def beak(z0,z1,yc,h,w,p=1.35): # hollow curve of a beak: middle height, half height and half width along z
    Z=np.linspace(z0,z1,len(yc))
    def f(P):
        z=np.clip(P[...,2],z0,z1);c=np.interp(z,Z,yc);a=np.interp(z,Z,w);b=np.interp(z,Z,h);q=((np.abs(P[...,0])/a)**p+(np.abs(P[...,1]-c)/b)**p)**(1/p);return np.maximum((q-1)*np.minimum(a,b)*.8,np.maximum(z0-P[...,2],P[...,2]-z1))
    return f
_r=np.random.RandomState(7);_g=[cv2.GaussianBlur(_r.randn(64,64,64).astype(np.float32).reshape(64,-1),(0,0),1.).reshape(64,64,64) for _ in range(1)][0]
def noise(P,k):q=(P*k%64).astype(int)%64;return _g[q[:,0],q[:,1],q[:,2]]
def bake(K,name,parts,cy,r,S=560,tk=1.):
    X=xatlas.Atlas()
    M=[]
    for n,f,c,tris,o in parts:
        V,T,N=mesh(f,o.get('lo',(-1.8,-1.4,-1.7)),o.get('hi',(1.8,2.1,1.9)),o.get('h',.035),tris);M.append((V,T,N))
    for q in range(16):
        X=xatlas.Atlas()
        for V,T,N in M:X.add_mesh(V.astype(np.float32),T.astype(np.uint32),N.astype(np.float32))
        co=xatlas.ChartOptions();co.max_cost=4.;co.normal_seam_weight=1.;po=xatlas.PackOptions();po.padding=2
        if q==0:po.resolution=S-2
        else:po.texels_per_unit=t
        X.generate(co,po)
        if q==0:t=X.texels_per_unit*1.05;continue
        if X.width<=S-2 and X.height<=S-2 and X.atlas_count<=1:break
        t*=.955
    Z=2;SS=S*Z;pos=np.zeros((SS,SS,3),np.float32);nor=pos.copy();pid=np.zeros((SS,SS),np.int16)-1;cov=pid>9;Vs=[];Ts=[];Ns=[];Ps=[];base=0
    for k in range(len(M)):
        vm,T,uv=X.get_mesh(k);uv=(uv*np.array([X.width,X.height])+1)*Z;V=M[k][0][vm];N=M[k][2][vm]
        for tr in T:
            q=uv[tr];a,b=np.floor(q.min(0)-.6).astype(int),np.ceil(q.max(0)+.6).astype(int);xs=np.arange(max(a[0],0),min(b[0]+1,SS));ys=np.arange(max(a[1],0),min(b[1]+1,SS))
            if not len(xs) or not len(ys):continue
            gx,gy=np.meshgrid(xs+.5,ys+.5);e0,e1=q[1]-q[0],q[2]-q[0];dt=e0[0]*e1[1]-e0[1]*e1[0]
            if abs(dt)<1e-9:continue
            px,py=gx-q[0,0],gy-q[0,1];l1=(px*e1[1]-py*e1[0])/dt;l2=(e0[0]*py-e0[1]*px)/dt;tol=.75/max(1.,math.sqrt(abs(dt)));m=(l1>=-tol)&(l2>=-tol)&(l1+l2<=1+tol)
            if not m.any():continue
            i=np.where(m);yy,xx=ys[i[0]],xs[i[1]];L=np.stack([1-l1[m]-l2[m],l1[m],l2[m]],1);ins=(L>=-1e-4).all(1);fr=ins|~cov[yy,xx];yy,xx,L,ins=yy[fr],xx[fr],L[fr],ins[fr];pos[yy,xx]=L@V[tr];nor[yy,xx]=L@N[tr];pid[yy,xx]=k;cov[yy,xx]|=ins
        Vs.append(V);Ns.append(N);Ts.append(T.astype(np.int64)+base);Ps.append(uv/Z);base+=len(V)
    im=np.zeros((SS,SS,3),np.float32);F=[p[1] for p in parts if not p[4].get('lit')]
    for k,(n,f,c,tris,o) in enumerate(parts):
        m=pid==k
        if not m.any():continue
        P=pos[m];N=nor[m];N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6);c=np.array(c,np.float32)/255
        if o.get('lit'):
            cl=o['cen'];d=np.hypot((np.abs(P[:,0])-cl[0])/cl[2],(P[:,1]-cl[1])/cl[3]);w=np.clip(1-d,0,1)[:,None];im[m]=np.clip(c*(.62+.55*w)+w**2*.55,0,1);continue
        ao=np.ones(len(P),np.float32)
        for d,q in((.05,.30),(.12,.36),(.28,.34)):ao-=q*np.clip(1-np.minimum.reduce([g(P+N*d) for g in F])/d,0,1)
        ao=np.clip(ao,0,1);e=.028;lap=(sum(f(P+e*d)+f(P-e*d) for d in np.eye(3,dtype=np.float32))-6*f(P))/e;edge=sm(.16,.75,lap+.12*noise(P,26));gl_=o.get('gloss',.5)
        lum=.62+.34*np.clip(N[:,1]*.7+N[:,2]*.35+.25,0,1.1);band=np.exp(-((N[:,1]*.8+N[:,2]*.5-.62+.05*noise(P,5))/.09)**2)+.55*np.exp(-((N[:,1]*.8+N[:,2]*.5+.18)/.07)**2);col=c*(lum+.05*noise(P,14)+.05*noise(P,40))[:,None]
        for g,w in o.get('seams',()):
            q=np.abs(g(P));s=1-sm(w*.55,w,q);h=(1-sm(w,w*2.1,q))*(1-s);col=col*(1-.72*s)[:,None]+h[:,None]*.12
        if 'tint' in o:
            for g,c2 in o['tint']:w=(g(P)<0)[:,None];col=np.where(w,np.array(c2,np.float32)/255*(lum+.05*noise(P,14))[:,None],col)
        col=col+(band*gl_*.42)[:,None]*(.45+.55*c)+(edge*o.get('edge',.55))[:,None]*(np.array([.80,.88,1.])*.5+c*.5);im[m]=np.clip(col*(1-(1-ao)[:,None]*np.array([.74,.72,.62])),0,1)
    hole=pid<0;im=(im[...,::-1]*255).astype(np.uint8)
    for _ in range(3*Z+2):
        m=(~hole).astype(np.uint8);d=cv2.dilate(np.where(hole[...,None],0,im),np.ones((3,3)));g=hole&(cv2.dilate(m,np.ones((3,3)))>0);im[g]=d[g];hole&=~g
    im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA);i,k0=K.tile(im,tk);V=np.concatenate(Vs)*r+np.array([0,cy,0]);K.m[name]=(V,np.concatenate(Ts),np.concatenate(Ns),np.full(len(V),i),np.concatenate(Ps)*k0);print(name,'tris',sum(map(len,Ts)),'texels/unit %.0f'%t)
def helm(K,kind,cy,r,name='head',tk=1.):
    L=[];add=lambda n,f,c,t,**o:L.append((n,f,c,t,o));SIL=(196,206,224);GUN=(58,63,80);GLD=(236,170,52)
    neck=lambda P:smax(np.hypot(P[...,0],P[...,2]+.10)-.34,np.abs(P[...,1]+.95)-.42,.04)
    add('neck',neck,(40,44,56),260,seams=[(lambda P:np.abs((P[:,1]*7)%1-.5)-.5,.12)],edge=.2)
    if kind=='nspike': # the raven knight: black swept helmet, long beak visor, folded wings behind the ears
        BLK=(38,43,60);STL=(92,104,134);BLU=(26,52,136)
        sk=lambda P:smax(ell(P,(0,.12,-.18),(.56,.66,.90)),facet(P,[(1,.25,.1,.54),(.5,1,.35,.78),(.6,.4,1,.80),(0,-1,0,.52)],.05),.05)
        add('skull',sk,BLK,1300,gloss=.9,seams=[(lambda P:np.abs(P[:,0])-.30+.10*P[:,2],.018),(lambda P:P[:,2]+.35+.3*P[:,1],.016)])
        add('face',lambda P:facet(P,[(1,0,.0,.44),(.7,0,1,.72),(0,1,.1,.32),(.35,-1,.1,.74),(0,0,-1,.0)],.03),(20,22,32),360,edge=.25)
        add('beakT',beak(.42,1.62,[.10,.09,.03,-.10,-.34],[.27,.23,.17,.10,.02],[.40,.29,.19,.10,.02]),(150,164,196),900,gloss=1.,edge=.75,seams=[(lambda P:P[:,1]+.02+.20*(P[:,2]-.42)**2,.016)],tint=[(lambda P:1.36-P[:,2],(28,31,44))])
        add('beakB',beak(.40,1.22,[-.33,-.33,-.36,-.42],[.17,.14,.09,.02],[.33,.24,.14,.03]),BLK,420,gloss=.7,edge=.6)
        add('trim',blade([(.04,.33,1.02),(.30,.32,.80),(.55,.38,.36),(.72,.50,-.25),(.84,.66,-.90)],[.05,.08,.08,.07,.0],.05,(.55,.75,.4)),GLD,560,gloss=.9,edge=.7)
        add('brow',blade([(.0,.46,.88),(.28,.50,.68),(.54,.60,.22),(.78,.80,-.40),(1.02,1.10,-1.20)],[.13,.21,.23,.13,.0],.10,(-.30,.55,.75)),BLU,800,gloss=1.,edge=.7)
        add('keel',blade([(0,.44,.96),(0,.74,.52),(0,.88,-.15),(0,.92,-.85),(0,.86,-1.62)],[.09,.20,.28,.24,.0],.13,(1,0,0)),STL,620,gloss=1.,edge=.8)
        for i,(p,w) in enumerate((([(.50,.18,.12),(.66,.26,-.45),(.70,.50,-1.36)],[.13,.19,.0]),([(.50,-.06,.12),(.67,-.05,-.42),(.70,.10,-1.22)],[.13,.18,.0]),([(.47,-.30,.10),(.62,-.36,-.36),(.63,-.32,-1.0)],[.13,.16,.0]))):add(f'wing{i}',blade(p,w,.075,(1,.15,0)),(BLU,STL,BLK)[i],460,gloss=.9,edge=.8)
        add('cheek',blade([(.50,.10,.34),(.47,-.26,.48),(.28,-.62,.66),(.08,-.80,.74)],[.10,.17,.13,.02],.09,(.75,-.1,.65)),BLK,520,gloss=.9,edge=.75)
        add('eye',plate(.62,[(.20,.13),(.27,.245),(.56,.27),(.62,.20),(.50,.115),(.28,.085)],.66,.90,.01),(120,226,255),420,lit=1,cen=(.38,.18,.26,.11),h=.022,lo=(-.8,-.1,.1),hi=(.8,.5,1.1))
    elif kind=='gkong': # the iron king: buffalo horns, heavy brow, slit mouth plate, long jaw guards
        ORG=(226,92,22)
        sk=lambda P:smax(ell(P,(0,.14,-.14),(.66,.76,.80)),facet(P,[(1,.1,0,.60),(.6,1,.2,.80),(.7,.2,.9,.80),(0,-1,0,.55)],.05),.05)
        add('skull',sk,ORG,1200,gloss=.7,seams=[(lambda P:np.abs(P[:,0])-.33,.02),(lambda P:P[:,2]+.10,.018),(lambda P:P[:,1]-.12-(P[:,2]>.0)*9,.018)])
        add('face',lambda P:facet(P,[(1,0,.0,.50),(.6,0,1,.74),(0,1,.1,.36),(.35,-1,.1,.80),(0,0,-1,.0)],.03),(20,22,30),360,edge=.25)
        add('mask',lambda P:smax(facet(P,[(1,0,0,.44),(.55,0,1,.84),(0,1,.25,.10),(.62,-1,.0,.86),(.1,-1,.5,1.16),(0,0,-1,-.1)],.018),-np.minimum.reduce([plate(.55,[(x,-.20),(x+.045,-.18),(x-.01,-.60),(x-.055,-.58)],.80,1.3,.008)(P) for x in(.13,.23,.33)]),.008),SIL,1300,gloss=.9,edge=.6,seams=[(lambda P:P[:,0],.016)],h=.026,lo=(-.6,-1.1,-.2),hi=(.6,.3,1.1))
        add('brow',blade([(.0,.26,.98),(.26,.24,.88),(.52,.34,.58),(.68,.44,.16)],[.10,.13,.14,.08],.13,(.35,.35,.9)),GUN,560,gloss=.8,edge=.8)
        add('horn',blade([(.08,.48,.90),(.44,.62,.78),(.86,.86,.54),(1.16,1.22,.26),(1.34,1.78,.00)],[.12,.20,.22,.17,.0],.12,(.25,-.30,1)),GLD,1100,gloss=1.,edge=.8,seams=[(lambda P:np.abs(P[:,0])-.62,.018)])
        add('fin',blade([(0,.44,.94),(0,.86,.68),(0,1.06,.10),(0,1.04,-.55),(0,.80,-1.02)],[.10,.17,.19,.17,.05],.15,(1,0,0)),GUN,640,gloss=.8,edge=.8)
        add('gem',plate(.4,[(-.12,.60),(0,.42),(.12,.60),(.09,.78),(-.09,.78)],.88,1.10,.03),(255,52,48),160,lit=1,cen=(0,.62,.13,.16),h=.026,lo=(-.3,.3,.6),hi=(.3,.9,1.3))
        add('jaw',blade([(.64,.22,.22),(.66,-.18,.36),(.56,-.62,.52),(.30,-1.0,.66)],[.13,.19,.17,.04],.12,(.85,-.1,.5)),ORG,760,gloss=.8,edge=.8,tint=[(lambda P:-P[:,1]*0+np.abs(P[:,1]+.36)-.055,(24,24,28)),(lambda P:np.abs(P[:,1]+.62)-.055,(24,24,28))])
        add('ear',lambda P:smax(np.hypot(P[...,1]-.08,P[...,2]+.20)-.27,np.abs(np.abs(P[...,0])-.68)-.12,.03),GUN,440,seams=[(lambda P:np.hypot(P[:,1]-.08,P[:,2]+.20)-.17,.03)],edge=.8)
        add('eye',plate(.55,[(.10,-.0),(.14,.12),(.50,.17),(.56,.10),(.46,.0),(.18,-.04)],.70,.93,.01),(255,214,90),420,lit=1,cen=(.32,.06,.27,.11),h=.022,lo=(-.8,-.2,.1),hi=(.8,.4,1.1))
    else: # the sky eagle: wing crest sweeping up and back, split visor, pilot mask, tank-green guards
        RED=(200,24,38);WHT=(224,230,240);OLV=(92,104,56)
        sk=lambda P:smax(ell(P,(0,.14,-.14),(.62,.74,.84)),facet(P,[(1,.1,0,.57),(.6,1,.2,.79),(.7,.2,.9,.79),(0,-1,0,.55)],.05),.05)
        add('skull',sk,WHT,1200,gloss=.7,seams=[(lambda P:np.abs(P[:,0])-.32,.018),(lambda P:P[:,2]+.12,.018)],tint=[(lambda P:np.abs(P[:,0])-.20,RED)])
        add('face',lambda P:facet(P,[(1,0,.0,.48),(.6,0,1,.73),(0,1,.1,.36),(.35,-1,.1,.78),(0,0,-1,.0)],.03),(20,22,30),360,edge=.25)
        add('mask',lambda P:smax(facet(P,[(1,0,0,.42),(.60,0,1,.86),(0,1,.3,.12),(.75,-1,.0,.84),(.1,-1,.5,1.18),(0,0,-1,-.1)],.018),-np.minimum.reduce([plate(.6,[(.05,y),(.24,y+.03),(.22,y-.02),(.05,y-.05)],.80,1.3,.008)(P) for y in(-.36,-.48,-.60)]),.008),SIL,1200,gloss=.9,edge=.6,h=.026,lo=(-.6,-1.1,-.2),hi=(.6,.3,1.1))
        add('brow',blade([(.0,.20,1.02),(.26,.28,.86),(.52,.36,.52),(.66,.42,.10)],[.07,.12,.13,.07],.12,(.35,.35,.9)),RED,560,gloss=1.,edge=.8)
        add('w1',blade([(.06,.40,.94),(.40,.62,.78),(.86,.98,.50),(1.36,1.62,.16)],[.11,.21,.21,.0],.09,(.25,-.30,1)),GLD,800,gloss=1.,edge=.8)
        add('w2',blade([(.36,.40,.56),(.72,.56,.36),(1.12,.80,.08),(1.62,1.20,-.28)],[.12,.21,.20,.0],.08,(.35,-.25,1)),WHT,760,gloss=.9,edge=.8)
        add('w3',blade([(.50,.22,.26),(.84,.30,.06),(1.20,.44,-.20),(1.62,.72,-.52)],[.11,.19,.17,.0],.08,(.4,-.2,1)),RED,700,gloss=.9,edge=.8)
        add('gem',plate(.4,[(-.10,.60),(0,.34),(.10,.60),(0,.86)],.90,1.12,.03),(70,255,170),160,lit=1,cen=(0,.60,.12,.24),h=.026,lo=(-.3,.2,.6),hi=(.3,1.,1.3))
        add('visor',plate(.55,[(.02,-.02),(.05,.13),(.52,.21),(.60,.13),(.48,.0),(.12,-.09)],.70,.96,.01),(70,216,255),460,lit=1,cen=(.32,.06,.32,.13),h=.022,lo=(-.8,-.2,.1),hi=(.8,.4,1.1))
        add('jaw',blade([(.60,.14,.22),(.62,-.24,.36),(.50,-.64,.54),(.26,-.98,.68)],[.11,.17,.15,.03],.11,(.85,-.1,.5)),OLV,700,gloss=.6,edge=.8)
        add('ear',lambda P:smax(np.hypot(P[...,1]-.08,P[...,2]+.18)-.24,np.abs(np.abs(P[...,0])-.64)-.11,.03),OLV,420,seams=[(lambda P:np.hypot(P[:,1]-.08,P[:,2]+.18)-.15,.03)],edge=.8)
    bake(K,name,L,cy,r,560,tk)
