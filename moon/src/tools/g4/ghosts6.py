# the ghosts of the hospital (chapter 3): python3 ghosts6.py nurse xray surg surgb doll morg wheel
from ghosts5 import *
from ghosts5 import _g
def jt(H,n): return np.array(H[B[n]],float)
def ell(c,r,n=10,m=8):
    """points, uv and squares of an ellipsoid"""
    P=[];q=[]
    for i in range(m+1):
        a=i/m*np.pi
        for j in range(n): b=j/n*2*np.pi;P.append([c[0]+r[0]*np.sin(a)*np.sin(b),c[1]+r[1]*np.cos(a),c[2]+r[2]*np.sin(a)*np.cos(b)])
    for i in range(m):
        for j in range(n): q.append([i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n])
    return np.array(P),np.array(q)
def mk_nurse():
    """the night nurse: her neck has grown from looking round every curtain"""
    v,v2,H=figure('female',{'young':.75,'old':.25},GAUNT[:4]+FING+two('eyes/%s-eye-scale-incr',1.25)+two('eyes/%s-eye-height2-incr',1.1)+[('head/head-oval',.7),('mouth/mouth-scale-horiz-incr',.6)],SCREAM+[('mouth/mouth-scale-horiz-incr',1.2),('chin/chin-jaw-drop-incr',.7)],weight='min',neck=1.75)
    S,C,E_,D,h_,M=parts6();sk=(.70,.68,.63);lin=(.40,.385,.345);yw,y0,ny=base(v,H)
    nk=lambda p:np.array(lin)*(1-.45*ridge(noise3(p*[1,3.2,1],2.2,3)*1.2)[:,None]*np.clip((p[:,1:2]-ny)/1.2,0,1))
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.1));skin(S,v,v2,hand+fore>.62,handcol(lin,H,.6));eyeball(E_,v,v2,CELLS,1.06);grin(D,S,v,v2,hw=108,rise=54,n=22,L=(12,11),open=(12,34),shut=(4.6,5.8),col=(.62,.58,.45),jag=.12,gap=.08,seed=12)
    f=Face(sk,381);f.eyes(.92,(.10,.05,.07),1.15,1.2);f.lips((.42,.05,.06),.92,27,.4);f.nostrils(.8);f.folds(.55);f.veins(.55,16,(.16,.15,.24));f.brows((.030,.026,.026),.75,-6);f.scalp((.014,.012,.013),1094);u=np.clip(f.d/108,0,1.1);f.mix(np.exp(-((f.X-(1273-54*u**1.7))/8)**2)*(f.d<110),(.18,.04,.05),.85);f.tears(.55,4,(.05,.03,.035),(60,150),(2,5));f.mix(np.exp(-(((f.X-1232)/20)**2+((f.d-70)/20)**2)**1.5),(.62,.24,.26),.30)
    bx=(-3.2,3.2,y0+.5,ny+.4);cl=Cloth(bx,383,col=(.66,.665,.62));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2
    cl.line((0,ny),(0,y0),(.40,.40,.36),4,0,.9);[cl.dot((.10,ny-1.0-i*.78),8,(.50,.50,.46)) for i in range(8)]
    for sx in(-1,1): cl.line((sx*.45,yw+1.6),(sx*1.15,yw+1.6),(.44,.44,.40),4,0,.9)
    cl.mix((np.abs(y-(bx[3]-yw-.35)/(bx[3]-bx[2]))<.018)*1.,(.50,.51,.47),.9);cl.damp(.30,(.52,.46,.34));cl.spots(46,(.34,.29,.17),.5,(8,70));cl.spots(9,(.13,.10,.075),.55,(14,50));cl.drips(40,(.42,.36,.24),.5,(.0,.6),(80,420),(2,7))
    sf,_=topwear(C,v,H,cl,off=.17,amp=.09,cut=.7,rk=.10,sleeve=.45);rp,rq,rw,rs=robe(sf,yw+.4,y0+2.6,.66,20,112,.03,.20,9,5,-.05,legw=.85);dress(C,rp,rq,rw,cl);collar(C,v,H,(.66,.66,.62),r0=.60,dr=.20,h=.22,gap=.34);skin(C,v,v2,(leg>.6)&(v[:,1]<yw-3.6)&(v[:,1]>y0+.3),lambda p:np.array([.46,.455,.42])*(1+.22*noise3(p,3.2,7))[:,None]);shoe(C,v,(.52,.52,.49),(.36,.35,.32),.10,.25)
    hd=v[(head>.6)&(np.arange(len(v))<NB)];hc=(hd.max(0)+hd.min(0))/2;R_=(hd.max(0)-hd.min(0))/2
    longhair(h_,v,H,solid_of(S,C),200,(1.1,1.9),75,0.,.10,(.09,.18),(.020,.018,.019),.03,.03,hl=1094,g=(0,.15,-1.),stiff=.55,seg=10,tips=.12);bun(h_,v,H,(hc[0],hc[1]+.30,hd[:,2].min()-.20),.46,(.022,.020,.021),5,76);longhair(h_,v,H,solid_of(S,C),26,(2.2,4.6),77,.2,.75,(.025,.06),(.018,.016,.017),.05,.10,hl=1090,tips=.12,seg=11)
    # the cap
    P=[];n1=17
    for k,(dy,dz) in enumerate(((0,0),(.20,.05),(.44,-.03))):
        for i in range(n1): a=(i/(n1-1)-.5)*2.5;r=1.04+(.05 if k else 0);P.append([hc[0]+R_[0]*r*np.sin(a),hc[1]+R_[1]*(1.0+.02)*np.cos(a*.86)+dy*(.55+.45*np.cos(a)),hc[2]+.34*np.cos(a)+dz-.10*abs(a)])
    P=np.array(P);q=np.array([[k*n1+i,k*n1+i+1,(k+1)*n1+i+1,(k+1)*n1+i] for k in range(2) for i in range(n1-1)]);co_=np.tile([.72,.72,.68],(len(P),1));co_[n1:2*n1]*=.80;C.both(P,LO,np.tile(bone('head'),(len(P),1)),co_,quads(q),k=.7)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['pin','pin'],seed=71),cl.done()),1.86,dict(skin=dict(r=.42))
