"""the girl's head, made from nothing: a lofted smooth form with a hand painted face. No body-scan features are used, only the ears."""
import sys;_a=sys.argv[1:];sys.argv=sys.argv[:1]
import avatar as AV
from avatar import *
from scipy.interpolate import PchipInterpolator as PI
# rings from crown to neck: height at front, side, back; depth of front, widest point, back; half width; front exponent
R_=np.array([
 # y front, side, back | z front, widest, back | half width | roundness front, back | shade | head weight
 [5.215,5.215,5.215, .52, .44, .36,.050,2.0,2.0,0,1],[5.17,5.17,5.17, .82, .42, .06,.285,2.0,2.0,0,1],[5.06,5.06,5.06,1.03, .40,-.18,.420,2.05,2.0,0,1],[4.88,4.88,4.88,1.18, .39,-.36,.530,2.1,2.0,0,1],[4.68,4.68,4.68,1.272,.39,-.46,.592,2.15,2.0,0,1],[4.48,4.48,4.48,1.318,.40,-.51,.625,2.2,2.0,0,1],[4.28,4.28,4.26,1.338,.42,-.52,.640,2.22,2.0,0,1],[4.12,4.12,4.10,1.340,.44,-.50,.640,2.22,2.0,0,1],
 [3.98,3.98,3.95,1.335,.46,-.45,.622,2.18,1.9,0,1],[3.86,3.86,3.82,1.332,.49,-.38,.600,2.14,1.8,0,1],[3.75,3.77,3.72,1.326,.53,-.32,.570,2.10,1.7,0,1],[3.65,3.69,3.64,1.318,.57,-.28,.537,2.06,1.6,0,1],[3.56,3.63,3.57,1.306,.60,-.25,.503,2.03,1.55,0,1],[3.47,3.585,3.52,1.288,.61,-.23,.474,2.0,1.55,0,1],[3.40,3.55,3.48,1.258,.61,-.22,.450,2.0,1.55,0,1],[3.34,3.518,3.45,1.208,.60,-.215,.427,1.98,1.6,0,1],[3.30,3.48,3.42,1.130,.57,-.21,.401,1.97,1.7,.05,1],
 [3.278,3.435,3.39,1.010,.50,-.21,.370,1.96,1.8,.45,1],[3.268,3.38,3.35,.870,.42,-.21,.341,2.0,1.9,.85,.95],[3.25,3.31,3.29,.745,.34,-.22,.320,2.0,2.0,1,.85],[3.16,3.20,3.19,.665,.27,-.235,.308,2.0,2.0,.9,.55],[3.03,3.07,3.06,.620,.21,-.25,.312,2.0,2.0,.75,.25],[2.88,2.89,2.88,.585,.18,-.26,.345,2.0,2.0,.6,.05],[2.60,2.60,2.62,.570,.12,-.31,.440,2.0,2.0,.6,0]])
NR,NC=84,80
ATTR=None
def loft():
    global ATTR
    s=np.r_[0,np.cumsum(np.hypot(np.hypot(np.diff(R_[:,0]),np.diff(R_[:,3])*.6),np.diff(R_[:,6])*.6))];s/=s[-1]
    f=[PI(s,R_[:,k]) for k in range(11)];y=f[0](np.linspace(0,1,2000));d=np.where((y<4.2)&(y>3.35),2.3,1.);d[:120]*=.6;c=np.cumsum(d);c=(c-c[0])/(c[-1]-c[0]);t=np.interp(np.linspace(0,1,NR),c,np.linspace(0,1,2000));q=np.stack([g(t) for g in f],1);ATTR=q[:,9:]
    # angles: dense across the face, sparse at the back
    a=np.linspace(-1,1,NC+1);th=np.pi*(np.sign(a)*(.42*np.abs(a)+.58*np.abs(a)**2.6));P=np.zeros((NR,NC+1,3))
    for i,(yf,ys,yb,zf,zc,zb,w,n,nb) in enumerate(q[:,:9]):
        c,s_=np.cos(th),np.sin(th);fr=c>=0;e=np.where(fr,2/n,2/nb);P[i,:,0]=w*np.sign(s_)*np.abs(s_)**e;P[i,:,2]=np.where(fr,zc+(zf-zc)*np.abs(c)**e,zc+(zc-zb)*-np.abs(c)**e);P[i,:,1]=np.where(fr,ys+(yf-ys)*c*c,ys+(yb-ys)*c*c)
    return P,th
