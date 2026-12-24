"""School uniforms cut like real clothes: every piece is a smooth surface of its own, laid over the slim body."""
from wardrobe import *
from scipy.interpolate import PchipInterpolator as PC
sgn=np.sign
def sm(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
class Trunk:
    """rows: height, half width, depth in front, depth behind, centre, squareness"""
    def __init__(s,rows): r=np.array(sorted(rows),float);s.y0,s.y1=r[0,0],r[-1,0];s.f=[PC(r[:,0],r[:,k]) for k in range(1,6)]
    def prof(s,y): y=np.clip(y,s.y0,s.y1);return [g(y) for g in s.f]
    def at(s,y,th,off=0.):
        y,th=np.broadcast_arrays(np.asarray(y,float),np.asarray(th,float));a,f,b,c,n=s.prof(y);S,C=np.sin(th),np.cos(th);e=2/n
        return np.stack([(a+off)*sgn(S)*np.abs(S)**e,y,c+np.where(C>0,f+off,b+off)*sgn(C)*np.abs(C)**e],-1)
    def th(s,y,x): a,_,_,_,n=s.prof(y);return np.arcsin(np.clip(np.abs(x)/a,0,1)**(n/2))*sgn(x)
def wtrunk(P):
    y,x=P[:,1],P[:,0];k1=sm(-1.5,-.5,y)[:,None];k2=sm(-.3,1.0,y)[:,None];w=bone('hips')*(1-k1)+bone('spine')*k1*(1-k2)+bone('chest')*k1*k2
    ka=(.45*sm(.80,1.12,np.abs(x))*sm(1.1,1.9,y))[:,None];kn=(.22*sm(2.5,2.95,y))[:,None];kt=(.40*sm(-1.25,-2.1,y))[:,None];l=(x>0)[:,None]
    arm_=np.where(l,bone('armL'),bone('armR'));k=np.clip(.5+x*1.2,0,1)[:,None];th=bone('thighL')*k+bone('thighR')*(1-k);w=w*(1-ka)+arm_*ka;w=w*(1-kn)+bone('neck')*kn;return w*(1-kt)+th*kt
BX=(-1.75,1.75,-2.35,3.05)
class Pic:
    """a picture for front and back; positions are given in body units"""
    def __init__(s,box=BX,seed=21,grain=.03): s.b=box;s.im,s.g=blank(seed,grain,False);y,x=np.mgrid[0:TH,0:2*TW];s.g=s.g*(1+.030*np.sin((x-y)*1.4));s.sh=np.ones((TH,2*TW))
    def px(s,x,back=0): a=(np.asarray(x,float)-s.b[0])/(s.b[1]-s.b[0]);a=1-a if back else a;return back*TW+TW*(.01+.98*a)
    def py(s,y): return TH*(.012+.98*(s.b[3]-np.asarray(y,float))/(s.b[3]-s.b[2]))
    def poly(s,P,col,back=0): poly(s.im,[(s.px(x,back),s.py(y)) for x,y in P],col)
    def line(s,P,col,w=1.6,back=0,k=1.):
        M=np.zeros((TH,2*TW),np.uint8);q=np.int32([[s.px(x,back)*16,s.py(y)*16] for x,y in P]);cv2.polylines(M,[q],False,255,max(1,int(round(w))),cv2.LINE_AA,4);M=M[...,None]/255*k;s.im[:]=s.im*(1-M)+np.array(col)*M
    def shade(s,P,w,k,back=0):
        M=np.zeros((TH,2*TW),np.float32);q=np.int32([[s.px(x,back)*16,s.py(y)*16] for x,y in P]);cv2.polylines(M,[q],False,1.,max(1,int(w*.6)),cv2.LINE_AA,4);s.sh*=1-k*cv2.GaussianBlur(M,(0,0),w*.7)
    def out(s): return fin(s.im*s.sh[...,None],s.g)
def grid(m,P,Wt,col,box=None,back=False,flip=None,uv=None,out_=None):
    """P: rows x columns x 3. Faces are turned outwards; back=True shows the inside too"""
    P=np.asarray(P,float);r,c=P.shape[:2];p=P.reshape(-1,3);q=np.array([[i*c+j,i*c+j+1,(i+1)*c+j+1,(i+1)*c+j] for i in range(r-1) for j in range(c-1)]);t=quads(q);n=normals(p,t);o=p-np.array([0,0,.08]) if out_ is None else p-np.asarray(out_).reshape(-1,3);o=o*[1,0,1] if out_ is None else o
    if (n*o).sum()<0: t=t[:,::-1];n=-n
    Wt=np.broadcast_to(Wt,(len(p),20)) if np.ndim(Wt)==1 else Wt;col=np.broadcast_to(np.asarray(col,float).reshape(-1,3) if np.ndim(col)>1 else col,(len(p),3))
    if uv is not None: m.add(p,uv,Wt,col,t,n)
    elif box is not None:
        x0,x1,y0,y1=box;f=n[t][:,:,2].mean(1)>=-.02
        for s,h in((f,0),(~f,1)):
            u=np.unique(t[s]);mp=np.zeros(len(p),int);mp[u]=np.arange(len(u));a=np.clip((p[u,0]-x0)/(x1-x0),0,1);a=1-a if h else a;m.add(p[u],np.stack([h*.5+.5*(.01+.98*a),np.clip(.012+.98*(y1-p[u,1])/(y1-y0),.012,1)],1),Wt[u],col[u],mp[t[s]],n[u])
    else: m.add(p,WU(len(p)),Wt,col,t,n)
    if back: m.add(p,WU(len(p)),Wt,col*.45,t[:,::-1],-n)
def disc(m,c,n,r,h,Wt,col,k=12):
    n=np.asarray(n,float)/np.linalg.norm(n);u=np.cross(n,[0,1,0]);u/=np.linalg.norm(u);v=np.cross(n,u);a=np.linspace(0,2*np.pi,k+1);P=[[np.asarray(c)+(u*np.cos(b)+v*np.sin(b))*r*q+n*z for b in a] for q,z in((1.,0),(1.,h*.7),(.86,h),(.0,h*.9))];P=np.array(P);grid(m,P,Wt,col,out_=np.broadcast_to(np.asarray(c)-n*.2,P.shape))
def sleeve(m,H,col,R,pic,cap=.225,end=.97,seed=5,wr=.02,n=20,cuff=None):
    """R: radius along the arm (0 shoulder, .5 elbow, 1 wrist)"""
    fr=PC(*zip(*R))
    for s,sg_ in(('L',1),('R',-1)):
        S,E,Wr=H[B['arm'+s]]+np.array([-sg_*.075,-.075,0]),H[B['fore'+s]],H[B['hand'+s]];L1=np.linalg.norm(E-S);L2=np.linalg.norm(Wr-E);cx=[PC([0,.5,1.],[S[k],E[k],Wr[k]]) for k in range(3)];ce=lambda t:np.array([c(t) for c in cx])
        d0=(E-S)/L1;C=[];Rr=[];T=[]
        for a in(4,30,55,75): a=np.radians(a);C.append(S-d0*cap*np.cos(a));Rr.append(fr(0)*np.sin(a)**.85);T.append(0.)
        for t in np.linspace(0,end,24): C.append(ce(t));Rr.append(float(fr(t)));T.append(t)
        C=np.array(C);T=np.array(T);P=np.zeros((len(C),n+1,3))
        for i in range(len(C)):
            d=C[min(i+1,len(C)-1)]-C[max(i-1,0)];d/=np.linalg.norm(d);u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);v=np.cross(u,d)
            for j in range(n+1): a=2*np.pi*j/n;P[i,j]=C[i]+Rr[i]*(u*np.cos(a)*sg_+v*np.sin(a)*(1.04 if i>3 else 1.))
        p=P.reshape(-1,3);c_=np.repeat(C,n+1,0);nn=p-c_;nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6);t_=np.repeat(T,n+1);an=np.tile(np.arange(n+1)*2*np.pi/n,len(C))
        # folds: soft ones everywhere, sharper ones in the bend of the elbow and above the cuff
        f=noise3(p*np.array([1.4,2.6,1.4]),9,seed)*wr+np.sin(t_*62+np.sin(an*2+1)*1.2)*wr*.85*np.exp(-((t_-.50)/.10)**2)*(.55+.45*np.sin(an+1.))+np.sin(t_*78+np.cos(an)*1.5)*wr*.55*np.exp(-((t_-.90)/.06)**2);f[t_<=0]*=.3;p=p+nn*f[:,None];P=p.reshape(P.shape);P[:,-1]=P[:,0]
        kc=np.clip(1-t_/.10,0,1)*.5+(t_<=0)*.12;kf=sm(.40,.60,t_);Wt=(bone('arm'+s)*(1-kf)[:,None]+bone('fore'+s)*kf[:,None])*(1-np.clip(kc,0,.6))[:,None]+bone('chest')*np.clip(kc,0,.6)[:,None]
        sh=1-.22*np.clip(-nn[:,0]*sg_,0,1)*sm(.55,.0,t_);grid(m,P,Wt,np.outer(sh,col),pic,out_=np.repeat(C,n+1,0))
        if cuff:   # shirt cuff looking out of the sleeve, or the cuff of the shirt itself
            r0,t0,t1,cc=cuff;Q=np.array([[ce(t)+(u*np.cos(a)*sg_+v*np.sin(a))*r for a in np.linspace(0,2*np.pi,n+1)] for t,r in((t0,r0*.98),(t0+.004,r0),(t1-.006,r0),(t1,r0*.97),(t1-.01,r0*.80))]);grid(m,Q,bone('fore'+s),cc,out_=np.repeat(np.array([ce(t) for t in(t0,t0+.004,t1-.006,t1,t1)]),n+1,0))
