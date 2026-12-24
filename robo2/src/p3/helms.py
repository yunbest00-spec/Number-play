# war helmets with face masks for the combined robots: every piece sculpted, one colour of painted metal each
import numpy as np,cv2
from man import mesh,ell,rot,box,tube,smin,smax,sm
def metal(rgb,seed=1,lines=(),w=150,h=150): # painted metal lit from above, scratches and seams
    r=np.random.RandomState(seed);y=np.linspace(1.16,.70,h)[:,None,None];t=np.ones((h,w,3),np.float32)*np.array(rgb[::-1],np.float32)*y
    t+=cv2.GaussianBlur(r.randn(h,w).astype(np.float32),(0,0),9)[...,None]*60;t=np.clip(t,0,255).astype(np.uint8)
    for a,b in lines:
        p,q=[(int(x*w),int(z*h)) for x,z in(a,b)];cv2.line(t,p,q,tuple(int(c*.38) for c in rgb[::-1]),2,cv2.LINE_AA);cv2.line(t,(p[0]+2,p[1]+2),(q[0]+2,q[1]+2),tuple(int(min(255,c*1.25)) for c in rgb[::-1]),1,cv2.LINE_AA)
    return t
def glow(c): # bright core, deeper rim
    y=np.abs(np.linspace(-1,1,48))[:,None,None];return np.clip(np.array(c[::-1],np.float32)*np.ones((48,24,1),np.float32)+0*y,0,255).astype(np.uint8)
A=lambda P:np.concatenate([np.abs(P[...,:1]),P[...,1:]],-1) # both halves at once
def slab(P,poly,z0,z1,r=.02): # a flat plate with a drawn outline (x,y), convex
    d=None;p=np.array(poly,np.float32);s=np.sign(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))))
    for i in range(len(p)):
        a,b=p[i-1],p[i];e=b-a;n=np.array([e[1],-e[0]])*s/np.linalg.norm(e);q=(P[...,0]-a[0])*n[0]+(P[...,1]-a[1])*n[1];d=q if d is None else np.maximum(d,q)
    return smax(d,np.maximum(z0-P[...,2],P[...,2]-z1),r)
def bend(P,k): # plates follow the round of the head
    Q=P.copy();Q[...,2]=P[...,2]+k*P[...,0]**2;return Q

def facet(P,F,r=.03): # a body cut by flat planes: (nx,ny,nz,distance)
    d=None;Q=A(P)
    for a,b,c,e in F:
        n=np.array([a,b,c],np.float32);n/=np.linalg.norm(n);q=Q@n-e;d=q if d is None else smax(d,q,r)
    return d
