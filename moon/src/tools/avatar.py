"""Modular heroes: one shared body, two faces, swappable hair, clothes and bags.
Hair and lashes: MakeHuman system assets (CC0). Everything else is generated here."""
import sys;_a=sys.argv;sys.argv=['x']
from chars import *
sys.argv=_a
B={k:i for i,k in enumerate(BONES)}
PX='/tmp/mhnpm/x/package/public/data/proxies/' if os.path.exists('/tmp/mhnpm') else '/home/claude/ext/mhproxies/'
fs=lambda ks:W[:,[B[k] for k in ks]].sum(1)
arm=fs(['armL','foreL','armR','foreR']);fore=fs(['foreL','foreR']);hand=fs(['handL','handR']);foot=fs(['footL','footR']);shin=fs(['shinL','shinR']);head=fs(['head','jaw']);neck=fs(['neck']);leg=fs(['thighL','thighR','shinL','shinR','footL','footR'])
have=lambda l:[(p,w) for p,w in l if os.path.exists(D+'targets/'+p+'.target')]
two=lambda p,w:[(p%'l',w),(p%'r',w)]
BODY=[('measure/measure-shoulder-dist-decr',.55),('torso/torso-scale-horiz-decr',.25),('measure/measure-upperarm-circ-decr',.35),('armslegs/l-upperarm-shoulder-muscle-decr',.6),('armslegs/r-upperarm-shoulder-muscle-decr',.6),('measure/measure-hips-circ-decr',.35),('measure/measure-thigh-circ-decr',.35),('measure/measure-bust-circ-decr',.5),('measure/measure-neck-circ-decr',.3)]
GIRL=two('eyes/%s-eye-scale-incr',1.16)+two('eyes/%s-eye-height2-incr',.62)+two('eyes/%s-eye-height1-incr',.34)+two('eyes/%s-eye-height3-incr',.40)+two('eyes/%s-eye-bag-decr',.8)+two('eyes/%s-eye-epicanthus-out',.40)+two('eyes/%s-eye-trans-out',.10)+two('eyes/%s-eye-trans-down',.12)+two('eyes/%s-eye-corner2-down',.10)+two('cheek/%s-cheek-bones-decr',1.)+two('cheek/%s-cheek-volume-incr',float(os.environ.get('FC','.08')))+[
 ('head/head-oval',.36),('head/head-fat-decr',.10),('head/head-scale-horiz-decr',float(os.environ.get('FH','.58'))),('head/head-invertedtriangular',.10),('chin/chin-width-decr',float(os.environ.get('FD','.28'))),('chin/chin-bones-decr',.8),('chin/chin-height-decr',.20),('chin/chin-prominent-decr',.10),('chin/chin-prognathism-decr',.25),
 ('nose/nose-scale-horiz-decr',.72),('nose/nose-scale-vert-decr',.42),('nose/nose-scale-depth-decr',.30),('nose/nose-base-down',.10),('nose/nose-flaring-decr',.7),('nose/nose-nostrils-width-decr',.6),('nose/nose-width1-decr',.3),('nose/nose-width2-decr',.5),('nose/nose-width3-decr',.6),('nose/nose-point-width-decr',.45),('nose/nose-volume-decr',.35),
 ('mouth/mouth-scale-horiz-decr',.66),('mouth/mouth-scale-vert-decr',.42),('mouth/mouth-scale-depth-decr',.60),('mouth/mouth-trans-backward',.22),('mouth/mouth-angles-up',.42),('mouth/mouth-lowerlip-middle-up',.25),('mouth/mouth-upperlip-volume-decr',.25),('mouth/mouth-lowerlip-volume-decr',.10),('mouth/mouth-philtrum-volume-decr',.35),('mouth/mouth-trans-up',.10)]