# the crown is pressed down and the back drawn in, the same way for skull, hair and front hair
CR,BK=.145,.06
def crown(p):
    p=np.array(p,float);t=np.clip((p[...,1]-4.2)/1.15,0,1.2);u=np.maximum(p[...,1]-4.2,0);p[...,1]=np.where(p[...,1]>4.2,4.2+u*(1-CR*t),p[...,1]);z=p[...,2];p[...,2]=np.where(z<.1,.1+(z-.1)*(1-BK),z);return p
G_=lambda u:np.exp(-u*u)
def relief(P,th):
    """soft features pushed out of the smooth form"""
    x,y=P[...,0],P[...,1];X=np.abs(x);fr=np.clip(np.cos(th)*3,0,1)[None,:]*np.clip((P[...,2]-.62)/.25,0,1)
    st=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
    d=-.040*G_((X-.272)/.140)*G_((y-4.035)/.100)+.020*G_((X-.274)/.110)*G_((y-3.99)/.078)
    h=np.where(y>3.742,1-st(3.742,4.10,y),st(3.678,3.742,y))**np.where(y>3.742,2.1,1.);sg=.040+.020*(1-st(3.74,3.98,y));d+=.088*h*G_(x/sg)+.016*G_(x/.06)*st(3.72,3.88,y)*(1-st(4.1,4.3,y))
    d+=.008*G_((X-.050)/.022)*G_((y-3.714)/.028)+.014*G_((X-.37)/.16)*G_((y-3.72)/.14)
    d+=.010*G_(x/.21)*G_((y-3.52)/.105)+.021*G_(x/.095)*G_((y-3.545)/.024)+.025*G_(x/.080)*G_((y-3.482)/.028)-.016*np.exp(-(x/.115)**4)*G_((y-3.516)/.010)+.010*G_(x/.12)*G_((y-3.355)/.045)
    P=P.copy();P[...,2]+=d*fr;return P
TS2=1024;SS=2
X0,X1,Y0,Y1=-.95,.95,2.85,4.95
def face_uv(P,th):
    u=(P[...,0]-X0)/(X1-X0);v=1-(P[...,1]-Y0)/(Y1-Y0);b=np.cos(th)<-.02;u=np.where(b[None,:],np.where(np.sin(th)>0,.985,.015)[None,:],u);return np.stack([u,np.clip(v,.004,.996)],-1)
