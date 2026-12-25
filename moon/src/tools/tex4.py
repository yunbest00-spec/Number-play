"""Walls and floors of the flats and of the hospital. Same way of working as tex3.py.   python3 tex4.py [names]"""
from tex3 import *
def conc():
    """raw concrete of the car park: marks of the boards, holes, thin cracks, white bloom and rust"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32);lo,mi,hi=fb(2,1.7,201),fb(12,1.4,202),fb(120,.8,203);im=base((.505,.500,.480))*(1+.075*lo+.055*mi+.04*hi)[...,None];h=.22*hi+.35*mi
    j=np.minimum(np.minimum(y%512,512-y%512),np.minimum(np.abs(x-300),np.abs(x-300-N)))+.7*mi;im=mix(im,(.255,.250,.235),S(2.6,.8,j)*.8);h-=S(3,.8,j)*3.4;bl=np.floor(y/512).astype(int)%2;im*=(1+.045*np.array([1,-1])[bl])[...,None]
    pit=S(2.0,2.3,fb(60,.85,204))+S(2.45,2.6,fb(24,1.,205));pit=np.clip(pit,0,1);im*=(1-.52*pit)[...,None];h-=pit*2.6
    for cx,cy in((150,120),(660,120),(150,640),(660,640),(410,380),(920,380),(410,890),(920,890)):
        d=np.hypot((x-cx+N/2)%N-N/2,(y-cy+N/2)%N-N/2);m=S(9,7,d);im=mix(im,(.10,.095,.09),m*.9);h-=m*5;run=np.exp(-(((x-cx+N/2)%N-N/2)/5)**2)*S(0,10,(y-cy))*S(200,20,(y-cy));im=mix(im,(.30,.19,.10),run*.45)
    c=cracks(5,206,1.6,(50,130),9,.04);im*=(1-.62*c)[...,None];h-=c*2.6;st=fb(16,1.1,207,ax=1.,ay=.08);im=mix(im,(.70,.69,.66),S(1.4,2.8,st)*.42);im=mix(im,(.16,.155,.14),S(.6,2.4,fb(4,1.5,208)+.25*mi)*.50);im*=cavity(h,5,.08)[...,None];out('conc',im,h,1.3,q=74)
def epox():
    """green paint on the floor of the car park: tyre marks, oil, scales that have come off down to the concrete"""
    lo,mi,hi=fb(2,1.7,211),fb(12,1.4,212),fb(150,.8,213);im=base((.215,.345,.270))*(1+.075*lo+.05*mi+.03*hi)[...,None];h=.12*hi+.30*mi;f=fb(5,1.9,214)+.30*fb(30,1.4,215);a=S(1.78,1.90,f);im=mix(im,base((.445,.435,.405))*(1+.08*hi+.06*mi)[...,None],a);ed=np.clip(blur(a,2)*(1-a)*2.2,0,1);im=mix(im,(.34,.46,.38),ed*.4);h-=a*1.9;h+=ed*.7
    r=R(216)
    def f_(M,o):
        for _ in range(9):
            x,y=o+r.uniform(0,N),o+r.uniform(0,N);a=r.choice([0,np.pi/2])+r.normal()*.10;p=[]
            for i in range(26): p.append((x,y));x+=np.cos(a)*24;y+=np.sin(a)*24;a+=r.normal()*.035
            for q in(-1,1): cv2.polylines(M,[np.int32((np.array(p)+[0,q*9])*16)],False,float(r.uniform(.4,.9)),9,cv2.LINE_AA,4)
    ty=blur(wrapdraw(f_),2.2)*S(-1.2,.7,fb(70,.8,217));im=mix(im,(.055,.060,.058),ty*.62);oil=blots(5,218,(16,64));im=mix(im,(.045,.048,.044),oil*.55);s=scratches(420,219,(20,220),curve=.002);im+=(s*.045)[...,None];h-=s*.4;im=mix(im,(.120,.125,.105),S(.3,2.3,fb(4,1.5,220))*.50);c=cracks(3,221,1.8,(60,130),9,.04);im*=(1-.6*c)[...,None];h-=c*2.6;out('epox',im,h,1.15,q=74)
def stuc():
    """walls of the landings: paint thrown on in drops, dark up to the chest, pale above; stuck and torn off again are the leaflets"""
    y=1-np.mgrid[0:N,0:N][0]/N;lo,mi=fb(3,1.8,231),fb(14,1.5,232);dr=fb(110,.55,233);dado=.40;D=S(dado+.0015,dado-.0015,y);im=mix(base((.700,.695,.640)),(.335,.385,.400),D);im*=(1+.045*lo+.030*mi+.055*dr)[...,None];h=1.05*dr+.25*lo;im=mix(im,(.13,.14,.14),S(.006,.004,np.abs(y-dado))*.8)
    r=R(234)
    for k in range(9):   # what is left of leaflets
        cx,cy=r.uniform(60,N-60),N*(1-r.uniform(.36,.62));w_,h_=r.uniform(26,54),r.uniform(34,70);Y,X=np.mgrid[0:N,0:N];e=np.maximum(np.abs(X-cx)-w_,np.abs(Y-cy)-h_)+9*mi;m=S(2,-2,e)*S(-.9,.5,fb(9,1.2,240+k));im=mix(im,(.62+.12*r.random(),.60,.50+.1*r.random()),m*.8);h=np.where(m>.5,h*.3+.9,h)
    a=S(1.62,1.68,fb(4,2.0,235)+.24*fb(26,1.6,236)+.5*S(.14,0,y));im=mix(im,base((.47,.455,.42))*(1+.09*mi)[...,None],a);h-=a*2.4;c=cracks(6,237,2.,(40,120));im*=(1-.70*c)[...,None];h-=c*2.6;st=fb(24,1.1,238,ax=1.,ay=.05)*S(.2,.95,y);im=mix(im,(.27,.245,.18),S(.8,2.4,st)*.62);im=mix(im,(.16,.150,.125),S(.16,.0,y+.03*mi)*.75);sk=S(.043,.039,y);im=mix(im,(.20,.20,.19),sk);h+=sk*3;sc=scratches(170,239,(30,240))*S(.62,.25,y);im+=(sc*.10)[...,None];h-=sc*.5;out('stuc',im,h,1.4,q=74)
def wallp():
    """paper on the walls of a flat: stripes and small flowers, yellow with age, loose at the seams, torn down in one place"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32);yv=1-y/N;lo,mi,hi=fb(3,1.8,251),fb(14,1.4,252),fb(140,.8,253);im=base((.640,.585,.455));k=(x/N*16)%2;im=mix(im,(.585,.520,.385),S(.96,1.0,k)*S(1.98,1.94,k)*.8)
    M=np.zeros((N,N),np.float32);L=np.zeros((N,N),np.float32)
    for i in range(8):
        for j in range(11):
            cx,cy=(i+.5)*N/8,(j+.25+.5*(i%2))*N/11%N
            for q in(-N,0,N):
                for a in range(5): t=a*1.2566+i;cv2.ellipse(M,(int(cx+np.cos(t)*7),int(cy+q+np.sin(t)*7)),(6,4),np.degrees(t),0,360,1.,-1,cv2.LINE_AA)
                cv2.circle(M,(int(cx),int(cy+q)),3,.2,-1,cv2.LINE_AA)
                for s in(-1,1): cv2.ellipse(L,(int(cx+s*14),int(cy+q+15)),(10,4),s*35,0,360,1.,-1,cv2.LINE_AA);cv2.line(L,(int(cx),int(cy+q+6)),(int(cx+s*3),int(cy+q+28)),1.,2,cv2.LINE_AA)
    im=mix(im,(.475,.245,.215),M*.72);im=mix(im,(.315,.350,.225),L*.62);im*=(1+.05*lo+.035*mi+.02*hi)[...,None];h=.12*hi+.4*lo+.35*(M+L)
    se=np.minimum(x%(N/3),N/3-x%(N/3))+.8*mi;lf=S(0,1.3,fb(5,1.4,254));h+=S(26,2,se)*lf*2.8;im=mix(im,(.30,.25,.17),S(2.2,.7,se)*.75);im=mix(im,(.42,.345,.215),S(40,0,se)*lf*.4)
    f=fb(3,2.1,255)+.24*fb(24,1.6,256,ay=.5)+.75*np.exp(-((x-700)/150)**2)*S(1.05,.45,yv);a=S(1.75,1.80,f);im=mix(im,base((.560,.535,.475))*(1+.07*mi+.05*hi)[...,None],a);ed=np.clip(blur(a,3)*(1-a)*2.4,0,1);im=mix(im,(.74,.70,.60),ed*.55);im*=(1-.45*np.clip(a-np.roll(a,(5,2),(0,1)),0,1))[...,None];h-=a*2.4;h+=ed*2.2;im=mix(im,(.33,.265,.150),S(.6,2.2,fb(4,1.5,257)+.9*S(.66,1.,yv))*.62);mo=S(1.5,2.7,fb(9,1.1,258)+1.3*S(.30,0,yv)+.6*S(.8,1,yv));im=mix(im,(.085,.095,.080),mo*.75);bd=S(.052,.048,yv);im=mix(im,(.245,.165,.105),bd);h+=bd*3.4;im=mix(im,(.09,.065,.045),S(5,1,np.abs(yv-.050)*N)*.7);out('wallp',im,h,1.25,q=74)