def mk_xray():
    """what stays on the plate: a shadow with bones in it"""
    v,v2,H=figure('male',{'young':.7,'old':.3},GAUNT+FING,SCREAM+[('chin/chin-jaw-drop-incr',.9)],weight='min',neck=.40)
    S,C,E_,D,h_,M=parts6();yw,y0,ny=base(v,H);bx=(-3.4,3.4,y0-.1,ny+.6);cl=Cloth(bx,391,col=(.008,.013,.020));N_=cl.n;X=((np.mgrid[0:N_,0:N_][1]+.5)/N_*2);fr=X<1
    U_=lambda x,y,b:cl.at(x,y,b)
    G_=np.zeros((N_,N_),np.float32);O=np.zeros((N_,N_),np.float32);px=N_/2/(bx[1]-bx[0]);py=N_/(bx[3]-bx[2]);ch=jt(H,'chest');sp=jt(H,'spine');hp=jt(H,'hips');nk=jt(H,'neck')
    def bone_(a,b,w,k=1.,ends=1.5):
        for s in(0,1):
            A,B_=cl.at(a[0],a[1],s),cl.at(b[0],b[1],s);cv2.line(G_,A,B_,k,max(1,int(w*px)),cv2.LINE_AA);cv2.line(O,A,B_,1.,max(1,int(w*px*.45)),cv2.LINE_AA)
            for q in(A,B_): cv2.circle(G_,q,int(w*px*ends*.62),k,-1,cv2.LINE_AA)
    top=ny+.25;bot=hp[1]-.1
    for i in range(19): y=top-(top-bot)*i/18;[cv2.ellipse(G_,cl.at(0,y,s),(int(.21*px),int(.085*py)),0,0,360,.95,-1,cv2.LINE_AA) for s in(0,1)]
    for i in range(10):   # ribs
        y=ny-.42-i*.33;w=(.80+.42*np.sin(min(1,(i+1.5)/6)*np.pi*.62))*1.0;d=.34+.05*i
        for s in(0,1):
            for g in(-1,1):
                pts=[]
                for t in np.linspace(0,1,14): a=t*np.pi*.92;pts.append(cl.at(g*w*np.sin(a)**.8,y+.18*np.sin(a*.9)-d*t*1.1+.0,s))
                cv2.polylines(G_,[np.array(pts,np.int32)],False,.82-.04*i,max(2,int(.085*px)),cv2.LINE_AA)
    for g,sd in((-1,'R'),(1,'L')):
        a,b,c=jt(H,'arm'+sd),jt(H,'fore'+sd),jt(H,'hand'+sd);bone_([.12*g,ny-.28],[a[0],a[1]+.12],.11,.9);bone_(a,b,.17);bone_(b+[.06*g,0,0],c+[.05*g,0,0],.11);bone_(b-[.06*g,0,0],c-[.05*g,0,0],.09,.9)
        d=(c-b)/np.linalg.norm(c-b)
        for k in range(5): o=(k-2)*.10;p0=c+d*.10+np.array([o,0,0]);p1=c+d*.85+np.array([o*1.7,0,0]);p2_=c+d*1.75+np.array([o*2.1,0,0]);bone_(p0,p1,.055,.85,1.6);bone_(p1,p2_,.045,.8,1.7)
        t,s_,f_=jt(H,'thigh'+sd),jt(H,'shin'+sd),jt(H,'foot'+sd);bone_(t+[.10*g,0,0],s_,.23);bone_(s_,f_,.18);bone_(s_+[.16*g,-.1,0],f_+[.12*g,0,0],.08,.8);bone_(f_,[f_[0]+.02*g,y0+.12],.20,.8)
        for s in(0,1): cv2.ellipse(G_,cl.at(g*.46,hp[1]+.18,s),(int(.46*px),int(.52*py)),float(-28*g*(1 if not s else -1)),0,360,.70,-1,cv2.LINE_AA);cv2.ellipse(G_,cl.at(g*.36,hp[1]-.28,s),(int(.17*px),int(.16*py)),0,0,360,.05,-1,cv2.LINE_AA)
    k=cv2.GaussianBlur(G_,(0,0),3.2);e=cv2.GaussianBlur(G_,(0,0),15);k=k*(.80+.20*cl.n2)*(1-.25*cv2.GaussianBlur(O,(0,0),5));cl.mix(np.clip(e*.62,0,1),(.060,.12,.17),.8);cl.mix(np.clip(k,0,1),(.62,.80,.92),.95)
    sel=(head+neck<.35)|(v[:,1]<ny-.05)
    ids=(np.arange(len(v))<NB)&(v[:,1]<ny+.35);fs=[[i for i,_ in f] for f in F['body'] if len(f)==4 and all(ids[i] for i,_ in f)];ix=np.unique(fs);mp={a:b for b,a in enumerate(ix)};q=np.array([[mp[i] for i in f] for f in fs]);dress(C,v[ix],q,W[ix],cl,both=False)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.2),(.010,.016,.024),socket(1.5));teeth(S,v,v2,col=(.80,.92,1.0),jag=.25,gap=.12)
    f=Face((.30,.42,.52),393);f.im*=.55;dk=(.004,.008,.013)
    f.mix(np.exp(-((((f.X-1177)/22)**2+((f.d-47)/27)**2))**2.2),dk,1.);f.mix(np.exp(-(((f.X-1229)/17)**2+(f.d/(4+.42*np.clip(f.X-1212,0,40)))**2)**2),dk,1.);f.mix(np.exp(-((f.X-1273)/30)**4)*(f.d<62),(.42,.56,.66),.85)
    for i in range(-7,8): f.mul(np.exp(-((f.Y-i*8.2)/1.5)**2)*np.exp(-((f.X-1273)/27)**4),(.03,.05,.07))
    f.mul(np.exp(-((f.X-1273)/2.2)**2)*(f.d<62),(.02,.04,.06));f.mix(np.exp(-(((f.X-1222)/30)**2+((f.d-92)/16)**2)**2),dk,.85);f.mix(np.clip((f.d-104)/22,0,1),dk,.9);f.mix(np.clip((1105-f.X)/40,0,1),(.09,.15,.20),.6);f.mix(np.exp(-((f.X-1322)/14)**2)*(f.d<70),(.36,.50,.60),.6)
    eyeball(E_,v,v2,CELLS,.96,-.05)
    return [S,C,E_],v,H,(f.done(),f.normal(.6),eyepic('pin',seed=73),cl.done()),1.80,dict(skin=dict(r=.55,nm=None),body=dict(r=.6,nm=None))