BOY=two('eyes/%s-eye-scale-incr',.42)+two('eyes/%s-eye-height2-incr',.18)+two('cheek/%s-cheek-volume-incr',.28)+[('head/head-round',.18),('chin/chin-width-decr',.12),('chin/chin-height-decr',.20),('nose/nose-scale-horiz-decr',.30),('nose/nose-scale-vert-decr',.18),('nose/nose-scale-depth-decr',.2),('nose/nose-flaring-decr',.2),('mouth/mouth-scale-horiz-decr',.12),('mouth/mouth-angles-up',.22)]
AGE={'child':.82,'young':.18}
ELL=True
CURL=((.34,.56,.34),(.10,.16,.18))   # hands at rest: the little finger bends most, the thumb lies beside the palm
def reface(v,eye=.040,mid=.006,mouth=float(os.environ.get('FM','.050')),chin=float(os.environ.get('FN','.071')),wide=float(os.environ.get('FW','-.05')),crown=.0,taper=float(os.environ.get('FT','.07'))):
    """shorter, rounder face: eyes and brows move down as one piece, nose, mouth and chin move up. Shares of the head height"""
    from scipy.interpolate import PchipInterpolator as PI
    h=Head(v);ye=np.mean([v[np.unique([i for f in F[f'helper-{s}-eye'] for i,_ in f])][:,1].mean() for s in 'lr']);top=h.hp[:,1].max()
    L={i:VT[t] for f in F['body'] for i,t in f if head[i]>.4};lm=lambda x:np.mean([v[i][1] for i,u in L.items() if abs(u[0]*1400-x)<4 and abs((1-u[1])*1400-723)<2]);yn,ym,yc=lm(1236),lm(1273),lm(1335);s=top-yc;nb=joints(v)['neck01____head'][1]
    P=sorted([(nb-9,0),(nb,0),(yc-.10*s,chin*s*.75),(yc,chin*s),(ym-.052*s,mouth*s*1.06),(ym+.036*s,mouth*s),(yn,mid*s),(ye-.085*s,-eye*s*.9),(ye,-eye*s),(ye+.13*s,-eye*s),(top-.12*s,-eye*s*.45-crown*s),(top,-crown*s),(top+9,-crown*s)]);S=PI(*zip(*P));w=np.clip(head+neck,0,1)
    k=np.exp(-((v[:,1]-(ye*.35+ym*.65))/(.30*s))**2)*w;v=v.copy();jw=np.clip((yn-v[:,1])/(yn-yc),0,1);jw=jw*jw*(3-2*jw)*np.clip((v[:,1]-(yc-.12*s))/(.10*s),0,1)*np.clip((v[:,2]-.15)/.6,0,1);v[:,0]*=1+(wide*k-taper*jw)*w;bk=np.clip((1.02-v[:,2])/.75,0,1)*np.clip((v[:,2]+.35)/.5,0,1)*np.exp(-((v[:,1]-(yc+.02*s))/(.15*s))**2)
    v[:,1]+=S(v[:,1])*w+float(os.environ.get('FJ','.045'))*s*bk*w
    ux=np.full(len(v),0.);ud=np.full(len(v),999.)
    for i,u in L.items(): ux[i]=u[0]*1400;ud[i]=abs((1-u[1])*1400-723)
    c=np.clip((19-ud)/9,0,1);lo=np.exp(-((ux-1281)/6)**2)*c;up=np.exp(-((ux-1268)/4)**2)*c;v[:,1]+=.022*lo-.010*up;v[:,2]+=.016*lo
    if not ELL: return v
    # the outline seen from the front becomes one short ellipse; eyes, nose and mouth stay where they are
    hb=(w>.8)&(np.arange(len(v))<13380);en=ye-eye*s;yb=v[hb&(np.abs(v[:,0])<.12)&(v[:,2]>.6)][:,1].min();ec=en-float(os.environ.get('EC','.25'));a_=float(os.environ.get('EA','.69'));bl=ec-yb+.012;bu=float(os.environ.get('EU','1.15'))
    fz=np.clip((v[:,2]+.40)/.26,0,1);ys=np.linspace(yb,ec+.8,60);X_=np.array([np.percentile(np.abs(v[hb&(v[:,2]>-.06)&(np.abs(v[:,1]-y)<.055)][:,0]),99.5) for y in ys]);X_=np.convolve(np.pad(X_,4,'edge'),np.ones(9)/9,'valid')
    t=np.where(v[:,1]<ec,(ec-v[:,1])/bl,(v[:,1]-ec)/bu);t=np.clip(np.abs(t),0,1);E_=a_*np.clip(1-t**2.5,.004,1)**(1/2.5);Xv=np.interp(v[:,1],ys,X_);xi=np.minimum(.30,E_*.55);k=np.clip((E_-xi)/np.maximum(Xv-xi,.05),.55,1.6);ax=np.abs(v[:,0]);nx=np.where(ax>xi,xi+(ax-xi)*k,ax)
    on=fz*w*np.clip((v[:,1]-(yb-.10))/.12,0,1)*np.clip((ec+.62-v[:,1])/.35,0,1);v[:,0]=np.sign(v[:,0])*(ax+(nx-ax)*on);print('ellipse',round(a_,3),round(bl,3),'was',np.round(X_[::8],2));return v
def build(face):
    a,b=(morph(g,AGE,extra=have(BODY)) for g in('female','male'));v=(a+b)/2
    for p,w in have(face): v=v+w*tgt(p)
    v=grow_head(v,.165)
    if face is GIRL: v=reface(v)
    import chars as CH_;CH_.RELAX=True;return slimbody(*repose(v,CURL))
