import numpy as np,subprocess,json,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;rng=np.random.default_rng(3)
def lp(x,f,o=2):return sosfilt(butter(o,min(f,SR*.45)/(SR/2),output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def saw(f,n,det=0,ph=None):
    t=np.arange(n)/SR;p=(f*(1+det)*t+(rng.random() if ph is None else ph))%1;dt=f/SR;y=2*p-1
    a=p<dt;y[a]-=(2*(p[a]/dt)-(p[a]/dt)**2-1);b=p>1-dt;q=(p[b]-1)/dt;y[b]-=(q*q+2*q+1);return y
def env(n,a,d,s,r,L):
    e=np.zeros(n);A=int(a*SR);D=int(d*SR);Rr=int(r*SR);on=min(int(L*SR),n);t=np.arange(on);e[:on]=np.where(t<A,t/max(A,1),s+(1-s)*np.exp(-(t-A)/max(D,1)));k=min(Rr,n-on)
    if k>0:e[on:on+k]=e[on-1]*np.linspace(1,0,k)**1.5
    return e
class T:
    def __init__(s,bpm,bars):s.b=60/bpm;s.N=int(round(bars*4*s.b*SR));s.L={}
    def put(s,tr,beat,y,g=1,pan=0):
        if tr not in s.L:s.L[tr]=np.zeros((2,s.N))
        i=int(round(beat*s.b*SR))%s.N;gl,gr=g*np.cos((pan+1)*np.pi/4)*1.2,g*np.sin((pan+1)*np.pi/4)*1.2
        k=0
        while k<len(y):
            m=min(len(y)-k,s.N-i);s.L[tr][0,i:i+m]+=y[k:k+m]*gl;s.L[tr][1,i:i+m]+=y[k:k+m]*gr;k+=m;i=0
def kick():
    n=int(.28*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+ 9*(1-np.exp(-t*34))))*np.exp(-t*13)*1.1+hp(rng.normal(size=n),2500)*np.exp(-t*240)*.25
def snare():
    n=int(.26*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*(185*t+2*(1-np.exp(-t*40))))*np.exp(-t*26)*.7+hp(rng.normal(size=n),1500)*np.exp(-t*18)*.55)
def hat(o=0):
    n=int((.22 if o else .05)*SR);t=np.arange(n)/SR;return hp(rng.normal(size=n),7500,4)*np.exp(-t*(16 if o else 80))*.4
def crash():
    n=int(1.8*SR);t=np.arange(n)/SR;return hp(rng.normal(size=n),4500,3)*np.exp(-t*2.6)*.42
def tom(f):
    n=int(.3*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t*30))))*np.exp(-t*11)
def guitar(ms,L):
    n=int((L+.06)*SR);y=sum(saw(hz(m),n,d) for m in ms for d in(-.0018,.0021));y=np.tanh(lp(y,3200)*1.5);y=lp(hp(y,95),3000,3);return y*env(n,.004,.5,.72,.05,L)*.42
def bass(m,L):
    n=int((L+.04)*SR);y=saw(hz(m),n)+.6*np.sign(np.sin(2*np.pi*hz(m)*np.arange(n)/SR));return np.tanh(lp(y,900)*1.2)*env(n,.003,.25,.6,.03,L)*.55
def brass(m,L,br=1):
    n=int((L+.16)*SR);t=np.arange(n)/SR;v=1+.0045*np.sin(2*np.pi*5.6*t)*np.clip((t-.18)*5,0,1);f=hz(m);y=0
    for d in(-.0035,0,.004):
        p=np.cumsum(f*(1+d)*v)/SR+rng.random();y=y+2*(p%1)-1
    c=lp(y,2600*br,2)*.6+lp(y,900)*.4;return c*env(n,.022,.3,.78,.14,L)*.33
