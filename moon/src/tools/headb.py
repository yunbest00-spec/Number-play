"""the boy's head: the same way of building as head2.py, with his own form, face and hair"""
import sys;_b=sys.argv[1:];sys.argv=sys.argv[:1]
import head2 as H,avatar as AV,numpy as np,cv2
from head2 import *
from avatar import BOY
R=H.R_.copy()
H.R_=np.array([*R[:4],
 [4.68,4.68,4.68,1.272,.39,-.46,.600,2.15,2.0,0,1],[4.48,4.48,4.48,1.318,.40,-.51,.636,2.2,2.0,0,1],[4.28,4.28,4.26,1.338,.42,-.52,.654,2.22,2.0,0,1],[4.12,4.12,4.10,1.340,.44,-.50,.656,2.22,2.0,0,1],[3.98,3.98,3.95,1.335,.46,-.45,.646,2.18,1.9,0,1],[3.86,3.86,3.82,1.332,.49,-.38,.627,2.14,1.8,0,1],[3.75,3.77,3.72,1.326,.53,-.32,.602,2.10,1.7,0,1],[3.65,3.69,3.64,1.318,.57,-.28,.573,2.08,1.6,0,1],
 [3.555,3.625,3.57,1.306,.60,-.25,.543,2.06,1.55,0,1],[3.455,3.57,3.51,1.290,.62,-.23,.514,2.05,1.55,0,1],[3.375,3.53,3.46,1.264,.62,-.22,.486,2.05,1.55,0,1],[3.305,3.492,3.42,1.216,.61,-.215,.456,2.04,1.6,0,1],[3.255,3.452,3.39,1.140,.58,-.21,.424,2.0,1.7,.05,1],
 [3.232,3.405,3.36,1.020,.51,-.21,.390,1.98,1.8,.45,1],[3.220,3.345,3.32,.880,.43,-.215,.360,2.0,1.9,.85,.95],[3.200,3.275,3.26,.760,.35,-.225,.344,2.0,2.0,1,.85],[3.12,3.165,3.15,.685,.28,-.24,.338,2.0,2.0,.9,.55],[3.0,3.04,3.03,.640,.22,-.25,.342,2.0,2.0,.75,.25],[2.88,2.89,2.88,.60,.18,-.26,.365,2.0,2.0,.6,.05],[2.60,2.60,2.62,.575,.12,-.31,.450,2.0,2.0,.6,0]])
H.GIRL=BOY   # ears and skull limits come from his own base head
def relief(P,th):
    x,y=P[...,0],P[...,1];X=np.abs(x);fr=np.clip(np.cos(th)*3,0,1)[None,:]*np.clip((P[...,2]-.62)/.25,0,1);G=H.G_
    st=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
    d=-.044*G((X-.270)/.140)*G((y-4.020)/.095)+.018*G((X-.272)/.110)*G((y-3.975)/.072)+.012*G((X-.28)/.17)*G((y-4.17)/.05)
    h=np.where(y>3.730,1-st(3.730,4.12,y),st(3.664,3.730,y))**np.where(y>3.730,1.9,1.);sg=.046+.022*(1-st(3.73,3.98,y));d+=.098*h*G(x/sg)+.020*G(x/.066)*st(3.72,3.88,y)*(1-st(4.1,4.3,y))
    d+=.010*G((X-.056)/.024)*G((y-3.702)/.030)+.012*G((X-.38)/.16)*G((y-3.72)/.14)
    d+=.010*G(x/.22)*G((y-3.505)/.105)+.018*G(x/.105)*G((y-3.527)/.022)+.022*G(x/.088)*G((y-3.468)/.027)-.015*np.exp(-(x/.125)**4)*G((y-3.503)/.010)+.016*G(x/.14)*G((y-3.315)/.055)
    P=P.copy();P[...,2]+=d*fr;return P
