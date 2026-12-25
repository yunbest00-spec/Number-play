# the ghosts of chapters 2-4: python3 ghosts5.py cart seat ...
from ghosts import *
import ghosts as _g, lib
def parts6(): S,C,E_,D,h_,M=[Part(t) for t in('skin','body','eye','void','hair','mask')];D.occ=False;return S,C,E_,D,h_,M
def base(v,H): return H[0][1],v[:NB,1].min(),H[B['neck']][1]
def topwear(C,v,H,cl,col=(1,1,1),off=.13,amp=.09,seed=5,cut=.75,sleeve=1.,rk=.10,both=True,wide=0.):
    """a garment for the upper body: cl = its picture, or None and a colour. Returns the surface a skirt can hang from"""
    yw,y0,ny=base(v,H);sel=(hand<.2)&(head<.05)&(neck<.5)&((v[:,1]>yw-cut)|(arm+fore>.5))
    if sleeve<1: sel=sel&(fore<sleeve)
    p,q,w=wear(v,None,sel,lambda p:np.full(len(p),off),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,amp,seed,keep=np.clip(1.1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,rk,ord(s)+seed)
    if wide: n=normals(p,quads(q));lo=np.clip((yw+1.2-p[:,1])/1.8,0,1)*np.clip(1-tw*2,0,1);p=p+n*(wide*lo)[:,None]
    dress(C,p,q,w,cl,col,both=both);return Surf(p[tw<.4],0,H[1][2]),(p,q,w)
def trousers(C,v,H,col,off=.13,amp=.09,seed=9,lo=.45,cl=None,bag=0.,both=False):
    yw,y0,ny=base(v,H);p,q,w=wear(v,None,(leg+W[:,0]>.5)&(v[:,1]<yw+.3)&(v[:,1]>y0+lo)&(arm<.05),off,1,4);p=folds(p,q,amp,seed,(1.,.22,1.))
    if bag: n=normals(p,quads(q));k=np.clip((yw+.2-p[:,1])/1.5,0,1)*np.clip((p[:,1]-(y0+lo+.1))/1.0,0,1);p=p+n*(bag*k)[:,None]
    dress(C,p,q,w,cl,(lambda p:np.array(col)*(1+.3*noise3(p,3,4))[:,None]) if cl is None else (1,1,1),both=both);return p,q,w
def flowers(cl,n,cols,r=(8,18),leaf=(.10,.16,.09),k=.9,seed=3,box=(0,1,0,1)):
    g=np.random.default_rng(seed);M=np.zeros((cl.n,cl.n),np.float32)
    for _ in range(n):
        x,y=g.uniform(box[0],box[1])*cl.n,g.uniform(box[2],box[3])*cl.n;s=g.uniform(*r);c=np.array(cols[int(g.integers(len(cols)))]);L=np.zeros_like(M);P=np.zeros_like(M)
        for a in np.arange(5)*1.2566+g.uniform(0,6): cv2.circle(P,(int(x+np.cos(a)*s*.6),int(y+np.sin(a)*s*.6)),int(s*.5),1.,-1,cv2.LINE_AA)
        cv2.ellipse(L,(int(x+s*1.3),int(y+s*.8)),(int(s*.7),int(s*.28)),35,0,360,1.,-1,cv2.LINE_AA);cl.mix(L,leaf,k);cl.mix(P,c,k);cv2.circle(M,(int(x),int(y)),max(2,int(s*.26)),1.,-1,cv2.LINE_AA)
    cl.mix(M,(.55,.42,.14),k)
def bun(h_,v,H,c,r=.36,col=(.10,.098,.09),seed=3,n=60):
    """a knot of hair"""
    g=np.random.default_rng(seed);c=np.array(c)
    for i in range(n):
        ax=g.normal(size=3);ax/=np.linalg.norm(ax);u=np.cross(ax,[0,1,.2]);u/=np.linalg.norm(u);w_=np.cross(ax,u);a0=g.uniform(0,6.28);P=[];U=[];N_=[];k=g.uniform(.82,1.04);wd=g.uniform(.05,.09);u0=int(g.integers(0,4))/4
        for j in range(9):
            a=a0+j*.42;d=u*np.cos(a)+w_*np.sin(a);p=c+d*r*k*np.array([1.,.82,.9]);s=ax*wd
            for x in(-.5,0,.5): P.append(p+s*x);U.append([u0+.25*(x*.9+.5),j/9*.8]);N_.append(d)
        h_.add(P,U,bone('head'),np.array(col)*g.uniform(.6,1.4),quads([[a*3+b,a*3+b+1,a*3+b+4,a*3+b+3] for a in range(8) for b in range(2)]),None,np.array(N_))
def blank(M,v,col,puff=.10,sm=70,lo=1108,hi=1345,wd=118,k=.4):
    """a face without a face: smooth skin from the brow to the chin"""
    U_={}
    for f_ in F['body']:
        for i_,t_ in f_: U_.setdefault(i_,(VT[t_][0]*1400,abs((1-VT[t_][1])*1400-723)))
    ins=lambda i_:i_ in U_ and head[i_]+neck[i_]>.5 and lo<U_[i_][0]<hi and U_[i_][1]<wd
    fs=[[i_ for i_,_ in f_] for f_ in F['body'] if len(f_)==4 and all(ins(i_) for i_,_ in f_)];ids=np.unique(fs);mp={a:b for b,a in enumerate(ids)};q=np.array([[mp[i_] for i_ in f_] for f_ in fs]);p=v[ids];b=border(q);p=evenedge(p,q,14);p=smooth(p,q,sm,b,.6);n=normals(p,quads(q))
    d=np.zeros(len(p));db=np.min(np.linalg.norm(p[:,None]-p[b][None],axis=2),1);p=p+n*(puff*np.clip(db/.35,0,1)+.012)[:,None];p=smooth(p,q,10,b);wt=np.tile(bone('head'),(len(p),1));p,q,(wt,)=cc(p,q,[wt],1);M.both(p,LO,wt,np.array(col)*(1+.06*noise3(p,3,2)+.03*noise3(p,12,4))[:,None],quads(q),k=k)
OLD=two('eyes/%s-eye-bag-incr',.8)+two('cheek/%s-cheek-inner-decr',1.)+two('cheek/%s-cheek-volume-decr',1.)+[('mouth/mouth-scale-vert-decr',.6),('nose/nose-hump-incr',.6),('chin/chin-prominent-incr',.5)]
def mk_cart():
    """the old woman who gathers cardboard. Her back is folded, so that she looks at one from below"""
    v,v2,H=figure('female',{'old':1.},GAUNT+FING+OLD,SCREAM+[('mouth/mouth-scale-horiz-incr',.7),('chin/chin-jaw-drop-incr',.6)],weight='min',neck=.55)
    S,C,E_,D,h_,M=parts6();sk=(.50,.44,.36);lin=(.235,.185,.135);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.35));skin(S,v,v2,hand+fore>.55,handcol(lin,H,.6));skin(C,v,v2,(leg>.6)&(v[:,1]<yw-5.2)&(v[:,1]>y0+.2),lambda p:np.array(lin)*.8*(1+.3*noise3(p,4,3))[:,None]);eyeball(E_,v,v2,CELLS,1.02)
    grin(D,S,v,v2,hw=74,rise=12,n=9,L=(11,12),open=(10,40),shut=(1.8,2.6),col=(.36,.27,.12),jag=.8,gap=.52,seed=8)
    f=Face(sk,301);f.eyes(.96,(.05,.03,.025),1.25,1.35);f.lips((.21,.11,.10),.7,22,1.);f.nostrils();f.folds(1.);f.folds(.7);f.veins(.4,14,(.20,.13,.10));f.brows((.20,.19,.17),.5,2);f.scalp((.13,.125,.115),1072,.45);g_=np.random.default_rng(2)
    for _ in range(34): x,y=g_.uniform(1080,1330),g_.uniform(-110,110);r=g_.uniform(1.5,5);f.mix(np.exp(-(((f.X-x)/r)**2+((f.Y-y)/r)**2)**1.4),(.17,.10,.06),.62)   # spots of age
    for x in range(1250,1300,5): f.mul(np.exp(-((f.d-(x-1250)*1.0-4)/.9)**2)*np.exp(-((f.X-1273)/11)**2)*.55,np.array(sk)*.4)   # the lips drawn together
    bx=(-3.2,3.2,y0+.4,ny+.4);cl=Cloth(bx,311,col=(.235,.085,.115));flowers(cl,170,((.55,.36,.36),(.58,.50,.36),(.42,.16,.20)),(9,19));cl.damp(.16,(.42,.38,.34));cl.spots(44,(.10,.075,.05),.5,(10,80))
    p2=Cloth((-3.,3.,y0,yw+.6),313,col=(.085,.095,.155));flowers(p2,200,((.42,.36,.34),(.34,.12,.14),(.20,.26,.40)),(6,13),(.06,.09,.07));p2.damp(.35,(.40,.36,.30));p2.spots(30,(.05,.045,.04),.5)
    sf,(p,q,w)=topwear(C,v,H,cl,off=.17,amp=.12,cut=.75,rk=.13,wide=.10)
    # quilted waistcoat, worn through
    pv,qv,wv=wear(v,None,(arm+fore+hand<.30)&(head<.05)&(neck<.45)&(v[:,1]>yw-.55)&(leg<.4),lambda p:np.full(len(p),.27),1,4);dx=np.minimum(np.abs((pv[:,1]*1.7+pv[:,0]*1.7)%1-.5),np.abs((pv[:,1]*1.7-pv[:,0]*1.7)%1-.5));pv=pv+normals(pv,quads(qv))*(.055*np.clip(dx*6,0,1))[:,None];keep=np.array([not(abs(pv[f,0].mean())<.10 and pv[f,2].mean()>H[2][2]) for f in qv]);C.both(pv,LO,wv,np.array([.165,.135,.085])*(.45+.65*np.clip(dx*7,0,1))[:,None]*(1+.30*noise3(pv,2.2,6))[:,None],quads(qv[keep]),k=.45)
    P2=Part('pant');trousers(P2,v,H,None,.14,.12,9,.75,p2,.22);P2.tag='pant'
    shoe(C,v,(.42,.42,.40),(.40,.40,.38),.07,.55)
    hd=v[(head>.6)&(np.arange(len(v))<NB)];c=(hd.max(0)+hd.min(0))/2;longhair(h_,v,H,solid_of(S,C),170,(1.2,2.0),51,0.,.05,(.05,.12),(.155,.15,.14),.03,.05,hl=1068,tips=.12,g=(0,.1,-1.),stiff=.6,seg=10);bun(h_,v,H,(c[0],c[1]+.35,hd[:,2].min()-.22),.40,(.15,.145,.135))
    longhair(h_,v,H,solid_of(S,C),26,(1.2,2.6),53,.1,.7,(.02,.05),(.17,.165,.155),.05,.16,hl=1072,tips=.1,seg=9)
    r=[S,C,P2,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['milk','pin'],seed=61),cl.done()),1.50,dict(skin=dict(r=.60),pant=dict(map='c_g_cart2.webp',r=.93,nm='cl_n.webp',ns=.32))
    pic('c_g_cart2.webp',p2.done());return r
