import numpy as np,ctypes,os,glob,subprocess,wave,functools
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from numpy.ctypeslib import ndpointer
SR=44100;D=os.path.dirname(os.path.abspath(__file__));rng=np.random.default_rng(11)
_l=ctypes.CDLL(D+'/dsp.so');F=ndpointer(np.float32,flags='C');I=ctypes.c_int;f32=ctypes.c_float
_l.svf.argtypes=[F,F,F,F,I,I,f32];_l.modal.argtypes=[F,I,F,F,F,F,I,f32];_l.vdelay.argtypes=[F,F,F,I];_l.limit.argtypes=[F,F,I,f32,I,f32]
N=lambda s:int(round(s*SR));T=lambda n:np.arange(n)/SR;A=lambda v,n:np.broadcast_to(np.asarray(v,np.float32),(n,)).copy()
def white(n):return rng.standard_normal(n)
def shaped(n,p,lo=25):
    X=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/SR);w=np.maximum(f,lo)**(-p);w[f<lo*.6]=0;y=np.fft.irfft(X*w,n);return y/np.sqrt((y**2).mean())
pink=lambda n:shaped(n,.5);brown=lambda n:shaped(n,1.)
def lp(x,f,o=2):return sosfilt(butter(o,min(f,SR*.45)/(SR/2),output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(SR/2),min(b,SR*.45)/(SR/2)],'band',output='sos'),x)
def svf(x,f,q=.7,mode=0):
    n=len(x);y=np.zeros(n,np.float32);_l.svf(np.ascontiguousarray(x,np.float32),y,A(f,n),A(q,n),n,mode,SR);return y.astype(float)
def modal(n,f,a,t60,jit=0):
    m=len(f);f=np.asarray(f,float)*(1+jit*rng.uniform(-1,1,m));y=np.zeros(n,np.float32);_l.modal(y,n,A(f,m),A(a,m),A(t60,m),A(rng.uniform(0,6.28,m),m),m,SR);return y.astype(float)
def vdelay(x,d):
    y=np.zeros(len(x),np.float32);_l.vdelay(np.ascontiguousarray(x,np.float32),y,A(d,len(x)),len(x));return y.astype(float)
# envelope through (time,value) points; exponential between them
def env(P,n):
    t=T(n);p=np.array(P,float);v=np.log(np.maximum(p[:,1],1e-4));return np.where(t>p[-1,0],p[-1,1],np.exp(np.interp(t,p[:,0],v)))*np.minimum(1,(n-np.arange(n))/90)
line=lambda P,n:np.interp(T(n),[p[0]for p in P],[p[1]for p in P])
gl=lambda P,n:np.exp(np.interp(T(n),[p[0]for p in P],np.log([p[1]for p in P])))
bell=lambda n,c=.5,w=.22:np.exp(-((np.arange(n)/n-c)/np.where(np.arange(n)/n<c,w,w*1.25))**2)*np.minimum(1,np.minimum(np.arange(n)/220,(n-np.arange(n))/300))
sin=lambda f,n,ph=0:np.sin(2*np.pi*(np.cumsum(A(f,n).astype(float))/SR)+ph)
def saw(f,n,ph=None):
    f=A(f,n).astype(float);dt=f/SR;p=(np.cumsum(dt)+(rng.random()if ph is None else ph))%1;y=2*p-1;a=p<dt;y[a]-=2*(p[a]/dt[a])-(p[a]/dt[a])**2-1;b=p>1-dt;q=(p[b]-1)/dt[b];y[b]-=q*q+2*q+1;return y
sat=lambda x,d=2.:np.tanh(x*d)/np.tanh(d)
def fold(x,d):return np.sin(np.clip(x*d,-4,4))
class Mix:
    def __init__(s,d):s.n=N(d);s.b=np.zeros((2,s.n));s.w=np.zeros((2,s.n))
    # x mono or stereo; send = share that goes to the room
    def put(s,x,at=0,g=1.,pan=0.,send=0.):
        x=np.atleast_2d(x);i=N(at);k=0
        if i<0:k=-i;i=0
        m=min(x.shape[1]-k,s.n-i)
        if m<=0:return s
        gl_,gr=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414;L=x[0,k:k+m]*gl_*g;R=x[-1,k:k+m]*gr*g;s.b[0,i:i+m]+=L;s.b[1,i:i+m]+=R
        if send:s.w[0,i:i+m]+=L*send;s.w[1,i:i+m]+=R*send
        return s
    def room(s,rt=1.2,tone=5000,pre=.012,g=1.,low=160):
        I=ir(rt,tone,pre,low)
        for c in(0,1):s.b[c]+=fftconvolve(s.w[c],I[c])[:s.n]*g
        s.w[:]=0;return s
@functools.lru_cache(None)
def ir(rt,tone,pre,low):
    r=np.random.default_rng(5);n=N(rt*1.15+pre);t=T(n);o=[]
    for c in(0,1):
        w=r.standard_normal(n);hi=hp(w,2500)*np.exp(-t*6.9/(rt*.45));mi=bp(w,400,2500)*np.exp(-t*6.9/(rt*.85));lo=lp(w,400)*np.exp(-t*6.9/rt);y=lp(hi+mi+lo,tone);y=hp(y,low);e=np.zeros(n)
        for k in range(9):
            i=N(.004+r.random()*.05);e[i]+=(1-i/N(.07))*r.choice([-1,1])*2.2
        y=y*np.minimum(1,t/.02)+hp(lp(e,tone),low);y=np.concatenate([np.zeros(N(pre)),y])[:n];o.append(y/np.sqrt((y**2).sum()))
    return np.array(o)