def portrait(o):
    n=TS2*SS;yy,xx=np.mgrid[0:n,0:n].astype(np.float32);x=X0+(xx+.5)/n*(X1-X0);y=Y1-(yy+.5)/n*(Y1-Y0);X=np.abs(x);sk=np.array(o['skin'],np.float32);im=np.ones((n,n,3),np.float32)*sk
    r=np.random.default_rng(2);no=cv2.resize(r.normal(size=(64,64)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC);im*=1+.0025*no[...,None]
    def mix(m,c): 
        nonlocal im;m=np.clip(m,0,1)[...,None];im=im*(1-m)+np.array(c,np.float32)*m
    def curve(pts,k=200):   # smooth curve through points, returned as polyline in pixels
        p=np.array(pts,float);t=np.linspace(0,1,len(p));q=np.stack([PI(t,p[:,j])(np.linspace(0,1,k)) for j in(0,1)],1);return q
    px=lambda q:np.stack([(q[:,0]-X0)/(X1-X0)*n,(Y1-q[:,1])/(Y1-Y0)*n],1)
    def fill(q,soft=0.):
        m=np.zeros((n,n),np.uint8);cv2.fillPoly(m,[np.int32(px(q)*16)],255,cv2.LINE_AA,4);m=m.astype(np.float32)/255;return cv2.GaussianBlur(m,(0,0),soft*n) if soft else m
    def stroke(q,w,soft=0.):  # tapered stroke, w = width per point
        p=px(q);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;nr=np.stack([-t[:,1],t[:,0]],1);w=np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(w)),w)*n/(X1-X0)/2;m=np.zeros((n,n),np.uint8);cv2.fillPoly(m,[np.int32(np.r_[p+nr*w[:,None],(p-nr*w[:,None])[::-1]]*16)],255,cv2.LINE_AA,4);m=m.astype(np.float32)/255;return cv2.GaussianBlur(m,(0,0),soft*n) if soft else m
    # colour of the skin
    mix(G_((X-.405)/.145)*G_((y-3.765)/.080)*o['blush'],sk*np.array([1.03,.70,.69]));mix(G_(x/.05)*G_((y-3.735)/.04)*o['blush']*.45,sk*np.array([1.02,.78,.75]));mix(G_(x/.13)*G_((y-3.345)/.045)*o['blush']*.25,sk*np.array([1.02,.80,.78]))
    mix(G_(x/.065)*G_((y-3.657)/.018)*.12,sk*np.array([.72,.52,.50]))
    for s in(-1,1):
        f=lambda q:np.array(q)*[s,1]
        mix(cv2.GaussianBlur(fill(curve(f([[.020,3.684],[.034,3.693],[.050,3.687],[.038,3.679],[.020,3.684]]))),(0,0),2.4)*.42,sk*np.array([.58,.36,.33]))
        up=curve(f([[.124,3.948],[.160,4.020],[.220,4.068],[.288,4.078],[.360,4.050],[.418,3.990]]));lo=curve(f([[.418,3.990],[.386,3.930],[.326,3.898],[.256,3.892],[.184,3.908],[.124,3.948]]));eye=np.r_[up,lo]
        # warm shade around the lids
        mix(G_((X-.275)/.17)*G_((y-4.085)/.050)*(s*x>0)*o['shade'],sk*np.array([.80,.58,.56]));mix(G_((X-.412)/.055)*G_((y-3.980)/.045)*(s*x>0)*o['shade']*.8,sk*np.array([.78,.52,.50]))
        if o.get('hollow'): mix(G_((X-.272)/.19)*G_((y-3.97)/.15)*(s*x>0)*o['hollow'],np.array([.16,.11,.14]))
        # double eyelid and the soft fold under the eye
        mix(stroke(up+np.array([s*.006,.040])*np.sin(np.linspace(.35,2.9,200))[:,None],[.001,.006,.007,.007,.003],.0006)*.55,sk*np.array([.56,.36,.34]));q=lo[::-1]+[0,-.034];mix(stroke(q[20:180],[.0,.006,.006,.0],.0016)*.26,sk*np.array([.66,.44,.44]));q=lo[::-1]+[0,-.016];mix(stroke(q[20:180],[.0,.018,.018,.0],.003)*.30,np.minimum(sk*1.06,1))
        e=fill(eye);A=(s*x-.0);cx,cy,ri=.270,3.993,.0985;d=np.hypot((A-cx),(y-cy)*1.0)/ri
        wh=np.array(o['white'],np.float32);sh=np.clip((y-3.99)/.10,0,1)[...,None];W_=wh*(1-.30*sh);W_=W_*(1-.10*np.clip(np.abs(A-cx)/.16,0,1)[...,None]);W_[...,1:]*=(1-.05*np.clip((.19-A)/.05,0,1)[...,None])
        a=np.arctan2(y-cy,A-cx);ir=np.array(o['iris'],np.float32);v=np.clip((cy-y)/ri*.5+.5,0,1);I=ir[None,None]*(.42+1.10*v**1.5)[...,None]*(1+.10*np.sin(a*31+3*np.sin(a*7)))[...,None];I=I+np.array(o['glowc'],np.float32)*(G_((d-.62)/.22)*np.clip(v-.45,0,1)*1.1)[...,None]
        rim=np.clip((d-.80)/.18,0,1)[...,None];I=I*(1-.80*rim);pu=np.clip((o['pup']-d)*14,0,1)[...,None];I=I*(1-pu)+np.array([.02,.015,.02])*pu;I=I*(1-.45*np.clip((y-cy)/ri,0,1)**1.2)[...,None]
        im_=np.clip((1.0-d)*22,0,1)[...,None];E_=W_*(1-im_)+I*im_
        for hx,hy,hr,ha in((-.036,.040,.027,1.),(-.018,.018,.010,.6),(.040,-.040,.0125,.8)):
            if o.get('hollow') and hr>.02: hr=.012
            h_=np.clip((1-np.hypot((x-(s*cx+hx))/hr,(y-(cy+hy))/(hr*1.18)))*7,0,1)*ha;E_=E_*(1-h_[...,None])+h_[...,None]
        im=im*(1-e[...,None])+E_*e[...,None]
        # corner, lashes
        mix(G_((A-.130)/.011)*G_((y-3.948)/.011)*.8,np.array([.86,.55,.52]));L_=np.array(o['lash'],np.float32);up2=np.r_[up,f([[.438,3.990],[.456,4.006]])]
        mix(stroke(up2,[.004,.009,.015,.0195,.023,.024,.014,.0]),L_);mix(stroke(up+[0,.008],[.0,.012,.016,.02,.02],.0014)*.5,L_);mix(stroke(lo[::-1][70:],[.0,.003,.005,.008])*.62,L_*1.6+.04)
        for k,ln,ag in((96,.024,1.62),(114,.029,1.42),(130,.033,1.22),(145,.037,1.02),(159,.041,.84),(172,.043,.66),(184,.042,.50),(195,.036,.36)):
            b=up[k];e1=b+np.array([s*np.cos(ag),np.sin(ag)])*ln;md=(b+e1)/2+np.array([s*.006,-.0035]);mix(stroke(curve([b,md,e1],40),[.0070,.0040,.0])*.9,L_)
        for k,ln in((40,.012),(56,.014),(73,.014),(90,.012)): b=lo[k];mix(stroke(curve([b,b+[s*.003,-ln*.6],b+[s*.007,-ln]],20),[.0030,.0020,.0])*.45,L_*1.6+.05)
        # brow
        bq=curve(f([[.138,4.205],[.215,4.236],[.305,4.248],[.392,4.230],[.462,4.190]]));mix(stroke(bq,[.018,.028,.027,.018,.0],.0022)*o['browa'],np.array(o['brow']))
        for k in range(8,190,7): b=bq[k]+[0,-.008];g=r.uniform(.55,.95);mix(stroke(curve([b,b+[s*.022,.010*g],b+[s*.044,.013*g]],16),[.006,.004,.0])*o['browa']*.45,np.array(o['brow'])*.8)
    # mouth: colour strongest at the line between the lips
    seam=curve([[-.122,3.539],[-.078,3.520],[-.030,3.517],[0,3.512],[.030,3.517],[.078,3.520],[.122,3.539]]);top=curve([[-.122,3.539],[-.080,3.548],[-.030,3.560],[0,3.553],[.030,3.560],[.080,3.548],[.122,3.539]]);bot=curve([[-.122,3.539],[-.084,3.490],[-.040,3.465],[0,3.460],[.040,3.465],[.084,3.490],[.122,3.539]]);L=np.array(o['lip'],np.float32)
    u=fill(np.r_[top,seam[::-1]],.0020);l=fill(np.r_[seam,bot[::-1]],.0026);ds=np.abs(y-(3.514+.024*(X/.122)**2));mix(u*(.42+.40*np.exp(-ds/.018)),L*[.94,.86,.86]);mix(l*(.36+.46*np.exp(-ds/.022)),L);mix(G_((x-.0)/.050)*G_((y-3.482)/.010)*.34*l,np.minimum(L*1.18+.16,1));mix(stroke(seam,[.0,.007,.009,.0095,.009,.007,.0],.0007)*.85,L*[.48,.30,.32])
    for s in(-1,1): mix(G_((s*x-.127)/.011)*G_((y-3.541)/.010)*.30,sk*np.array([.70,.48,.46]))
    mix(G_(x/.09)*G_((y-3.432)/.014)*.13,sk*np.array([.78,.60,.58]))
    return cv2.resize(np.clip(im,0,1),(TS2,TS2),interpolation=cv2.INTER_AREA)