def slimbody(v,H):
    """a slim twelve-year-old: thinner limbs, narrower trunk, legs closer together"""
    o=v.copy();n=v.copy();J=H.copy()
    for s,sg in(('L',1),('R',-1)):
        for a,b,k in(('arm','fore',.82),('fore','hand',.87),('thigh','shin',.82),('shin','foot',.86)):
            A,C=H[B[a+s]],H[B[b+s]];d=(C-A)/np.linalg.norm(C-A);r=o-A;rad=r-(r@d)[:,None]*d;n+=W[:,B[a+s]][:,None]*(k-1)*rad
        wl=W[:,[B[x+s] for x in('thigh','shin','foot')]].sum(1);wa=W[:,[B[x+s] for x in('arm','fore','hand')]].sum(1);n[:,0]-=sg*(.19*wl+.08*wa)
        for x,dx in(('thigh',.19),('shin',.19),('foot',.19),('arm',.08),('fore',.08),('hand',.08)): J[B[x+s]][0]-=sg*dx
    wt=W[:,[B['hips'],B['spine'],B['chest']]].sum(1);n[:,0]*=1-.07*wt;n[:,2]=.06+(n[:,2]-.06)*(1-.07*wt);return n,J
# ---- warped face texture: the front of the face takes three quarters of the picture
XB=([895,1120,1325,1395],[0,.16,.90,1.]);YB=([250,488,611,835,958,1195],[0,.02,.135,.865,.98,1.])
def fuv(U): return np.stack([np.interp((1-U[:,1])*1400,*YB),np.interp(U[:,0]*1400,*XB)],1)
TS=1024
def grid(n=TS):
    t=(np.arange(n)+.5)/n;return np.meshgrid(np.interp(t,XB[1],XB[0]),np.interp(t,YB[1],YB[0]),indexing='ij')