def strg(m,L):
    n=int((L+.4)*SR);y=sum(saw(hz(m),n,d) for d in(-.004,-.0015,.002,.005));return lp(hp(y,220),2400)*env(n,.12,1,.85,.4,L)*.10
def pluck(m,L=.18):
    n=int(.4*SR);t=np.arange(n)/SR;y=saw(hz(m),n)+saw(hz(m),n,.004);return lp(y,4200)*np.exp(-t*11)*.16
def bell(m):
    n=int(1.2*SR);t=np.arange(n)/SR;f=hz(m);return np.sin(2*np.pi*f*t+1.6*np.sin(2*np.pi*f*3.5*t)*np.exp(-t*7))*np.exp(-t*4)*.2
def mel(s,tr,notes,inst,g,pan=0,tp=0,start=0,ov=.94):
    b=start
    for m,L in notes:
        if m:s.put(tr,b,inst(m+tp,L*s.b*ov),g,pan)
        b+=L
    return b
CH={'F':(41,[53,57,60]),'G':(43,[55,59,62]),'Em':(40,[52,55,59]),'Am':(45,[57,60,64]),'C':(36,[55,60,64]),'Dm':(38,[53,57,62]),'E':(40,[52,56,59]),'Bb':(46,[53,58,62]),'A':(45,[57,61,64]),'D':(38,[54,57,62])}
def band(s,prog,start,style,hatp=.5,arp=True):
    K,Sn=kick(),snare()
    for i,c in enumerate(prog):
        b=start+i*4;root,tr=CH[c];lo=root if root>=40 else root+12
        if style=='drive':
            for k in(0,.75,2,2.5):s.put('dr',b+k,K,.9)
            for k in(1,3):s.put('dr',b+k,Sn,.8)
            for k in np.arange(0,4,hatp):s.put('hh',b+k,hat(k%2==1.5),.5 if k%1 else .75,.3)
            for k in np.arange(0,4,.5):s.put('ba',b+k,bass(lo-12 if k%2!=1.5 else lo,.46*s.b),.8)
            for k,l in((0,.7),(.75,.7),(1.5,.45),(2,.7),(2.75,.7),(3.5,.45)):
                y=guitar([lo,lo+7,lo+12],l*s.b);s.put('gt',b+k,y,.55,-.55);s.put('gt',b+k+.004,guitar([lo,lo+7,lo+12],l*s.b),.55,.55)
        elif style=='half':
            for k in(0,1.75,2.5):s.put('dr',b+k,K,1)
            s.put('dr',b+2,Sn,.95)
            for k in np.arange(0,4,.5):s.put('hh',b+k,hat(),.55,.3)
            for k,l in((0,1.9),(2,1.9)):
                s.put('gt',b+k,guitar([lo,lo+7,lo+12],l*s.b),.62,-.6);s.put('gt',b+k,guitar([lo,lo+7,lo+12],l*s.b),.62,.6)
            for k in(0,1,1.75,2.5,3,3.5):s.put('ba',b+k,bass(lo-12,.45*s.b),.85)
        elif style=='gallop':
            for q in range(4):
                for k in(0,.5,.75):s.put('dr',b+q+k,K,.72 if k else .95);s.put('ba',b+q+k,bass(lo-12,(.45 if k==0 else .22)*s.b),.8);s.put('gt',b+q+k,guitar([lo,lo+7],(.42 if k==0 else .2)*s.b),.52,-.55);s.put('gt',b+q+k,guitar([lo,lo+7],(.42 if k==0 else .2)*s.b),.52,.55)
            for k in(1,3):s.put('dr',b+k,Sn,.9)
            for k in range(4):s.put('hh',b+k,hat(1),.42,.3)
        elif style=='march':
            for k in(0,2):s.put('dr',b+k,K,.9)
            for k in(1,1.5,1.75,3,3.5):s.put('dr',b+k,Sn,.42 if k%1 else .62)
            for k in np.arange(0,4,.5):s.put('hh',b+k,hat(),.4,.3)
            for k in(0,1,2,3):s.put('ba',b+k,bass(lo-12 if k%2==0 else lo-5,.6*s.b),.7)
        for m in tr:s.put('st',b,strg(m+12,4*s.b),.9,(-.4 if m%2 else .4))
        if arp:
            pat=[tr[0],tr[1],tr[2],tr[1]+12,tr[2],tr[1],tr[0]+12,tr[2]]
            for k in range(16):s.put('ar',b+k*.25,pluck(pat[k%8]+12),.5,.5*np.sin(k*.8))
    s.put('dr',start,crash(),.7)