LOOK=dict(skin=(.985,.848,.785),lip=(.905,.475,.485),blush=.34,shade=.17,white=(.975,.965,.965),iris=(.33,.195,.145),glowc=(.50,.30,.19),pup=.40,lash=(.085,.055,.055),brow=(.40,.27,.22),browa=.62)
PALE=dict(skin=(.560,.600,.610),lip=(.36,.34,.38),blush=.0,shade=.55,white=(.76,.78,.75),iris=(.10,.10,.10),glowc=(.0,.0,.0),pup=.62,lash=(.05,.045,.05),brow=(.15,.14,.15),browa=.5,hollow=.55)
EZ,ES=.255,.93
def ears(m,skin,P):
    AV.ELL=False;v,H=build(GIRL);AV.ELL=True;uv={i:VT[t] for f in F['body'] for i,t in f}
    q=[]
    for f in F['body']:
        if len(f)==4 and all(((uv[i][0]*1400-1187)/40)**2+((abs((1-uv[i][1])*1400-723)-199)/27)**2<1.45 and head[i]>.5 for i,_ in f): q.append([i for i,_ in f])
    ids=np.unique(q);mp={a:b for b,a in enumerate(ids)};p=v[ids].copy();q=np.array([[mp[i] for i in f] for f in q])
    from collections import Counter
    e=Counter(tuple(sorted((f[k],f[(k+1)%4]))) for f in q for k in range(4));rim=np.unique([i for k,n in e.items() if n==1 for i in k])
    S=P.reshape(-1,3);S=S[(S[:,0]>.25)&(S[:,2]>-.2)&(S[:,2]<1.15)];T_=cKDTree(S[:,1:]);p2=p.copy()
    for s in(-1,1):
        k=p[:,0]*s>0;r=np.array([i for i in rim if k[i]]);A=np.c_[np.ones(len(r)),p[r][:,1:]];co=np.linalg.lstsq(A,np.abs(p[r][:,0]),rcond=None)[0];o=np.abs(p[k][:,0])-np.c_[np.ones(k.sum()),p[k][:,1:]]@co;c=p[k][:,1:].mean(0);yz=(p[k][:,1:]-c)*ES+c+[-.01,EZ];d,ii=T_.query(yz,k=6);w=1/(d+.01);xs=(S[ii][...,0]*w).sum(1)/w.sum(1);p2[k,0]=s*(xs+o*ES+.002);p2[k,1:]=yz
    m.add(p2,np.tile([.015,.5],(len(p),1)),bone('head'),(1.0,.955,.94),quads(q));return H