def panel(T,side,xo,yb,yt,nr=34,nc=22,off=0.,p=1.25):
    """one half of a front-opening garment, from its front edge to the middle of the back"""
    P=np.zeros((nr,nc,3))
    for j,u in enumerate(np.linspace(0,1,nc)):
        for i,t in enumerate(np.linspace(0,1,nr)):
            th=side*1.;y=0.
            for _ in range(26): x_=np.abs(T.at(y,th)[0])*(1 if abs(th)<np.pi/2 else 9);y=.5*y+.5*(yb(x_,abs(th))+(yt(abs(th))-yb(x_,abs(th)))*t);o=T.th(y,side*xo(y,side)) if xo(y,side)>=0 else -side*abs(T.th(y,-xo(y,side)));th=o+(side*np.pi-o)*u**p
            P[i,j]=T.at(y,th,off)
    return P
def hem(m,P,Wt,col,d=.05): # turned-in edge
    c=np.array([0,0,.08]);A=P[0];n=(A-c)*[1,0,1];n/=np.linalg.norm(n,axis=1,keepdims=True);Q=np.stack([A,A-n*d,A-n*d+[0,.16,0]]);m_=Mesh();q=Q.reshape(-1,3);k=len(A);t=quads(np.array([[i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j] for i in range(2) for j in range(k-1)]));nr=normals(q,t)
    if nr[:k,1].sum()>0: t=t[:,::-1];nr=-nr
    m.add(q,WU(len(q)),wtrunk(q),np.asarray(col)*.5,t,nr)