def surg_(arms):
    v,v2,H=figure('male',{'young':.45,'old':.55},GAUNT[:4]+FING+two('eyes/%s-eye-scale-incr',1.0),SCREAM,weight='min',neck=.45)
    S,C,E_,D,h_,M=parts6();sk=(.62,.58,.52);lin=(.34,.31,.27);yw,y0,ny=base(v,H);bx=(-3.4,3.4,y0+.3,ny+.4);cl=Cloth(bx,401,col=(.115,.255,.215));cl.damp(.32,(.42,.40,.34));cl.spots(48,(.060,.115,.10),.55,(10,90));cl.spots(16,(.055,.040,.030),.6,(16,70),box=(.05,.45,.10,.55));cl.drips(60,(.055,.10,.09),.55,(.05,.5),(100,520),(2,8));glove=lambda p:np.array([.46,.44,.36])*(1-.45*np.clip((H[B['handL']][1]-p[:,1:2])/1.9,0,1))*(1+.10*noise3(p,5,2))[:,None]
    if arms:   # only a pair of arms, for the second and the third pair
        skin(S,v,v2,hand+fore>.86,glove);p,q,w=wear(v,None,(arm+fore>.62)&(hand<.35),lambda p:np.full(len(p),.13),1,4);p=folds(p,q,.08,7)
        for s in 'LR': p=rings(p,w,H,s,.11,ord(s))
        dress(C,p,q,w,cl);f=Face(sk,403);return [S,C],v,H,(f.done(),f.normal(),eyepic('milk',seed=75),cl.done()),1.84
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.0));skin(S,v,v2,hand+fore>.86,glove);eyeball(E_,v,v2,CELLS,1.06)
    f=Face(sk,403);f.eyes(1.0,(.13,.05,.055),1.35,1.35);f.folds(1.);f.folds(.7);f.veins(.6,20,(.22,.12,.14));f.brows((.14,.13,.12),.85,8);f.scalp((.10,.095,.09),1078)
    sf,_=topwear(C,v,H,cl,off=.19,amp=.11,cut=.7,rk=.11,wide=.10);rp,rq,rw,rs=robe(sf,yw+.4,y0+1.5,.56,22,112,.03,.24,8,5,-.08,legw=.85);dress(C,rp,rq,rw,cl);trousers(C,v,H,(.085,.19,.16),.13,.08);shoe(C,v,(.10,.20,.17),(.08,.15,.13),.16,.5)
    # mask: cloth tight over nose and mouth, sucked in between the teeth; cap over the skull
    U_={}
    for f_ in F['body']:
        for i_,t_ in f_: U_.setdefault(i_,(VT[t_][0]*1400,abs((1-VT[t_][1])*1400-723)))
    def patch(ins,off,sm,col,P_=C,p2=1):
        fs=[[i_ for i_,_ in f_] for f_ in F['body'] if len(f_)==4 and all(ins(i_) for i_,_ in f_)];ids=np.unique(fs);mp={a:b for b,a in enumerate(ids)};q=np.array([[mp[i_] for i_ in f_] for f_ in fs]);b=border(q);out=[]
        for x in(v,v2): p=evenedge(x[ids],q,18);p=smooth(p,q,sm,b,.6);out.append(p+normals(p,quads(q))*off)
        p,p_=out;wt=np.tile(bone('head'),(len(p),1));p,q,(wt,p_)=cc(p,q,[wt,p_],1);r=.030*ridge(noise3(p*[.6,2.4,1],3.0,5)*1.5);n=normals(p,quads(q));p=p+n*r[:,None];p_=p_+n*r[:,None];P_.both(p,LO,wt,np.array(col)*(1+.10*noise3(p,3,2)+.05*noise3(p,12,4)-.35*np.clip(r/.03,0,1))[:,None],quads(q),p_,k=.5);return p
    patch(lambda i_:i_ in U_ and head[i_]+neck[i_]>.5 and 1212<U_[i_][0]<1338 and U_[i_][1]<132,.075,16,(.135,.29,.245))
    hd=v[(head>.6)&(np.arange(len(v))<NB)];hc=(hd.max(0)+hd.min(0))/2;R_=(hd.max(0)-hd.min(0))/2;p,q=ell(hc+[0,.02,-.02],R_*np.array([1.10,1.09,1.08]),26,18);keep=p[:,1]>hc[1]+.30*R_[1]-.55*np.clip((hc[2]-p[:,2])/R_[2],0,1);q=np.array([f_ for f_ in q if keep[f_].all()]);p=p+normals(p,quads(q))*(.05*noise3(p,2.2,8)+.03*ridge(noise3(p,4,9)*1.4))[:,None];C.both(p,LO,np.tile(bone('head'),(len(p),1)),np.array([.12,.265,.225])*(1+.16*noise3(p,3,3))[:,None],quads(q),k=.5)
    # a lamp on the brow
    c=hc+np.array([0,.62*R_[1],R_[2]*1.02]);p,q=ell(c,(.17,.17,.10),12,8);C.add(p,LO,bone('head'),(.44,.45,.44),quads(q));p,q=ell(c+[0,0,.05],(.115,.115,.06),12,8);C.add(p,LO,bone('head'),(.92,.96,.88),quads(q))
    return [S,C,E_],v,H,(f.done(),f.normal(),eyepic(['red','pin'],seed=77),cl.done()),1.84,dict(skin=dict(r=.45))