def jang():
    """the oiled yellow floor of a Korean flat: seams, a burnt place near the warm end, dents of furniture, cuts"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32);lo,mi,hi=fb(2,1.8,261),fb(12,1.4,262),fb(160,.8,263);gr=fb(30,1.,264,ax=.05,ay=1.);im=base((.610,.440,.205))*(1+.06*lo+.045*mi+.03*gr+.015*hi)[...,None];h=.45*lo+.12*gr;se=np.minimum(np.minimum(x,N-x),np.abs(y-N*.52))+.7*mi;im=mix(im,(.155,.095,.040),S(3,.9,se)*.9);im=mix(im,(.40,.265,.115),S(30,0,se)*.38);h-=S(3.4,.8,se)*3.6;h+=S(24,3,se)*S(0,1.4,fb(4,1.4,265))*2.2
    b=S(1.0,.15,np.hypot((x-690)/230,(y-240)/150)+.16*mi);im=mix(im,(.235,.120,.045),b*.80);im=mix(im,(.075,.045,.028),S(.62,.95,b)*.60);h-=b*.8
    for cx,cy in((180,700),(420,700),(180,900),(420,900)): d=np.hypot(x-cx,y-cy);h-=S(20,14,d)*2.4;im*=(1-.28*S(22,15,d))[...,None]
    s=scratches(520,266,(20,240),curve=.002);im+=(s*.055)[...,None];h-=s*.6;c=cracks(3,267,2.,(30,80),7,.05);im*=(1-.7*c)[...,None];h-=c*2.2;im=mix(im,im*np.array([.62,.55,.46]),blots(8,268,(24,130))*.7);im=mix(im,(.235,.180,.105),S(.3,2.2,fb(4,1.5,269))*.50);out('jang',im,h,1.2,q=74)
def mint():
    """hospital corridor: mint paint up to the shoulder, a rail for the beds, white above; long scars of trolleys"""
    y=1-np.mgrid[0:N,0:N][0]/N;lo,mi,hi=fb(3,1.8,271),fb(14,1.5,272),fb(100,.9,273);dado=.435;D=S(dado+.0015,dado-.0015,y);im=mix(base((.735,.740,.705)),(.420,.560,.500),D);im*=(1+.04*lo+.028*mi+.018*hi)[...,None];h=.30*blur(fb(60,1.2,274),1.2)+.25*lo
    f=fb(4,2.0,275)+.24*fb(28,1.7,276)+.45*S(.16,0,y);a=S(1.5,1.55,f);b=S(2.25,2.32,f);im=mix(im,base((.640,.625,.575))*(1+.06*mi+.05*hi)[...,None],a);im=mix(im,base((.40,.39,.37))*(1+.10*hi)[...,None],b);ed=np.clip(blur(a,2.2)*(1-a)*2.4,0,1);im*=(1-.40*np.clip(a-np.roll(a,(4,2),(0,1)),0,1))[...,None];h-=a*2.4+b*3;h+=ed*1.3
    c=np.maximum(cracks(4,277,2.,(40,120)),cracks(8,278,1.,(14,50))*.7);im*=(1-.70*c)[...,None];h-=c*2.4
    sc=scratches(70,279,(120,420),curve=.0006);an=S(.05,.12,y)*S(.36,.28,y);im+=(sc*an*.18)[...,None];h-=sc*an;rl=S(.030,.027,np.abs(y-.335));im=mix(im,base((.395,.285,.185))*(1+.10*fb(30,1.,280,ax=.05,ay=1.))[...,None],rl);h+=rl*4.5;im*=(1-.45*S(.018,0,np.abs(y-.296)))[...,None]
    st=fb(26,1.1,281,ax=1.,ay=.05)*S(.3,1.,y);im=mix(im,(.330,.270,.145),S(.9,2.5,st)*.60);im=mix(im,(.155,.160,.130),S(.17,.0,y+.03*mi)*.78);mo=S(1.1,2.4,fb(5,1.3,282)+1.0*S(.68,1.,y));im=mix(im,(.150,.170,.145),mo*.62);sk=S(.045,.041,y);im=mix(im,(.115,.125,.120),sk);h+=sk*3;im*=cavity(h,5,.10)[...,None];out('mint',im,h,1.4,q=74)
def lino():
    """hospital floor: speckled sheet, a darker track down the middle from thousands of wheels, dried puddles"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32);lo,mi,hi=fb(2,1.8,291),fb(10,1.4,292),fb(150,.8,293);im=base((.500,.530,.475))*(1+.045*lo+.03*mi+.02*hi)[...,None];sp=fb(130,.5,294);im=mix(im,(.29,.35,.31),S(1.5,1.9,sp)*.55);im=mix(im,(.72,.73,.66),S(1.6,2.,-sp)*.5);h=.10*hi+.4*lo;se=np.minimum(np.minimum(x,N-x),np.abs(y-N/2))+.8*mi;im=mix(im,(.12,.13,.11),S(2.8,.8,se)*.9);h-=S(3,.6,se)*3.6
    r=R(295)
    def f(M,o):
        for _ in range(34):
            x0,y0=o+r.uniform(0,N),o+r.uniform(0,N);a=r.choice([0,np.pi/2])+r.normal()*.22;p=[]
            for i in range(20): p.append((x0,y0));x0+=np.cos(a)*22;y0+=np.sin(a)*22;a+=r.normal()*.07
            cv2.polylines(M,[np.int32(np.array(p)*16)],False,float(r.uniform(.3,.9)),int(r.integers(2,5)),cv2.LINE_AA,4)
    w=blur(wrapdraw(f),1.)*S(-1.2,.8,fb(60,.8,296));im=mix(im,(.085,.090,.085),w*.60)
    for cx,cy,q in((260,300,130),(760,700,170),(700,180,70)):
        dx,dy=(x-cx+N/2)%N-N/2,(y-cy+N/2)%N-N/2;rr=np.hypot(dx,dy)/q+.12*mi+.10*np.sin(np.arctan2(dy,dx)*3+q);im=mix(im,(.235,.215,.155),(np.exp(-((rr-1)/.05)**2)*.8+S(1.,.3,rr)*.40)*.8)
    s=scratches(560,297,(20,240),curve=.002);im+=(s*.045)[...,None];h-=s*.4;im=mix(im,(.215,.225,.185),S(.3,2.3,fb(3,1.6,298)+.3*mi)*.50);c=cracks(3,299,1.8,(40,110),8,.04);im*=(1-.6*c)[...,None];h-=c*2.2;out('lino',im,h,1.2,q=74)