def under_hair(P,th):
    AV.ELL=False;v,_=build(GIRL);AV.ELL=True;hd=Head(v);e=(np.abs(hd.hp[:,0])>.735)&(hd.hp[:,1]<4.3);hp=hd.hp[~e];c=np.array([0,4.25,.38]);d=hp-c;R=np.linalg.norm(d,axis=1);tr=cKDTree(d/R[:,None]);q=P.reshape(-1,3)-c;l=np.linalg.norm(q,axis=1);dd,ii=tr.query(q/l[:,None],k=6);w=1/(dd+.03);rr=(R[ii]*w).sum(1)/w.sum(1)*.950
    y=P[...,1].ravel();z=P[...,2].ravel();on=np.clip(np.maximum((.74-z)/.24,(y-4.40)/.20),0,1)*np.clip((y-3.78)/.22,0,1);k=np.where(l>rr,1+(rr/l-1)*on,1.);return (c+q*k[:,None]).reshape(P.shape)
class NH:
    """radius lookup on the new head, with face positions taken from the old one"""
    def __init__(s,P,v):
        s.old=Head(v);s.sc=s.old.sc;s.c=np.array([0,4.12,.38]);s.hp=P.reshape(-1,3);s.hp=s.hp[s.hp[:,1]>3.2];d=s.hp-s.c;s.R=np.linalg.norm(d,axis=1);s.t=cKDTree(d/s.R[:,None])
    def rad(s,p):
        q=p-s.c;l=np.linalg.norm(q);dd,ii=s.t.query(q/l,k=5);k=1/(dd+.01);return (s.R[ii]*k).sum()/k.sum(),l,q/l
    def uvpos(s,x,dy): return crown(s.old.uvpos(x,dy))
# hairline on one side, from the middle of the forehead over the temple, round the ear, to the nape
LINE=np.array([[0,4.70,1.20],[.20,4.69,1.18],[.37,4.62,1.10],[.49,4.51,1.01],[.555,4.39,.95],[.585,4.26,.90],[.60,4.185,.82],[.61,4.165,.70],[.615,4.14,.56],[.61,4.02,.45],[.59,3.86,.39],[.54,3.70,.30],[.40,3.58,.05],[.20,3.53,-.12],[0,3.51,-.18]])
def cap(m,h):
    """combed-back hair that grows out of the hairline"""
    r=np.random.default_rng(5);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(LINE,axis=0),axis=1))];d/=d[-1];T_=np.array([0,4.42,-.52])-h.c;T_/=np.linalg.norm(T_);S=8;rows=3
    for s in(-1,1):
        N_=62
        for j in range(N_):
            t0=(j+.5+r.uniform(-.2,.2))/N_;p=np.array([np.interp(t0,d,LINE[:,k]) for k in range(3)]);p[0]*=s;a=p-h.c;a/=np.linalg.norm(a);b=T_+np.array([s*.10*r.uniform(.2,1),r.uniform(-.12,.12),0]);b/=np.linalg.norm(b);om=np.arccos(np.clip(a@b,-1,1));C=[];NN=[]
            for i in range(S+1):
                t=i/S;u_=t*.42;n=(np.sin((1-u_)*om)*a+np.sin(u_*om)*b)/np.sin(om);n/=np.linalg.norm(n);R,_,_=h.rad(h.c+n);C.append(h.c+n*(R+.002+.010*min(1,t*4)+.005*r.uniform(0,1)*min(1,t*4)));NN.append(n)
            C=np.array(C);NN=np.array(NN);uu=r.uniform(.085,.205) if r.random()<.5 else r.uniform(.345,.465);P=[];U=[];N=[];w0=.105*r.uniform(.85,1.15)
            for i in range(S+1):
                t=i/S;tg=C[min(i+1,S)]-C[max(i-1,0)];sd=np.cross(tg,NN[i]);sd/=np.linalg.norm(sd);w=w0*(1-.35*t)*min(1,.12+t*5)
                for k in range(rows): x=k-1;P.append(C[i]+sd*w*x*.5+NN[i]*.10*w*(1-x*x));N.append(NN[i]+sd*x*.35);U.append([uu+.032*x,.965-.20*t])
            q=np.array([[i*rows+k,i*rows+k+1,(i+1)*rows+k+1,(i+1)*rows+k] for i in range(S) for k in range(rows-1)]);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);tt=quads(q);nn=normals(np.array(P),tt)
            if (nn*N).sum()<0: tt=tt[:,::-1]
            m.add(P,U,bone('head'),(r.uniform(.92,1.04)*(1-.38*np.clip((t0-.48)/.08,0,1)),)*3,tt,N)