def mk_surg():
    """the surgeon. One pair of hands was never enough"""
    return surg_(0)
def mk_surgb(): return surg_(1)
def mk_doll():
    """a rag doll as big as the child it belonged to"""
    v,v2,H=figure('female',{'child':1.},[('head/head-scale-horiz-incr',.6)],SCREAM,weight='max',neck=0.,curl=.15)
    S,C,E_,D,h_,M=parts6();yw,y0,ny=base(v,H);bx=(-2.8,2.8,y0+.2,ny+.5);cl=Cloth(bx,411,col=(.44,.12,.13));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2
    for i in range(9):
        for j in range(22): cv2.circle(cl.im,(int((j+.5*(i%2)+.4)/22*cl.n),int((i+.6)/9*cl.n)),8,(.62,.55,.42),-1,cv2.LINE_AA)
    g=np.random.default_rng(5)
    for (cx,cy,s,c) in((.6,yw-.6,.44,(.20,.26,.36)),(-.9,yw-2.2,.40,(.50,.42,.20)),(.3,yw-3.3,.46,(.22,.32,.22)),(-.2,yw+1.4,.32,(.36,.34,.30))):
        a,b=cl.at(cx-s,cy+s),cl.at(cx+s,cy-s);cv2.rectangle(cl.im,a,b,c,-1,cv2.LINE_AA);n_=9
        for k in range(n_):
            t=(k+.5)/n_
            for(p_,q_)in(((a[0]+(b[0]-a[0])*t,a[1]-6),(a[0]+(b[0]-a[0])*t,a[1]+7)),((a[0]+(b[0]-a[0])*t,b[1]-7),(a[0]+(b[0]-a[0])*t,b[1]+6)),((a[0]-6,a[1]+(b[1]-a[1])*t),(a[0]+7,a[1]+(b[1]-a[1])*t)),((b[0]-7,a[1]+(b[1]-a[1])*t),(b[0]+6,a[1]+(b[1]-a[1])*t))): cv2.line(cl.im,tuple(int(z) for z in p_),tuple(int(z) for z in q_),(.70,.66,.54),3,cv2.LINE_AA)
    cl.damp(.30,(.45,.40,.32));cl.spots(46,(.13,.085,.055),.55,(10,80));fab=(.52,.44,.33)
    weave=lambda p:np.array(fab)*(1+.06*np.sin(p[:,0]*46)*np.sin(p[:,1]*46)+.10*noise3(p,2.4,4)-.34*np.clip(noise3(p,1.3,9)*1.6-.3,0,1))[:,None]
    # limbs are stuffed tubes, tied at the joints
    p,q,w=wear(v,None,(arm+fore+hand>.55)|((leg+W[:,0]>.5)&(v[:,1]<yw+.2)),lambda p:np.full(len(p),.12),1,14);k=np.zeros(len(p))
    for n in('foreL','foreR','handL','handR','shinL','shinR','footL','footR'): k=np.maximum(k,np.exp(-(np.linalg.norm(p-jt(H,n),axis=1)/.42)**2) if n[0]!='h' else np.exp(-(np.abs(p[:,1]-H[B[n]][1])/.12)**2)*(np.abs(p[:,0]-H[B[n]][0])<.8))
    p=p-normals(p,quads(q))*(.10*k)[:,None];C.both(p,LO,w,weave(p)*(1-.45*k)[:,None],quads(q),k=.5)
    for g_,n in((1,'L'),(-1,'R')):   # mittens
        c_=jt(H,'hand'+n);d_=c_-jt(H,'fore'+n);d_/=np.linalg.norm(d_);p,q=ell(np.zeros(3),(.29,.50,.21),16,11);p=p+np.array([0,0,0]);up=-d_;x_=np.cross(up,[0,0,1.]);x_/=np.linalg.norm(x_);z_=np.cross(x_,up);p=c_+d_*.40+p@np.stack([x_,up,z_]);C.add(p,LO,bone('hand'+n),weave(p),quads(q));p,q=ell(np.zeros(3),(.12,.24,.12),10,7);p=c_+d_*.28+z_*.16+x_*(-.10)*g_+p@np.stack([x_,up,z_]);C.add(p,LO,bone('hand'+n),weave(p),quads(q));tube(C,[c_-d_*.02+(x_*np.cos(t)*.30+z_*np.sin(t)*.24) for t in np.linspace(0,2*np.pi,17)],.035,bone('hand'+n),(.50,.09,.08),5)
    sf,_=topwear(C,v,H,cl,off=.22,amp=.10,cut=.7,rk=.10,sleeve=.30,wide=.12);rp,rq,rw,rs=robe(sf,yw+.5,y0+2.0,1.05,20,112,.05,.36,9,5,-.10,legw=.7);dress(C,rp,rq,rw,cl);collar(C,v,H,(.62,.58,.48),r0=.62,dr=.34,h=.14,gap=.10)
    hd=v[(head>.6)&(np.arange(len(v))<NB)];hc=(hd.max(0)+hd.min(0))/2;R_=(hd.max(0)-hd.min(0))/2*np.array([1.16,1.02,1.10]);hc=hc+[0,.02,0];p,q=ell(hc,R_,44,30);wh=np.tile(bone('head'),(len(p),1))
    # the seam down the middle, cheeks, dirt
    sm_=np.exp(-((p[:,0]-hc[0])/.035)**2)*(p[:,2]>hc[2]-.2);n=normals(p,quads(q));p=p-n*(.035*sm_)[:,None]+n*(.03*noise3(p,2.0,3))[:,None];co_=weave(p)*(1-.40*sm_)[:,None];ck=np.exp(-(((np.abs(p[:,0]-hc[0])-.52*R_[0])/.17)**2+((p[:,1]-hc[1]+.22*R_[1])/.15)**2)**1.3)*(p[:,2]>hc[2]);co_=co_*(1-ck[:,None]*.75)+np.array([.46,.15,.14])*ck[:,None]*.75;C.add(p,LO,wh,co_,quads(q))
    on=lambda a,b,o=0.:hc+R_*np.array([np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)])*(1+o)
    # button eyes: one hangs on its thread
    def button(c,nrm,r,col):
        nrm=nrm/np.linalg.norm(nrm);u=np.cross([0,1,0],nrm);u/=np.linalg.norm(u);w_=np.cross(nrm,u);P=[];qq=[];m=22;prof=((0,.05),(.55,.045),(.62,.075),(.92,.075),(1.,.03),(1.,-.02))
        for a_,(rr_,h) in enumerate(prof):
            for j in range(m): t=j/m*2*np.pi;P.append(c+(u*np.cos(t)+w_*np.sin(t))*r*rr_+nrm*h)
        for a_ in range(len(prof)-1):
            for j in range(m): qq.append([a_*m+j,(a_+1)*m+j,(a_+1)*m+(j+1)%m,a_*m+(j+1)%m])
        P=np.array(P);qq=np.array(qq);t=quads(qq);nn=normals(P,t);t=t if (nn@nrm).mean()>0 else t[:,::-1];C.add(P,LO,bone('head'),np.tile(col,(len(P),1)),t)
        for(sx,sy)in((1,1),(1,-1),(-1,1),(-1,-1)): C.add(*(lambda e:(e[0],LO,bone('head'),(.006,.005,.005),quads(e[1])))(ell(c+u*sx*r*.24+w_*sy*r*.24+nrm*.055,(.032,.032,.02),7,5)))
        for d_ in(1,-1): tube(C,[c+u*r*.24+w_*d_*r*.24+nrm*.062,c+nrm*.10,c-u*r*.24-w_*d_*r*.24+nrm*.062],.016,bone('head'),(.55,.10,.09),5)
    a=on(.40,.16);button(a,a-hc,.27,(.035,.030,.034));b_=on(-.42,.13);h_b=b_+np.array([-.04,-.46,.10]);tube(C,[b_,b_+[0,-.05,.07],(b_+h_b)/2+[0,0,.06],h_b+[0,.2,.02]],.014,bone('head'),(.55,.10,.09),5);button(h_b,np.array([-.25,.10,1.]),.27,(.035,.030,.034));p,q=ell(b_-.02*(b_-hc),(.12,.10,.04),12,7);C.add(p,LO,bone('head'),(.012,.009,.008),quads(q))
    for k in range(7): t=k/7*2*np.pi;c_=b_+np.array([.15*np.cos(t),.13*np.sin(t),.02]);tube(C,[c_,c_+np.array([.07*np.cos(t),.07*np.sin(t),.02])],.010,bone('head'),(.55,.10,.09),4)
    # the mouth: a cut that is sewn up, and what is behind it when the thread gives way
    P=[];P2=[];n1,n2=33,7
    for i in range(n1):
        s=i/(n1-1)*2-1;a=s*.98;mid=-.42+.24*abs(s)**1.8
        for j in range(n2): e=j/(n2-1)*2-1;w_=(1-abs(s)**2.2);P.append(on(a,mid+e*.018*w_,.012));P2.append(on(a,mid+e*(.36 if e<0 else .20)*w_,.016-.03*(1-e*e)*w_))
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);t=quads(q);P=np.array(P);P2=np.array(P2);nn=normals(P2,t);t=t if nn[:,2].mean()>0 else t[:,::-1];D.add(P,LO,bone('head'),(.006,.003,.003),t,P2)
    for i in range(13):
        s=(i/12*2-1)*.90;a=s*.98;mid=-.42+.24*abs(s)**1.8;w_=(1-abs(s)**2.2);k_=[(on(a+.02,mid+.085,.02),on(a-.02,mid-.085,.02)),(on(a+.02,mid+.085+.20*w_,.02),on(a-.02,mid-.085-.36*w_,.02))]
        def th(e): d=e[1]-e[0];L_=np.linalg.norm(d);d/=L_;o=np.cross(d,[0,0,1]);o/=np.linalg.norm(o);zz=(e[0]+e[1])/2-hc;zz/=np.linalg.norm(zz);return np.array([e[0]-o*.020,e[0]+o*.020,(e[0]+e[1])/2+zz*.045+o*.020,(e[0]+e[1])/2+zz*.045-o*.020,e[1]+o*.020,e[1]-o*.020])
        A,B_=th(k_[0]),th(k_[1]);C.both(A,LO,bone('head'),(.50,.08,.075),quads(np.array([[0,1,2,3],[3,2,4,5]])),B_,k=.8)
    # hair of wool
    yarn=np.random.default_rng(8)
    for i in range(150):
        az=yarn.uniform(-np.pi,np.pi);fr_=abs(az)<1.05;el=yarn.uniform(.92,1.50) if fr_ else yarn.uniform(.1,1.4);p0=on(az,el,.01);sd=np.sign(p0[0]-hc[0]) or 1.;fr_=fr_ and i%3>0;L=yarn.uniform(.50,.78) if fr_ else yarn.uniform(1.5,2.6);pts=[p0]
        for k in range(9):
            q0=pts[-1];o=q0-hc;d=np.array([.05*sd,-1.,.25]) if fr_ else np.array([sd*(1.5 if p0[2]>hc[2] else .30) if k<4 else .06*sd,-1.,-.55 if p0[2]>hc[2] and k<5 else .10*np.sin(i+k)]);q1=q0+d/np.linalg.norm(d)*L/9;r=(q1-hc)/R_;m=np.linalg.norm(r)
            if m<1.05: q1=hc+(q1-hc)*1.05/m
            pts.append(q1)
        tube(C,pts,.052,bone('head')*.8+bone('chest')*.2,np.array([.30,.085,.035])*yarn.uniform(.6,1.25),5)
    f=Face(fab,413);return [C,D],v,H,(f.done(),f.normal(),eyepic('milk',seed=79),cl.done()),1.42,dict(body=dict(r=.95))