def mk_seat():
    """the man on the back seat: his face has been pressed against the glass for too long"""
    v,v2,H=figure('male',{'young':.55,'old':.45},GAUNT[:5]+FING+two('eyes/%s-eye-scale-incr',.9)+[('nose/nose-scale-horiz-incr',.9)],SCREAM+[('chin/chin-jaw-drop-incr',.8)],weight='min',neck=.45)
    zc=np.percentile(v[(head>.6)&(np.arange(len(v))<NB)][:,2],78)
    def flat_(x):
        x=x.copy();k=np.clip(head,0,1);z=x[:,2];o=np.maximum(0,z-zc);x[:,2]=z-k*o*.72;x[:,0]=x[:,0]*(1+k*.16*np.clip(o/.35,0,1)*(np.abs(x[:,0])<.8));return x
    v,v2=flat_(v),flat_(v2);S,C,E_,D,h_,M=parts6();sk=(.52,.55,.55);lin=(.235,.255,.25);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(.9));skin(S,v,v2,hand+fore>.82,handcol(lin,H,.5));eyeball(E_,v,v2,CELLS,1.05,.02);grin(D,S,v,v2,hw=70,rise=-16,n=13,L=(9,9),open=(16,56),shut=(2.6,4.2),col=(.42,.38,.27),jag=.4,gap=.2,seed=5)
    f=Face(sk,321);f.eyes(.90,(.10,.08,.11),1.2,1.2);f.lips((.26,.16,.20),.85,30,.8);f.nostrils(.8);f.veins(.75,24,(.18,.14,.26));f.folds(.45);f.brows((.03,.028,.028),.85,3);f.scalp((.02,.02,.022),1078);f.mix(np.exp(-(((f.X-1236)/26)**2+(f.d/34)**2)**2),(.66,.67,.64),.62);f.mix(np.exp(-(((f.X-1215)/22)**2+((f.d-66)/26)**2)**2),(.64,.65,.62),.5);f.mix(np.exp(-(((f.X-1292)/16)**2+(f.d/30)**2)**2),(.62,.60,.60),.5);f.tears(.5,5,(.10,.12,.14),(80,170),(2,6))
    bx=(-3.1,3.1,yw-1.2,ny+.4);cl=Cloth(bx,331,col=(.070,.078,.092));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2;t=(bx[3]-(yw+1.2))/(bx[3]-bx[2]);cl.mix(np.clip((.080*(1-y/t)-np.abs(x-.5)+.008)/.005,0,1)*(x<1)*(y<t),(.50,.51,.49));cl.mix(np.clip((.012+.012*y/t-np.abs(x-.5-.012*y))/.004,0,1)*(x<1)*(y<t*1.02),(.12,.022,.028));cl.line((0,yw+1.2),(0,bx[2]),(.012,.013,.016),4,0,.9)
    for i in range(2): cl.dot((.12,yw+.9-i*.8),8,(.02,.02,.022))
    cl.spots(40,(.035,.038,.045),.5,(14,90));cl.drips(90,(.032,.036,.044),.6,(0,.5),(100,500),(2,9))
    topwear(C,v,H,cl,off=.18,amp=.10,cut=1.0,rk=.12,wide=.06);trousers(C,v,H,(.018,.020,.025),.15,.10);collar(C,v,H,(.44,.45,.43),r0=.62,dr=.08,h=.20,gap=.22);shoe(C,v,(.012,.011,.011),(.008,.008,.008),.08)
    # the belt that still holds him
    sf=Surf(np.concatenate([x for x in C.p[:1]]),0,H[1][2]);P=[];sh=H[B['armL']]
    pts=[np.array([sh[0]*.62,ny-.05,H[2][2]-.35]),np.array([sh[0]*.60,ny+.02,H[2][2]+.30])]
    for t in np.linspace(0,1,12): yy=ny-.45-(ny-.45-yw-.05)*t;a=.62-1.35*t;pts.append(np.array(sf.at(yy,a,.26)))
    pts=np.array(pts);sd=[]
    for i,q_ in enumerate(pts): d=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)];d/=np.linalg.norm(d);o=np.array([q_[0],0,q_[2]-H[2][2]]);o/=max(np.linalg.norm(o),1e-6);s=np.cross(d,o);s/=np.linalg.norm(s);sd+=[q_+s*.17,q_-s*.17]
    q=np.array([[i*2,i*2+1,i*2+3,i*2+2] for i in range(len(pts)-1)]);C.both(np.array(sd),LO,bone('chest')*.6+bone('spine')*.4,(.022,.022,.024),quads(q),k=.8)
    longhair(h_,v,H,solid_of(S,C),190,(1.2,2.5),55,.3,.55,(.06,.13),(.016,.017,.020),.03,.05,hl=1080,seg=10,tips=.12)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['pin','milk'],seed=63),cl.done()),1.78,dict(skin=dict(r=.32),hair=dict(r=.24),body=dict(r=.60))