def fill(s,b):
    for i,k in enumerate(np.arange(0,2,.25)):s.put('dr',b+k,tom([190,190,150,150,120,120,95,95][i]) if i%2==0 else snare(),.8,-.4+i*.1)
def mix(s,name,vol,verb=.16):
    n=int(1.1*SR);ir=rng.normal(size=(2,n))*np.exp(-np.arange(n)/SR*5.2);ir=np.array([lp(c,5200) for c in ir]);ir/=np.sqrt((ir**2).sum())
    w={'dr':1.0,'hh':.55,'ba':.85,'gt':.72,'ld':1.15,'l2':.8,'st':.75,'ar':.6,'be':.9};dry=sum(s.L[k]*w.get(k,1) for k in s.L);snd=sum(s.L[k]*w.get(k,1) for k in s.L if k in('ld','l2','st','ar','be'))+.25*s.L['dr']
    wet=np.zeros_like(dry)
    for c in(0,1):
        f=fftconvolve(snd[c],ir[c]);wet[c]=f[:s.N];wet[c][:len(f)-s.N]+=f[s.N:]
    x=dry+wet*verb*2.2;x=x/np.sqrt((x**2).mean())*vol;x=np.tanh(x*1.05);x/=max(1,np.abs(x).max()/.97)
    pre,post=int(.2*SR),int(.4*SR);y=np.concatenate([x[:,-pre:],x,x[:,:post]],1);i=(y.T*32767*.94).astype(np.int16)
    with wave.open(f'{name}.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(i.tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{name}.wav','-b:a','112k',f'../dist/a/{name}.mp3'],check=True);print(name,round(s.N/SR,2),'s rms',round(float(np.sqrt((x**2).mean())),3));return[.2,round(.2+s.N/SR,5)]