def paint(o,seed=1):
    """o: skin, lip, brow, iris etc. All positions in UV units: X runs forehead to chin, dy runs from the nose line outwards"""
    n=TS;r=np.random.default_rng(seed);X,Y=grid();sg=np.sign(Y-723);dy=np.abs(Y-723);s=np.array(o['skin']);im=np.ones((n,n,3))*s
    g=lambda cx,cy,sx,sy:np.exp(-((X-cx)/sx)**2-((dy-cy)/sy)**2)
    def mix(m,c):
        nonlocal im;m=np.clip(m,0,1)[...,None];im=im*(1-m)+np.array(c)*m
    n1=cv2.resize(r.normal(size=(n//3,n//3)),(n,n),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(r.normal(size=(24,24)),(n,n),interpolation=cv2.INTER_CUBIC)
    im*=1+.007*n1[...,None]+.010*n2[...,None]
    bl=o.get('blush',.3);mix(g(1212,62,24,27)*bl,s*[1.02,.74,.71]);mix(g(1228,0,13,13)*bl*.45,s*[1.0,.80,.76]);mix(g(1190,199,26,20)*.25,s*[1.,.76,.72]);mix(g(1303,0,13,24)*bl*.25,s*[1.,.80,.77])
    # light planes: forehead, bridge, under the eyes, chin
    hi=np.clip(s*1.10+.03,0,1);mix(g(1185,0,34,4.5)*.35,hi);mix(g(1110,0,34,40)*.16,hi);mix(g(1190,46,6,24)*.20,hi);mix(g(1256,0,6,4)*.18,hi)
    mix(g(1200,15,24,7)*.08,s*[.82,.68,.64])
    # eyelids: the opening sits at 1174.2/46 and is 24 wide, 8 high (measured on the mesh)
    ex,ey,rx,ry=1174.2,46.,4.1,12.2;w=(dy-ey)/ry;arc=np.sqrt(np.clip(1-w**2,0,1));Xu=ex-rx*arc;Xl=ex+(rx-.3)*arc;ins=np.clip((1.04-np.abs(w))*9,0,1)
    mix(np.exp(-((X-Xu+3.2)/3.4)**2)*np.clip((1.25-np.abs(w))*3,0,1)*(X<Xu+1)*o.get('lid',.16),s*[.80,.60,.57])
    if o.get('fold'):   # double eyelid: a fine crease that opens towards the outer corner
        gap=2.6+1.3*np.clip(w+.5,0,1.6);cx=Xu-gap*np.clip((w+1.15)*2.2,0,1);k=np.clip((w+1.05)*4,0,1)*np.clip((1.28-w)*4,0,1);mix(np.exp(-((X-cx)/.62)**2)*k*o['fold'],s*[.52,.34,.32]);mix(np.exp(-((X-(cx+Xu)/2)/1.0)**2)*k*.25,hi)
    lw=o.get('liner',1.)*(.95+.75*np.clip(w,-.4,1.1));wing=np.clip((1.16-np.abs(w-.04))*8,0,1)
    mix(np.clip(1.25-np.abs(X-(Xu-.25*lw))/lw,0,1)*wing*.96,[.052,.034,.032])
    mix(np.exp(-((X-Xl-.2)/.9)**2)*ins*.34,s*[.62,.42,.40]);mix(np.exp(-((X-Xl-1.6)/1.0)**2)*ins*.30,np.clip(s*[1.06,.92,.90],0,1))
    if o.get('bag'): mix(np.exp(-((X-Xl-4.2)/2.0)**2)*np.clip(1-w**2,0,1)*o['bag'],hi);mix(np.exp(-((X-Xl-7.4)/1.2)**2)*np.clip(1-w**2,0,1)*o['bag']*.5,s*[.86,.70,.68])
    mix(np.exp(-((X-ex)/1.7)**2-((dy-33.6)/2.0)**2)*.55,s*[.84,.50,.48])
    mix(g(1235,8.6,2.2,3.4)*o.get('nostril',.50),s*[.40,.25,.23]);mix(g(1238,0,4,12)*.10,s*[.7,.5,.48])
    # lips: upper 1249..1270, lower 1276..1301, corners 24.5 from the middle
    hw=o.get('lipw',24.);u=np.clip(dy/hw,0,1.3);k=np.clip(1-u**2,0,1);top=1271.5-o.get('lipu',19.5)*k**.72*(1-.16*np.exp(-(dy/3.6)**2));bot=1273.5+o.get('lipl',24.)*k**o.get('lipk',.62)
    m=np.clip((X-top)/3.0,0,1)*np.clip((bot-X)/4.5,0,1)*np.clip((hw+.5-dy)/3.5,0,1);L=np.array(o['lip'])
    mix(m*o.get('lipa',.62),L);mix(m*np.exp(-((X-1273)/8.)**2)*np.clip((hw*.85-dy)/8,0,1)*o.get('tint',.5),L*[.90,.58,.58]);mix(m*np.exp(-((X-1287)/3.6)**2-((dy-4)/8)**2)*.36,np.clip(L*1.22+.12,0,1));mix(m*np.exp(-((X-1256)/2.6)**2-((dy-6)/5)**2)*.18,np.clip(L*1.2+.1,0,1))
    mix(np.exp(-((X-1273.4)/2.4)**2)*np.clip((hw+2-dy)/6,0,1)*.62,L*[.72,.50,.50]);mix(np.exp(-((X-1272.5)/2.2)**2-((dy-hw-.5)/2.4)**2)*.18,s*[.74,.55,.52]);mix(g(1305,0,3.8,13)*.18,s*[.76,.60,.57])
    # brows: single hairs along a gentle arch
    BR=np.zeros((n,n),np.float32);b0,b1=o.get('b0',27),o.get('b1',64);px=lambda x,d,sd:(int(np.interp(723+sd*d,*YB)*n*16),int(np.interp(x,*XB)*n*16))
    for sd in(-1,1):
        for i in range(o.get('bn',170)):
            t=r.uniform(0,1)**.92;wd=o.get('bw',3.0)*(1-.55*t**1.5)*(.62+.38*min(1,t*6));c=o.get('by',1151)+o.get('tilt',0)*t-o.get('arch',3)*np.sin(t*2.4);f=r.uniform(-1,1);x0=c+f*wd;d0=b0+(b1-b0)*t;ln=r.uniform(4.5,8.5)*(1-.25*t);an=(.95-1.05*t)+f*.18
            cv2.line(BR,px(x0,d0,sd),px(x0-np.sin(an)*ln*.55,d0+np.cos(an)*ln,sd),float(r.uniform(.45,1)),2 if r.random()<.55 else 1,cv2.LINE_AA,4)
    BR=np.clip(cv2.GaussianBlur(BR,(0,0),.8)*.85+cv2.GaussianBlur(BR,(0,0),5)*.55,0,1);mix(BR*o.get('ba',.75),np.array(o['brow']))
    # scalp under the hair
    hl0=o.get('hl',1072);d=(hl0-X)-((dy/88)**2.6)*20*(X>1040)+n2*2.2;hm=np.maximum(np.clip(d/18,0,1),np.maximum(np.clip((dy-150)/22,0,1)*np.clip((1166+(dy-150)*.55-X)/20,0,1),np.clip((dy-224)/14,0,1)*np.clip((1232-X)/22,0,1)))
    hm=np.where(((X-1187)/38)**2+((dy-199)/25)**2<1.15,0,hm)*o.get('scalp',.9);mix(hm,np.array(o['hair']))
    im[:24,:24]=1.;return np.clip(im,0,1)
def eyetex(iris,n=256,white=(.94,.925,.915),ri=.60,pup=.44):
    y,x=np.mgrid[0:n,0:n]/(n/2)-1;r=np.hypot(x,y);a=np.arctan2(y,x);im=np.ones((n,n,3))*np.array(white);im*=1-.30*np.clip(r-.55,0,1)[...,None]
    im*=1-.34*np.clip((-y-.10)*1.6,0,1)[...,None]                       # shade under the upper lid
    base=np.array(iris);t=np.clip(r/ri,0,1);fib=.5+.5*np.sin(a*41+np.sin(a*7)*2+r*7);i=base*((.55+.75*np.clip((y+.35)*1.1,0,1.1))*(.80+.35*fib*t))[...,None]
    m=np.clip((ri-r)*34,0,1)[...,None];im=im*(1-m)+np.clip(i,0,1)*m;m=np.exp(-((r-ri)/.050)**2)[...,None]*.78;im=im*(1-m)+base*.12*m
    m=np.clip((ri*pup-r)*34,0,1)[...,None];im=im*(1-m)+.012*m
    for cx,cy,rad,k in((-.20,-.24,.115,1.),(.20,.20,.055,.75)): m=np.clip((rad-np.hypot(x-cx,y-cy))*22,0,1)[...,None]*k;im=im*(1-m)+m
    return np.clip(im,0,1)
EYE=(.0,.0)
def eyeballs(m,v,cell):
    u0,v0,sz,sv=cell
    for s,sg in(('l',1),('r',-1)):
        idx=np.unique([i for f in F[f'helper-{s}-eye'] for i,_ in f]);c=v[idx].mean(0);r=np.ptp(v[idx][:,1])/2;P=[];U=[]
        for a in np.linspace(0,1.45,10):
            for b in np.linspace(0,2*np.pi,21): P.append(c+r*np.array([np.sin(a)*np.cos(b)-.02*sg,np.sin(a)*np.sin(b),np.cos(a)]));k=np.sin(a)*.485;U.append([u0+sz*(.5+k*np.cos(b)),v0+sv*(.5-k*np.sin(b))])
        q=[[i*21+j,(i+1)*21+j,(i+1)*21+j+1,i*21+j+1] for i in range(9) for j in range(20)];m.add(P,U,bone('head'),(1,1,1),quads(q))
def soft(v,H,nose=10,it=26):
    """returns head positions with shallow nostrils and a normal field taken from a smoothed copy"""
    ids=np.array(sorted({i for f in F['body'] for i,_ in f if head[i]+neck[i]>.5}));mp=-np.ones(len(v),int);mp[ids]=np.arange(len(ids));q=np.array([[mp[i] for i,_ in f] for f in F['body'] if all(mp[i]>=0 for i,_ in f)])
    uv={}
    for f in F['body']:
        for i,t in f: uv.setdefault(i,VT[t])
    X=np.array([uv[i][0]*1400 for i in ids]);dy=np.abs(np.array([(1-uv[i][1])*1400-723 for i in ids]));p=v[ids].copy()
    m=np.clip(1-np.hypot((X-1234)/10,(dy-8)/12),0,1)*2.2;m2=np.clip(1-np.hypot((X-1272.5)/8,(dy-23.5)/8),0,1)*.35;m3=.0*X;m=np.maximum(m,np.maximum(m2,m3 if nose>8 else 0))
    if nose>8: # cheeks and jaw become one even curve, away from eyes, nose, mouth and ears
        pa=np.abs(p[:,0]);ey=p[(np.abs(X-1174)<4)&(np.abs(dy-46)<8)][:,1].mean();m=np.maximum(m,.85*np.clip((pa-.36)/.12,0,1)*np.clip((ey-.10-p[:,1])/.12,0,1)*np.clip((p[:,2]-.16)/.2,0,1)*np.clip((p[:,1]-(p[(np.abs(X-1335)<4)&(dy<3)][:,1].mean()+.02))/.12,0,1))
    m=np.clip(m,0,1)[:,None]
    for _ in range(nose): p=p*(1-m)+smooth(p,q,1,None,.6)*m
    s=smooth(p,q,it,None,.5);n0=normals(p,quads(q));n1=normals(s,quads(q))
    eye=np.exp(-((X-1174)/9)**2-((dy-46)/15)**2);k=(.80*np.clip((1320-X)/30,0,1)*np.clip((X-1090)/20,0,1)*np.clip((150-dy)/40,0,1)*(1-.55*eye))[:,None];n=n0*(1-k)+n1*k;n/=np.linalg.norm(n,axis=1,keepdims=True);v=v.copy();v[ids]=p;N=np.zeros_like(v);N[ids]=n;return v,N,mp
def headpart(v,H,skin,shirt=None,so=None):
    m=Mesh();sel=(head+neck+W[:,B['chest']]>.6)&(v[:,1]>H[B['neck']][1]-.30);k={};P=[];U=[];Wt=[];q=[]
    for f in F['body']:
        if not all(sel[i] for i,_ in f): continue
        r=[]
        for i,t in f:
            if (i,t) not in k: k[(i,t)]=len(P);P.append(v[i]);Wt.append(W[i]);U.append(VT[t])
            r.append(k[(i,t)])
        q.append(r)
    src=[i for i,_ in k];P=np.array(P);U=np.array(U);uv=fuv(U);px,py=U[:,0]*1400,(1-U[:,1])*1400;o=(px<890)|(py>1200);c=np.ones((len(P),3));sk=np.array(skin);W0=(.01,.01)
    uv[o]=W0;c[o]=[.86,.53,.50];c[o&(px<890)&(px>215)]=sk*.95;c[o&(px<=215)]=sk*[.62,.46,.42];nr=normals(P,quads(q))
    if so is not None: g=np.linalg.norm(so[src],axis=1)>.5;nr[g]=so[src][g]
    m.add(P,uv,np.array(Wt),c,quads(q),nr);return m
# ---- library hair and lashes, fitted with their own reference triangles
def proxy(path,v,sc=1.):
    j=json.load(open(PX+path));r=np.array(j['ref_vIdxs']);w=np.array(j['weights']);o=np.array(j['offsets'])
    k=np.array([abs(v[a]-v[b])[ax]/d for a,b,ax,d in((5399,11998,0,1.48),(791,881,1,2.3298),(962,5320,2,1.9221))])
    p=(v[r]*w[...,None]).sum(1)+o*k*sc;uvs=np.array(j['uvs'][0]).reshape(-1,2);f=np.array(j['faces']).reshape(-1,10);assert (f[:,0]==11).all()
    mp={};P=[];U=[];Q=[];I=[]
    for a in f:
        z=[]
        for i,t in zip(a[1:5],a[6:10]):
            if (i,t) not in mp: mp[(i,t)]=len(P);P.append(p[i]);U.append([uvs[t][0],1-uvs[t][1]]);I.append(i)
            z.append(mp[(i,t)])
        Q.append(z)
    return np.array(P),np.array(U),np.array(Q),np.array(I)
def inorm(P,t,I):
    n=np.zeros((I.max()+1,3));a=np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]])
    for k in range(3): np.add.at(n,I[t[:,k]],a)
    n=n[I];return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def tris(Q): t=quads(Q);return t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