H.relief=relief
def portrait(o):
    X0,X1,Y0,Y1=H.X0,H.X1,H.Y0,H.Y1;G=H.G_;n=H.TS2*H.SS;yy,xx=np.mgrid[0:n,0:n].astype(np.float32);x=X0+(xx+.5)/n*(X1-X0);y=Y1-(yy+.5)/n*(Y1-Y0);X=np.abs(x);sk=np.array(o['skin'],np.float32);im=np.ones((n,n,3),np.float32)*sk
    r=np.random.default_rng(3);no=cv2.resize(r.normal(size=(64,64)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC);im*=1+.003*no[...,None]
    def mix(m,c):
        nonlocal im;m=np.clip(m,0,1)[...,None];im=im*(1-m)+np.array(c,np.float32)*m
    def curve(pts,k=200): p=np.array(pts,float);t=np.linspace(0,1,len(p));return np.stack([PI(t,p[:,j])(np.linspace(0,1,k)) for j in(0,1)],1)
    px=lambda q:np.stack([(q[:,0]-X0)/(X1-X0)*n,(Y1-q[:,1])/(Y1-Y0)*n],1)
    def fill(q,soft=0.):
        m=np.zeros((n,n),np.uint8);cv2.fillPoly(m,[np.int32(px(q)*16)],255,cv2.LINE_AA,4);m=m.astype(np.float32)/255;return cv2.GaussianBlur(m,(0,0),soft*n) if soft else m
    def stroke(q,w,soft=0.):
        p=px(q);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;nr=np.stack([-t[:,1],t[:,0]],1);w=np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(w)),w)*n/(X1-X0)/2;m=np.zeros((n,n),np.uint8);cv2.fillPoly(m,[np.int32(np.r_[p+nr*w[:,None],(p-nr*w[:,None])[::-1]]*16)],255,cv2.LINE_AA,4);m=m.astype(np.float32)/255;return cv2.GaussianBlur(m,(0,0),soft*n) if soft else m
    mix(G((X-.40)/.15)*G((y-3.77)/.085)*o['blush'],sk*np.array([1.02,.76,.72]));mix(G(x/.055)*G((y-3.725)/.04)*o['blush']*.5,sk*np.array([1.01,.80,.76]));mix(G((X-.066)/.020)*G((y-3.80)/.10)*.10,sk*np.array([.80,.62,.56]));mix(G(x/.07)*G((y-3.645)/.018)*.14,sk*np.array([.72,.52,.48]))
    for s in(-1,1):
        f=lambda q:np.array(q)*[s,1];side=(s*x>0)
        mix(cv2.GaussianBlur(fill(curve(f([[.022,3.671],[.038,3.681],[.056,3.675],[.042,3.666],[.022,3.671]]))),(0,0),2.4)*.46,sk*np.array([.55,.35,.31]))
        up=curve(f([[.130,3.948],[.166,4.004],[.222,4.040],[.288,4.049],[.354,4.028],[.410,3.976]]));lo=curve(f([[.410,3.976],[.380,3.930],[.322,3.906],[.256,3.902],[.188,3.915],[.130,3.948]]));eye=np.r_[up,lo]
        mix(G((X-.275)/.16)*G((y-4.062)/.045)*side*o['shade'],sk*np.array([.78,.58,.53]));mix(G((X-.150)/.05)*G((y-4.06)/.09)*side*.10,sk*np.array([.78,.60,.55]))
        mix(stroke(up+np.array([s*.006,.032])*np.sin(np.linspace(.35,2.9,200))[:,None],[.0,.004,.006,.006,.003],.0006)*.42,sk*np.array([.54,.36,.32]));q=lo[::-1]+[0,-.032];mix(stroke(q[20:180],[.0,.006,.006,.0],.0018)*.20,sk*np.array([.68,.48,.45]))
        e=fill(eye);A=s*x;cx,cy,ri=.270,3.981,.0885;d=np.hypot(A-cx,y-cy)/ri
        wh=np.array(o['white'],np.float32);sh=np.clip((y-3.97)/.09,0,1)[...,None];W_=wh*(1-.32*sh);W_=W_*(1-.10*np.clip(np.abs(A-cx)/.15,0,1)[...,None])
        a=np.arctan2(y-cy,A-cx);ir=np.array(o['iris'],np.float32);v=np.clip((cy-y)/ri*.5+.5,0,1);I=ir[None,None]*(.45+1.00*v**1.4)[...,None]*(1+.13*np.sin(a*29+3*np.sin(a*5)))[...,None];I=I+np.array(o['glowc'],np.float32)*(G((d-.60)/.24)*np.clip(v-.42,0,1))[...,None]
        rim=np.clip((d-.80)/.18,0,1)[...,None];I=I*(1-.78*rim);pu=np.clip((.42-d)*14,0,1)[...,None];I=I*(1-pu)+np.array([.02,.016,.018])*pu;I=I*(1-.45*np.clip((y-cy)/ri,0,1)**1.2)[...,None];im_=np.clip((1.0-d)*22,0,1)[...,None];E_=W_*(1-im_)+I*im_
        for hx,hy,hr,ha in((-.031,.032,.021,1.),(.034,-.034,.010,.7)):
            h_=np.clip((1-np.hypot((x-(s*cx+hx))/hr,(y-(cy+hy))/(hr*1.15)))*7,0,1)*ha;E_=E_*(1-h_[...,None])+h_[...,None]
        im=im*(1-e[...,None])+E_*e[...,None]
        mix(G((A-.135)/.011)*G((y-3.948)/.010)*.7,np.array([.84,.56,.52]));L_=np.array(o['lash'],np.float32)
        mix(stroke(np.r_[up,f([[.422,3.968]])],[.003,.008,.0125,.0145,.015,.014,.008,.0]),L_);mix(stroke(up+[0,.006],[.0,.010,.013,.013,.010],.0014)*.40,L_);mix(stroke(lo[::-1][80:],[.0,.003,.005,.006])*.45,L_*1.8+.06)
        for k,ln,ag in((150,.017,.95),(168,.019,.70),(184,.018,.48)): b=up[k];e1=b+np.array([s*np.cos(ag),np.sin(ag)])*ln;mix(stroke(curve([b,(b+e1)/2+[s*.003,-.002],e1],30),[.0060,.0035,.0])*.8,L_)
        # brow: a soft base and single hairs that lean outwards
        bq=curve(f([[.126,4.158],[.200,4.190],[.296,4.206],[.390,4.194],[.468,4.146]]));br=np.array(o['brow'],np.float32);mix(stroke(bq,[.020,.041,.040,.026,.0],.0030)*o['browa']*.76,br)
        for k in range(3,194,3):
            t=k/200;wd=np.interp(t,[0,.2,.6,1],[.016,.024,.021,.006]);b=bq[k]+[0,r.uniform(-1,.6)*wd];an=np.interp(t,[0,.25,.6,1],[1.25,.62,.25,-.30])+r.uniform(-.12,.12);ln=r.uniform(.030,.050)*(1-.35*t);e1=b+np.array([s*np.cos(an),np.sin(an)])*ln;mix(stroke(curve([b,(b+e1)/2+[0,.002],e1],14),[.0055,.0040,.0])*o['browa']*r.uniform(.35,.7),br*r.uniform(.7,1.1))
    seam=curve([[-.133,3.519],[-.086,3.506],[-.032,3.506],[0,3.501],[.032,3.506],[.086,3.506],[.133,3.519]]);top=curve([[-.133,3.519],[-.086,3.530],[-.031,3.541],[0,3.535],[.031,3.541],[.086,3.530],[.133,3.519]]);bot=curve([[-.133,3.519],[-.092,3.474],[-.044,3.452],[0,3.448],[.044,3.452],[.092,3.474],[.133,3.519]]);L=np.array(o['lip'],np.float32)
    u=fill(np.r_[top,seam[::-1]],.0024);l=fill(np.r_[seam,bot[::-1]],.0032);ds=np.abs(y-(3.503+.016*(X/.133)**2));mix(u*(.34+.30*np.exp(-ds/.018)),L*[.92,.86,.84]);mix(l*(.28+.34*np.exp(-ds/.022)),L);mix(G(x/.055)*G((y-3.470)/.010)*.22*l,np.minimum(L*1.15+.14,1));mix(stroke(seam,[.0,.006,.008,.009,.008,.006,.0],.0007)*.80,L*[.46,.32,.31])
    for s in(-1,1): mix(G((s*x-.138)/.011)*G((y-3.520)/.010)*.28,sk*np.array([.70,.50,.46]))
    mix(G(x/.10)*G((y-3.420)/.014)*.15,sk*np.array([.76,.60,.55]));return cv2.resize(np.clip(im,0,1),(H.TS2,H.TS2),interpolation=cv2.INTER_AREA)