def helm(K,kind,cy,r,name='head',tk=1.):
    S=(206,216,230);D=(44,48,60);G=(250,188,48);out=[]
    def part(n,f,col,tris,lo=(-1.75,-1.5,-1.5),hi=(1.75,2.0,1.6),h=.045,lines=(),lit=0,back=None):
        V,T,N=mesh(f,lo,hi,h,tris);img=glow(col) if lit else metal(col,len(out)+3,lines);i,k0=K.tile(img,1. if lit else tk);H,W=img.shape[:2];P=np.c_[(np.clip(V[:,0]/2.4+.5,.02,.98))*(W-1),(np.clip(.5-V[:,1]/2.6,.02,.98))*(H-1)]*k0
        q=f'{name}_{n}';K.m[q]=(V*r+np.array([0,cy,0]),T,N,np.full(len(V),i),P);out.append(q)
    wide={'gkong':.80,'nspike':.68,'sky':.72}[kind]
    # angular dome: flat temples, sloped crown, cut-away nape
    dome=lambda P:facet(P,[(1,0,0,wide),(1,.75,0,wide*1.12),(.35,1,0,.98),(0,1,.55,.93),(.55,.75,.75,.95),(0,.25,1,.86),(.75,.1,.8,.90),(0,1,-.6,1.02),(0,0,-1,.98),(.8,.2,-.8,.98),(0,-.8,-1,.92),(0,-1,0,.62)],.05)
    opening=lambda P:smax(np.abs(P[...,0])-wide*.86,smax(P[...,1]-.36,.05-P[...,2],.04),.04)
    shell=lambda P:smax(dome(P),-opening(P),.03)
    # face plate: a keel down the middle, cheeks falling back, square chin
    mask=lambda P:facet(P,[(1,0,.0,.52),(.42,0,1,.76),(.85,0,.9,.80),(0,1,0,-.10),(.55,-1,.0,.92),(.15,-1,.55,1.06),(0,0,-1,.1),(0,-1,0,.90)],.025)
    socket=lambda P:facet(P,[(1,0,0,wide*.92),(.42,0,1,.66),(0,1,0,.42),(0,-1,0,.30),(0,0,-1,.1)],.02)
    def eye(x0,x1,y,h,drop): # long six-sided lens, outer end a touch lower
        def f(P):
            Q=A(P).copy();Q[...,2]=P[...,2]+.42*np.abs(P[...,0]);m=(x0+x1)/2
            return slab(Q,[(x0,y),(x0+.07,y+h),(m+.06,y+h-drop*.5),(x1,y+h*.35-drop),(x1-.08,y-h*.7-drop),(x0+.05,y-h)],.62,.735,.015)
        return f
    pl=lambda k,poly,z0,z1,rr=.025:(lambda P:slab(np.stack([np.abs(P[...,0]),P[...,1],P[...,2]+k*np.abs(P[...,0])],-1),poly,z0,z1,rr))
    side=lambda poly,x0,x1,k=0:(lambda P:slab(np.stack([-P[...,2],P[...,1],np.abs(P[...,0])-k*np.maximum(-P[...,2],0)],-1),poly,x0,x1,.025))
    part('neck',lambda P:smax(np.hypot(P[...,0],P[...,2]+.12)-.40,np.abs(P[...,1]+1.0)-.42,.04),D,200)
    part('sock',socket,(20,22,32),160)
    if kind=='gkong': # king of machines: dozer-blade crest, heavy brow, striped jaw guards, vent mouth
        O=(236,104,24)
        part('shell',shell,O,1300,lines=(((.5,0),(.5,.4)),((.2,.28),(.8,.28)),((.15,.5),(.32,.5)),((.68,.5),(.85,.5))))
        part('mask',mask,S,420)
        part('mouth',lambda P:np.minimum.reduce([pl(.42,[(x-.028,-.36),(x+.028,-.36),(x+.02,-.66),(x-.036,-.66)],.70,.80,.01)(P) for x in(.07,.19,.31)]),D,260)
        part('brow',pl(.42,[(-.2,.20),(0,.14),(.18,.12),(.66,.22),(.86,.42),(.70,.50),(-.2,.46)],.60,.93),D,360)
        part('crest',lambda P:np.minimum(pl(.34,[(-.2,.36),(.10,.36),(.74,.50),(1.30,.92),(1.46,1.34),(1.22,1.30),(.74,.92),(.24,.80),(-.2,.80)],.74,.94)(P),facet(P,[(1,0,0,.15),(0,.0,1,.96),(0,1,.5,1.10),(0,1,0,1.12),(0,1,-.6,1.18),(0,0,-1,1.08),(0,-1,0,-.30)],.03)),G,1100,lines=(((.0,.24),(1,.24)),))
        part('gem',pl(.42,[(-.13,.62),(0,.42),(.13,.62),(.09,.78),(-.09,.78)],.80,1.08,.03),(255,52,52),140,lit=1)
        part('jaw',pl(.42,[(.40,-.10),(.52,.06),(.92,.12),(.98,-.36),(.70,-.86),(.24,-1.02),(.20,-.84),(.44,-.62)],.38,1.0),G,520,lines=(((.02,.55),(.22,.80)),((.10,.50),(.32,.84)),((.98,.55),(.78,.80)),((.90,.50),(.68,.84))))
        part('ear',lambda P:smax(np.hypot(P[...,1]-.10,P[...,2]+.22)-.36,np.abs(np.abs(P[...,0])-.86)-.15,.04),D,420)
        part('cap',lambda P:smax(np.hypot(P[...,1]-.10,P[...,2]+.22)-.22,np.abs(np.abs(P[...,0])-.98)-.13,.04),G,300)
        part('eye',eye(.09,.60,.035,.15,.02),(120,248,255),160,lit=1)
    elif kind=='nspike': # a knight: pointed visor with slits, swept crest, police star
        N_=(34,62,168)
        part('shell',shell,N_,1300,lines=(((.34,.1),(.28,.6)),((.66,.1),(.72,.6)),((.2,.3),(.8,.3))))
        part('mask',lambda P:smax(facet(P,[(1,0,0,.50),(.75,0,1,.92),(0,1,0,-.08),(.55,-1,0,.96),(.0,-1,.45,1.14),(0,0,-1,.1)],.02),-np.minimum.reduce([pl(.75,[(x,-.30),(x+.05,-.28),(x+.0,-.62),(x-.05,-.60)],.80,1.3,.01)(P) for x in(.13,.24,.35)]),.01),S,900,lines=(((.5,.4),(.5,.95)),))
        part('brow',pl(.55,[(-.2,.24),(0,.10),(.12,.13),(.62,.20),(1.02,.46),(1.10,.74),(.62,.50),(.14,.44),(-.2,.44)],.66,.95),G,520)
        part('crest',lambda P:facet(P,[(1,0,.0,.075),(0,.1,1,.98),(0,1,.75,1.10),(0,1,.1,1.36),(0,1,-.35,1.52),(0,-.3,-1,1.12),(0,-1,0,-.30)],.02),G,360)
        part('crest2',lambda P:facet(P,[(1,0,0,.16),(0,.1,1,.90),(0,1,.75,.98),(0,1,.1,1.16),(0,1,-.35,1.30),(0,-.3,-1,1.02),(0,-1,0,-.30)],.02),S,420)
        part('star',lambda P:smax(starf(P[...,0],P[...,1]-.50,.27),np.abs(P[...,2]-.96)-.10,.01),(255,232,120),260,h=.028,lo=(-.4,.1,.7),hi=(.4,.9,1.2))
        part('cheek',pl(.42,[(.40,-.06),(.56,.10),(.80,.16),(.86,-.30),(.60,-.84),(.22,-1.08),(.18,-.90),(.44,-.62)],.36,.96),N_,480)
        part('wing',side([(-.30,-.10),(-.24,.26),(.36,.62),(1.18,1.02),(.98,.62),(.40,.02),(.10,-.24)],wide+.0,wide+.13,.16),S,420)
        part('wing2',side([(-.16,-.02),(-.12,.18),(.34,.46),(.84,.70),(.40,.12),(.08,-.12)],wide+.10,wide+.19,.16),G,300)
        part('eye',eye(.08,.55,.035,.125,-.01),(120,215,255),160,lit=1)
    else: # sky: a fighter pilot's helmet, wing crest spread wide, long visor, breathing mask with a hose block, green guards
        R_=(206,28,40);W=(238,241,247);V_=(86,98,52)
        part('shell',shell,W,1300,lines=(((.33,.05),(.27,.6)),((.67,.05),(.73,.6)),((.2,.26),(.8,.26))))
        part('mask',mask,D,420)
        part('duct',lambda P:facet(P,[(1,0,0,.26),(.5,0,1,.90),(0,1,0,-.24),(.5,-1,0,.76),(0,0,-1,-.3),(0,-1,.3,.86)],.03),S,300)
        part('vent',lambda P:np.minimum.reduce([pl(.50,[(-.15,y),(.15,y),(.13,y-.05),(-.13,y-.05)],.86,1.04,.01)(P) for y in(-.36,-.47,-.58)]),D,200)
        part('stripe',lambda P:facet(P,[(1,0,0,.20),(0,.25,1,.92),(0,1,.55,1.0),(0,1,0,1.06),(0,1,-.6,1.10),(0,0,-1,1.04),(0,-1,0,-.34)],.03),R_,420)
        part('brow',pl(.42,[(-.2,.24),(0,.22),(.66,.24),(.84,.44),(.62,.54),(-.2,.50)],.60,.94),R_,340)
        part('crest',pl(.30,[(-.2,.42),(.06,.40),(.60,.60),(1.50,1.12),(1.34,1.16),(1.20,1.28),(.98,1.20),(.80,1.26),(.58,1.04),(.20,.86),(-.2,.90)],.78,.93),G,620)
        part('gem',pl(.42,[(-.12,.70),(0,.44),(.12,.70),(0,.96)],.84,1.08,.03),(60,255,170),140,lit=1)
        part('visor',pl(.42,[(-.2,.17),(.60,.17),(.70,.08),(.58,-.13),(.16,-.13),(.06,-.08),(-.2,-.08)],.56,.80,.02),(70,214,255),260,lit=1)
        part('guard',pl(.42,[(.42,-.18),(.60,-.02),(.88,.04),(.92,-.36),(.64,-.84),(.26,-1.0),(.22,-.84),(.46,-.62)],.36,.98),V_,480,lines=(((.05,.6),(.3,.6)),((.70,.6),(.95,.6))))
        part('ear',lambda P:smax(np.hypot(P[...,1]-.08,P[...,2]+.18)-.30,np.abs(np.abs(P[...,0])-.80)-.15,.04),V_,380)
        part('cap',lambda P:smax(np.hypot(P[...,1]-.08,P[...,2]+.18)-.16,np.abs(np.abs(P[...,0])-.92)-.10,.03),G,240)
    from art import merge
    merge(K,name,out)
def starf(x,y,R): # five-pointed star
    a=np.abs(np.mod(np.arctan2(x,y)+np.pi/5,2*np.pi/5)-np.pi/5);d=np.hypot(x,y);px,py=d*np.sin(a),d*np.cos(a);q=R*.42;ax,ay=0.,R;bx,by=q*np.sin(np.pi/5),q*np.cos(np.pi/5);n=np.array([by-ay,-(bx-ax)]);n=-n/np.hypot(*n);return (px-ax)*n[0]+(py-ay)*n[1]