# ---- shirt, collar, tie
NK=(0.,.165)   # middle of the neck
def shirt(m,T,y0,wide=1.15,off=-.045):
    ys=np.linspace(y0,2.70,14);P=np.stack([T.at(y,np.linspace(-wide,wide,17),off) for y in ys]);grid(m,P,wtrunk(P.reshape(-1,3)),N_(.90))
    # button strip
    Q=np.stack([T.at(y,T.th(y,np.array([-.075,0,.075])),off+.012) for y in ys]);grid(m,Q,wtrunk(Q.reshape(-1,3)),N_(.93))
def collar(m,T,col=.95,rx=.415,rz=.485,drop=2.27,spread=.60,lift=.03,reach=(.66,.70),side=2.80):
    kb=bone('chest')*.55+bone('neck')*.45;ph=np.linspace(.14,2*np.pi-.14,45);c=np.cos(ph);yt=2.965-.165*(.5+.5*c)**1.2;ctr=np.stack([0*ph+NK[0],yt,0*ph+NK[1]],1)
    band=np.stack([np.stack([rx*k*np.sin(ph),yt+dy,NK[1]+rz*k*c],1) for dy,k in((-.36,1.10),(-.18,1.03),(0.,1.),(.0,.95),(-.2,.93))]);b2=np.concatenate([band[:,-1:],np.stack([np.stack([0*band[:,0,0],band[:,0,1]-.012,band[:,0,2]+.006],1)],1),band[:,:1]],1);grid(m,band,kb,N_(col*.97),out_=np.stack([ctr]*5));grid(m,b2,kb,N_(col*.95),out_=np.stack([ctr[:3]]*5)*[0,1,1])
    # the leaf folds over the band and ends in two points in front
    a=np.minimum(ph,2*np.pi-ph);sd=np.where(ph<np.pi,1.,-1.);k=np.clip((a-.14)/(np.pi-.14),0,1);low=spread+(np.pi-spread)*k**.93;yl=drop+(side-drop)*(1-np.exp(-(k/.20)**1.35));rows=[]
    for u in np.linspace(0,1,6):
        x0,z0=rx*1.005*np.sin(ph),NK[1]+rz*1.005*c;rl=np.array(reach);x1,z1=sd*rl[0]*np.sin(low),NK[1]+rl[1]*np.cos(low);tr=T.at(yl,sd*np.abs(T.th(yl,np.minimum(np.abs(x1),.9))),lift);fr=np.clip((1.35-low)/.5,0,1);z1=z1*(1-fr)+np.maximum(tr[:,2]+.012,z1*.0+tr[:,2]+.012)*fr
        q=u**.85;b=np.sin(np.pi*np.minimum(1,u*1.05))*.045;x=x0+(x1-x0)*q+b*np.sin(ph);z=z0+(z1-z0)*q+b*c;y=yt+.035*np.sin(np.pi*min(1,u*3.2))*(u<.32)+(yl-yt)*q**1.05;rows.append(np.stack([x,y,z],1))
    L=np.array(rows);cl=N_(col)[None]*np.repeat(np.linspace(1.,.965,6),45)[:,None];grid(m,L,kb,cl,out_=np.stack([ctr-[0,.5,0]]*6));E=np.stack([L[-1],L[-1]-(L[-1]-ctr)*[.05,0,.05]-[0,-.03,0]]);grid(m,E,kb,N_(col*.6),out_=np.stack([ctr+[0,1.5,0]]*2))
def tie(m,T,ye,col,w=1.,off=-.02,xo=None):
    kb=wtrunk(np.array([[0,2.2,.8]]))[0];K=[];z0=T.at(2.50,0.,off)[2]
    for y,hw,d in((2.735,.10,.00),(2.725,.150,.075),(2.64,.150,.115),(2.53,.122,.120),(2.435,.092,.095),(2.415,.078,.03)): zz=.675+(2.73-y)*.16;K.append([[x*hw*w,y,zz+d*(1-abs(x)**2.4)] for x in np.linspace(-1,1,9)])
    grid(m,np.array(K),kb,np.outer(np.repeat([.75,1.,1.,.97,.90,.6],9),col),out_=np.array(K)*[1,1,0]);ys=np.r_[np.linspace(2.45,ye+.55,8),np.linspace(ye+.42,ye,5)];P=[]
    for i,y in enumerate(ys):
        h=np.interp(y,[ye,ye+.6,1.6,2.45],[.150,.160,.128,.080])*w
        if xo is not None: h=min(h,max(.012,xo(y)+.012))
        z=T.at(y,0.,off)[2]+.13*sm(2.05,2.45,y);dn=sm(ye+.50,ye,y)*.085;P.append([[x*h,y,z+.030-dn+.034*(1-abs(x)**1.6)+.02*(i==0)] for x in np.linspace(-1,1,7)])
    P=np.array(P);sh=np.repeat(np.r_[.62,.85,np.ones(len(ys)-2)],7);grid(m,P,wtrunk(P.reshape(-1,3)),np.outer(sh,col),out_=P*[1,1,0])