def hairpart(name,v,H):
    P,U,Q,I=proxy(f'hair/{name}/{name}.json',v);t=tris(Q);m=Mesh();ny=H[B['neck']][1]
    lim=H[B['chest']][1]+1.05;y1=ny-.10
    if name in('long01','Braid01') and P[:,1].min()<lim:   # end above the school bag
        lo=P[:,1]<y1;f=(y1-lim)/(y1-P[:,1].min());P[lo,1]=y1-(y1-P[lo,1])*f;
    nr=inorm(P,t,I);c=np.array([0,np.percentile(P[:,1],70),np.median(P[:,2])]);out=P-c;out/=np.linalg.norm(out,axis=1,keepdims=True)
    # library strips are single sheets: make every normal look away from the head, then soften towards the round shape
    nr=np.where(((nr*out).sum(1)<0)[:,None],-nr,nr);nr=nr*.62+out*.5;nr/=np.linalg.norm(nr,axis=1,keepdims=True)
    k=np.clip((P[:,1]-(ny-.35))/.9,0,1)[:,None];m.add(P,U,k*bone('head')+(1-k)*bone('chest'),(1,1,1),t,nr);return m
def lashes(v,keep=.62):
    P,U,Q,I=proxy('eyelashes/eyelashes02/eyelashes02.json',v);Q=Q[U[Q][:,:,1].mean(1)<.555];m=Mesh();uvb={}
    for f in F['body']:
        for i,t in f: uvb.setdefault(i,VT[t])
    ids=np.array([i for i in uvb if head[i]>.6 and i<13380 and 1168.5<uvb[i][0]*1400<1174.8 and 30<abs((1-uvb[i][1])*1400-723)<60]);d,j=cKDTree(v[ids]).query(P);root=v[ids[j]];P=root+(P-root)*keep+[0,0,.006]
    use=np.unique(Q);mp=-np.ones(len(P),int);mp[use]=np.arange(len(use));m.add(P[use],np.stack([.5+U[use][:,0]*.5,U[use][:,1]],1),bone('head'),(1,1,1),tris(mp[Q]));return m