# ---- recordings (all CC0)
R0='/tmp/snd/'
@functools.lru_cache(None)
def _load(p):
    f=glob.glob(R0+p,recursive=True);assert f,p
    b=subprocess.run(['ffmpeg','-v','error','-i',sorted(f)[0],'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout;x=np.frombuffer(b,np.float32).reshape(-1,2).T.astype(float);m=np.abs(x).max(0);k=np.argmax(m>m.max()*.03);x=x[:,max(0,k-60):];return x/np.abs(x).max()
def rec(p,rate=1.,d=None,at=0.,fade=.03,mono=False):
    x=_load(p)[:,N(at):]
    if d:x=x[:,:N(d*rate)+8]
    if rate!=1:
        n=int(x.shape[1]/rate);u=np.arange(n)*rate;k=u.astype(int);k=np.minimum(k,x.shape[1]-2);v=u-k;x=x[:,k]*(1-v)+x[:,k+1]*v
    n=x.shape[1];x=x*np.minimum(1,(n-np.arange(n))/max(1,N(fade)));return x.mean(0)if mono else x
# ---- instruments (FluidR3Mono, MIT)
_s=None
def synth():
    global _s
    if _s is None:
        import tinysoundfont as tsf
        s=tsf.Synth(gain=0,samplerate=SR);_s=(s,s.sfload('/tmp/snd/ms/share/sound/FluidR3Mono_GM.sf3'))
    return _s
_gen=lambda s,n:np.frombuffer(bytes(s.generate(n)),np.float32).reshape(-1,2).T.astype(float)*3 if n>0 else np.zeros((2,0))
def gm(prog,notes,d,vel=110,rel=.35,bank=0):
    s,i=synth();s.sounds_off();s.program_select(0,i,bank,prog)
    for m in(notes if isinstance(notes,(list,tuple))else[notes]):s.noteon(0,int(m),int(vel))
    a=_gen(s,N(d));s.notes_off();b=_gen(s,N(rel));s.sounds_off();_gen(s,64);x=np.concatenate([a,b],1);n=x.shape[1];return x*np.minimum(1,(n-np.arange(n))/N(.03))
# a whole part: events (start s, length s, notes, velocity)
def part(prog,ev,total,bank=0,cents=0,hum=0.,seed=1):
    s,i=synth();s.sounds_off();s.program_select(0,i,bank,prog);s.pitchbend(0,8192+int(cents/200*8192));r=np.random.default_rng(seed);E=[]
    for a,l,ns,v in ev:
        for m in(ns if isinstance(ns,(list,tuple))else[ns]):
            j=r.uniform(-hum,hum);E+=[(max(0,a+j),1,int(m),int(np.clip(v+r.uniform(-6,6)*(hum>0),1,127))),(max(0,a+j)+l,0,int(m),0)]
    E.sort(key=lambda e:(e[0],e[1]));o=[];t=0
    for a,on,m,v in E:
        k=N(a)
        if k>t:o.append(_gen(s,k-t));t=k
        s.noteon(0,m,v)if on else s.noteoff(0,m)
    o.append(_gen(s,N(total)-t));s.sounds_off();s.pitchbend(0,8192);_gen(s,64);x=np.concatenate(o,1);return x[:,:N(total)]
# ---- levels: loudest 120 ms as a phone speaker plays it
def loud(x):
    x=np.atleast_2d(x);y=np.array([lp(hp(c,330,2),9000)for c in x]);p=(y**2).mean(0);w=N(.12);c=np.cumsum(np.concatenate([np.zeros(w),p,np.zeros(w)]));return 10*np.log10(((c[w:]-c[:-w]).max()/w)+1e-12)
# small speakers cannot move the lowest octave: its overtones stand in for it
def small(x,g=.9):
    o=[]
    for c in x:
        b=lp(c,170,3);p=np.abs(b).max()+1e-9;h=np.tanh(b/p*5)+.7*np.abs(np.tanh(b/p*4));o.append(hp(c,58,2)*.0+hp(c-.62*lp(c,100,2),48,2)+bp(h,190,760,2)*p*g)
    return np.array(o)
def finish(x,lv,ceil=.93,drive=None,tail=.012,low=1):
    x=np.atleast_2d(x).copy();x=x if x.shape[0]==2 else np.repeat(x,2,0);x=small(x)if low else np.array([hp(c,40)for c in x])
    if drive:x=np.array([sat(c/np.abs(x).max(),drive)for c in x])
    e=np.abs(x).max(0);k=np.nonzero(e>e.max()*.0055)[0];x=x[:,:k[-1]+N(.02)]
    for _ in range(3):
        x*=10**((lv-loud(x))/20);l,r=x[0].astype(np.float32).copy(),x[1].astype(np.float32).copy();_l.limit(l,r,len(l),ceil,160,.0012);x=np.array([l,r],float)
    n=x.shape[1];return x*np.minimum(1,(n-np.arange(n))/N(tail))
def wav(p,x):
    y=(np.clip(x,-1,1).T*32767).astype(np.int16)
    with wave.open(p,'wb')as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(y.tobytes())
def thump(a,b,d,drive=2.5,k=.3):n=N(d);return sat(sin(b+(a-b)*np.exp(-T(n)/(d*k*.4)),n)*env([(0,1),(d*.25,.8),(d,.001)],n),drive)