def dine_(k):
    """a family at the table. All of them have the same face, and only one shows it"""
    w_=k==0;v,v2,H=figure('female' if w_ else 'male',{'young':.75,'old':.25},GAUNT[:4]+FING+[('head/head-oval',.6)]+two('eyes/%s-eye-scale-incr',1.15)+two('eyes/%s-eye-height2-incr',1.),SCREAM+[('mouth/mouth-scale-horiz-incr',1.)],weight='min',neck=.40)
    S,C,E_,D,h_,M=parts6();sk=(.66,.635,.585);lin=(.36,.335,.29);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.1));skin(S,v,v2,hand+fore>.82,handcol(lin,H,.55));eyeball(E_,v,v2,CELLS,1.05);grin(D,S,v,v2,hw=98,rise=42,n=20,L=(12,11),open=(12,30),shut=(5.2,6.2),col=(.62,.58,.46),jag=.10,gap=.06,seed=4)
    f=Face(sk,341);f.eyes(.82,(.12,.07,.08),1.05,1.);f.lips((.28,.07,.07),.75,24,.6);f.nostrils();f.folds(.35);f.veins(.35,12,(.20,.15,.20));f.brows((.03,.026,.026),.8,-10);f.scalp((.016,.014,.015),1092);u=np.clip(f.d/98,0,1.1);f.mix(np.exp(-((f.X-(1273-42*u**1.7))/8)**2)*(f.d<100),(.14,.05,.055),.8)
    bx=(-3.1,3.1,y0+.6,ny+.4);cl=Cloth(bx,343+k,col=(.34,.27,.20) if w_ else (.20,.23,.225));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2
    if w_: flowers(cl,120,((.46,.14,.13),(.50,.40,.20)),(8,15));cl.line((0,ny),(0,yw-.4),(.16,.12,.09),3,0,.8);[cl.dot((.06,ny-.9-i*.62),6,(.52,.48,.40)) for i in range(6)]
    else: cl.mix((np.abs((x*8)%1-.5)<.10)*1.,(.13,.15,.15),.6);cl.mix((np.abs((y*22)%1-.5)<.10)*1.,(.13,.15,.15),.6);cl.line((0,ny),(0,yw-.8),(.10,.11,.11),4,0,.9);[cl.dot((.08,ny-.9-i*.62),7,(.40,.38,.33)) for i in range(5)]
    cl.damp(.12,(.45,.42,.38));cl.spots(34,(.13,.10,.075),.45,(10,70))
    sf,_=topwear(C,v,H,cl,off=.16,amp=.09,cut=.7,rk=.11,both=False)
    if w_:
        rp,rq,rw,rs=robe(sf,yw+.4,y0+1.9,.70,14,84,.03,.22,9,5,-.1,legw=.85);dress(C,rp,rq,rw,cl);skin(C,v,v2,(leg>.6)&(v[:,1]<yw-4.4)&(v[:,1]>y0+.3),(.17,.155,.135))
        ap=[];n1,n2=16,17   # apron
        for i in range(n1):
            t=i/(n1-1);yy=yw+1.0-(yw+1.0-(y0+2.5))*t
            for j in range(n2): a=(j/(n2-1)-.5)*2*.95;r_=np.interp(0,[0,1],[sf(max(yy,yw+.4),a),0])+.18+.62*max(0,(yw+.4-yy)/(yw+.4-(y0+1.9)))+.03*np.sin(a*7+t*3);ap.append([sf.cx+r_*np.sin(a),yy,sf.cz+r_*np.cos(a)])
        ap=np.array(ap);q=np.array([[a*n2+b,(a+1)*n2+b,(a+1)*n2+b+1,a*n2+b+1] for a in range(n1-1) for b in range(n2-1)]);nm=normals(ap,quads(q));q=q if nm[:,2].mean()>0 else q[:,::-1];k_=np.clip((yw+.4-ap[:,1])/5,0,1)[:,None]*.85;tt=np.clip(.5+ap[:,0:1]*.5,0,1);wa=bone('hips')*(1-k_)+k_*(tt*bone('thighL')+(1-tt)*bone('thighR'));st=np.clip(noise3(ap,1.4,4)*2.-.1,0,1)[:,None]*.7;C.both(ap,LO,wa,np.array([.40,.39,.34])*(1-st)+np.array([.11,.06,.035])*st,quads(q),k=.4)
    else: trousers(C,v,H,(.055,.050,.045));collar(C,v,H,(.24,.27,.265),r0=.62,dr=.08,h=.18,gap=.25)
    shoe(C,v,(.16,.05,.05) if w_ else (.07,.06,.055),(.10,.09,.08),.09,.45);blank(M,v,np.array(sk)*np.array([.96,.93,.88]))
    if w_: longhair(h_,v,H,solid_of(S,C),230,(1.8,2.9),61,.1,.0,(.10,.18),(.020,.017,.017),.05,.09,hl=1092,seg=11,curl=.32,tips=.4)
    else: longhair(h_,v,H,solid_of(S,C),170,(.9,1.7),63,.4,.0,(.06,.12),(.022,.019,.019),.03,.05,hl=1082,seg=9,tips=.15)
    return [S,C,E_,D,h_,M],v,H,(f.done(),f.normal(),eyepic(['pin','pin'],seed=65),cl.done()),1.64 if w_ else 1.74