def lock(m,h,p0,pe,w0,w1,lift,u,bulge=.10,S=9,curl=0.,shade=1.,rows=5):
    """one lock: a slightly domed strip that follows the skull; u = window of the strand picture"""
    sc=h.sc;P=[];U=[];N=[]
    ctr=[];nrm=[]
    for i in range(S+1):
        t=i/S;p=p0*(1-t)+pe*t;r,l,n=h.rad(p);o=(lift[0]+(lift[1]-lift[0])*t+.055*np.sin(np.pi*min(1,t*1.1)))*sc;ctr.append(h.c+n*(r+o));nrm.append(n)
    ctr=np.array(ctr)
    for i in range(S+1):
        t=i/S;d=ctr[min(i+1,S)]-ctr[max(i-1,0)];s=np.cross(d,nrm[i]);s/=np.linalg.norm(s);w=(w0+(w1-w0)*t)*sc
        for k in range(rows):
            x=k/(rows-1)*2-1;P.append(ctr[i]+s*w*x*.5+nrm[i]*(bulge*w*(1-x*x))+s*curl*sc*t*t);N.append(nrm[i]+s*x*.55);U.append([u[0]+(u[1]-u[0])*(x*.5+.5),u[2]+(u[3]-u[2])*t])
    q=np.array([[i*rows+k,i*rows+k+1,(i+1)*rows+k+1,(i+1)*rows+k] for i in range(S) for k in range(rows-1)]);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);t=quads(q);nn=normals(np.array(P),t)
    if (nn*N).sum()<0: t=t[:,::-1]
    m.add(P,U,bone('head'),(shade,)*3,t,N)