def ribbon(m,T,col):
    kb=bone('chest')*.8+bone('neck')*.2;y=2.47;z=T.at(y,0.,0.)[2]+.07;bb=lambda c_,s_,cc,b=.8,R=None:box(m,c_,s_,kb,cc,R=R,bev=b,uv=W1)
    for s in(-1,1): bb([s*.19,y,z-.01],[.32,.21,.11],np.asarray(col),.62,axr(np.array([0,0,1.]),s*.16));bb([s*.085,y-.23,z-.03],[.095,.34,.04],np.asarray(col)*.88,.5,axr(np.array([0,0,1.]),s*.20))
    bb([0,y,z+.025],[.12,.14,.13],np.asarray(col)*.85,.7)
def crest(pic,x,y,k=.85):
    qx,qy=pic.px(x),pic.py(y);w=17*k;S=[(-w,-20*k),(w,-20*k),(w,6*k),(0,25*k),(-w,6*k)];im=pic.im
    poly(im,[(qx+a*1.34,qy+b*1.28) for a,b in S],N_(.70));poly(im,[(qx+a,qy+b) for a,b in S],B_(.55));M=np.zeros((TH,2*TW),np.uint8);cv2.circle(M,(int(qx*16),int((qy-4*k)*16)),int(10*k*16),255,-1,cv2.LINE_AA,4);cv2.circle(M,(int((qx+5*k)*16),int((qy-6*k)*16)),int(8.6*k*16),0,-1,cv2.LINE_AA,4);im[:]=im*(1-M[...,None]/255)+N_(.80)*(M[...,None]/255);poly(im,[(qx-w+3,qy+8*k),(qx-4*k,qy+4*k),(qx+4*k,qy+9*k),(qx+w-3,qy+5*k),(qx+w-3,qy+8*k),(qx,qy+22*k)],N_(.50))
# ---- blazer
def blazer(f,knot='tie'):
    H=f.H;m=Mesh();HY=-2.42;T=Trunk([(HY,1.245,1.03,.95,.10,2.35),(-2.02,1.205,1.01,.91,.10,2.35),(-1.40,1.15,.97,.82,.10,2.4),(-.65,1.065,.94,.64,.08,2.45),(.05,1.03,.95,.54,.06,2.5),(.75,1.05,.95,.58,.04,2.55),(1.35,1.10,.92,.64,.02,2.6),(1.80,1.15,.84,.66,.01,2.5),(2.08,1.175,.73,.66,.01,2.35),(2.25,1.15,.63,.62,.02,2.2),(2.37,1.02,.57,.57,.03,2.1),(2.50,.80,.51,.52,.05,2.),(2.64,.58,.47,.46,.08,2.),(2.80,.46,.42,.42,.10,2.)])
    pic=Pic();VB,LB=.62,-.62   # where the V starts, where the lower edges part
    def xo(y,side):
        up=.50*(np.clip((y-VB)/(2.62-VB),0,1))**.92;q=np.clip(HY+.34-y,0,.3399);lo=.13*np.clip((LB-y)/(LB-HY),0,1)**1.8+(.34-(.1156-q*q)**.5)*.9;mid=sm(VB+.28,VB,y)*sm(LB-.30,LB+.05,y);return float(up+lo-(.075 if side>0 else .0)*mid)
    yb=lambda x,th:HY;yt=lambda th:2.63+.19*sm(.55,2.2,th)
    # painted details
    for s in(-1,1):
        pic.line([(s*.60,1.55),(s*.63,.6),(s*.66,-.45)],A_(.42),1.5,k=.7);pic.line([(s*.99,-.66),(s*.50,-.61)],A_(.30),2.6);pic.shade([(s*.98,-.92),(s*.50,-.88)],7,.22)
        pic.shade([(s*1.02,1.75),(s*1.00,.4),(s*1.02,-1.2)],16,.30);pic.shade([(s*1.02,1.75),(s*1.00,.4),(s*1.02,-1.2)],16,.30,1);pic.line([(s*.62,1.9),(s*.66,.7),(s*.70,-1.9)],A_(.55),1.3,1,k=.55)
    pic.line([(0,2.6),(0,HY-.1)],A_(.42),1.7,1,k=.8);pic.line([(0,-.95),(0,HY-.1)],A_(.18),3.,1);pic.line([(.42,1.52),(.86,1.60)],A_(.36),2.2);crest(pic,.565,1.12,.86)
    for s in(1,-1):
        P=panel(T,s,xo,yb,yt,off=.012 if s>0 else 0.);p=P.reshape(-1,3);grid(m,P,wtrunk(p),(1.,1.,1.),BX);hem(m,P,None,A_(1.));E=P[:,0];n=(E-[0,0,.08])*[1,0,1];n/=np.linalg.norm(n,axis=1,keepdims=True);Q=np.stack([E,E-n*.05],1);q=Q.reshape(-1,3);grid(m,Q,wtrunk(q),A_(.55),out_=np.repeat(E+np.array([s*.3,0,0]),2,0).reshape(Q.shape))
        # lapel: starts at the button, widest at the notch
        N=16;C=6;Lp=np.zeros((N,C,3))
        for i,t in enumerate(np.linspace(0,1,N)):
            y=VB-.04+(2.02-VB)*t;x0=max(0,xo(y,-1));w=.46*np.sin(np.pi/2*min(1,t*1.02))**.85+.02
            for j,u in enumerate(np.linspace(0,1,C)):
                yy=y+.30*(1-u)*sm(.62,1.,t)-.02*u;o=(.040,.052,.052,.046,.036,.004)[j];x=max(0,xo(yy,-1))-.012+(w*u if u<.99 else w);Lp[i,j]=T.at(yy,s*T.th(yy,x),o)
        sh=np.tile([.98,1.,1.,1.,.96,.42],N);grid(m,Lp,wtrunk(Lp.reshape(-1,3)),np.outer(sh,A_(1.)))
        ed=Lp[:,-2:,:];pic.shade([(q_[0],q_[1]) for q_ in Lp[::3,-1]],6,.28)
        top=np.stack([Lp[-1],Lp[-1]-[0,.03,.05]]);grid(m,top,wtrunk(top.reshape(-1,3)),A_(.40),out_=top-[0,1,0])
        # flap pocket and button
        F=np.array([[T.at(y,s*T.th(y,x),o) for x in np.linspace(.50,.985,8)] for y,o in((-.60,.004),(-.605,.030),(-.72,.036),(-.845,.036),(-.855,.004))]);F[:,:,1]+=np.linspace(.03,-.02,8)[None];grid(m,F,wtrunk(F.reshape(-1,3)),np.outer(np.repeat([.8,1.02,1.,.98,.4],8),A_(1.)))
    # collar round the neck, lying on the shoulders
    g=np.linspace(-1,1,33);R=[];th0=T.th(2.30,.60)
    for u,(yy,o,k) in zip(np.linspace(0,1,6),((2.82,.03,0.),(2.875,.045,.10),(2.86,.07,.30),(2.76,.075,.55),(2.64,.062,.80),(2.54,.012,1.))):
        r=[]
        for q in g:
            a=abs(q);th=(1. if q>=0 else -1.)*(np.pi-(np.pi-th0)*a);yb_=2.50-.23*sm(.45,1.,a);yn=2.80-.25*sm(.50,1.,a);y=yn+(yb_-yn)*k+(.05*np.sin(np.pi*min(1,k*2.2)) if k<.45 else 0.)*(1-sm(.7,1.,a));A=T.at(min(y,2.80),th,o)
            if y>2.62: rr=.47+.30*(k);A2=np.array([rr*np.sin(th),y,.12+(rr+.05)*np.cos(th)]);z=sm(2.60,2.80,y);A=A*(1-z)+A2*z;A[1]=y
            r.append(A)
        R.append(r)
    R=np.array(R);grid(m,R,wtrunk(R.reshape(-1,3)),np.outer(np.repeat([.6,.95,1.,1.,.98,.42],33),A_(1.)),out_=R*0+np.array([0,1.6,.1]))
    for e in(0,-1): E=R[:,e];Q=np.stack([E,E-[0,.03,.04]],1);grid(m,Q,wtrunk(Q.reshape(-1,3)),A_(.45),out_=Q-[sgn(E[0,0])*.0,.5,-1])
    for y in(.52,-.38): c=T.at(y,-T.th(y,.035),.014);disc(m,c,[0,0,1],.066,.030,wtrunk(c[None])[0],N_(.42)+B_(.10))
    shirt(m,T,.35,1.0);collar(m,T,lift=.052,drop=2.33,spread=.50,reach=(.545,.60),side=2.86)
    if knot=='tie': tie(m,T,VB-.02,B_(.95),xo=lambda y:xo(y,-1))
    else: ribbon(m,T,B_(1.))
    sleeve(m,H,A_(1.),[(0,.372),(.12,.368),(.30,.335),(.5,.306),(.7,.288),(.9,.266),(1.,.260)],BX,cuff=(.225,.93,1.005,N_(.92)))
    for s in 'LR':
        a,b=H[B['fore'+s]],H[B['hand'+s]];sg_=1 if s=='L' else -1
        for k in(.80,.86): c=a+(b-a)*k+np.array([sg_*.262,0,-.09]);disc(m,c,[sg_,0,-.35],.034,.018,bone('fore'+s),N_(.42)+B_(.08),8)
    return m,pic.out(),T