def mk_dinea(): return dine_(0)
def mk_dineb(): return dine_(1)
def mk_tub():
    """what stands behind the shower curtain has the curtain on: wet, tight over the face, and it breathes in"""
    v,v2,H=figure('female',{'young':1.},GAUNT+FING+two('eyes/%s-eye-scale-incr',.6),SCREAM+[('mouth/mouth-scale-vert-incr',1.),('chin/chin-jaw-drop-incr',1.)],weight='min',neck=.75)
    S,C,E_,D,h_,M=parts6();sk=(.50,.53,.53);lin=(.24,.265,.27);yw,y0,ny=base(v,H)
    skin(S,v,v2,(arm+fore+hand>.75),handcol(lin,H,.5));skin(S,v,v2,(leg>.6)&(v[:,1]<yw-5.6),lambda p:np.array(lin)*(.55+.45*np.clip((p[:,1:2]-y0)/2,0,1))*(1+.25*noise3(p,3.5,6))[:,None])
    hd=v[(head>.6)&(np.arange(len(v))<NB)];hc=(hd.max(0)+hd.min(0))/2;bx=(-3.3,3.3,y0+.2,hd[:,1].max()+.4);cl=Cloth(bx,351,col=(.52,.53,.44));flowers(cl,150,((.60,.44,.16),(.56,.30,.24),(.42,.46,.50)),(13,26),(.26,.34,.22),.62);cl.damp(.34,(.50,.46,.32));cl.drips(150,(.34,.37,.33),.5,(0,.6),(120,640),(2,10));cl.spots(60,(.16,.15,.09),.55,(5,40));fm=FaceMap(v)
    # the head: skin of the face, pulled smooth, and dark where it is hollow
    sel=(head+neck>.55)&(np.arange(len(v))<NB)&(v[:,1]>ny-.35);ino=lambda f:any((VT[t][0]*1400<890)|((1-VT[t][1])*1400>1200) for _,t in f);fs=[[i for i,_ in f] for f in F['body'] if len(f)==4 and all(sel[i] for i,_ in f) and not ino(f)]
    ids=np.unique(fs);mp={i:k for k,i in enumerate(ids)};q=np.array([[mp[i] for i in f] for f in fs]);b=border(q)
    def shell(x): p=x[ids];p=smooth(p,q,9,b,.55);n=normals(p,quads(q));return p+n*.115
    p,p2=shell(v),shell(v2);w=W[ids]
    ey=[fm(1178,s*47)[0] for s in(-1,1)];mo=fm(1274,0)[0]
    p,q,(w,p2)=cc(p,q,[w,p2],1);n=normals(p,quads(q));de=np.min([np.linalg.norm((p-e)*[1.,1.15,.8],axis=1) for e in ey],0);dm=np.linalg.norm((p-mo)*[.95,.8,.8],axis=1);p=p-n*(.16*np.exp(-(de/.26)**2)+.05*np.exp(-(dm/.34)**2))[:,None];dm2=np.linalg.norm((p2-mo+np.array([0,.30,0]))*[1.05,.60,.8],axis=1);p2=p2-normals(p2,quads(q))*(.16*np.exp(-(de/.26)**2)+.62*np.exp(-(dm2/.40)**2))[:,None]
    cre=.030*ridge(noise3(p*[1,.35,1],3.2,5)*1.5)+.018*ridge(noise3(p*[1.2,.4,1.2],7,6)*1.5);k=np.clip(dm/.5,.15,1)*np.clip(de/.4,.2,1);p=p+n*(cre*k)[:,None];p2=p2+n*(cre*k)[:,None]
    dk=lambda P_:(1-.86*np.exp(-(np.min([np.linalg.norm((P_-e)*[1.,1.15,.6],axis=1) for e in ey],0)/.25)**2)-.72*np.exp(-(np.linalg.norm((P_-mo)*[.80,1.25,.6],axis=1)/.27)**2)).clip(.05,1)[:,None]
    fb=p[:,2]<hc[2]-.35;uv=cl.uv(p,fb.astype(int));C.add(p,uv,w,dk(p)*np.array([1.02,1.02,1.]),quads(q),p2)
    # the rest hangs from the shoulders in long wet folds, slit where the arms come out
    r=np.random.default_rng(9);n1,n2=40,150;P=[];Wt=[];sx=abs(H[B['armL']][0])+.42;an=np.linspace(0,2*np.pi,n2);ph=r.uniform(0,6.28,6)
    for i in range(n1):
        s=i/(n1-1);y=ny+.18-(ny+.18-(y0+.10))*s
        for a in an:
            sh=np.clip(s/.13,0,1)**.55;rx=.62+(sx-.62)*sh+.45*s;rz=.60+.42*sh+.62*s;f_=(.40*np.sin(a*9+ph[0]+.8*np.sin(a*2))+.28*np.sin(a*17+ph[1]+s*2)+.20*np.sin(a*5+ph[2]))*(.05+.26*s**.8)*sh;yy=y+(.24*(1-sh)*0)+.16*np.sin(a*3+ph[3])*s**4;P.append([(rx+f_)*np.sin(a),yy,H[2][2]+.10+(rz+f_)*np.cos(a)]);t=np.clip(.5+np.sin(a)*1.1,0,1);l=np.clip((s-.42)/.58,0,1)*.72;u=np.clip(1-s/.40,0,1);Wt.append((1-l)*(u*bone('chest')+(1-u)*bone('hips'))+l*(t*bone('thighL')+(1-t)*bone('thighR')))
    P=np.array(P);q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);keep=[]
    for f_ in q: c=P[f_].mean(0);a=np.arctan2(c[0],c[2]-H[2][2]-.1);keep.append(not(abs(abs(a)-1.35)<.16 and c[1]<ny-.55 and c[1]>yw-.6))
    q=q[np.array(keep)];nn=normals(P,quads(q));o=P-np.array([0,0,H[2][2]+.1]);o[:,1]=0;q=q if (nn*o).sum()>0 else q[:,::-1];dress(C,P,q,np.array(Wt),cl,k=.5)
    # rings of the rail, and black hair that has grown out below
    for i in range(9): a=i/9*6.28;c=np.array([.66*np.sin(a),ny+.22+.05*np.sin(i*3),H[2][2]+.12+.60*np.cos(a)]);tube(C,[c+np.array([.10*np.cos(b)*np.cos(a),.10*np.sin(b),-.10*np.cos(b)*np.sin(a)]) for b in np.linspace(0,6.28,11)],.018,bone('chest'),(.34,.34,.33),5)
    r=np.random.default_rng(7)
    for i in range(150):
        a=r.uniform(0,6.28);R_=r.uniform(.5,1.25);x,z=R_*np.sin(a),H[2][2]+.2+R_*np.cos(a);yb=y0+r.uniform(.4,1.6);L=r.uniform(1.0,2.6);P=[];U=[];N_=[];wd=r.uniform(.10,.22);u0=int(r.integers(0,4))/4;d=np.array([np.sin(a),0,np.cos(a)]);t_=np.array([np.cos(a),0,-np.sin(a)]);p_=np.array([x,yb,z])
        for j in range(9):
            for e in(-.5,0,.5): P.append(p_+t_*wd*e*(1-.7*j/8));U.append([u0+.25*(e*.9+.5),j/8]);N_.append(d*.4+np.array([0,.9,0]) if p_[1]<y0+.1 else d)
            st=L/8;p_=p_+(np.array([0,-st,0])+d*st*.15 if p_[1]-st>y0+.03 else np.array([0,y0+.03-p_[1],0])+(d+t_*r.normal()*.5)*st)
        h_.add(P,U,bone('hips')*.3+bone('thighL')*.35+bone('thighR')*.35,np.array([.014,.015,.018])*r.uniform(.7,1.6),quads([[a_*3+b_,a_*3+b_+1,a_*3+b_+4,a_*3+b_+3] for a_ in range(8) for b_ in range(2)]),None,np.array(N_))
    f=Face(sk,353);nails(S,v,(.16,.13,.15),.10);eyeball(E_,v,v2,CELLS,1.08);return [S,C,E_,h_],v,H,(f.done(),f.normal(),eyepic('milk',seed=69),cl.done()),1.70,dict(skin=dict(r=.30),hair=dict(r=.22),body=dict(r=.26,ns=.16))
