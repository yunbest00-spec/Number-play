"""Walls and floors, second making: every picture has a height map, and from it the light gets its relief (n_<name>.webp).
The mean colour of the old pictures is kept, so the baked light stays right.   python3 tex3.py [names]"""
import numpy as np,cv2,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));N=1024
R=np.random.default_rng
def fb(f=2.,b=1.6,seed=0,ax=1.,ay=1.,hi=None,n=N):
    """noise that repeats at the edges. f = coarsest waves over the picture, b = how fast the fine ones fade, ax/ay = stretched"""
    r=R(seed);ky,kx=np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n,indexing='ij');k=np.hypot(kx/ax,ky/ay);A=np.where(k<f*.6,(k/(f*.6))**4,(np.maximum(k,1e-6)/f)**-b);A[0,0]=0
    if hi: A*=np.exp(-(k/hi)**2)
    x=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*A).real;return (x/x.std()).astype(np.float32)
S=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def mix(a,c,m): m=np.clip(m,0,1)[...,None];return a*(1-m)+np.array(c,np.float32)*m if np.ndim(c)==1 else a*(1-m)+c*m
def wrapdraw(f,n=N):
    """draws with room at the edges and folds what sticks out back in"""
    M=np.zeros((n*2,n*2),np.float32);f(M,n//2);o=M[n//2:n//2+n,n//2:n//2+n].copy();h=n//2
    o[h:,:]=np.maximum(o[h:,:],M[:h,h:h+n]);o[:h,:]=np.maximum(o[:h,:],M[h+n:,h:h+n]);o[:,h:]=np.maximum(o[:,h:],M[h:h+n,:h]);o[:,:h]=np.maximum(o[:,:h],M[h:h+n,h+n:]);return o
def cracks(k,seed,w=2.,L=(30,90),step=7,branch=.045,n=N):
    r=R(seed)
    def f(M,o):
        def run(x,y,a,l,t):
            p=[(x,y)]
            for i in range(int(l)):
                a+=r.normal()*.17+(r.choice([-1,1])*r.uniform(.4,1.) if r.random()<.11 else 0);x+=np.cos(a)*step*r.uniform(.5,1.3);y+=np.sin(a)*step*r.uniform(.5,1.3);p.append((x,y))
                if t>.8 and r.random()<branch: run(x,y,a+r.choice([-1,1])*r.uniform(.5,1.2),l*.45,t*.6)
            for i in range(len(p)-1): cv2.line(M,tuple(int(c*16) for c in p[i]),tuple(int(c*16) for c in p[i+1]),1.,max(1,int(round(t*(1-.7*i/len(p))))),cv2.LINE_AA,4)
        for _ in range(k): run(o+r.uniform(0,n),o+r.uniform(0,n),r.uniform(0,6.28),r.uniform(*L),w*r.uniform(.6,1.2))
    return wrapdraw(f,n)
def scratches(k,seed,L=(20,160),n=N,curve=.004):
    r=R(seed)
    def f(M,o):
        for _ in range(k):
            x,y=o+r.uniform(0,n),o+r.uniform(0,n);a=r.uniform(0,6.28);l=r.uniform(*L);c=r.normal()*curve;v=float(r.uniform(.25,1));p=[]
            for i in range(9): p.append((x,y));x+=np.cos(a)*l/8;y+=np.sin(a)*l/8;a+=c*l/8
            cv2.polylines(M,[np.int32(np.array(p)*16)],False,v,1,cv2.LINE_AA,4)
    return wrapdraw(f,n)
def blots(k,seed,rr=(8,60),rough=.35,n=N):
    r=R(seed);w=fb(9,1.2,seed+77,n=n)
    def f(M,o):
        for _ in range(k): cv2.ellipse(M,(int(o+r.uniform(0,n)),int(o+r.uniform(0,n))),(int(r.uniform(*rr)),int(r.uniform(*rr))),float(r.uniform(0,180)),0,360,float(r.uniform(.5,1)),-1,cv2.LINE_AA)
    M=wrapdraw(f,n);M=blur(M,rr[1]*.22);return S(.35,.62,M+w*rough*.18)*M.clip(0,1)
def blur(a,s): p=int(s*3)+2;return cv2.GaussianBlur(np.pad(a,((p,p),(p,p))+((0,0),)*(a.ndim-2),mode='wrap'),(0,0),s)[p:-p,p:-p]
def grid(nx,ny,g,off=0.,jit=0.,seed=0,n=N):
    """distance to the joints of a grid of tiles, and a number for every tile"""
    y,x=np.mgrid[0:n,0:n].astype(np.float32);ty=y/n*ny;row=np.floor(ty);tx=(x/n*nx+off*(row%2))%nx;c=np.floor(tx);fx,fy=tx-c,ty-row;d=np.minimum(np.minimum(fx,1-fx)*n/nx,np.minimum(fy,1-fy)*n/ny);r=R(seed).random((ny,nx,4));i=(row.astype(int)%ny,c.astype(int)%nx);return d,r[i],fx,fy
def cavity(h,s=6,k=.5): return np.clip(1+(h-blur(h,s))*k,.35,1.35)
def out(name,im,h,rel=1.,size=N,q=78,nq=74,ns=512,keep=1.):
    old=cv2.imread(f'../img/old_{name}.jpg') if os.path.exists(f'../img/old_{name}.jpg') else None
    im=np.clip(im,0,1).astype(np.float32)
    if old is not None:
        a=(old[...,::-1]/255.)**2.2;b=im**2.2;k=(a.mean((0,1))/b.mean((0,1)))**keep;im=np.clip(b*k,0,1)**(1/2.2)
    if size!=N: im=cv2.resize(im,(size,size),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'../img/{name}.webp',(im[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q])
    p=np.pad(h.astype(np.float32),2,mode='wrap');gx=cv2.Sobel(p,cv2.CV_32F,1,0,ksize=3)[2:-2,2:-2]/8*rel;gy=cv2.Sobel(p,cv2.CV_32F,0,1,ksize=3)[2:-2,2:-2]/8*rel;m=np.dstack([-gx,gy,np.ones_like(gx)]);m/=np.linalg.norm(m,axis=2,keepdims=True);m=m*.5+.5;t=ns or size
    if t!=N: m=cv2.resize(m,(t,t),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'../img/n_{name}.webp',(np.clip(m,0,1)[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,nq]);print(name,os.path.getsize(f'../img/{name}.webp')//1024,os.path.getsize(f'../img/n_{name}.webp')//1024,'KB')
base=lambda c:np.ones((N,N,3),np.float32)*np.array(c,np.float32)
def paint():
    """plaster with old oil paint: it blisters, comes off in scales, and has cracks. The dark band is as high as a child"""
    y=1-np.mgrid[0:N,0:N][0]/N;lo,mi,hi=fb(3,1.8,1),fb(14,1.5,2),fb(90,1.,3);dado=.375;D=S(dado+.0015,dado-.0015,y+.0008*mi);im=mix(base((.735,.700,.600)),(.515,.475,.385),D);im*=(1+.045*lo+.030*mi+.022*hi)[...,None];h=.35*blur(fb(60,1.2,4),1.2)+.25*lo
    # brush marks run up and down
    br=fb(40,1.1,5,ax=1.,ay=.05);im*=(1+.018*br)[...,None];h+=.16*br
    # scales of paint that have come off; below them the grey plaster, and deeper the cement
    f=fb(4,2.05,6)+.22*fb(26,1.7,7)+.55*S(.25,0,np.abs(y-dado))*0+.5*S(.16,.0,y);a=S(1.42,1.47,f);b=S(2.15,2.22,f);edge=np.clip(blur(a,2.2)*(1-a)*2.4,0,1);pl=base((.62,.60,.555))*(1+.06*mi+.05*hi)[...,None];ce=base((.395,.385,.365))*(1+.10*hi+.06*mi)[...,None];im=mix(im,(.80,.77,.68),edge*.22);im=mix(im,pl,a);im=mix(im,ce,b);sh=np.roll(a,(3,2),(0,1))*(1-a);im*=(1-.0*sh)[...,None];im*=(1-.38*np.clip(a-np.roll(a,(4,2),(0,1)),0,1))[...,None];h-=a*2.6;h-=b*3.2+b*.7*hi;h+=edge*1.3
    c=cracks(4,11,2.2,(40,110));c2=cracks(9,12,1.1,(14,50));c=np.maximum(c,c2*.7);im*=(1-.72*c)[...,None];h-=c*2.4;h+=np.clip(blur(c,3)-c,0,1)*.9
    # dirt: hands and bags along the band, damp from the floor, a dusty edge on the band
    sc=scratches(150,13,(30,220))*S(.02,.12,y)*S(.62,.30,y);im*=(1-.30*sc)[...,None];h-=sc*.5;im=mix(im,(.20,.175,.13),S(.17,.0,y+.030*mi)*.72);im=mix(im,(.27,.245,.19),S(.012,.0,np.abs(y-dado))*.45);mo=S(.9,2.2,fb(4,1.3,14)+.8*S(.62,1.,y));im=mix(im,(.235,.245,.205),mo*.55*(1+.25*hi).clip(0,1.4));sk=S(.045,.041,y);im=mix(im,(.115,.105,.095),sk);h+=sk*3.2;h-=S(.0035,0,np.abs(y-.0435))*2.5;h+=S(.004,0,np.abs(y-dado-.002))*.8;im*=cavity(h,5,.10)[...,None];out('paint',im,h,1.5,q=76)
def wtile():
    """white wall tiles of the wash room: glaze with hair cracks, black joints, rust that has run down"""
    d,t,fx,fy=grid(6,6,3,seed=21);y=np.mgrid[0:N,0:N][0]/N;mi,hi,lo=fb(16,1.4,22),fb(120,.9,23),fb(3,1.8,24);g=S(3.2,1.6,d+.35*mi);im=base((.735,.745,.725))*(1+.035*lo+.05*(t[...,0]-.5)+.012*hi)[...,None];bev=S(9,3,d);h=6*(1-bev)**.5+1.0*((fx-.5)*(t[...,1]-.5)+(fy-.5)*(t[...,2]-.5))*4
    cr=cracks(22,25,1.,(8,34),6,.10)*(t[...,3]>.62);im*=(1-.42*cr)[...,None];h-=cr*.35;br=cracks(4,26,2.4,(16,36),9,.10);im*=(1-.75*br)[...,None];h-=br*3
    ms=(t[...,3]>.965)|(t[...,1]>.985);ms=ms&(d>2.5);im=np.where(ms[...,None],base((.36,.345,.31))*(1+.12*hi+.10*mi)[...,None],im);h=np.where(ms,-2.2+.6*hi+.5*mi,h)
    im=mix(im,(.105,.095,.075),g*(.72+.22*mi).clip(0,1));h-=g*3
    st=fb(18,1.2,27,ax=1.,ay=.09);im=mix(im,(.42,.265,.12),S(1.05,2.5,st+.4*lo)*.55);im=mix(im,(.27,.255,.17),S(26,0,d)*S(-.4,1.5,lo+.5*mi)*.55);sp=S(2.1,2.6,fb(50,.9,28))*S(0,1.2,lo);im=mix(im,(.10,.11,.085),sp*.8);im*=(1-.10*S(0,1.2,fb(5,1.6,29)))[...,None];out('wtile',im,h,1.1,q=76)
def tile():
    """dark floor tiles: worn in the middle, grey joints full of dirt, some are broken"""
    d,t,fx,fy=grid(4,4,3,seed=31);lo,mi,hi=fb(3,1.7,32),fb(18,1.3,33),fb(130,.9,34);g=S(4.2,2.0,d+.5*mi);im=base((.225,.238,.250))*(1+.13*(t[...,0]-.5)*2*.5+.07*lo+.05*mi+.05*hi)[...,None];h=7*(1-S(11,3,d))**.5+((fx-.5)*(t[...,1]-.5)+(fy-.5)*(t[...,2]-.5))*7+.25*hi
    ch=S(1.2,1.6,fb(22,1.2,35)+2.2*S(22,2,d)-1.0);im=mix(im,(.33,.325,.31),ch*.75);h-=ch*3
    c=cracks(5,36,2.4,(20,50),9,.08);im*=(1-.70*c)[...,None];h-=c*3.4;s=scratches(420,37,(14,150));im+=(s*.045)[...,None];h-=s*.25;im=mix(im,(.155,.142,.118),g*.9);h-=g*3;im=mix(im,(.145,.128,.095),S(.4,2.4,lo+.45*mi)*.55);im=mix(im,(.30,.30,.29),S(1.2,2.8,fb(7,1.4,38))*.28);out('tile',im,h,1.1,q=76)
def terrazzo():
    """ground stone floor with chips of marble, scratched dull, with stains and thin brass lines gone black"""
    lo,mi,hi=fb(2,1.8,41),fb(12,1.4,42),fb(160,.8,43);im=base((.520,.500,.462))*(1+.05*lo+.035*mi+.045*hi)[...,None];r=R(44);h=.10*hi;cols=[(.25,.24,.235),(.68,.655,.60),(.44,.335,.245),(.17,.165,.17),(.60,.545,.46),(.345,.305,.27),(.76,.745,.71)]
    for k in range(3):
        for j,c in enumerate(cols):
            def f(M,o):
                for _ in range([150,60,16][k]):
                    x,y=o+r.uniform(0,N),o+r.uniform(0,N);q=r.uniform([2,5,11][k],[5.5,11,20][k]);n=int(r.integers(5,9));a=np.sort(r.uniform(0,6.28,n));p=np.stack([x+np.cos(a)*q*r.uniform(.55,1.1,n),y+np.sin(a)*q*r.uniform(.45,1.,n)],1);cv2.fillPoly(M,[np.int32(p*16)],float(r.uniform(.7,1)),cv2.LINE_AA,4)
            M=wrapdraw(f);im=mix(im,np.array(c)*(1+.10*R(j+k*9).normal()),M*.92);h+=M*.10
    s=scratches(700,45,(20,190));im+=(s*.040)[...,None];h-=s*.22;c=cracks(4,46,1.8,(50,120),9,.035);im*=(1-.62*c)[...,None];h-=c*2.6;st=blots(9,47,(24,110));im=mix(im,im*np.array([.66,.60,.50]),st*.7);wr=S(.2,2.3,fb(4,1.5,48));im=mix(im,(.275,.250,.205),wr*.42);pit=S(2.25,2.6,fb(70,.8,49));im*=(1-.45*pit)[...,None];h-=pit*1.3;out('terrazzo',im,h,1.2,q=72)
def vinyl():
    """a sheet floor in the class rooms: seams that lift, black marks of shoes, drag marks of chairs"""
    lo,mi,hi=fb(2,1.8,51),fb(10,1.4,52),fb(150,.8,53);im=base((.585,.630,.600))*(1+.045*lo+.03*mi+.03*hi)[...,None];sp=S(1.7,2.1,fb(120,.6,54));im*=(1-.10*sp)[...,None];h=.10*hi+.5*fb(5,1.8,55);x=np.mgrid[0:N,0:N][1]/N;se=np.minimum(np.abs(x-.5),np.minimum(x,1-x))*N+1.0*mi;im=mix(im,(.12,.12,.105),S(2.6,.8,se)*.9);im=mix(im,(.30,.30,.255),S(26,0,se)*.35);h-=S(3,.5,se)*4;h+=S(20,3,se)*S(0,1.4,fb(4,1.4,56))*2.2
    r=R(57)
    def f(M,o):
        for _ in range(95):
            x0,y0=o+r.uniform(0,N),o+r.uniform(0,N);a=r.uniform(0,6.28);l=r.uniform(16,120);w=int(r.integers(2,8));b=a+r.normal()*.5;cv2.polylines(M,[np.int32(np.array([[x0,y0],[x0+np.cos(a)*l*.5,y0+np.sin(a)*l*.5],[x0+np.cos(a)*l*.5+np.cos(b)*l*.5,y0+np.sin(a)*l*.5+np.sin(b)*l*.5]])*16)],False,float(r.uniform(.3,.9)),w,cv2.LINE_AA,4)
    sk=blur(wrapdraw(f),1.1)*S(-1.3,.9,fb(60,.9,58));im=mix(im,(.115,.115,.110),sk*.62);s=scratches(520,59,(20,260),curve=.002);im+=(s*.05)[...,None];h-=s*.45;st=blots(8,60,(26,120));im=mix(im,im*np.array([.70,.62,.46]),st*.62);im=mix(im,(.285,.285,.235),S(.3,2.4,fb(3,1.6,61)+.3*mi)*.45);out('vinyl',im,h,1.3,q=74)
def wood():
    """boards: grain, dark gaps, varnish worn off along the middle, nails"""
    im=np.zeros((N,N,3),np.float32);h=np.zeros((N,N),np.float32);r=R(71);ro=8;H_=N//ro;y,x=np.mgrid[0:N,0:N];gr=fb(20,1.0,72,ax=.045,ay=1.);g2=fb(70,.8,73,ax=.03,ay=1.);lo=fb(3,1.7,74);mi=fb(16,1.4,75);cols=np.array([(.60,.405,.250),(.51,.335,.205),(.66,.455,.285),(.44,.285,.175),(.56,.375,.225)]);gap=np.zeros((N,N),np.float32);nail=np.zeros((N,N),np.float32)
    for i in range(ro):
        cut=np.sort(r.uniform(0,N,2));cut=cut if cut[1]-cut[0]>N*.28 and cut[1]-cut[0]<N*.72 else np.array([N*(.1+.07*i),N*(.55+.05*(i%3))]);sl=slice(i*H_,(i+1)*H_);xs=np.arange(N)
        for j in range(2):
            m=((xs>=cut[0])&(xs<cut[1])) if j==0 else ~((xs>=cut[0])&(xs<cut[1]));sx,sy=int(r.integers(0,N)),int(r.integers(0,N));G=np.roll(gr,(sy,sx),(0,1))[sl][:,m];g_=np.roll(g2,(sx,sy),(0,1))[sl][:,m];c=cols[int(r.integers(0,5))]*r.uniform(.88,1.08);im[sl][:,m]=0;block=c*(1+.115*G+.06*g_)[...,None];tmp=im[sl];tmp[:,m]=block;im[sl]=tmp;hh=h[sl];yy=(np.arange(H_)+.5)/H_*2-1;hh[:,m]=(r.normal()*.8-1.2*np.abs(yy)**5+.5*yy*r.normal())[:,None]+.42*G+.25*g_;h[sl]=hh
        for c in cut:
            d=np.abs((xs-c+N/2)%N-N/2);gap[sl]=np.maximum(gap[sl],S(2.4,.7,d)[None])
            for q in(.22,.78):
                for s in(-9,9): cv2.circle(nail,(int((c+s)%N),int((i+q)*H_)),2,1.,-1,cv2.LINE_AA)
    d=np.minimum(y%H_,H_-1-y%H_)+.8*mi*.6;gap=np.maximum(gap,S(2.6,.8,d));w=S(.35,2.2,fb(4,1.5,76)+.35*mi);lum=im.mean(2,keepdims=True);im=im*(1-w[...,None]*.6)+(lum*np.array([1.02,.95,.86])*1.06)*w[...,None]*.6;kn=blots(5,77,(5,11),.2);im*=(1-.55*kn)[...,None];s=scratches(620,78,(20,220),curve=.002);im+=(s*.055)[...,None];h-=s*.55;st=blots(7,79,(26,120));im*=(1-.40*st)[...,None];im=mix(im,(.055,.040,.030),gap*.94);h-=gap*6;im=mix(im,(.16,.115,.08),S(9,0,d)*.30);im=mix(im,(.10,.095,.09),nail*.85);h-=nail*1.4;im*=(1-.26*S(.2,2.2,lo))[...,None];out('wood',im,h,1.15,q=76)
def panel():
    """veneer on the walls: joints with shadow, the lower edge swollen by water, scratches, a pale ghost where a notice hung"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32);yv=1-y/N;gr=fb(26,1.05,81,ax=1.,ay=.040);g2=fb(90,.8,82,ax=1.,ay=.02);lo,mi=fb(3,1.7,83),fb(18,1.4,84);wave=blur(fb(7,1.8,85,ax=1.,ay=.16),4);im=base((.640,.455,.285))*(1+.075*gr+.045*g2+.085*wave)[...,None];h=.30*gr+.2*g2+.6*lo;ro=[.0425,.36,.72,1.001];jy=np.min([np.abs(yv-q) for q in ro],0)*N;jx=np.minimum(np.abs(x-N/2),np.minimum(x,N-x));j=np.maximum(S(3.2,1.2,jy),S(3.0,1.1,jx));r=R(86).normal(size=(4,2));k=(np.searchsorted(ro,yv.ravel()).reshape(N,N)%4,(x>N/2).astype(int));im*=(1+.055*r[k])[...,None]
    sw=S(.19,.045,yv+.03*mi+.03*lo);im=mix(im,im*np.array([.52,.46,.42]),sw*.85);h+=sw*(1.6*wave+1.1*fb(24,1.2,87));pe=S(1.55,1.66,fb(9,1.5,88)+1.5*sw-.35);im=mix(im,(.405,.330,.235),pe);h-=pe*2.2;st=fb(14,1.2,89,ax=1.,ay=.10);im=mix(im,(.20,.135,.085),S(1.1,2.6,st)*.45);s=scratches(260,90,(24,260))*S(.75,.3,yv);im+=(s*.10)[...,None];h-=s*.8
    gh=((np.abs(x-N*.27)<92)&(np.abs(y-N*.40)<128)).astype(np.float32);gh=blur(gh,1.5);im=im*(1+.13*gh)[...,None];im=mix(im,(.055,.038,.026),j*.95);h-=j*5;h+=S(12,3,np.minimum(jy,jx))*1.0;sk=S(.0425,.040,yv);im=mix(im,(.150,.108,.075),sk);h+=sk*3;im*=cavity(h,6,.08)[...,None];out('panel',im,h,1.15,q=76)
def brick():
    """bricks, each with its own face, mortar set back, soot and white bloom"""
    ny,nx=20,6;d,t,fx,fy=grid(nx,ny,3,off=.5,seed=101);lo,mi,hi=fb(3,1.7,102),fb(20,1.3,103),fb(110,.9,104);w=d+1.1*mi+.5*hi;m=S(4.4,2.2,w);pal=np.array([(.46,.205,.145),(.52,.245,.165),(.37,.165,.125),(.56,.300,.205),(.30,.175,.150),(.55,.420,.310)]);im=pal[np.minimum(5,(t[...,0]*5.6).astype(int))].astype(np.float32)*(.86+.28*t[...,1])[...,None];im*=(1+.10*mi+.10*hi+.05*lo)[...,None];h=4.5*(1-S(8,2.4,w))+1.6*(t[...,2]-.5)*2+.55*hi+.8*mi;ch=S(1.7,2.0,fb(26,1.1,105)+1.2*S(12,3,w));im=mix(im,(.50,.29,.21),ch*.6);h-=ch*2.4;im=mix(im,base((.545,.510,.455))*(1+.10*hi+.07*mi)[...,None],m);h-=m*(1.2-.5*hi);im=mix(im,(.68,.655,.62),S(1.0,2.6,fb(6,1.4,106))*.34);im=mix(im,(.105,.095,.085),S(.7,2.4,fb(5,1.4,107)+.3*mi)*.50);im*=cavity(h,5,.07)[...,None];out('brick',im,h,1.3,q=74)
def ceil():
    """fibre boards with holes: yellow rings of old leaks, sagging joints"""
    lo,mi,hi=fb(3,1.8,111),fb(16,1.4,112),fb(140,.8,113);y,x=np.mgrid[0:N,0:N].astype(np.float32);im=base((.700,.710,.690))*(1+.03*lo+.02*mi+.03*hi)[...,None];h=.35*hi;r=R(114)
    def f(M,o):
        for _ in range(1500): cv2.ellipse(M,(int(o+r.uniform(0,N)),int(o+r.uniform(0,N))),(int(r.integers(1,5)),int(r.integers(1,4))),float(r.uniform(0,180)),0,360,float(r.uniform(.5,1)),-1,cv2.LINE_AA)
    M=wrapdraw(f);im*=(1-.66*M)[...,None];h-=M*2.6;jy=np.minimum(np.abs(y-N/2),np.minimum(y,N-y));jx=np.minimum(x,N-x);j=np.maximum(S(3.6,1.4,jy),S(3.6,1.4,jx));im=mix(im,(.105,.10,.09),j*.92);h-=j*5;h+=S(30,4,np.minimum(jy,jx))*S(0,1.5,fb(4,1.5,115))*2.6
    for k,(cx,cy,q) in enumerate(((270,690,175),(740,250,120),(820,800,70))):
        dx=(x-cx+N/2)%N-N/2;dy=(y-cy+N/2)%N-N/2;a=np.arctan2(dy,dx);rr=np.hypot(dx,dy)/q+.10*np.sin(a*3+k)+.07*np.sin(a*7+k*2)+.05*mi;ring=np.exp(-((rr-1)/.045)**2)+.55*np.exp(-((rr-.78)/.05)**2);im=mix(im,(.44,.31,.16),np.clip(ring*.85+S(1.0,.2,rr)*.42,0,1)*.80);h+=S(1.05,.6,rr)*1.4*(1+.5*mi)
    im=mix(im,(.17,.175,.145),S(1.6,2.8,fb(8,1.2,116)+.4*mi)*.62);out('ceil',im,h,1.2,q=74)
def slat():
    """wooden slats under a black ceiling"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32);p=(x/N*8)%1;i=np.floor(x/N*8).astype(int)%8;r=R(121).normal(size=8);gr=fb(24,1.05,122,ax=1.,ay=.03);mi=fb(14,1.4,123);w=S(.02,.05,p)*S(.565,.535,p);im=base((.445,.415,.385))*(1+.09*gr+.05*mi+.10*r[i])[...,None];im=mix(im,(.20,.185,.17),S(.9,2.4,fb(6,1.4,124))*.6);im*=(1-.45*S(.16,.07,p)-.45*S(.46,.55,p))[...,None];im=mix(base((.012,.012,.013)),im,w);h=w*9+w*.5*gr;out('slat',im,h,.8,size=512,q=80)
def trim():
    """dark wood of frames and edges"""
    gr,g2,mi=fb(22,1.05,131,ax=1.,ay=.04),fb(80,.8,132,ax=1.,ay=.02),fb(16,1.4,133);im=base((.390,.262,.175))*(1+.13*gr+.07*g2+.05*mi)[...,None];h=.6*gr+.3*g2;ch=S(1.75,1.95,fb(24,1.2,134)+.2*mi);im=mix(im,(.55,.42,.29),ch*.8);h-=ch*2.2;s=scratches(220,135,(16,160));im+=(s*.09)[...,None];h-=s*.8;im*=(1-.32*S(.3,2.2,fb(4,1.5,136)))[...,None];out('trim',im,h,1.2,size=512,q=80)
def grime():
    """what lies over everything. red: puddles and dirt on floors, green: what runs down the walls (one floor high), blue: fine dust and scratches"""
    y=1-np.mgrid[0:N,0:N][0]/N;f1=fb(3,1.55,141)+.35*fb(20,1.3,142);red=.5+.5*np.tanh(f1*.72)
    # streaks from the ceiling, mould in the upper corners, damp from below
    st=fb(26,1.05,143,ax=1.,ay=.035);top=S(.30,.82,y+.10*fb(5,1.6,144));run=S(.45,2.3,st+.9*fb(4,1.5,145))*top;mo=S(.75,2.2,fb(7,1.25,146)+1.5*S(.52,.83,y)-.4);low=S(.22,.0,y+.05*fb(7,1.5,147));green=np.clip(.80*run+.75*mo*S(.3,.8,y)+.85*low,0,1);blue=.5+.5*np.tanh(fb(30,.9,148)*.55)
    im=np.dstack([red,green,blue]);cv2.imwrite('../img/grime.webp',(im[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,70]);print('grime',os.path.getsize('../img/grime.webp')//1024,'KB')
ALL=['paint','wtile','tile','terrazzo','vinyl','wood','panel','brick','ceil','slat','trim','grime']
if __name__=='__main__':
    for n in ALL:
        if n!='grime' and not os.path.exists(f'../img/old_{n}.jpg') and os.path.exists(f'../img/{n}.jpg'): os.rename(f'../img/{n}.jpg',f'../img/old_{n}.jpg')
    for n in sys.argv[1:] or ALL: globals()[n]()