# ---- vest over a white shirt
def vest(f):
    H=f.H;m=Mesh();HY=-1.30;T=Trunk([(HY-.35,1.12,.93,.74,.10,2.35),(-.95,1.045,.92,.66,.09,2.4),(-.35,.975,.92,.57,.08,2.45),(.25,.955,.93,.53,.06,2.5),(.85,.98,.93,.56,.04,2.55),(1.35,1.02,.90,.61,.02,2.6),(1.80,1.055,.81,.63,.01,2.45),(2.08,1.075,.71,.63,.01,2.3),(2.25,1.07,.61,.59,.02,2.2),(2.36,.97,.56,.55,.03,2.1),(2.50,.77,.50,.50,.05,2.),(2.64,.57,.47,.45,.08,2.),(2.80,.46,.42,.42,.10,2.)])
    pic=Pic(seed=27);VB,LB=1.02,-.82
    def xo(y,side):
        up=.47*(np.clip((y-VB)/(2.62-VB),0,1))**.85;lo=.33*np.clip((LB-y)/(LB-HY+.26),0,1.1)**1.1;mid=sm(VB+.25,VB,y)*sm(LB-.12,LB+.05,y);return float(up+lo-(.07 if side>0 else 0.)*mid)
    yb=lambda x,th:HY-.26*np.clip(1-(x-.33)/.46,0,1)*(th<1.35);yt=lambda th:2.63+.17*sm(.55,2.2,th)
    for s in(-1,1):
        pic.line([(s*.50,1.35),(s*.53,.3),(s*.58,-1.2)],A_(.50),1.5,k=.75);pic.line([(s*.55,1.6),(s*.56,.4),(s*.62,-1.2)],A_(.55),1.4,1,k=.6);pic.shade([(s*.93,1.7),(s*.90,.3),(s*.98,-1.1)],16,.30);pic.shade([(s*.93,1.7),(s*.90,.3),(s*.98,-1.1)],16,.30,1)
        pic.shade([(s*.86,-.66),(s*.40,-.60)],5,.25)
    pic.line([(0,2.6),(0,HY-.3)],A_(.52),1.5,1,k=.7)
    for s in(1,-1):
        P=panel(T,s,xo,yb,yt,off=.012 if s>0 else 0.);grid(m,P,wtrunk(P.reshape(-1,3)),(1.,1.,1.),BX);hem(m,P,None,A_(1.));E=P[:,0];n=(E-[0,0,.08])*[1,0,1];n/=np.linalg.norm(n,axis=1,keepdims=True);Q=np.stack([E,E-n*.05],1);grid(m,Q,wtrunk(Q.reshape(-1,3)),A_(.55),out_=np.repeat(E+np.array([s*.3,0,0]),2,0).reshape(Q.shape))
        # a stitched edge along the V
        ys=np.linspace(VB+.06,2.60,14);V=np.array([[T.at(y,s*T.th(y,max(0,xo(y,-1))+d),o) for d,o in((-.006,.004),(.0,.024),(.055,.026),(.062,.006))] for y in ys]);grid(m,V,wtrunk(V.reshape(-1,3)),np.outer(np.tile([.6,1.03,1.02,.55],14),A_(1.)))
        # welt pocket
        F=np.array([[T.at(y,s*T.th(y,x),o) for x in np.linspace(.42,.84,7)] for y,o in((-.50,.004),(-.505,.026),(-.60,.028),(-.61,.004))]);F[:,:,1]+=np.linspace(.0,-.045,7)[None];grid(m,F,wtrunk(F.reshape(-1,3)),np.outer(np.repeat([.6,1.03,1.,.40],7),A_(1.)))
    for y in(.90,.36,-.18,-.70): c=T.at(y,-T.th(y,.035),.014);disc(m,c,[0,0,1],.058,.026,wtrunk(c[None])[0],N_(.34))
    c=np.array([[T.at(y,T.th(y,x),o) for x in(.46,.60,.74,.88)] for y,o in((1.50,.002),(1.495,.028),(1.37,.028),(1.365,.002))]);grid(m,c,wtrunk(c.reshape(-1,3)),np.outer(np.repeat([.5,1.,1.,.4],4),N_(.40)))
    shirt(m,T,.75,1.0);collar(m,T,lift=.060);tie(m,T,VB-.02,B_(.95),.92,xo=lambda y:xo(y,-1));sleeve(m,H,N_(.88),[(0,.335),(.12,.338),(.30,.315),(.5,.288),(.7,.272),(.86,.262),(.93,.228)],None,cap=.185,end=.935,wr=.026,seed=9,cuff=(.232,.915,1.02,N_(.92)))
    return m,pic.out(),T
