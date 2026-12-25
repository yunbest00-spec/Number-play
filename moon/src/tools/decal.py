"""Marks on walls and floors: hands, scratches, cracks, damp, torn paper, drawings of children, webs, things that lie about. python3 decal.py -> img/decal.webp (8 x 4 cells)"""
import numpy as np,cv2,json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));from tex3 import fb,S,blur
C=256;K=2;n=C*K;R=np.random.default_rng
yy,xx=(np.mgrid[0:n,0:n].astype(np.float32)+.5)/n;soft=S(.0,.06,np.minimum(np.minimum(xx,1-xx),np.minimum(yy,1-yy)))
P=lambda q:np.int32(np.array(q)*n*16)
def noise(f,b=1.4,s=0,ax=1.,ay=1.): return fb(f,b,s,ax,ay,n=n)
def cell(col,a): return np.dstack([np.broadcast_to(np.asarray(col,np.float32),(n,n,3)) if np.ndim(col)<3 else col,np.clip(a,0,1)*soft]).astype(np.float32)
def over(b,c,a): a=np.clip(a,0,1)[...,None];A=b[...,3:]+a*(1-b[...,3:]);rgb=(np.asarray(c,np.float32)*a+b[...,:3]*b[...,3:]*(1-a))/np.maximum(A,1e-4);return np.dstack([rgb,A[...,0]]).astype(np.float32)
Z=lambda:np.zeros((n,n),np.float32)
def line(M,p,w,v=1.): cv2.polylines(M,[P(p)],False,float(v),max(1,int(round(w*K))),cv2.LINE_AA,4)
def hand(M,cx,cy,s,an=0,mir=1,v=1.,smear=0):
    """one print; every finger presses differently"""
    c,d=np.cos(an),np.sin(an);T=lambda x,y:(cx+(x*mir*c-y*d)*s,cy+(x*mir*d+y*c)*s);r=R(int(cx*999+cy*77));L=Z()
    e=lambda x,y,a,b,w,q:cv2.ellipse(L,(tuple(float(k)*n for k in T(x,y)),(a*2*s*n,b*2*s*n),np.degrees(an+w*mir)),float(q),-1,cv2.LINE_AA)
    e(.02,.30,.24,.13,.1,.95);e(-.16,.12,.10,.17,.25,.85);e(.18,.12,.09,.16,-.2,.9)
    for x,y,w,l in((-.40,.10,-.95,.20),(-.20,-.26,-.18,.25),(-.02,-.34,-.03,.28),(.15,-.29,.12,.25),(.31,-.14,.32,.19)):
        q=r.uniform(.55,1);e(x,y,.050,l*.42,w,q*.75);e(x+np.sin(w)*l*.62,y-np.cos(w)*l*.62,.062,.075,w,q);e(x-np.sin(w)*l*.35,y+np.cos(w)*l*.35,.058,.06,w,q*.8)
    if smear:
        G=L.copy()
        for i in range(1,42): G=np.maximum(G,np.roll(L,int(i*smear*n/42),0)*(1-i/42)**1.2*(.5+.5*np.clip(noise(40,.8,7,1.,.02),0,1)))
        L=G
    M[:]=np.maximum(M,blur(L,1.6)*v)
gr=noise(60,1.0,1);gm=noise(9,1.4,2);ink=lambda M,k=.5:M*np.clip(1-k*np.clip(gr*.7+gm*.35+.1,0,1.4),0,1)
soot=(.035,.032,.030);cells=[]
def add(c): cells.append(cv2.resize(c,(C,C),interpolation=cv2.INTER_AREA))
# ---- walls
M=Z();hand(M,.32,.40,.44,-.18,1);hand(M,.70,.56,.44,.22,-1,.85);add(cell(soot,ink(M,.55)*.82))
M=Z();hand(M,.36,.22,.40,-.05,1,1.,.55);hand(M,.68,.18,.40,.1,-1,.9,.62);add(cell(soot,ink(M,.6)*.80))
M=Z();r=R(3)
for i in range(4):
    x=.22+i*.155;p=[(x+.05*np.sin(t*2+i)+.10*t,.07+.80*t+.02*i) for t in np.linspace(0,1,14)];line(M,p,3.4+r.uniform(-1,1.4));line(M,[(a+.012,b) for a,b in p],1.2,.6)