FACE=dict(skin=(.950,.796,.714),lip=(.800,.500,.460),blush=.20,shade=.15,white=(.965,.958,.955),iris=(.27,.170,.115),glowc=(.40,.26,.15),lash=(.085,.060,.052),brow=(.185,.130,.105),browa=.92)
H.LINE=np.array([[0,4.72,1.20],[.20,4.71,1.18],[.37,4.66,1.10],[.50,4.55,1.01],[.575,4.42,.95],[.605,4.28,.90],[.618,4.20,.82],[.628,4.175,.70],[.632,4.15,.56],[.625,4.02,.45],[.600,3.86,.39],[.55,3.70,.30],[.41,3.56,.05],[.22,3.48,-.12],[0,3.46,-.18]])
def burns(m,h,r):
    """short hair in front of the ear, close to the skin"""
    for s in(-1,1):
        for k,(x0,z0,y1) in enumerate(((.600,.925,3.99),(.612,.895,3.93),(.620,.860,3.96),(.626,.830,4.03))):
            C=[];NN=[]
            for i in range(9):
                t=i/8;p=np.array([s*(x0-.02*(1-t)),4.46+(y1-4.46)*t,z0-.03*(1-t)+.012*t]);R_,_,n=h.rad(p);C.append(h.c+n*(R_+.006+.014*np.sin(np.pi*min(1,t*1.1)*.9)));NN.append(n)
            uu=r.uniform(.09,.20);H.strip(m,np.array(C),np.array(NN),np.interp(np.linspace(0,1,9),[0,.35,.75,1],[.03,.085,.06,.0]),(uu-.02,uu+.02),.70,.975,r.uniform(.8,.95),rows=3,dome=.05)