# ---- pleated skirt over tights
def tube_leg(m,H,R,col,box_=None,n=20,shin=None,crease=0.,seed=3,wr=0.,y0=None,brk=0.):
    """R: height, half width, depth in front, depth behind, shift in z"""
    r=np.array(sorted(R),float);g=[PC(r[:,0],r[:,k]) for k in range(1,5)]
    for s,sg_ in(('L',1),('R',-1)):
        A,K,F_=H[B['thigh'+s]],H[B['shin'+s]],H[B['foot'+s]];cx=PC([F_[1]-.5,F_[1],K[1],A[1],A[1]+1.],[F_[0],F_[0],K[0],A[0],A[0]-.0*sg_+sg_*.0]);cz=PC([F_[1]-.5,F_[1],K[1],A[1],A[1]+1.],[F_[2],F_[2],K[2]*.75,A[2],A[2]]);ys=np.linspace(r[0,0],r[-1,0],38);P=np.zeros((len(ys),n+1,3))
        for i,y in enumerate(ys):
            a,f_,b,dz=[h_(y) for h_ in g];br=brk*np.exp(-((y-ys[0]-.22)/.20)**2)*np.sin((y-ys[0])*26)
            for j in range(n+1): t=2*np.pi*j/n;S,C=np.sin(t),np.cos(t);cr=crease*np.exp(-(((t+np.pi)%(2*np.pi)-np.pi)/.22)**2);P[i,j]=[cx(y)+a*S,y,cz(y)+dz+(f_+cr+br*(C>0))*C if C>0 else cz(y)+dz+(b+br*.4)*C]
        p=P.reshape(-1,3);ce=np.stack([cx(p[:,1]),p[:,1],cz(p[:,1])],1)
        if wr: nn=(p-ce)*[1,0,1];nn/=np.linalg.norm(nn,axis=1,keepdims=True);p=p+nn*(noise3(p*np.array([1.3,1.6,1.3]),7,seed)*wr)[:,None];P=p.reshape(P.shape);P[:,-1]=P[:,0];p=P.reshape(-1,3)
        k=sm(K[1]+.55,K[1]-.55,p[:,1])[:,None];h_=(.55*sm(A[1]-.9,A[1]+.2,p[:,1]))[:,None];Wt=(bone('thigh'+s)*(1-k)+bone('shin'+s)*k)*(1-h_)+bone('hips')*h_;cl=np.outer(1-.25*np.clip(-(p[:,0]-ce[:,0])*sg_/.4,0,1)*sm(K[1]-1.,A[1],p[:,1]),col);grid(m,P,Wt,cl,box_,out_=ce)