def sidelocks(m,h,r,L_):
    for s in(-1,1):
        for az0,az1,e1,w0,w1,lf in L_:
            C=[];S=12
            for i in range(S+1):
                t=i/S;az=az0+(az1-az0)*min(1,t*1.5)**.8;el=.62+(-.62-.62)*t;d=np.array([s*np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]);rr,_,_=h.rad(h.c+d);C.append((rr+lf*h.sc*min(1,.1+t*3.2))*d)
            C=np.array(C);kf=int(S*.52);yb=C[kf][1]
            for i in range(kf+1,S+1): C[i]=C[kf]+np.array([s*.04*h.sc*(i-kf)/(S-kf),(e1-.55)*h.sc*(i-kf)/(S-kf),-.03*h.sc*(i-kf)/(S-kf)])
            for _ in range(3): C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
            P=[];U=[];N=[];rows=5;uu=r.uniform(.08,.2) if s<0 else r.uniform(.34,.46)
            for i in range(S+1):
                t=i/S;tg=C[min(i+1,S)]-C[max(i-1,0)];n=C[i]/np.linalg.norm(C[i]);sd=np.cross(tg,n);sd/=np.linalg.norm(sd);w=(w0+(w1-w0)*t)*h.sc
                for k in range(rows): x=k/(rows-1)*2-1;P.append(h.c+C[i]+sd*w*x*.5+n*.16*w*(1-x*x));N.append(n+sd*x*.6+np.array([0,.25,.9]));U.append([uu+.05*x*.5,.42+.565*t])
            q=np.array([[i*rows+k,i*rows+k+1,(i+1)*rows+k+1,(i+1)*rows+k] for i in range(S) for k in range(rows-1)]);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);tt=quads(q);nn=normals(np.array(P),tt)
            if (nn*N).sum()<0: tt=tt[:,::-1]
            m.add(P,U,bone('head'),(1,1,1),tt,N)