def bangs(kind,h):
    """his front hair: loose pointed locks. side = parted, full = over the forehead, see = light"""
    m=Mesh();r=np.random.default_rng({'see':14,'full':17,'side':15}[kind]);S=12
    def lock(az0,az1,ye,wd,lift,top,tip,sh=1.,el0=75,rise=.0,hook=0.):
        e1=0.;a1=np.radians(az1);a0=np.radians(az0);e0=np.radians(el0)
        for _ in range(4): d=np.array([np.sin(a1)*np.cos(e1),np.sin(e1),np.cos(a1)*np.cos(e1)]);q=h.rad(h.c+d)[0]+lift*.5;e1=np.arcsin(np.clip((ye-h.c[1])/q,-.9,.9))
        C=[];NN=[]
        for i in range(S+1):
            t=i/S;el=e0+(e1-e0)*t**(.94+rise);az=a0+(a1-a0)*(t**.75)+np.radians(hook)*np.clip((t-.6)/.4,0,1)**2;d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]);C.append(h.c+d*(h.rad(h.c+d)[0]+np.interp(t,[0,.16,.45,.78,1],[top,top+.04,lift,lift*.84,lift*.42])));NN.append(d)
        W_=np.interp(np.linspace(0,1,S+1),[0,.12,.45,.75,1],[.02,.45,1.,.82,tip])*wd*r.uniform(.9,1.1);uu=r.uniform(.075,.215) if r.random()<.5 else r.uniform(.335,.475);H.strip(m,np.array(C),np.array(NN),W_,(uu-.031,uu+.031),.36,.985,sh*r.uniform(.92,1.06),dome=.12)
    if kind=='side':
        P_=-13   # parting a little to one side; the hair rises at the root and falls away from it
        for j,(a,ye) in enumerate(((3,4.30),(10,4.20),(18,4.14),(26,4.11),(34,4.07),(42,4.02))): lock(P_+3+a*.55,P_+9+a*1.32,ye+r.uniform(-.015,.015),.215,.165,.115,.12,rise=-.12,hook=7)
        for j,(a,ye) in enumerate(((7,4.27),(15,4.18),(23,4.13),(31,4.08))): lock(P_+4+a*.5,P_+10+a*1.35,ye,.150,.190,.125,.05,sh=1.06,rise=-.10,hook=9)
        for j,(a,ye) in enumerate(((3,4.33),(10,4.21),(18,4.13),(27,4.05))): lock(P_-3-a*.55,P_-7-a*1.10,ye+r.uniform(-.015,.015),.205,.160,.115,.12,rise=-.12,hook=-6)
        for j,(a,ye) in enumerate(((7,4.26),(15,4.16),(23,4.09))): lock(P_-4-a*.5,P_-8-a*1.12,ye,.140,.185,.125,.05,sh=1.06,rise=-.10,hook=-8)
    else:
        n,wd=((10,.200) if kind=='full' else (8,.165))
        for lay,(k,l,sh) in enumerate(((n,.140,1.),(n-1,.165,1.04),(n-3,.185,1.07))):
            if kind=='see' and lay==2: continue
            for j in range(k): a=(j+.5)/k*2-1+r.uniform(-.05,.05);lock(a*60+6,a*39+7,4.205-.10*max(0,abs(a)-.45)/.55+r.uniform(-.035,.035),wd*(1-.2*lay),l,.100+.008*lay,.10 if lay else .16,sh=sh,hook=5)
    burns(m,h,r);return m