def pskirt(f,hemy=-4.02,NP=22):
    H=f.H;m=Mesh();im,g=blank(31,.02,False);y,x=np.mgrid[0:TH,0:2*TW];per=2*TW/NP
    # the check runs along the pleats: one wide dark block and a pair of thin lines to every pleat
    u=(x%per)/per;v=(y%78)/78;dk=lambda q,c,w:np.clip(1.4-np.abs(((q-c+.5)%1)-.5)/w,0,1);im*=(1-.42*np.clip(dk(u,.30,.19),0,1))[...,None];im*=(1-.42*np.clip(dk(v,.30,.20),0,1))[...,None]
    for c,w,k in((.80,.016,.85),(.90,.012,.60)):
        for q in(u,v): a=np.clip(1.6-np.abs(q-c)/w,0,1)[...,None]*k;im=im*(1-a*.55)+B_(.85)*(a*.55)
    im*=(1-.30*np.exp(-((1-u)/.10)**2)-.10*np.exp(-(u/.10)**2))[...,None];y1,y0=-.98,hemy;rows=11;sub=6;n=NP*sub;P=np.zeros((rows,n+1,3));UV=[];Wt=[]
    A=PC([y0,-3.0,-2.05,-1.45,y1],[1.56,1.38,1.12,1.03,.93]);D=PC([y0,-3.0,-2.05,-1.45,y1],[1.36,1.18,.89,.83,.75]);cz=.12
    for i,t in enumerate(np.linspace(0,1,rows)):
        yy=y1+(y0-y1)*t;amp=.012+.095*t**1.1
        for j in range(n+1):
            k=(j%sub)/sub;th=2*np.pi*(j//sub+(.0,.24,.48,.72,.93,.985)[j%sub])/NP if j<n else 2*np.pi;saw=(.0,.35,.65,.88,1.,.18)[j%sub] if j<n else 0.;r=amp*(saw-.55);S,C=np.sin(th),np.cos(th);P[i,j]=[(A(yy)+r)*S,yy+.03*np.sin(j*1.7)*t*0,cz+(D(yy)+r)*C];UV.append([th/(2*np.pi),.012+.976*t]);b=.70*sm(.0,1.,t);q=np.clip(.5+S*1.2,0,1);Wt.append(bone('hips')*(1-b)+b*(q*bone('thighL')+(1-q)*bone('thighR')))
    grid(m,P,np.array(Wt),(1.,1.,1.),uv=np.array(UV));p=P.reshape(-1,3);t=quads(np.array([[i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1] for i in range(rows-1) for j in range(n)]));nr=normals(p,t)
    if (nr*(p-[0,0,cz])*[1,0,1]).sum()>0: t=t[:,::-1];nr=-nr
    m.add(p,WU(len(p)),np.array(Wt),A_(.18),t,nr);tights(m,f);return m,fin(im,g)
def tights(m,f):
    tube_leg(m,f.H,[(-7.75,.235,.26,.27,.02),(-7.3,.245,.255,.30,.0),(-6.5,.315,.30,.38,-.02),(-5.7,.375,.345,.44,-.03),(-5.0,.365,.37,.39,.0),(-4.55,.365,.40,.34,.0),(-4.0,.405,.42,.39,.0),(-3.2,.475,.48,.47,.0),(-2.4,.53,.53,.55,.0)],N_(.034),n=18)
# ---- trousers
def trousers(f):
    H=f.H;m=Mesh();bx=(-1.75,1.75,-8.1,-.85);pic=Pic(bx,seed=34,grain=.03);an=-7.62
    for s in(-1,1):
        for b in(0,1): pic.line([(s*.60,-1.6),(s*.78,-3.),(s*.95,-4.55),(s*1.10,-6.),(s*1.29,-7.9)],A_(1.12 if not b else 1.0)*np.array([1,0,0]),1.4,b,k=.55);pic.shade([(s*.68,-1.6),(s*.86,-3.),(s*1.03,-4.55),(s*1.18,-6.),(s*1.37,-7.9)],4,.14,b)
        pic.shade([(s*.10,-2.2),(s*.42,-2.9),(s*.70,-4.6)],14,.34);pic.shade([(s*.10,-2.2),(s*.42,-2.9),(s*.70,-4.6)],14,.34,1);pic.line([(s*.92,-1.25),(s*1.10,-2.0)],A_(.45),1.6,k=.8)
    pic.line([(0,-1.0),(0,-2.4)],A_(.45),1.6);pic.line([(0,-1.0),(0,-2.6)],A_(.45),1.6,1);PV=Trunk([(-2.62,.10,.16,.20,.06,2.0),(-2.50,.34,.34,.42,.06,2.0),(-2.32,.82,.58,.62,.07,2.1),(-2.12,1.02,.72,.72,.08,2.25),(-1.8,1.06,.79,.72,.08,2.35),(-1.3,1.00,.80,.60,.09,2.35),(-.95,.95,.78,.52,.09,2.35)])
    P=np.stack([PV.at(y,np.linspace(-np.pi,np.pi,37)) for y in np.r_[-2.62,-2.54,np.linspace(-2.45,-.95,14)]]);p=P.reshape(-1,3);k=np.clip(.5+p[:,0]*1.3,0,1)[:,None];b=(.65*sm(-1.3,-2.4,p[:,1]))[:,None];grid(m,P,bone('hips')*(1-b)+b*(bone('thighL')*k+bone('thighR')*(1-k)),A_(1.),bx)
    tube_leg(m,H,[(an,.355,.42,.36,.05),(an+.5,.350,.375,.36,.03),(-6.2,.375,.375,.40,.0),(-5.2,.405,.41,.42,.0),(-4.5,.430,.45,.42,.0),(-3.6,.495,.50,.50,.0),(-2.9,.590,.57,.58,.0),(-2.5,.625,.60,.62,.0),(-2.1,.560,.60,.62,.0),(-1.75,.44,.50,.52,.0)],A_(1.),bx,n=22,crease=.03,wr=.022,brk=.022,seed=12);return m,pic.out()
# ---- school rucksack with padded straps
def pack(f,T,fat=0.):
    m=Mesh();cb=bone('chest')*.70+bone('spine')*.30;cy=.75;bz=-.66-fat;bx=lambda c,s,col,b=.42,R=None:box(m,c,s,cb,col,R=R,bev=b,uv=W1)
    bx([0,cy,bz-.36],[1.62,2.35,.72],A_(.95),.40);bx([0,cy-.38,bz-.74],[1.34,1.20,.34],A_(1.05),.36);bx([0,cy+.62,bz-.70],[1.30,.50,.20],B_(.95),.45);bx([0,cy+.235,bz-.905],[1.16,.045,.05],N_(.03),.5);bx([0,cy-.62,bz-.905],[1.10,.085,.03],N_(.82),.4);bx([0,cy+.90,bz-.72],[1.36,.05,.08],N_(.03),.5)
    for s in(-1,1): bx([s*.80,cy-.45,bz-.42],[.20,.95,.50],B_(.8),.5)
    tube(m,[[.42,cy+.21,bz-.95],[.44,cy+.05,bz-.97]],.014,cb,N_(.5),5,uv=W1);tube(m,[[-.20,cy+1.12,bz-.18],[-.13,cy+1.36,bz-.16],[.13,cy+1.36,bz-.16],[.20,cy+1.12,bz-.18]],.045,cb,A_(.7),6,uv=W1)
    for s in(-1,1):   # strap: wide and padded over the shoulder, a buckle, then a thin band back to the bag
        pts=[]
        def lay(x,z):   # height of the shoulder above a point
            lo,hi=1.6,2.80
            for _ in range(30):
                y=(lo+hi)/2;a_,f_,b_,c_,n_=T.prof(y);d_=f_ if z>c_ else b_;ins=abs(x/a_)**n_+abs((z-c_)/d_)**n_<1
                lo,hi=(y,hi) if ins else (lo,y)
            return lo
        for y,x in((1.35,.60),(1.75,.66),(2.05,.71)): th=np.pi-T.th(y,x);pts.append((T.at(y,s*th,.055+fat),T.at(y,s*th,0.)))
        for x,z in((.745,-.36),(.76,-.10),(.77,.16),(.78,.38)): y=lay(x,z);pts.append((np.array([s*x,y+.055+fat,z]),np.array([s*x,y-.05,z*.72])))
        for y,x in((2.02,.79),(1.70,.80),(1.30,.80),(.95,.805),(.70,.82)): th=T.th(y,x);pts.append((T.at(y,s*th,.055+fat),T.at(y,s*th,0.)))
        C=np.array([a for a,_ in pts]);N=C-np.array([b for _,b in pts]);N/=np.linalg.norm(N,axis=1,keepdims=True);t=np.linspace(0,1,len(C));u=np.linspace(0,1,30);C=np.stack([PC(t,C[:,k])(u) for k in range(3)],1);N=np.stack([PC(t,N[:,k])(u) for k in range(3)],1);N/=np.linalg.norm(N,axis=1,keepdims=True);P=[]
        for i in range(30):
            d=C[min(i+1,29)]-C[max(i-1,0)];d/=np.linalg.norm(d);b=np.cross(d,N[i]);b/=np.linalg.norm(b);w=.135*(1-.28*sm(.80,1.,u[i]));h=.055*(1-.4*sm(.85,1.,u[i]));P.append([C[i]+b*w*np.cos(a)*(1-.0*0)+N[i]*h*np.sin(a)*(1.) for a in np.linspace(0,2*np.pi,13)])
        P=np.array(P);S_=np.abs(np.cos(np.linspace(0,2*np.pi,13)));grid(m,P,cb,np.outer(np.tile(.72+.28*(1-S_**6),30),B_(1.)),out_=np.repeat(C,13,0));bx(C[-1]+N[-1]*.012,[.22,.17,.10],N_(.035),.3)
        q=[T.at(y,s*T.th(y,x) if x is not None else s*th,.035+fat) for y,x,th in((.60,.84,0),(.30,.88,0),(.0,None,1.25),(-.20,None,1.75),(-.28,None,2.3))];tube(m,q,.036,cb,B_(.75),6,uv=W1);e=T.at(.12,s*T.th(.12,.80),.05+fat);tube(m,[C[-1]-[0,.06,0],e],.030,cb,B_(.8),6,uv=W1)
    return m,None
if __name__=='__main__':
    f=Fit();todo=sys.argv[1:];want=lambda n:not todo or n in todo
    def save(name,tag,r,rough=.85):
        x={'rough':rough}
        if r[1] is not None: x['tex']=name+'.webp'
        out(name,[(tag,r[0])],r[1],None,f.y0,f.k,x)
    if want('vest'): save('c_uniform','t',vest(f),.80)
    if want('blazer'): save('c_uniform2','t',blazer(f),.78);save('c_uniform3','t',blazer(f,'ribbon'),.78)
    if want('skirt'): save('c_uskirt','p',pskirt(f),.82)
    if want('slacks'): save('c_slacks','p',trousers(f),.80)
    if want('bag'): T=blazer(f)[2];save('b_basic_s','b',pack(f,T,.02),.72);save('b_basic','b',pack(f,T,.16),.72)
