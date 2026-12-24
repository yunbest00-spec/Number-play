"""All music and effects are synthesised here from original material (no samples)."""
import numpy as np,sys,subprocess,os
from scipy.signal import fftconvolve,butter,sosfilt,lfilter,resample_poly
SR=44100;rng=np.random.default_rng(11)
T=lambda s:np.arange(int(s*SR))/SR
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def slow(n,rate,seed=None):  # smooth random curve 0..1
    r=np.random.default_rng(seed) if seed is not None else rng;k=int(n/SR*rate)+4;p=r.random(k);x=np.linspace(0,k-1.001,n);i=x.astype(int);f=x-i;f=f*f*(3-2*f);return p[i]*(1-f)+p[np.minimum(i+1,k-1)]*f
def ir(sec,bright=5000,pre=.02,seed=1):
    r=np.random.default_rng(seed);n=int(sec*SR);t=np.arange(n)/SR;o=[]
    for c in range(2):
        x=r.normal(size=n)*np.exp(-t*6.0/sec);x=lp(x,bright);y=lp(x,900);k=np.exp(-t*3/sec);x=x*k+y*(1-k)*1.4;x=np.concatenate([np.zeros(int(pre*SR)),x])
        for d,g in((.011,.5),(.019,.42),(.031,.36),(.043,.3)): x[int((d+c*.003)*SR)]+=g*8
        o.append(x/np.sqrt((x**2).sum()))
    return np.stack(o,1)
def rev(x,sec,wet,bright=5000,seed=1,pre=.02):
    if x.ndim==1: x=np.stack([x,x],1)
    h=ir(sec,bright,pre,seed);w=np.stack([fftconvolve(x[:,c],h[:,c]) for c in(0,1)],1);d=np.zeros_like(w);d[:len(x)]=x;return d*(1-wet*.5)+w*wet
def pan(x,p): a=(p+1)*np.pi/4;return np.stack([x*np.cos(a),x*np.sin(a)],1)
def put(o,x,at):
    i=int(at*SR)
    if x.ndim==1: x=np.stack([x,x],1)
    n=min(len(x),len(o)-i)
    if n>0: o[i:i+n]+=x[:n]
def save(name,x,peak=.86,br='112k',fade=.01):
    x=x/np.abs(x).max()*peak;n=int(fade*SR);x[:n]*=np.linspace(0,1,n)[:,None] if x.ndim>1 else np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)[:,None] if x.ndim>1 else np.linspace(1,0,n)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac',str(1 if x.ndim==1 else 2),'-i','-','-b:a',br,f'../snd/{name}.mp3'],stdin=subprocess.PIPE);p.communicate(x.astype('<f4').tobytes());print(name,round(len(x)/SR,1),'s',os.path.getsize(f'../snd/{name}.mp3')//1024,'KB')
def loopify(x,sec,xf=4.):  # seamless loop with a crossfade
    n=int(sec*SR);k=int(xf*SR);y=x[:n].copy();w=np.sqrt(np.linspace(0,1,k))[:,None];y[:k]=y[:k]*w+x[n:n+k]*np.sqrt(1-np.linspace(0,1,k))[:,None];return y
f=lambda m:440*2**((m-69)/12)
def glass(m,sec,v=1.):  # rubbed-glass / music box hybrid with slightly sour partials
    t=T(sec);a=np.minimum(1,t/.012)*np.exp(-t*2.1);x=0
    for k,g,d in((1,1,1),(2.01,.32,1.6),(3.03,.12,2.6),(5.42,.10,5),(8.1,.05,9)): x=x+g*np.sin(2*np.pi*f(m)*k*t+.4*np.sin(2*np.pi*4.7*t)*np.minimum(1,t/1.2)*.35)*np.exp(-t*d*.9)
    return x*a*v
