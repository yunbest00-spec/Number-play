"""snd/wail.mp3: a ghost that has been caught in a picture. '끼아아아악' in pain: it breaks out, cracks, is held far too long and is pulled away backwards. Synthetic voice and synthesis only."""
from voice2 import *
from scipy.signal import butter,sosfilt
D=2.75
def sv(n,rate,seed): return slow(n,rate,seed)-.5
def throat(top,seed,F1,F2,rough,crack=1.):
    """a voice without a word: 'ki' opens into 'a', the cords tear, at the end the air is sucked out of it"""
    r=np.random.default_rng(seed);n=int(D*SR);t=np.arange(n)/SR
    f0=np.interp(t,[0,.06,.20,.55,.95,1.30,1.75,2.25,D],[.45*top,.72*top,top,1.05*top,.90*top,1.12*top,.97*top,.74*top,.40*top])
    f0=f0*(1+(.022+.030*np.clip(t-.7,0,1))*np.sin(2*np.pi*(7.4*t+.5*np.sin(2*np.pi*.9*t))+seed)+.07*sv(n,20,seed)+.012*r.normal(size=n))
    # the voice jumps down for a moment, as cords do that are strained too far
    for a,b in((.62,.70),(1.12,1.24),(1.58,1.64),(2.02,2.16)): f0[(t>a)&(t<b)]*=1-.46*crack
    ph=np.cumsum(f0)/SR%1;g=np.where(ph<.54,np.sin(np.pi*np.minimum(ph,.54)/.54)**1.5,0);g=np.diff(g,prepend=0)*8;am=1+rough*np.sin(2*np.pi*np.cumsum(58+52*slow(n,6,seed+3))/SR)*np.clip((t-.12)*4,0,1)*(.45+.55*slow(n,5,seed+4));ns=r.normal(size=n);g=np.tanh(g*1.5)*am
    a=form(g+ns*.13,F2);i=form(g+ns*.18,F1);m=np.clip((t-.10)/.20,0,1);v=i/np.abs(i).max()*(1-m)+a/np.abs(a).max()*m
    return v*np.interp(t,[0,.03,.16,1.5,2.2,D],[0,.55,1.,1.,.66,0])
def form(x,F):
    y=0
    for fc,bw,g in F: R=np.exp(-np.pi*bw/SR);y=y+lfilter([(1-R)*g],[1,-2*R*np.cos(2*np.pi*fc/SR),R*R],x)
    return y
from scipy.signal import lfilter
KI=((470,90,.8),(3050,220,1.4),(3950,300,1.05),(5300,500,.6));A=((1080,200,1.),(1720,210,1.25),(3150,260,1.15),(4500,380,.9),(6400,700,.45));LOW=((620,110,1.),(1150,150,1.0),(2500,240,.7),(3500,320,.4))
def wail():
    sid,k,sp=WHO['G'];x,sr=say('끼아아아아악!',sid,sp/k*.72,20);x=trim(x,sr);y=rs(rs(x,sr,sr*k*1.06),SR,sr);y=stretch(y,min(4.6,D*.96*SR/len(y)));y=warp(y,([0,.08,.25,.6,.85,1],[1.0,1.35,1.75,1.70,1.35,.9]));y=stretch(y,D*.96*SR/len(y));y=y/np.abs(y).max()
    hi=throat(1290,5,KI,A,.70);by=throat(1290*1.058,11,KI,A,.55,.6);dn=throat(430,23,LOW,LOW,.95,.2);n=int((D+.05)*SR);o=np.zeros(n)
    for v,g in((hi,.95),(by,.26),(dn,.24)): o[:len(v)]+=v*g
    y=y[:n];t=np.arange(len(y))/SR;o[:len(y)]+=y*np.interp(t,[0,.04,1.8,D],[0,1,.8,.25])*.60
    r=np.random.default_rng(2);b=int(.018*SR);o[:b]+=sosfilt(butter(2,[2200/(SR/2),6500/(SR/2)],'band',output='sos'),r.normal(size=b)*np.hanning(b))
    o=np.tanh(o*1.15)*.80;o=sosfilt(butter(2,240/(SR/2),'high',output='sos'),o)
    # further and further away: the highs go, only the room is left
    t=np.arange(len(o))/SR;w=np.clip((t-1.75)/1.0,0,1);far=sosfilt(butter(2,1700/(SR/2),output='sos'),o);o=o*(1-w)+far*w*1.1
    return np.tanh(hallway(np.r_[o,np.zeros(int(.5*SR))],.34,1.7)*1.05)
if __name__=='__main__':
    from hear import hear
    y=wail();y=y/np.abs(y).max()*.93;q=int(.35*SR);y[-q:]*=np.linspace(1,0,q)**2
    print(hear(y[:int(1.6*SR)],SR),round(len(y)/SR,2),'s | heard as',hear(y,SR),'| rms',[round(20*np.log10(np.sqrt((y[int(a*SR):int((a+.4)*SR)]**2).mean())+1e-9),1) for a in np.arange(0,len(y)/SR-.4,.4)])
    pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','64k',G+'snd/wail.mp3'],stdin=subprocess.PIPE);pr.communicate(y.astype('<f4').tobytes());print(os.path.getsize(G+'snd/wail.mp3')//1024,'KB')