def style(a):
    k={'s1':.82,'s2':.80,'s4':.82,'mini':.84,'bob':.86}[a]
    def f(p):
        q=crown(p);u=np.clip((3.9-q[:,1])/.7,0,1);bk=np.clip((.15-q[:,2])/.3,0,1);q[:,2]-=bk*u*.05;q[:,0]*=k*(1-.10*np.clip((4.15-q[:,1])/.5,0,1));q[:,2]=.40+(q[:,2]-.40)*np.where(q[:,2]<.40,.93-.06*np.clip((4.2-q[:,1])/.6,0,1),1.);return q
    return f
if __name__=='__main__':
    what=_b or ['head','hair','bangs'];b,_=build([]);y0=b[:13380,1].min()-.10;k=1.48/(b[:13380,1].max()-y0);H.LOOK=FACE
    if 'head' in what:
        m,J,cp,em=H.make();burns(cp,NH(H.shape()[0],build(BOY)[0]),np.random.default_rng(8));out('h_boy',[('head',m),('ear',em),('cap',cp)],portrait(FACE),J,y0,k,{'h':1.48});cv2.imwrite('/home/claude/work/portrait_b.jpg',(portrait(FACE)[...,::-1]*255).astype(np.uint8)[180:920,180:844],[1,92])
    if 'hair' in what:
        vh,J=build(BOY);h=NH(H.shape()[0],vh)
        for a,n in {'s1':'short01','s2':'short02','s4':'short04','mini':'short03','bob':'bob02'}.items():
            hp_,fr=H.part_fringe(H.fit(hairpart(n,vh,J),style(a)),h,a,False,a!='bob');out(f'hr_boy_{a}',[('hair',hp_)]+([('fringe',fr)] if fr.n else []),None,None,y0,k)
    if 'bangs' in what:
        h=NH(H.shape()[0],build(BOY)[0])
        for q in('see','full','side'): out(f'bg_boy_{q}',[('bangs',bangs(q,h))],None,None,y0,k)