def bow(m,sec,v=1.,seed=0):  # breathy bowed pad
    t=T(sec);r=np.random.default_rng(seed+int(m*7));x=0
    for dt in(-.055,.0,.06): 
        ph=2*np.pi*np.cumsum(f(m+dt)*(1+.0016*np.sin(2*np.pi*(4.4+dt*9)*t+dt*50)))/SR+r.random()*6
        for h in range(1,9): x=x+np.sin(ph*h+h)*(1/h**1.55)*(.6 if h%2==0 else 1)
    n=bp(r.normal(size=len(t)),f(m)*1.5,min(9000,f(m)*7))*.5;env=np.clip(t/(sec*.38),0,1)**1.4*np.clip((sec-t)/(sec*.42),0,1)**1.2;return (lp(x,1900)*.33+n*.18)*env*v
def ritual():
    """opening theme: 5/4, whole-tone colours over a dropping bass; quiet, strange, hypnotic"""
    beat=60/66;bar=5*beat;bars=9;L=bars*bar;o=np.zeros((int((L+9)*SR),2))
    pat=[(0,0),(1,3),(1.5,8),(2.5,2),(3.5,7),(4.25,11)]      # own ostinato, asymmetric
    roots=[50,50,46,46,43,43,49,48,50];up=[0,0,2,2,1,1,3,2,0]
    for b in range(bars):
        for i,(p,s) in enumerate(pat):
            if b==0 and i>3: continue
            m=62+s+up[b]*(1 if i%2 else 0)-(12 if (b*7+i)%11==5 else 0);put(o,pan(glass(m,2.6,.30*(.8+.2*np.sin(i*2.1+b))),np.sin(i*1.9+b)*.6),b*bar+p*beat+rng.normal()*.006)
        r=roots[b];put(o,bow(r-12,bar*1.25,.50,b),b*bar);put(o,pan(bow(r+3 if b%2 else r+7,bar*1.2,.26,b+40),-.5),b*bar+.3)
        if b>=2: put(o,pan(bow([74,73,70,69,68,67,74][b-2],bar*.95,.17,b+80),.45),b*bar+beat*.7)
        t=T(1.6);put(o,np.sin(2*np.pi*(46*t+14*(1-np.exp(-t*22))/22*3))*np.exp(-t*4.2)*.55,b*bar)               # soft heartbeat drum
        if b%2: t=T(.9);put(o,np.sin(2*np.pi*44*t)*np.exp(-t*7)*.32,b*bar+beat*.55)
    n=len(o);w=rng.normal(size=n);air=bp(w,500,2600)*(.25+.75*slow(n,.35,3))*.020;o+=np.stack([air,np.roll(air,900)],1)
    # pen scratching on paper, circling
    t=T(L);sc=hp(rng.normal(size=len(t)),2600)*np.clip(np.sin(2*np.pi*1.55*t+1.2*np.sin(t*.7)),0,1)**2*(slow(len(t),.4,9)>.42)*.022;put(o,pan(lp(sc,8200),.2),0)
    x=rev(o,3.8,.55,4200,2);x=x[:int((L+4)*SR)];k=int(3.5*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**1.5;save('ritual',x,.82)
def wind(n,seed):
    r=np.random.default_rng(seed);w=r.normal(size=n);g=slow(n,.22,seed+1)**1.6;lo=bp(w,70,420)*(.25+.9*g);out=lo*.9
    # howl through window gaps: resonances that glide with the gust
    blk=2048;y=np.zeros(n);zi={};c1=430+520*g;c2=c1*1.52
    for q,(cf,gn,bwid) in enumerate(((c1,.85,18.),(c2,.38,24.))):
        s1=s2=0.;st=np.zeros(2)
        for i in range(0,n,blk):
            fc=cf[i];R=np.exp(-np.pi*bwid/SR);a=[1,-2*R*np.cos(2*np.pi*fc/SR),R*R];b=[(1-R)*1.];seg,st=lfilter(b,a,w[i:i+blk],zi=st);y[i:i+blk]+=seg*gn*g[i:i+blk]**1.8
    return out+y*2.6
def explore():
    """searching the school at night: wind, a low beating drone, far wood and metal"""
    L=48;xf=5;n=int((L+xf)*SR);t=np.arange(n)/SR;o=np.zeros((n,2));o+=np.stack([wind(n,21),wind(n,57)],1)*.55
    d=0
    for m,g,b in((26,.60,.07),(26.12,.55,.05),(33.0,.25,.11),(38.08,.16,.09),(39.02,.13,.06)): d=d+g*np.sin(2*np.pi*f(m)*t+1.2*np.sin(2*np.pi*b*t))*(.55+.45*np.sin(2*np.pi*b*t*.7+m))
    d=np.tanh(d*1.2)*.42;o+=np.stack([d,np.roll(d,700)],1)
    for k,(at,m,s) in enumerate(((3,61,9),(11,60,8),(19.5,67.0,7),(26,54,10),(35,61.4,8),(42,66,8))): put(o,pan(bow(m,s,.085,k+200),(-1)**k*.6),at)
    # groaning structure, distant locker, drips
    for at,fr,p in((7.4,88,-.7),(23.2,72,.5),(39.6,96,-.2)):
        tt=T(2.2);x=np.sin(2*np.pi*np.cumsum(fr*(1+.35*slow(len(tt),5,int(at*10))))/SR);x=np.tanh(x*3+rng.normal(size=len(tt))*.25)*np.sin(np.pi*np.clip(tt/2.2,0,1))**2;put(o,rev(pan(bp(x,120,900)*.12,p),3.2,.75,2200,5)[:int(5*SR)],at)
    for at,p in((14.6,.8),(31.7,-.8)):
        tt=T(1.1);x=sum(np.sin(2*np.pi*q*tt+q)*np.exp(-tt*(5+i*2.5))*g for i,(q,g) in enumerate(((211,1),(367,.8),(589,.5),(911,.35))));put(o,rev(pan(x*.045,p),4.0,.85,1800,7)[:int(5*SR)],at)
    for i in range(15):
        at=rng.uniform(0,L);tt=T(.16);x=np.sin(2*np.pi*(rng.uniform(900,1500)*tt+900*tt**2*4))*np.exp(-tt*34);put(o,rev(pan(x*rng.uniform(.012,.035),rng.uniform(-.9,.9)),2.6,.7,5200,8)[:int(3*SR)],at)
    x=loopify(o,L,xf);save('explore',x,.72,'112k',.002)
def formant(x,fs_,seed=0):
    y=0
    for fc,bw,g in fs_: R=np.exp(-np.pi*bw/SR);y=y+lfilter([(1-R)*g],[1,-2*R*np.cos(2*np.pi*fc/SR),R*R],x)
    return y
def glottal(f0,oq=.6,tilt=1.):
    ph=np.cumsum(f0)/SR%1;g=np.where(ph<oq,np.clip(np.sin(np.pi*np.minimum(ph,oq)/oq),0,1)**1.5,0);return np.diff(g,prepend=0)*SR/3000*tilt
def scream(name='scream',base=880,dur=2.4,seed=5):
    """layered shriek: voice with vocal-fold roughness, breath tail, reversed swell in front"""
    r=np.random.default_rng(seed);o=np.zeros((int((dur+3.2)*SR),2))
    for k,(b,g,p,dl) in enumerate(((base,1.,-.12,0),(base*1.335,.5,.4,.03),(base*.5,.34,-.4,.02))):
        t=T(dur);u=t/dur;f0=b*(1+.62*np.exp(-((u-.20)/.16)**2)+.30*np.exp(-((u-.55)/.25)**2)-.34*u**2.2);f0=f0*(1+.022*np.sin(2*np.pi*6.8*t+k)+.035*(slow(len(t),24,seed+k)-.5)+.012*r.normal(size=len(t)))
        x=glottal(f0,.52);rough=1+.75*np.sin(2*np.pi*np.cumsum(62+38*slow(len(t),7,seed+9+k))/SR)*(.25+.75*np.clip((u-.12)*3,0,1))
        x=np.tanh(x*1.4)*rough;n=r.normal(size=len(t));y=formant(x+n*.10,((980,130,1.),(1750,160,1.15),(2950,240,1.0),(4100,340,.75),(6200,600,.4)))
        env=np.clip(t/.035,0,1)*np.clip((dur-t)/(dur*.45),0,1)**1.3*(.82+.18*slow(len(t),9,seed+3));br=bp(n,1800,8000)*.05*np.clip((u-.45)*2,0,1);put(o,pan((hp(y,350)*1.0+br)*env*g,p),.55+dl)
    s=T(.6);sw=bp(r.normal(size=len(s)),700,5200)*(s/.6)**4*.55;put(o,sw,0)
    t=T(2.2);put(o,np.sin(2*np.pi*(38*t+30*(1-np.exp(-t*9))/9))*np.exp(-t*1.8)*1.1,.55)
    for q in(1187,1261,1613): t=T(2.4);put(o,np.sin(2*np.pi*q*t*(1-.02*t))*np.exp(-t*1.9)*.05,.55)          # scraped-string sting
    x=rev(np.tanh(o*1.5)*.7,2.9,.42,6200,4);k=int(1.4*SR);x=x[:int((dur+3.0)*SR)];x[-k:]*=np.linspace(1,0,k)[:,None]**2;save(name,x,.93)
def laugh():
    """the woodcutter: dry throat clicks and a wheeze heard from inside a hollow log, with the jaw clacking"""
    r=np.random.default_rng(3);o=np.zeros(int(6.4*SR));at=.25
    seqs=[(5,.190,1.),(4,.225,.85),(7,.165,1.08)]
    for q,(n,gap,pit) in enumerate(seqs):
        for i in range(n):
            d=.088+.010*(i%2);t=T(d);u=t/d;f0=(118-6.5*i+6*(q==2))*pit*(1-.20*u)*(1+.05*(slow(len(t),60,q*9+i)-.5));x=glottal(f0,.38)*(1+.55*np.sign(np.sin(2*np.pi*f0/2*t)))
            v=formant(np.tanh(x*2.2)+r.normal(size=len(t))*.16,((690,95,1.1),(1130,110,1.0),(2350,190,.62),(3300,260,.4)))*np.clip(t/.006,0,1)*np.clip((d-t)/.028,0,1)
            kt=T(.034);k=bp(r.normal(size=len(kt)),1300,4300)*np.exp(-kt*120)*1.2;j=int(at*SR);amp=(.72+.28*np.sin(np.pi*(i+.7)/n))
            o[j:j+len(k)]+=k*amp*.8;j2=j+int(.017*SR);o[j2:j2+len(v)]+=v*amp;c=T(.07);cl=sum(np.sin(2*np.pi*fr*c)*np.exp(-c*dc)*g for fr,dc,g in((410,70,.9),(1030,95,.7),(1790,140,.45)));j3=j+int((d-.004)*SR);o[j3:j3+len(cl)]+=cl*amp*.42
            at+=gap*(1+.05*r.normal())
        w=T(.62);br=(bp(r.normal(size=len(w)),500,2300)*.7+formant(glottal(np.full(len(w),205.)*(1+.25*w),.7)*.5,((820,160,1),(1500,200,.7)))*.35)*np.sin(np.pi*np.clip(w/.62,0,1))**1.6*.42;j=int((at+.03)*SR);o[j:j+len(br)]+=br;at+=.72+.12*q
    # hollow log body
    b=o+.0
    for fr,bw,g in((172,26,.9),(355,40,.75),(618,60,.5),(1010,90,.25)): R=np.exp(-np.pi*bw/SR);b=b+lfilter([(1-R)*g*2.2],[1,-2*R*np.cos(2*np.pi*fr/SR),R*R],o)
    b=hp(lp(np.tanh(b*1.3),5600),110);x=rev(b,1.7,.17,3000,9)[:int(6.2*SR)];k=int(.9*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**2;save('laugh',x,.92)
def saw():
    """two-stroke engine: pull cord, idle, rev"""
    n=int(5.4*SR);t=np.arange(n)/SR;r=np.random.default_rng(8);rpm=np.interp(t,[0,.9,1.0,1.35,2.3,2.7,3.5,3.9,4.5,5.4],[0,0,26,44,40,118,124,70,44,40]);rpm=rpm*(1+.05*(slow(n,18,4)-.5));ph=np.cumsum(rpm)/SR
    p=(ph%1);pulse=np.exp(-p*9)*(1-np.exp(-p*70));k=np.floor(ph).astype(int);jit=.72+.28*np.random.default_rng(2).random(k.max()+2)[k];x=pulse*jit*np.clip((t-.95)*6,0,1)
    nse=r.normal(size=n);x=np.tanh(formant(x*3+x*nse*1.1,((150,60,1.),(420,120,.8),(980,220,.7),(2300,500,.5)))*3.0);chain=bp(nse,2400,6800)*.10*np.clip((rpm-55)/60,0,1)*(1+.6*np.sin(2*np.pi*ph*7));x=hp(x*.8+chain,45)
    for a in(.05,.45): c=T(.34);z=bp(r.normal(size=len(c)),500,3800)*np.clip(np.sin(2*np.pi*(38+30*c)*c),0,1)*np.sin(np.pi*c/.34)*.35;j=int(a*SR);x[j:j+len(z)]+=z
    x=rev(x,2.3,.30,3600,6)[:int(6.2*SR)];q=int(1.0*SR);x[-q:]*=np.linspace(1,0,q)[:,None]**1.6;save('saw',x,.80)
def stop():
    """time stops: reversed swell, shutter, then the room rings on one note while a clock runs backwards"""
    o=np.zeros((int(8.4*SR),2));r=np.random.default_rng(6);s=T(.9);put(o,bp(r.normal(size=len(s)),300,6000)*(s/.9)**5*.8,0)
    for a,fr in((.88,2600),(.95,1700)): c=T(.05);put(o,bp(r.normal(size=len(c)),fr*.5,fr*1.8)*np.exp(-c*90)*1.3,a)
    t=T(6.6);e=np.clip(t/.05,0,1)*np.clip((6.6-t)/2.4,0,1)
    for m,g,p in((86,.10,-.5),(86.21,.09,.5),(74.1,.08,0),(38,.30,0),(38.09,.28,0)): put(o,pan(np.sin(2*np.pi*f(m)*t)*e*g,p),1.0)
    for i in range(7):
        a=1.35+i*.62+i*i*.022;c=T(.30);z=(sum(np.sin(2*np.pi*q*c)*np.exp(-c*d) for q,d in((1830,46),(2710,60),(760,34))))[::-1]*.12;put(o,pan(z,(-1)**i*.5),a)
    for i,(a,d) in enumerate(((2.2,.7),(3.5,.5),(4.4,.9))):   # joints creaking
        c=T(d);x=np.sign(np.sin(2*np.pi*np.cumsum(30+58*slow(len(c),9,i+3))/SR))*np.sin(np.pi*c/d)**1.2;put(o,pan(bp(x,700,3100)*.16,(-1)**i*.3),a)
    x=rev(o,4.2,.5,5200,11)[:int(8.6*SR)];q=int(1.6*SR);x[-q:]*=np.linspace(1,0,q)[:,None]**1.6;save('stop',x,.84)
def keys():
    o=np.zeros((int(4.2*SR),2));r=np.random.default_rng(12)
    for st in range(5):
        a=.15+st*.62;c=T(.16);put(o,lp(r.normal(size=len(c)),260)*np.exp(-c*32)*1.0,a);c=T(.03);put(o,bp(r.normal(size=len(c)),900,2600)*np.exp(-c*150)*.28,a+.012)
        for i in range(7):
            b=a+.05+abs(r.normal())*.10+i*.018;c=T(.42);q=r.uniform(2600,6900);z=sum(np.sin(2*np.pi*q*k*c+k)*np.exp(-c*(16+9*j))*g for j,(k,g) in enumerate(((1,1),(1.47,.6),(2.09,.35))));put(o,pan(z*r.uniform(.03,.09),r.uniform(-.3,.3)),b)
    x=rev(o,2.8,.42,6500,13)[:int(4.6*SR)];q=int(.8*SR);x[-q:]*=np.linspace(1,0,q)[:,None];save('keys',x,.8)
for n in(sys.argv[1:] or ['ritual','explore','scream','laugh','saw','stop','keys']): globals()[n]()