def shape():
    P,th=loft();P=relief(P,th);P=under_hair(P,th);k=(np.clip((np.abs(th)-1.45)/.35,0,1)[None,:]*np.clip((3.95-P[...,1])/.2,0,1)*np.clip((P[...,1]-2.7)/.15,0,1))[...,None]*.9
    for _ in range(26):
        Q=P.copy();Q[1:-1]=(P[:-2]+P[2:])/4+P[1:-1]/2;Q[:,0]=Q[:,-1]=(Q[:,1]+Q[:,-2])/2;R2=Q.copy();R2[:,1:-1]=(Q[:,:-2]+Q[:,2:])/4+Q[:,1:-1]/2;P=P*(1-k)+R2*k
    return crown(P),th
def make():
    P,th=shape();U=face_uv(P,th);m=Mesh();n=NC+1;q=np.array([[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(NR-1) for j in range(NC)]);p=P.reshape(-1,3);t=quads(q);nr=normals(p,t)
    if (nr[len(p)//2-n//2*0]@(p[len(p)//2]-[0,4,.4]))<0: t=t[:,::-1];nr=-nr
    # the seam at the back is hidden by hair, close its normals anyway
    N=nr.reshape(NR,n,3);a=N[:,0]+N[:,-1];a/=np.linalg.norm(a,axis=1,keepdims=True);N[:,0]=N[:,-1]=a;nr=N.reshape(-1,3)
    yv=p[:,1];hw=np.repeat(ATTR[:,1],n);sd=np.repeat(ATTR[:,0],n);cw=np.clip((2.80-yv)/.22,0,1)*.45;w=hw[:,None]*bone('head')+(1-hw)[:,None]*((1-cw)[:,None]*bone('neck')+cw[:,None]*bone('chest'));col=1-sd[:,None]*np.array([.11,.145,.15])
    # the scalp behind the hairline is dark, so nothing shines through the strands
    TH=np.array([[np.arctan2(abs(a),c-.38),b] for a,b,c in LINE]);ang=np.arctan2(np.abs(p[:,0]),p[:,2]-.38);lim=np.interp(ang,np.maximum.accumulate(TH[:,0]),TH[:,1]);dk=np.clip((yv-lim-.05)/.06,0,1)*(hw>.9);col=col*(1-dk[:,None])+np.array([.26,.19,.16])*dk[:,None]
    m.add(p,U.reshape(-1,2),w,col,t,nr);em=Mesh();H=ears(em,LOOK['skin'],P);v,_=build(GIRL);cp=Mesh();cap(cp,NH(P,v));return m,H,cp,em
def strip(m,C,NN,W_,u,v0,v1,shade,rows=5,dome=.14):
    S=len(C)-1;P=[];U=[];N=[]
    for i in range(S+1):
        tg=C[min(i+1,S)]-C[max(i-1,0)];n=NN[i];sd=np.cross(tg,n);sd/=np.linalg.norm(sd)
        for k in range(rows): x=k/(rows-1)*2-1;P.append(C[i]+sd*W_[i]*x*.5+n*dome*W_[i]*(1-x*x));N.append(n+sd*x*.6);U.append([u[0]+(u[1]-u[0])*(x*.5+.5),v0+(v1-v0)*i/S])
    q=np.array([[i*rows+k,i*rows+k+1,(i+1)*rows+k+1,(i+1)*rows+k] for i in range(S) for k in range(rows-1)]);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);tt=quads(q);nn=normals(np.array(P),tt)
    if (nn*N).sum()<0: tt=tt[:,::-1]
    m.add(P,U,bone('head'),(shade,)*3,tt,N)
def strand(m,pts,w,u,v0,v1,r,S=12):
    """a lock along a curve through points, wide in the middle, closing to a tip"""
    p=np.array(pts,float);t=np.linspace(0,1,len(p));C=np.stack([PI(t,p[:,k])(np.linspace(0,1,S+1)) for k in range(3)],1);n=C-np.array([0,0,.34]);n[:,1]=0;n/=np.linalg.norm(n,axis=1,keepdims=True);strip(m,C,n,np.interp(np.linspace(0,1,S+1),np.linspace(0,1,len(w)),w),u,v0,v1,r.uniform(.94,1.04))
SIDE=[([(.40,4.60,1.13),(.535,4.32,1.05),(.588,4.05,1.00),(.578,3.80,.985),(.515,3.55,1.01)],(.06,.15,.13,.075,.0)),([(.47,4.53,1.05),(.590,4.25,.965),(.625,3.98,.930),(.618,3.71,.920),(.572,3.42,.945)],(.06,.15,.13,.075,.0))]
def locks(m,r,n=2,ln=1.):
    for s in(-1,1):
        for pts,w in SIDE[:n]:
            p=np.array(pts)+r.uniform(-.008,.008,(5,3));p[1:,1]=p[0,1]+(p[1:,1]-p[0,1])*ln*r.uniform(.96,1.05);p[:,0]*=s;uu=r.uniform(.09,.20) if s<0 else r.uniform(.35,.46);strand(m,p,w,(uu-.034,uu+.034),.50,.975,r)
def bangs(kind,h):
    """front hair: every lock starts at the crown and falls to the brow, so no cut edge shows on top"""
    m=Mesh();r=np.random.default_rng({'see':4,'full':7,'side':5}[kind]);S=12
    def lay(n,span,yc,ys,wd,top,lift,sweep=0.,off=0.,sh=1.,skip=0.,tip=.72):
        for j in range(n):
            if r.random()<skip: continue
            a=(j+.5+off)/n*2-1+r.uniform(-.03,.03);ye=yc+(ys-yc)*np.clip((abs(a)-.35)/.65,0,1)**1.6+r.uniform(-.018,.018);az1=np.radians(a*span+sweep*(1-.3*abs(a)));az0=np.radians(a*62+sweep*.5);el0=np.radians(77);e1=0.
            for _ in range(4): d=np.array([np.sin(az1)*np.cos(e1),np.sin(e1),np.cos(az1)*np.cos(e1)]);R=h.rad(h.c+d)[0]+lift*.5;e1=np.arcsin(np.clip((ye-h.c[1])/R,-.9,.9))
            C=[];NN=[]
            for i in range(S+1):
                t=i/S;el=el0+(e1-el0)*t**.94;az=az0+(az1-az0)*t**.7;d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]);C.append(h.c+d*(h.rad(h.c+d)[0]+np.interp(t,[0,.16,.45,.78,1],[top,top+.035,lift,lift*.86,lift*.46])));NN.append(d)
            W_=np.interp(np.linspace(0,1,S+1),[0,.12,.45,.8,1],[.02,.42,.95,.62+.38*(tip>.6),tip])*wd*r.uniform(.9,1.1);uu=r.uniform(.075,.215) if r.random()<.5 else r.uniform(.335,.475);strip(m,np.array(C),np.array(NN),W_,(uu-.031,uu+.031),.36,.985,sh*r.uniform(.93,1.05),dome=.10)
    if kind=='full': lay(9,39,4.165,4.04,.225,.100,.145);lay(10,37,4.17,4.06,.200,.108,.163,sh=1.04);lay(7,32,4.18,4.13,.12,.115,.180,sh=1.06);lay(13,41,4.150,4.05,.275,.078,.110,sh=.40)   # the last lies under the others and closes the gaps
    if kind=='see': lay(8,39,4.17,4.04,.185,.100,.135,tip=.42);lay(7,35,4.15,4.08,.110,.108,.152,sh=1.05,tip=.45);lay(17,40,4.165,4.075,.105,.080,.112,sh=.62,tip=.40)   # fine hair behind the gaps
    if kind=='side':
        def sweep(a0,a1,ye,wd,lift,top,tip,sh=1.,hook=0.,rise=-.10):
            az1,az0,el0,e1=np.radians(a1),np.radians(a0),np.radians(76),0.
            for _ in range(4): d=np.array([np.sin(az1)*np.cos(e1),np.sin(e1),np.cos(az1)*np.cos(e1)]);R=h.rad(h.c+d)[0]+lift*.5;e1=np.arcsin(np.clip((ye-h.c[1])/R,-.9,.9))
            C=[];NN=[]
            for i in range(S+1):
                t=i/S;el=el0+(e1-el0)*t**(.94+rise);az=az0+(az1-az0)*t**.80+np.radians(hook)*np.clip((t-.55)/.45,0,1)**2;d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]);C.append(h.c+d*(h.rad(h.c+d)[0]+np.interp(t,[0,.16,.45,.78,1],[top,top+.035,lift,lift*.85,lift*.45])));NN.append(d)
            W_=np.interp(np.linspace(0,1,S+1),[0,.12,.45,.75,1],[.02,.45,1.,.85,tip])*wd*r.uniform(.92,1.08);uu=r.uniform(.075,.215) if r.random()<.5 else r.uniform(.335,.475);strip(m,np.array(C),np.array(NN),W_,(uu-.031,uu+.031),.36,.985,sh*r.uniform(.94,1.05),dome=.11)
        p0=13.   # parted above one eye; both sides swing out and down to the cheeks
        for j,(a,ye) in enumerate(((2,4.30),(8,4.21),(15,4.165),(23,4.13),(31,4.09),(39,4.02),(47,3.90))): sweep(p0-4-a*.50,p0-9-a*1.12,ye+r.uniform(-.012,.012),.200,.150,.102,.16,hook=-7)
        for j,(a,ye) in enumerate(((5,4.25),(13,4.17),(21,4.13),(30,4.08),(40,3.98))): sweep(p0-4-a*.50,p0-10-a*1.14,ye,.130,.172,.110,.06,sh=1.05,hook=-9)
        for j,(a,ye) in enumerate(((2,4.32),(8,4.20),(15,4.11),(23,3.98),(30,3.84))): sweep(p0+2+a*.55,p0+6+a*1.02,ye,.180,.148,.102,.16,hook=7)
        for j,(a,ye) in enumerate(((5,4.26),(12,4.14),(20,4.02))): sweep(p0+3+a*.5,p0+7+a*1.05,ye,.120,.168,.110,.06,sh=1.05,hook=9)
    locks(m,r)
    return m
