"""Lines that came later, in a file of their own: the hero's scream when she is caught, and what she says when she wakes up."""
from voice import *
import re
G='/home/claude/game/'
def stretch(x,k,sr=SR):
    """longer or shorter at the same pitch"""
    n=int(sr*.040);h=n//2;w=np.hanning(n+1)[:n];N=int(len(x)*k);o=np.zeros(N+n);z=np.zeros(N+n);p=0;s=int(sr*.010);x=np.r_[np.zeros(s),x,np.zeros(n+s)];last=None
    for i in range(0,N,h):
        c=int(i/k)+s
        if last is not None:
            t=x[last+h:last+h+n];b=0;bv=-1e9
            for d in range(-s,s,6):
                q=x[max(0,c+d):max(0,c+d)+n]
                if len(q)<n or len(t)<n: continue
                v=float(q@t)/(np.sqrt(float(q@q))+1e-6)
                if v>bv: bv=v;b=d
            c=max(0,c+b)
        f=x[c:c+n]
        if len(f)<n: break
        o[i:i+n]+=f*w;z[i:i+n]+=w;last=c
    return (o/np.maximum(z,.2))[:N]
def warp(x,r):
    """pitch that rises and falls: r = speed of the tape at every moment (0..1 of the sound)"""
    out=[];p=0.;n=len(x)
    while p<n-2: i=int(p);f=p-i;out.append(x[i]*(1-f)+x[i+1]*f);p+=float(np.interp(p/n,*r))
    return np.array(out)
def slow(n,rate,seed): r=np.random.default_rng(seed);k=int(n/SR*rate)+4;p=r.random(k);x=np.linspace(0,k-1.001,n);i=x.astype(int);f=x-i;f=f*f*(3-2*f);return p[i]*(1-f)+p[np.minimum(i+1,k-1)]*f
def form(x,F):
    y=0
    for fc,bw,g in F: R=np.exp(-np.pi*bw/SR);y=y+lfilter([(1-R)*g],[1,-2*R*np.cos(2*np.pi*fc/SR),R*R],x)
    return y
def shriek(who,top,D=1.12,seed=5):
    """a word that breaks into a scream: the spoken syllables pulled up and stretched, and over them a voice that cracks"""
    r=np.random.default_rng(seed);sid,k,sp=WHO[who];x,sr=say('끼야아아악!',sid,sp/k*.8,20);x=trim(x,sr);y=rs(rs(x,sr,sr*k*1.12),SR,sr);y=stretch(y,3.0);y=warp(y,([0,.10,.32,.75,1],[1.30,1.55,2.05,1.90,1.55]));y=y/np.abs(y).max()
    n=int(D*SR);t=np.arange(n)/SR;f0=np.interp(t,[0,.05,.17,.40,D*.80,D],[.50*top,.70*top,top,1.02*top,.93*top,.70*top]);f0=f0*(1+.020*np.sin(2*np.pi*7.1*t+1)*np.clip(t*4,0,1)+.05*(slow(n,22,seed)-.5)+.010*r.normal(size=n))
    ph=np.cumsum(f0)/SR%1;g=np.where(ph<.56,np.sin(np.pi*np.minimum(ph,.56)/.56)**1.5,0);g=np.diff(g,prepend=0)*8;am=1+.62*np.sin(2*np.pi*np.cumsum(66+44*slow(n,6,seed+3))/SR)*np.clip((t-.16)*4,0,1)*(.35+.65*slow(n,5,seed+4));ns=r.normal(size=n);g=np.tanh(g*1.3)*am
    a=form(g+ns*.10,((1050,190,1.),(1780,200,1.25),(3150,260,1.10),(4450,380,.85),(6300,700,.45)));i=form(g+ns*.16,((460,90,.8),(3000,220,1.3),(3900,300,1.0),(5200,500,.6)));m=np.clip((t-.05)/.14,0,1);v=i/np.abs(i).max()*(1-m)+a/np.abs(a).max()*m
    v=v*np.clip(t/.030,0,1)*np.clip((D-t)/.030,0,1)*np.interp(t,[0,.12,.55,D],[.55,1.,1.,.72]);o=np.zeros(max(n,len(y))+int(.05*SR));o[:n]+=v*.80
    y=y[:n];y=y*np.clip((D-np.arange(len(y))/SR)/.03,0,1);o[:len(y)]+=y*.85;b=int(.014*SR);o[:b]+=sosfilt(butter(2,[2200/(SR/2),6500/(SR/2)],'band',output='sos'),r.normal(size=b)*np.hanning(b))*.8
    o=np.tanh(o*1.7)*.62;o=sosfilt(butter(2,300/(SR/2),'high',output='sos'),o);return np.tanh(hallway(o,.42,1.5)*1.05)
if __name__=='__main__':
    from hear import hear
    from say import f0
    o=dict(eekg=(shriek('G',1180),'끼야악'),eekm=(shriek('M',1010,1.08,9),'끼야악'))
    for s in 'GM': o['nm'+s.lower()]=(line('뭐지? 이 악몽 같은 상황은?',s,.26,.90,.2,3,-19.),'뭐지? 이 악몽 같은 상황은?')
    S=[np.zeros(int(SR*.1))];p=len(S[0]);T={}
    for k,(y,t) in o.items():
        y=y[:max(1,np.where(np.abs(y)>.0035)[0][-1]+int(.05*SR))];n=int(SR*.03);y=y.copy();y[:24]*=np.linspace(0,1,24);y[-n:]*=np.linspace(1,0,n);print(k.ljust(8),round(len(y)/SR,2),t,'|',hear(y,SR),'| rms',round(20*np.log10(np.sqrt((y[:SR]**2).mean())),1));T[k]=[round(p/SR,3),round(len(y)/SR,3),1];S+=[y,np.zeros(int(SR*.12))];p+=len(y)+int(SR*.12)
    x=np.concatenate(S);pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','56k',G+'snd/voice2.mp3'],stdin=subprocess.PIPE);pr.communicate(x.astype('<f4').tobytes())
    q=open(G+'js/lines.js').read();L=json.loads(re.search(r'LN=(\{.*?\});',q,re.S).group(1));L={k:v for k,v in L.items() if len(v)<3};L.update(T);open(G+'js/lines.js','w').write('// where every spoken line sits in snd/voice.mp3 (or, with a 1 at the end, in snd/voice2.mp3): start, length in seconds (made by tools/voice.py and voice2.py, synthetic voices)\nexport const LN='+json.dumps(L,separators=(',',':'))+';\n');print('total',round(len(x)/SR,1),'s',os.path.getsize(G+'snd/voice2.mp3')//1024,'KB')