def mk_ceil():
    """the child from the floor above, where there is no floor"""
    v,v2,H=figure('male',{'child':1.},GAUNT[:4]+FING+two('eyes/%s-eye-scale-incr',1.5)+two('eyes/%s-eye-height2-incr',1.1)+[('head/head-scale-horiz-incr',.4),('chin/chin-width-decr',.5)],SCREAM+[('mouth/mouth-scale-horiz-incr',1.2)],weight='min',neck=.25)
    S,C,E_,D,h_,M=parts6();sk=(.66,.62,.56);lin=(.36,.325,.28);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.0));skin(S,v,v2,hand+fore>.82,handcol(lin,H,.75));skin(S,v,v2,(leg>.6)&(v[:,1]<y0+1.25),lambda p:np.array(lin)*(1-.82*np.clip((y0+.42-p[:,1:2])/.4,0,1))*(1+.2*noise3(p,5,6))[:,None]);eyeball(E_,v,v2,CELLS,1.05)
    grin(D,S,v,v2,hw=112,rise=58,n=24,L=(12,11),open=(14,30),shut=(6.,7.),col=(.60,.56,.44),jag=.14,gap=.08,seed=6)
    f=Face(sk,361);f.eyes(.94,(.07,.045,.06),1.15,1.1);f.lips((.30,.07,.07),.6,22,.5);f.nostrils(.7);f.veins(.45,14,(.20,.14,.20));f.brows((.05,.042,.040),.4,-9);f.scalp((.018,.016,.017),1100);u=np.clip(f.d/112,0,1.1);f.mix(np.exp(-((f.X-(1273-58*u**1.7))/8)**2)*(f.d<114),(.16,.05,.055),.85);f.tears(.4,3,(.10,.05,.05),(40,110),(2,5),1290,30,40)
    bx=(-2.7,2.7,y0+.6,ny+.4);cl=Cloth(bx,363,col=(.46,.50,.50));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2;cl.mix((np.abs((x*9)%1-.5)<.22)*1.,(.16,.24,.34),.75);cl.line((0,ny),(0,yw-.6),(.10,.14,.19),3,0,.9);[cl.dot((.08,ny-.7-i*.52),7,(.60,.56,.46)) for i in range(5)];cl.damp(.12,(.45,.42,.38));cl.spots(46,(.15,.12,.085),.5,(8,60));cl.spots(8,(.05,.04,.035),.6,(20,50))
    topwear(C,v,H,cl,off=.15,amp=.10,cut=.75,rk=.12,wide=.10);trousers(C,v,H,None,.14,.10,9,.95,cl,.12);collar(C,v,H,(.42,.46,.46),r0=.56,dr=.10,h=.14,gap=.32)
    longhair(h_,v,H,solid_of(S,C),260,(1.3,2.1),71,0.,.25,(.09,.18),(.018,.016,.017),.05,.045,hl=1102,g=(0,1.,0),stiff=.5,seg=11,tips=.30)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic('black'),cl.done()),1.24