def mk_morg():
    """number 7: tied in the seven places, and covered with frost"""
    v,v2,H=figure('male',{'young':.35,'old':.65},GAUNT+FING+OLD[:3],SCREAM+[('mouth/mouth-scale-horiz-incr',.8),('chin/chin-jaw-drop-incr',1.)],weight='min',neck=.55)
    S,C,E_,D,h_,M=parts6();sk=(.46,.53,.57);lin=(.24,.30,.335);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.4));skin(S,v,v2,hand+fore>.52,lambda p:handcol(lin,H,.75)(p)*(1+.35*np.clip(noise3(p,6,5),0,1))[:,None]);skin(S,v,v2,(leg>.6)&(v[:,1]<y0+3.2),lambda p:np.array(lin)*(1-.55*np.clip((y0+.8-p[:,1:2])/.8,0,1))*(1+.25*noise3(p,3.5,6))[:,None]);eyeball(E_,v,v2,CELLS,1.0);teeth(S,v,v2,col=(.50,.49,.42),jag=.5);tongue(S,v,v2,(.045,.03,.04))
    f=Face(sk,421);f.eyes(1.,(.06,.07,.13),1.35,1.4);f.lips((.13,.12,.22),.92,24,1.);f.nostrils();f.folds(1.);f.veins(.85,30,(.10,.12,.26));f.brows((.50,.54,.56),.7,3);f.scalp((.26,.29,.31),1070,.7)
    fz=np.clip(f.noise(120)*.8+f.noise(300)*.8-.55,0,1);e=np.exp(-((f.X-1149)/16)**2)*(f.d<78)+np.exp(-((f.X-1190)/9)**2)*(f.d>22)*(f.d<74)+np.exp(-(((f.X-1262)/16)**2+(f.d/36)**2)**2)+.6*np.clip((1110-f.X)/40,0,1);f.mix(np.clip(fz*(.35+1.4*e),0,1),(.82,.90,.96),.92);f.h+=fz*e*1.4
    bx=(-3.2,3.2,y0,ny+.5);cl=Cloth(bx,423,col=(.56,.545,.46));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;cl.damp(.24,(.56,.52,.40));cl.spots(60,(.36,.32,.20),.5,(10,90));cl.spots(10,(.16,.14,.10),.5,(20,60));cl.mix(np.clip(cl.n3*.7+cl.n2*.6-.75,0,1),(.80,.88,.93),.8)
    sf,_=topwear(C,v,H,cl,off=.20,amp=.12,cut=.8,rk=.12,sleeve=.45,wide=.05);rp,rq,rw,rs=robe(sf,yw+.4,y0+2.4,.22,24,112,.03,.20,8,5,-.12,legw=.92);dress(C,rp,rq,rw,cl)
    # seven cords
    s3=sf;ty=[ny-.55,ny-1.5,yw+1.0,yw+.1]
    for y_ in ty:
        pts=[np.array(s3.at(y_+.05*np.sin(a*2),a,.07)) for a in np.linspace(0,2*np.pi,36)];wt=bone('chest') if y_>yw+.9 else bone('hips');tube(C,pts,.050,wt,(.46,.41,.28),6);k_=np.array(s3.at(y_,.35,.12));[tube(C,[k_,k_+np.array([.10*g,-.18,.05]),k_+np.array([.05*g,-.55,.04])],.040,wt,(.44,.39,.27),5) for g in(-1,1)]
    p_,q_=ell(np.array([0,0,0]),(1,1,1),30,2)
    for y_,l_ in((yw-1.2,.35),(yw-2.5,.60),(yw-3.6,.80)):
        k0=np.argmin(np.abs((yw+.4-(yw+.4-(y0+2.4))*rs)-y_));ring_=rp[(np.abs(rs-rs[k0])<1e-6)];c_=ring_.mean(0);pts=[c_+(q-c_)*1.03 for q in ring_[::4]]+[c_+(ring_[0]-c_)*1.03];wt=[]
        tube(C,pts,.048,bone('hips')*(1-l_)+l_*.5*(bone('thighL')+bone('thighR')),(.46,.41,.28),6)
    longhair(h_,v,H,solid_of(S,C),150,(1.4,2.8),81,.2,.30,(.05,.12),(.24,.27,.29),.03,.07,hl=1066,seg=10,tips=.10)
    # the label on the toe
    ft=v[(leg>.6)&(v[:,1]<y0+.35)&(v[:,0]>0)];c_=np.array([ft[:,0].mean()+.05,y0+.42,ft[:,2].max()-.12]);tube(C,[c_,c_+[.05,.12,.10],c_+[.09,-.08,.20]],.014,bone('footL'),(.44,.39,.27),4);l0=c_+np.array([.09,-.10,.22]);P=np.array([l0+[-.20,0,0],l0+[.20,0,0],l0+[.20,-.02,.52],l0+[-.20,-.02,.52]]);C.both(P,LO,bone('footL'),(.62,.55,.36),quads(np.array([[0,1,2,3]])),k=.9)
    return [S,C,E_,h_],v,H,(f.done(),f.normal(),eyepic('milk',seed=83),cl.done()),1.76,dict(skin=dict(r=.34))