def fit(mesh,f):
    for i,q in enumerate(mesh.p): mesh.p[i]=f(q)
    return mesh
def style(a):
    """how a library style is laid on the smaller head"""
    k={'long':1.,'pony':.985,'bob':.93,'wave':.90,'braid':.92,'mini':.93}[a]
    def f(p):
        q=crown(p);u=np.clip((3.9-q[:,1])/.7,0,1);bk=np.clip((.15-q[:,2])/.3,0,1);q[:,2]-=bk*u*(.05+(.11 if a in('long','braid') else 0.));q[:,0]*=k;return q
    return f
def part_fringe(m,h,a,wide=None,cut=None):
    """splits off what hangs over the face, so that chosen front hair can replace it"""
    p=np.concatenate(m.p);t=np.concatenate(m.t);c=p[t].mean(1);d=c-h.c;az=np.degrees(np.arctan2(np.abs(c[:,0]),c[:,2]-.38));wide=a=='mini' if wide is None else wide;cut=a in('pony','braid','mini') if cut is None else cut;fr=((az<36)&(c[:,1]<4.80)&(c[:,2]>.6))|((az<(66 if wide else 47))&(c[:,1]<(4.62 if wide else 4.34))&(c[:,2]>(.55 if wide else .70)));fr&=a not in('long','pony');r=[];ear=(c[:,1]<4.235)&(c[:,1]>3.3)&(c[:,2]>.40)&(np.abs(c[:,0])>.40)&cut;fr&=~ear
    for k in(~fr&~ear,fr):
        u,iv=np.unique(t[k],return_inverse=True);q=Mesh()
        if len(u): q.add(p[u],np.concatenate(m.uv)[u],np.concatenate(m.w)[u],np.concatenate(m.c)[u],iv.reshape(-1,3),np.concatenate(m.nr)[u])
        r.append(q)
    return r
if __name__=='__main__':
    import make_avatar as M
    what=_a or ['head','hair','bangs'];b,_=build([]);y0=b[:13380,1].min()-.10;k=1.48/(b[:13380,1].max()-y0)
    if 'head' in what:
        m,H,cp,em=make();out('h_girl',[('head',m),('ear',em),('cap',cp)],portrait(LOOK),H,y0,k,{'h':1.48})
        cv2.imwrite('../img/h_girl_g.webp',(portrait(PALE)[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88])
    if 'hair' in what:
        AV.ELL=False;vh,H=build(GIRL);AV.ELL=True;h=NH(shape()[0],build(GIRL)[0])
        for a,n in {'long':'long01','pony':'ponytail01','bob':'bob02','wave':'bob01','braid':'Braid01','mini':'short03'}.items():
            hp_,fr=part_fringe(fit(hairpart(n,vh,H),style(a)),h,a);out(f'hr_girl_{a}',[('hair',hp_)]+([('fringe',fr)] if fr.n else []),None,None,y0,k)
    if 'bangs' in what:
        v,_=build(GIRL);h=NH(shape()[0],v)
        for b in('see','full','side'): out(f'bg_girl_{b}',[('bangs',bangs(b,h))],None,None,y0,k)