c=over(cell((.72,.69,.62),blur(M,2.6)*.55),(.055,.048,.042),M*.95);add(c)
M=Z();r=R(4)
for g in range(7):
    x0,y0=.08+(g%4)*.23,.18+(g//4)*.40
    for i in range(4): line(M,[(x0+i*.036+r.normal()*.004,y0+r.normal()*.01),(x0+i*.036+r.normal()*.008,y0+.22+r.normal()*.02)],2.1,r.uniform(.6,1))
    if g<6: line(M,[(x0-.02,y0+.18+r.normal()*.02),(x0+.135,y0+.04+r.normal()*.02)],2.1,.9)
add(over(cell((.74,.71,.64),blur(M,1.6)*.40),(.07,.06,.055),ink(M,.3)))
def crack(seed,k=4,w=4.):
    M=Z();r=R(seed)
    def run(x,y,a,l,t):
        p=[(x,y)]
        for i in range(l):
            a+=r.normal()*.30;x+=np.cos(a)*.019;y+=np.sin(a)*.019;p.append((x,y))
            if t>1 and r.random()<.16: run(x,y,a+r.choice([-1,1])*r.uniform(.5,1.1),int(l*.5),t*.6)
        for i in range(len(p)-1): line(M,p[i:i+2],t*(1-.75*i/len(p)))
    for i in range(k): run(.5+r.normal()*.03,.5+r.normal()*.03,i/k*6.28+r.normal()*.4,22,w)
    return M
M=crack(5,4,4.4);add(over(cell((.70,.67,.60),np.clip(blur(M,2.4)-M*.4,0,1)*.55),(.028,.025,.022),M*.96))
f=np.hypot((xx-.5)/.30,(yy-.47)/.34)+.16*gm+.05*gr;hole=S(1.0,.95,f);rim=S(1.17,1.10,f)*(1-hole);by=((yy*9)%1);bx=((xx*4+.5*(np.floor(yy*9)%2))%1);mj=np.minimum(np.minimum(bx,1-bx)*.22*4,np.minimum(by,1-by));br=np.where((mj<.075)[...,None],np.array([.30,.28,.25]),np.array([.31,.135,.095]))*(1+.18*gr+.12*gm)[...,None];sh=np.clip(blur(np.roll(1-hole,(9,6),(0,1)),6)*1.3,0,1);c=over(cell((.66,.63,.565),rim),br*(1-.80*sh)[...,None],hole);c=over(c,(.03,.026,.023),crack(6,5,2.6)*(1-hole)*.85);add(c)
m=S(.35,1.9,noise(5,1.35,11)+1.5*np.exp(-(((xx-.5)/.30)**2+((yy-.42)/.30)**2))-.5);add(cell((.085,.095,.070),m*.86*(1-.25*np.clip(gr,0,1))))
st=noise(20,1.1,12,1.,.03);m=S(-.2,1.8,st+1.4*np.exp(-((xx-.5)/.20)**2)-.35)*S(1.,.15,yy)**.7;add(over(cell((.27,.145,.06),m*.72),(.10,.07,.045),S(.9,2.2,st+1.1*np.exp(-((xx-.5)/.13)**2)-.2)*S(.8,.02,yy)*.7))
def sheet(c,cx,cy,w,h,an,col,seed,torn=1.,rows=8,shadow=.55):
    ca,sa=np.cos(an),np.sin(an);X=(xx-cx)*ca+(yy-cy)*sa;Y=-(xx-cx)*sa+(yy-cy)*ca;e=noise(22,1.2,seed)*.010*torn;m=S(.0,.006,w/2-np.abs(X)+e*.3)*S(.0,.006,h/2-np.abs(Y)+e*(Y>0)*2.2+e*.3);s=np.roll(m,(int(.012*n),int(.009*n)),(0,1));c=over(c,(.01,.01,.01),blur(s,5)*(1-m)*shadow);sd=(1+.05*noise(5,1.6,seed+1)+.03*gr-.18*S(.2,1.5,noise(6,1.5,seed+2)))[...,None];c=over(c,np.array(col)*sd,m);r=R(seed);q=Z()
    for i in range(rows):
        y=-h*.36+i*h*.085
        if r.random()<.86: k=r.uniform(.35,.80);a=(cx+(-w*.38)*ca-y*sa,cy+(-w*.38)*sa+y*ca);b=(cx+(-w*.38+w*.76*k)*ca-y*sa,cy+(-w*.38+w*.76*k)*sa+y*ca);line(q,[a,b],1.8,.75)
    return over(c,(.20,.19,.18),q*m*.60),m
E=lambda:np.zeros((n,n,4),np.float32)
c,m=sheet(E(),.5,.5,.60,.74,.05,(.66,.62,.50),21,2.4);t=Z();cv2.fillPoly(t,[P([(.40,.10),(.60,.115),(.595,.165),(.395,.15)])],1.,cv2.LINE_AA,4);c=over(c,(.62,.56,.38),t*.72);add(c)
def crayon(M,p,w=4.,v=1.): line(M,p,w,v)
wax=lambda M:M*np.clip(.62+.55*noise(110,.6,31),0,1)
arc=lambda x,y,a,b,s=0,e=6.4,k=26:[(x+a*np.cos(t)*(1+.03*np.sin(t*5)),y+b*np.sin(t)) for t in np.linspace(s,e,k)]
c,m=sheet(E(),.5,.5,.84,.70,-.04,(.70,.68,.60),22,1.2,0);A,B_,D=Z(),Z(),Z()
for i,(x,h) in enumerate(((.24,.26),(.39,.22),(.54,.17),(.72,.24))):
    y=.70;crayon(A,arc(x,y-h,.036,.042));crayon(A,[(x,y-h+.042),(x,y-.07)]);crayon(A,[(x-.055,y-h+.10),(x,y-h+.07),(x+.055,y-h+.10)]);crayon(A,[(x-.035,y),(x,y-.07),(x+.035,y)])
r=R(32)
for i in range(60): a=r.uniform(0,6.28);crayon(D,[(.72+np.cos(a)*.075*r.uniform(.5,1),.46+np.sin(a)*.065),(.72-np.cos(a+.5)*.075,.46-np.sin(a+.4)*.065*r.uniform(.5,1))],3.2)
crayon(B_,arc(.20,.28,.05,.05));crayon(B_,[(.12,.735),(.9,.725)],3.6);c=over(c,(.10,.12,.22),wax(A)*m*.95);c=over(c,(.42,.33,.08),wax(B_)*m*.9);c=over(c,(.055,.045,.045),wax(D)*m);add(c)
c,m=sheet(E(),.5,.5,.72,.86,.06,(.68,.66,.58),23,1.2,0);A,B_,D=Z(),Z(),Z()
cv2.fillPoly(A,[P([(.40,.20),(.62,.19),(.63,.78),(.41,.79)])],.85,cv2.LINE_AA,4);crayon(A,[(.62,.40),(.80,.50)],7);crayon(D,[(.78,.47),(.90,.24)],6)
for x in(.47,.56): crayon(B_,arc(x,.30,.022,.026),4)
crayon(B_,[(.44,.40),(.47,.43),(.49,.39),(.52,.43),(.545,.39),(.57,.43),(.60,.39)],3.6);crayon(D,arc(.26,.20,.055,.055),4);crayon(D,[(.17,.80),(.86,.79)],3)
for i,x in enumerate((.22,.29)): crayon(D,arc(x,.66,.018,.020),3);crayon(D,[(x,.68),(x,.745)],3);crayon(D,[(x-.02,.79),(x,.745),(x+.02,.79)],3)
c=over(c,(.16,.085,.05),wax(A)*m*.95);c=over(c,(.60,.57,.46),wax(B_)*m);c=over(c,(.08,.09,.14),wax(D)*m*.95);add(c)
W=json.load(open('words.json'))
for i,(k,s) in enumerate((('찾아줘',.285),('꺼져',.42),('구해줘',.285))):
    st=[np.array(q) for q in W[k]];A=np.concatenate(st);lo,hi=A.min(0),A.max(0);s=min(.86/(hi-lo)[0],.62/(hi-lo)[1]);M=Z()
    for q in st: q=(q-(lo+hi)/2)*s+.5;line(M,q,8.5,.95);line(M,q+[.006,.004],4,1.)
    d=Z()
    for j,q in enumerate(st): q=(q[-1]-(lo+hi)/2)*s+.5;line(d,[tuple(q),(q[0]+.003,min(.97,q[1]+.05+.13*((j*37)%10)/10))],2.4,.8)
    add(cell((.040,.036,.036),np.clip(ink(M,.42)*.92+ink(d,.3)*.7,0,1)))
f=np.hypot((xx-.5)/.40,(yy-.60)/.44)+.20*gm+.05*gr;add(cell((.020,.018,.017),S(1.05,.25,f)*.90*S(.0,.25,yy+.05*gm)))
M=Z();r=R(41);cs=[(np.cos(a),np.sin(a)) for a in np.linspace(.04,1.53,9)]
for a,b in cs: line(M,[(0,0),(a*.93,b*.93)],1.1,.75)
for q in np.linspace(.14,.90,13):
    for i in range(8):
        a,b=np.array(cs[i])*q*r.uniform(.96,1.03),np.array(cs[i+1])*q*r.uniform(.96,1.03);mid=(a+b)/2*.93;line(M,[a,mid,b],.9,.62)
soft_=soft.copy();soft=np.ones_like(soft);add(cell((.62,.63,.60),np.clip(M*.62+S(.45,0,np.hypot(xx,yy))*.16*np.clip(gm+.6,0,1),0,1)));soft=soft_
# ---- floors
c=E()
for i,(x,y,a) in enumerate(((.33,.35,.5),(.64,.44,-.7),(.46,.70,1.9))): c,_=sheet(c,x,y,.30,.41,a,(.62,.60,.53),51+i,.8,9,.6)
add(c)
c,_=sheet(E(),.5,.5,.52,.70,.35,(.60,.575,.49),61,1.6,9,.6);add(c)
def foot(M,cx,cy,s,an,mir):
    c,d=np.cos(an),np.sin(an);T=lambda x,y:(float(cx+(x*mir*c-y*d)*s)*n,float(cy+(x*mir*d+y*c)*s)*n);e=lambda x,y,a,b,q:cv2.ellipse(M,(T(x,y),(a*2*s*n,b*2*s*n),np.degrees(an)),float(q),-1,cv2.LINE_AA)
    e(.0,.36,.115,.14,.95);e(.06,.08,.055,.24,.7);e(.0,-.20,.155,.14,.95)
    for x,y,q in((-.13,-.42,.062),(-.035,-.45,.046),(.045,-.43,.042),(.11,-.39,.038),(.165,-.33,.034)): e(x,y,q,q*1.15,.9)
M=Z();foot(M,.34,.70,.46,-.06,1);foot(M,.64,.30,.46,.05,-1);add(cell((.045,.050,.050),ink(blur(M,2.),.45)*.70))
M=Z();r=R(71)
for i in range(150):
    a=r.uniform(0,6.28);x,y=.5+r.normal()*.10,.5+r.normal()*.08;p=[]
    for j in range(18): p.append((x,y));a+=r.normal()*.38+.10;x+=np.cos(a)*.021;y+=np.sin(a)*.021
    line(M,p,.8,r.uniform(.4,1))
add(cell((.018,.016,.017),M*.92))
c=E();r=R(81)
for i in range(46):
    x,y=.5+r.normal()*.17,.5+r.normal()*.17;k=int(r.integers(3,5));a=np.sort(r.uniform(0,6.28,k));q=r.uniform(.008,.050);p=[(x+np.cos(t)*q*r.uniform(.5,1.2),y+np.sin(t)*q*r.uniform(.5,1.2)) for t in a];M=Z();cv2.fillPoly(M,[P(p)],1.,cv2.LINE_AA,4);c=over(c,(.01,.01,.01),np.roll(M,(3,2),(0,1))*.5);c=over(c,np.array([.30,.36,.36])*r.uniform(.5,1.7),M*.75);E_=Z();line(E_,p[:2],1.,1.);c=over(c,(.80,.88,.86),E_*.8)
add(c)
c=E();r=R(91);c=over(c,(.12,.11,.095),S(.6,2.,noise(7,1.2,92)+1.3*np.exp(-((xx-.5)**2+(yy-.5)**2)/.055)-.55)*.70)
for i in range(130): x,y=.5+r.normal()*.18,.5+r.normal()*.18;M=Z();q=r.uniform(.003,.017);cv2.fillPoly(M,[P([(x+np.cos(t)*q*r.uniform(.6,1.2),y+np.sin(t)*q*r.uniform(.6,1.2)) for t in np.linspace(0,6.28,6)[:-1]])],1.,cv2.LINE_AA,4);c=over(c,(.01,.01,.01),np.roll(M,(2,2),(0,1))*.5);c=over(c,np.array([.46,.44,.39])*r.uniform(.45,1.25),M)
add(c)
f=np.hypot((xx-.5)/.40,(yy-.5)/.34)+.13*gm+.03*gr;add(over(cell((.10,.090,.070),S(1.0,.80,f)*.38),(.055,.048,.036),np.exp(-((f-.93)/.055)**2)*.62))
st=noise(26,1.0,95,.03,1.);add(cell((.050,.045,.040),S(.0,1.8,st+1.5*np.exp(-((yy-.38)/.07)**2)+1.5*np.exp(-((yy-.62)/.07)**2)-1.1)*S(.0,.25,xx)*S(1.,.7,xx)*.62))
# ---- a few more for the walls
M=Z();r=R(101)
for i in range(17):
    x,y=(.14+(i%5)*.18+r.normal()*.02,.16+(i//5)*.21+r.normal()*.02);w=r.uniform(.050,.082);line(M,[(x-w,y),(x-w*.5,y-w*.42),(x,y-w*.55),(x+w*.5,y-w*.42),(x+w,y)],2.4);line(M,[(x-w,y),(x-w*.5,y+w*.36),(x,y+w*.46),(x+w*.5,y+w*.36),(x+w,y)],2.4);cv2.circle(M,tuple(int(v*n) for v in(x+r.normal()*.012,y)),int(w*.27*n),1.,-1,cv2.LINE_AA)
add(cell((.042,.038,.040),ink(M,.35)*.90))
M=Z();r=R(111)
for i in range(11): hand(M,r.uniform(.16,.84),r.uniform(.18,.82),r.uniform(.17,.24),r.uniform(-.6,.6),r.choice([-1,1]),r.uniform(.45,1))
add(cell(soot,ink(M,.5)*.80))
m=S(.5,.53,xx+.05*gm+.012*gr)*S(.98,.90,yy)*S(.02,.10,yy);cu=S(.60,.50,xx+.05*gm);add(over(cell((.36,.34,.31),m*S(.95,.6,xx+.06*gm)),(.70,.665,.57),m*cu*.95))
M=Z();r=R(121)
for i in range(16):
    x=r.uniform(.08,.92);p=[(x+.02*np.sin(t*4+i),t*r.uniform(.45,.95)) for t in np.linspace(0,1,14)];line(M,p,1.,r.uniform(.35,.85))
soft=np.ones_like(soft);add(cell((.50,.50,.47),M*.60*S(1.,.3,yy)));soft=soft_
f=np.hypot((xx-.5)/.42,(yy-.5)/.42)+.22*gm+.05*gr;add(cell((.060,.050,.040),S(1.0,.35,f)*.66))
c=E();r=R(131)
for i in range(26):
    x,y,a=r.uniform(.12,.88),r.uniform(.12,.88),r.uniform(0,6.28);l=r.uniform(.035,.07);u=np.array([np.cos(a),np.sin(a)]);v=np.array([-u[1],u[0]]);o=np.array([x,y]);p=[o-u*l,o-u*l*.3+v*l*.42,o+u*l*.4+v*l*.36,o+u*l,o+u*l*.4-v*l*.36,o-u*l*.3-v*l*.42];M=Z();cv2.fillPoly(M,[P(p)],1.,cv2.LINE_AA,4);c=over(c,(.01,.01,.01),np.roll(M,(3,2),(0,1))*.5);c=over(c,np.array([[.20,.12,.05],[.26,.17,.06],[.13,.085,.045]][i%3])*r.uniform(.7,1.3),M);E_=Z();line(E_,[o-u*l*1.3,o+u*l],1.,1.);c=over(c,(.09,.055,.03),E_*.9)
add(c)
M=Z();line(M,[(.30,.06),(.70,.07),(.70,.94),(.30,.93),(.30,.06)],4)
for i in range(1,5): line(M,[(.30,.06+i*.175),(.70,.065+i*.175)],4)
line(M,[(.5,.235),(.5,.41)],4);line(M,[(.5,.585),(.5,.76)],4);add(cell((.60,.59,.55),M*np.clip(.55+.5*noise(90,.7,141),0,1)*.62))
c=E();r=R(151)
for i in range(3): x,y,a=r.uniform(.25,.75),r.uniform(.25,.75),r.uniform(0,3.1);u=np.array([np.cos(a),np.sin(a)])*.13;o=np.array([x,y]);M=Z();line(M,[o-u+.006,o+u+.006],7,.6);c=over(c,(.01,.01,.01),blur(M,2)*.6);M=Z();line(M,[o-u,o+u],6);c=over(c,[(.42,.30,.07),(.10,.17,.12),(.30,.06,.05)][i],M);M=Z();line(M,[o+u,o+u*1.22],3.4);c=over(c,(.48,.36,.23),M)
add(c)
assert len(cells)==32,len(cells);A=np.vstack([np.hstack(cells[i*8:i*8+8]) for i in range(4)]);a=A[...,3:];
# the colour runs on under the edges so that nothing gets a dark seam when it is made smaller
rgb=A[...,:3]*a;w=a.copy()
for s in(2,6,16): k=lambda q:cv2.GaussianBlur(q,(0,0),s);g=k(rgb);h=k(a)[...,None] if k(a).ndim==2 else k(a);rgb=rgb+g*(1-np.clip(w,0,1))*.8;w=w+h*(1-np.clip(w,0,1))*.8
rgb=np.clip(rgb/np.maximum(w,1e-3),0,1)**(1/2.2);o=(np.dstack([rgb[...,::-1],a])*255+.5).astype(np.uint8);cv2.imwrite('../img/decal.webp',o,[cv2.IMWRITE_WEBP_QUALITY,80]);print(o.shape,os.path.getsize('../img/decal.webp')//1024,'KB')