def steel():
    """sheets of steel: brushed, with screws along the joints, finger marks and rust at the edges"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32);br=fb(60,.7,301,ax=.02,ay=1.);b2=fb(20,1.1,302,ax=.03,ay=1.);lo,mi,hi=fb(3,1.8,303),fb(14,1.4,304),fb(130,.8,305);im=base((.500,.520,.530))*(1+.060*br+.05*b2+.06*lo)[...,None];h=.18*br+.5*lo+.3*mi;j=np.minimum(np.minimum(x%512,512-x%512),np.minimum(y%512,512-y%512));im=mix(im,(.045,.048,.050),S(3.4,1.4,j)*.95);h-=S(4,1.2,j)*5;h+=S(12,5,j)*1.2
    for i in range(2):
        for k in range(2):
            for a in range(8):
                for(u,v) in((26,26+a*66),(486,26+a*66),(26+a*66,26),(26+a*66,486)):
                    cv2.circle(h,(int(i*512+u),int(k*512+v)),6,3.2,-1,cv2.LINE_AA);cv2.circle(im,(int(i*512+u),int(k*512+v)),6,(.40,.41,.41),-1,cv2.LINE_AA);cv2.line(im,(int(i*512+u-4),int(k*512+v-2)),(int(i*512+u+4),int(k*512+v+2)),(.10,.10,.10),1,cv2.LINE_AA)
    ru=S(.9,2.3,fb(16,1.2,306)+1.5*S(46,0,j)-.55);im=mix(im,(.265,.140,.070),ru*.80);h+=ru*.8*hi;dn=blots(6,307,(14,60));h-=blur(dn,8)*5;s=scratches(520,308,(20,260),curve=.001);im+=(s*.10)[...,None];h-=s*.5;sm=blots(12,309,(10,44));im*=(1-.16*sm)[...,None];im=mix(im,(.17,.175,.165),S(.5,2.4,fb(4,1.4,310))*.45);out('steel',im,h,1.1,q=74)
def otile():
    """green tiles of the operating room, small and square"""
    d,t,fx,fy=grid(10,10,3,seed=321);mi,hi,lo=fb(16,1.4,322),fb(120,.9,323),fb(3,1.8,324);g=S(3.0,1.5,d+.35*mi);im=base((.300,.480,.420))*(1+.045*lo+.16*(t[...,0]-.5)+.015*hi)[...,None];h=6*(1-S(8,2.6,d))**.5+((fx-.5)*(t[...,1]-.5)+(fy-.5)*(t[...,2]-.5))*4.2;ms=((t[...,3]>.972)&(d>2.));im=np.where(ms[...,None],base((.33,.32,.29))*(1+.12*hi+.10*mi)[...,None],im);h=np.where(ms,-2.2+.6*hi,h);br=cracks(5,326,2.2,(16,40),9,.10);im*=(1-.72*br)[...,None];h-=br*2.8;im=mix(im,(.085,.095,.080),g*(.80+.2*mi).clip(0,1));h-=g*3;st=fb(18,1.2,327,ax=1.,ay=.08);im=mix(im,(.250,.180,.090),S(1.0,2.5,st+.4*lo)*.55);im=mix(im,(.110,.135,.110),S(24,0,d)*S(-.3,1.6,lo+.5*mi)*.5);out('otile',im,h,1.1,q=74)
NEW=['conc','epox','stuc','wallp','jang','mint','lino','steel','otile']
if __name__=='__main__':
    for n in sys.argv[1:] or NEW: globals()[n]()
    for n in NEW:
        p=f'../img/{n}.webp'
        if os.path.exists(p): a=(cv2.imread(p)[...,::-1]/255.);l=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);print(n,(l.reshape(-1,3).mean(0)*.92).round(3).tolist())