def earcover(m,v): sidelocks(m,Head(v),np.random.default_rng(3),((1.14,1.36,-.80,.40,.30,.075),(1.40,1.52,-1.05,.42,.34,.06),(1.66,1.70,-1.10,.42,.36,.05)))
def bangpart(kind,v):
    """front hair in broad locks, drawn with the strand picture of the long hair"""
    m=Mesh();h=Head(v);r=np.random.default_rng({'see':4,'full':7,'side':5}[kind])
    def row(n,span,end,side,w0,w1,lift,vv,skip=0.,sweep=0.,x0=1052,sh=1.):
        for j in range(n):
            if r.random()<skip: continue
            a=((j+.5+r.uniform(-.18,.18))/n*2-1);dy=a*span;e=end+(side-end)*np.clip((abs(a)-.5)/.5,0,1)**1.4+r.uniform(-3,3);uu=r.uniform(.075,.215) if r.random()<.5 else r.uniform(.335,.475);uw=.062
            lock(m,h,h.uvpos(x0,dy*.80),h.uvpos(e,np.clip(dy*1.05+sweep,-118,118)),w0*r.uniform(.9,1.1),w1*r.uniform(.85,1.1),lift,(uu-uw/2,uu+uw/2,vv-r.uniform(0,.05),.985),curl=r.uniform(-.02,.02),shade=sh*r.uniform(.93,1.05))
    if kind=='full': row(11,74,1158,1163,.36,.25,(.03,.075),.52);row(10,78,1159,1166,.33,.21,(.05,.105),.55,sh=1.04);row(9,70,1154,1160,.22,.12,(.07,.13),.58,sh=1.06)
    if kind=='see': row(9,74,1157,1164,.24,.11,(.03,.075),.52);row(7,78,1160,1168,.17,.08,(.05,.10),.55,.1,sh=1.05)
    if kind=='side': row(10,70,1150,1156,.36,.26,(.03,.08),.52,sweep=24);row(8,68,1150,1158,.28,.17,(.055,.115),.55,sweep=30,sh=1.05)
    if kind in('full','see'): sidelocks(m,h,r,((.74,1.10,-.30,.16,.05,.07),(.84,1.18,-.55,.14,.035,.09)))
    return m
def hairimg(name,out,lift=1.):
    """keep the strands, drop the colour: the game multiplies the chosen hair colour"""
    f=[x for x in os.listdir(PX+f'hair/{name}/textures')][0];a=cv2.imread(PX+f'hair/{name}/textures/{f}',-1).astype(np.float32)/255;al=a[...,3];l=a[...,:3].max(2)*.5+a[...,:3].mean(2)*.5
    m=al>.5;hi=np.percentile(l[m],97);med=np.median(l[m]);l=np.clip(l/med*.50,0,1.25);l=l**.85
    if name=='long01':
        h_=l.shape[0];y=np.arange(h_)/h_;rm=np.array([np.median(l[i][m[i]]) if m[i].sum()>8 else np.nan for i in range(h_)]);ok=~np.isnan(rm);rm=np.interp(np.arange(h_),np.where(ok)[0],rm[ok]);rm=np.convolve(np.pad(rm,20,'edge'),np.ones(41)/41,'valid');l=l/rm[:,None]*(.50+.20*np.exp(-((y-.30)/.07)**2)+.13*np.exp(-((y-.66)/.06)**2))[:,None]
    im=np.dstack([np.clip(l,0,1)*255]*3+[al*255]).astype(np.uint8);im[:22,:300][al[:22,:300]<.99]=0
    cv2.imwrite(f'../img/{out}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,88])
def out(name,parts,tex,H,y0,k,extra=None,outdir='av'):
    """parts: [(tag, mesh)] -> one js file"""
    global _p;blob=b'';o={'name':name,'meshes':[]}
    for tag,mm in parts:
        p=(np.concatenate(mm.p)-[0,y0,0])*k;n=np.concatenate(mm.nr);uv=np.concatenate(mm.uv);w=np.concatenate(mm.w);c=np.concatenate(mm.c);t=np.concatenate(mm.t)
        i=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,i,1);ww/=ww.sum(1,keepdims=True);wi=np.round(ww*255).astype(int);wi[:,0]+=255-wi.sum(1);a=np.abs(p).max();rec=dict(tag=tag,nv=len(p),ni=int(t.size),sc=float(a),off=len(blob));z=lambda b:b+b'\0'*(-len(b)%4)
        blob+=z((p/a*32767).astype('<i2').tobytes())+z((n*127).astype('i1').tobytes())+(np.clip(uv,0,1)*65535).astype('<u2').tobytes()+i.astype('u1').tobytes()+wi.astype('u1').tobytes()+z((np.clip(c,0,1)*255).astype('u1').tobytes())+z(t.astype('<u2').tobytes());o['meshes'].append(rec)
    if H is not None: o['bones']=np.round((H-[0,y0,0])*k,4).tolist()
    if extra: o.update(extra)
    os.makedirs(f'../js/{outdir}',exist_ok=True);open(f'../js/{outdir}/{name}.js','w').write('export const meta='+json.dumps(o)+';\nexport const data="'+base64.b64encode(blob).decode()+'";\n')
    if tex is not None: cv2.imwrite(f'../img/{name}.webp',(np.clip(tex,0,1)[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90])
    print(name,[(x['tag'],x['nv'],x['ni']//3) for x in o['meshes']],len(blob)//1024,'KB')