def mk_wheel():
    """she waits to be fetched. The chair is seen by everybody, she only by the phone"""
    v,v2,H=figure('female',{'old':1.},GAUNT+FING+OLD+[('head/head-scale-vert-incr',.3)],SCREAM+[('chin/chin-jaw-drop-incr',.9)],weight='min',neck=.85)
    S,C,E_,D,h_,M=parts6();sk=(.58,.545,.50);lin=(.31,.285,.255);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.5));skin(S,v,v2,hand+fore>.45,handcol(lin,H,.5));skin(S,v,v2,(leg>.6)&(v[:,1]<yw-3.8),lambda p:np.array(lin)*(1-.6*np.clip((y0+.5-p[:,1:2])/.5,0,1))*(1+.30*noise3(p,3.4,6))[:,None]);eyeball(E_,v,v2,CELLS,1.0);tongue(S,v,v2,(.05,.02,.025))
    f=Face(sk,431);f.eyes(1.,(.08,.05,.07),1.4,1.5);f.lips((.20,.12,.12),.6,20,1.);f.nostrils();f.folds(1.);f.folds(1.);f.folds(.8);f.veins(.6,20,(.20,.14,.20));f.scalp((.34,.33,.31),1068,.6);f.brows((.36,.35,.33),.3,2);f.tears(.4,3,(.12,.10,.10),(40,110),(2,4))
    for x in range(1248,1302,5): f.mul(np.exp(-((f.d-(x-1250)*1.0-4)/.9)**2)*np.exp(-((f.X-1273)/12)**2)*.6,np.array(sk)*.4)
    bx=(-3.2,3.2,y0+.5,ny+.4);cl=Cloth(bx,433,col=(.50,.53,.54));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2;cl.mix((np.abs((x*13)%1-.5)<.10)*1.,(.24,.33,.44),.8);cl.line((.0,ny),(-.5,yw),(.26,.32,.40),4,0,.9)
    for i in range(3): cl.dot((-.12-i*.13,ny-.9-i*.8),7,(.40,.42,.42))
    cl.damp(.34,(.46,.42,.32));cl.spots(48,(.30,.27,.19),.5,(10,80));cl.spots(8,(.12,.10,.08),.5,(20,50))
    sf,_=topwear(C,v,H,cl,off=.18,amp=.11,cut=.7,rk=.12,sleeve=.55,wide=.10);rp,rq,rw,rs=robe(sf,yw+.4,y0+3.0,.50,18,112,.03,.24,8,5,-.08,legw=.95);dress(C,rp,rq,rw,cl);collar(C,v,H,(.42,.46,.48),r0=.62,dr=.12,h=.16,gap=.5)
    longhair(h_,v,H,solid_of(S,C),210,(3.2,6.2),85,.0,.72,(.05,.13),(.40,.39,.37),.05,.10,hl=1066,tips=.10,gap=(.12,.62));nails(S,v,(.20,.17,.12),.30)
    return [S,C,E_,h_],v,H,(f.done(),f.normal(),eyepic(['milk','black'],seed=87),cl.done()),1.58,dict(skin=dict(r=.50),hair=dict(r=.60))
if __name__=='__main__':
    _g.__dict__.update({k:x for k,x in globals().items() if k.startswith('mk_')})
    for k in lib._a: _g.make(k)