def mk_peep():
    """she has looked through the spy hole for so long that one eye has grown to fit it"""
    v,v2,H=figure('female',{'young':.45,'old':.55},GAUNT[:5]+FING+[('head/head-scale-vert-incr',.7),('mouth/mouth-scale-horiz-decr',.8)],SCREAM,weight='min',neck=1.05)
    ix=G('helper-l-eye');c=v[ix].mean(0).copy();c2=v2[ix].mean(0).copy();hm=np.clip(head+neck*.3,0,1)
    def big(x,c):
        d=x-c;r=np.hypot(d[:,0]*1.0,d[:,1]);front=np.clip((x[:,2]-(c[2]-.62))/.5,0,1);w=np.exp(-(r/.62)**3)*front*hm;x=x.copy();x[:,0]+=d[:,0]*w*1.25;x[:,1]+=d[:,1]*w*1.25;x[:,2]+=.26*w;s=np.exp(-((r-.95)/.55)**2)*front*hm;x[:,2]+=.05*s;return x
    v,v2=big(v,c),big(v2,c2);S,C,E_,D,h_,M=parts6();sk=(.62,.59,.53);lin=(.33,.31,.265);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(.9));skin(S,v,v2,hand+fore>.60,handcol(lin,H,.6));skin(C,v,v2,(leg>.6)&(v[:,1]<yw-4.6)&(v[:,1]>y0+.3),(.13,.12,.105));eyeball(E_,v,v2,CELLS,1.0);teeth(S,v,v2,col=(.44,.38,.24),jag=.5);tongue(S,v,v2,(.05,.02,.025))
    f=Face(sk,371);l=f.sg*f.Y>0;f.eyes(.72,(.12,.07,.075),1.,1.);f.lips((.24,.12,.12),.8,18,1.);f.nostrils();f.folds(.75);f.veins(.55,14,(.22,.11,.15));f.scalp((.05,.046,.043),1082);f.brows((.05,.045,.04),.55,2)
    e=np.hypot((f.X-1176)/17,(f.d-47)/27);f.mix(np.exp(-((e-1.25)/.30)**2),(.30,.10,.105),.5)   # raw round the great eye
    bx=(-3.2,3.2,y0+.5,ny+.4);cl=Cloth(bx,373,col=(.36,.24,.27));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2;a_=np.minimum(np.abs((x*9+y*13)%1-.5),np.abs((x*9-y*13)%1-.5));cl.mul(np.clip(1-a_*9,0,1)*.45,(.4,.36,.38));flowers(cl,60,((.52,.42,.38),(.46,.20,.22)),(10,18));cl.line((0,ny),(0,y0),(.14,.09,.10),4,0,.9);[cl.dot((.10,ny-1.0-i*.8),8,(.50,.42,.34)) for i in range(7)];cl.damp(.22,(.42,.38,.36));cl.spots(40,(.13,.09,.08),.5,(10,80))
    sf,_=topwear(C,v,H,cl,off=.19,amp=.09,cut=.7,rk=.12);rp,rq,rw,rs=robe(sf,yw+.4,y0+.95,.62,22,112,.03,.22,8,5,-.05,legw=.82);dress(C,rp,rq,rw,cl);collar(C,v,H,(.30,.20,.225),r0=.66,dr=.16,h=.26,gap=.40);shoe(C,v,(.30,.12,.13),(.22,.20,.17),.13,.35)
    longhair(h_,v,H,solid_of(S,C),230,(3.0,5.2),73,.25,.10,(.08,.18),(.050,.046,.043),.06,.085,hl=1082,tips=.16)
    # rollers left in the hair
    hd=v[(head>.6)&(np.arange(len(v))<NB)];hc=(hd.max(0)+hd.min(0))/2;R_=(hd.max(0)-hd.min(0))/2
    for i,(a,b) in enumerate(((0,.62),(.75,.75),(-.75,.75),(1.5,.95),(-1.5,.95),(2.4,.8),(-2.4,.8),(3.14,.55))):
        n_=np.array([np.sin(a)*np.sin(b),np.cos(b),np.cos(a)*np.sin(b)]);c_=hc+n_*R_*np.array([1.02,1.0,1.0])+n_*.16;t_=np.cross(n_,[0,1,.01]);t_/=np.linalg.norm(t_);tube(C,[c_-t_*.34,c_-t_*.33,c_+t_*.33,c_+t_*.34],(.02,.15,.15,.02),bone('head'),[(.36,.16,.22),(.20,.28,.36),(.34,.30,.14)][i%3],10)
    return [S,C,E_,h_],v,H,(f.done(),f.normal(),eyepic(['red','pin'],seed=67),cl.done()),1.84
if __name__=='__main__':
    _g.__dict__.update({k:x for k,x in globals().items() if k.startswith('mk_')})
    for k in lib._a: _g.make(k)