LOOP={}
# ---- battle: heroic, F-G-Em-Am "royal road", 158 bpm, 32 bars
s=T(158,32);A1=['Am','F','G','C','Am','F','G','E'];B1=['F','G','Em','Am','F','G','A','A']
band(s,A1,0,'drive');band(s,A1,32,'drive');band(s,B1,64,'drive',.25);band(s,['F','G','Em','Am','Dm','G','C','E'],96,'half')
v=[(69,1.5),(72,.5),(76,1),(74,.5),(72,.5),(72,1.5),(69,.5),(77,1),(76,1),(74,1.5),(71,.5),(79,1),(77,.5),(74,.5),(76,3),(0,1)]
v2=[(69,1.5),(72,.5),(76,1),(74,.5),(72,.5),(72,1.5),(69,.5),(77,1),(79,1),(79,1),(77,.5),(74,.5),(71,1),(74,1),(76,1.5),(80,1.5),(83,1)]
mel(s,'ld',v+v2,brass,1);mel(s,'ld',v+v2,brass,1,0,0,32);mel(s,'l2',v+v2,brass,.6,.4,-12,32)
c=[(81,1.5),(79,.5),(77,1),(76,1),(79,1.5),(77,.5),(74,1),(71,1),(76,1.5),(74,.5),(71,1),(67,1),(72,2),(76,1),(81,1),(81,1.5),(79,.5),(77,1),(81,1),(83,1.5),(81,.5),(79,1),(83,1),(85,4),(81,1),(85,1),(88,2)]
mel(s,'ld',c,brass,1.05,0,0,64);mel(s,'l2',c,brass,.55,-.4,-12,64)
q=[(72,2),(77,2),(74,2),(79,2),(71,2),(76,2),(72,3),(0,1),(77,2),(74,2),(79,2),(74,2),(76,1),(79,1),(84,2),(83,2),(80,2)]
mel(s,'l2',q,brass,.9,0,0,96)
for i,(m,L) in enumerate(q[:0]):pass
fill(s,62);fill(s,94);fill(s,126);LOOP['m_battle']=mix(s,'m_battle',.235)
# ---- boss: dark gallop, 168 bpm, 24 bars
s=T(168,24);P=['Am','Am','F','E'];band(s,P*2,0,'gallop',arp=False);band(s,['Am','Bb','Am','E','Dm','Bb','E','E'],32,'gallop',arp=False);band(s,['F','G','Am','Am','F','G','E','E'],64,'drive')
r=[(69,.5),(69,.5),(72,.5),(69,.5),(75,1),(74,.5),(72,.5)];r2=[(69,.5),(69,.5),(72,.5),(69,.5),(76,1),(75,1)];r3=[(65,.5),(65,.5),(69,.5),(65,.5),(72,1),(71,1)];r4=[(68,1),(71,1),(74,1),(76,1)]
mel(s,'ld',(r+r2+r3+r4)*2,brass,.95,0,-12);mel(s,'l2',(r+r2+r3+r4)*2,brass,.6,.4,0)
d=[(76,3),(75,1),(74,2),(70,2),(72,3),(71,1),(68,2),(71,2),(77,2),(74,2),(70,2),(74,2),(76,2),(80,2),(83,4)]
mel(s,'ld',d,brass,1.05,0,0,32);mel(s,'l2',d,strg,1.6,0,-12,32)
e=[(77,1.5),(76,.5),(72,2),(79,1.5),(77,.5),(74,2),(81,1.5),(79,.5),(76,2),(72,1),(76,1),(81,2),(84,1.5),(83,.5),(81,2),(86,1.5),(84,.5),(83,2),(88,4),(80,2),(83,2)]
mel(s,'ld',e,brass,1.1,0,0,64);mel(s,'l2',e,brass,.55,-.4,-12,64);fill(s,30);fill(s,62);fill(s,94);LOOP['m_boss']=mix(s,'m_boss',.245)
# ---- menu: bright march, 118 bpm, 16 bars
s=T(118,16);band(s,['C','G','Am','Em','F','C','Dm','G'],0,'march');band(s,['F','G','Em','Am','F','G','C','G'],32,'march')
m1=[(67,1),(72,1.5),(74,.5),(76,1),(74,1.5),(71,.5),(67,2),(69,1),(72,1.5),(76,.5),(81,1),(79,3),(0,1),(77,1.5),(76,.5),(74,1),(72,1),(76,1.5),(74,.5),(72,1),(67,1),(69,1),(74,1),(77,1),(81,1),(79,3),(0,1)]
m2=[(81,1.5),(79,.5),(77,1),(72,1),(79,1.5),(77,.5),(74,1),(71,1),(76,1.5),(79,.5),(83,1),(79,1),(81,3),(0,1),(77,1),(81,1),(84,2),(83,1),(79,1),(86,2),(84,4),(79,1),(77,1),(74,1),(71,1)]
mel(s,'ld',m1,brass,.8);mel(s,'ld',m2,brass,.9,0,0,32);mel(s,'l2',m2,brass,.45,.4,-12,32)
for i in range(16):s.put('be',i*4,bell([84,83,81,79,77,76,74,79][i%8]),.6,.3)
fill(s,62);LOOP['m_menu']=mix(s,'m_menu',.17,.2)
open('../src/loops.json','w').write(json.dumps(LOOP));print(LOOP)
