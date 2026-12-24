# the recorded lines, made into machine voices. python3 voice.py <folder with 1.wav..12.wav> <variant m|g|r> <out folder>
import sys,subprocess,wave,numpy as np
from kit import *
SEMI={'m':dict(zip(range(1,13),(-1,-5,-3,-4,1.5,-6,-3,-3,-2,-2,-7,2))),'g':dict(zip(range(1,13),(-4,-7.5,-6,-6.5,-2.5,-8,-6,-6,-5,-5,-9,-1))),'r':dict(zip(range(1,13),(1.5,-3,-1.5,-2,3,-4,-1,-1,1,1,-6,3)))}
def load(p):
    with wave.open(p)as f:x=np.frombuffer(f.readframes(f.getnframes()),np.int16)/32768
    x=hp(x.astype(float),85,3);h=N(.02);m=len(x)//h;r=np.sqrt((x[:m*h].reshape(m,h)**2).mean(1))+1e-7;db=20*np.log10(r/r.max());on=db>-34
    # keep speech, 60 ms before it and 140 after; a pause inside is at most 0.22 s
    k=np.zeros(m,bool);I=np.nonzero(on)[0];I=I[I>=np.nonzero(db>-20)[0][0]-4]
    for i in I:k[max(0,i-3):i+8]=1
    o=[];q=0
    for i in range(I[0]-3 if I[0]>3 else 0,min(m,I[-1]+8)):
        q=0 if k[i]else q+1
        if q<=4:o.append(x[i*h:i*h+h])
    y=np.concatenate(o);n=len(y);y=y*np.minimum(1,np.minimum(np.arange(n)/N(.012),(n-np.arange(n))/N(.05)));return y
def shift(x,s,formant=0,tempo=1.):
    a=x.astype(np.float32).tobytes();return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=pitch={2**(s/12)}:tempo={tempo}:formant={"preserved"if formant else"shifted"}:pitchq=quality','-f','f32le','-'],input=a,capture_output=True,check=True).stdout,np.float32).astype(float)
def comp(x,t=-20,r=4.):# even out loud and soft syllables
    e=np.sqrt(np.convolve(x**2,np.ones(N(.03))/N(.03),'same'))+1e-6;g=np.minimum(1,(e/10**(t/20))**(1/r-1));return x*np.convolve(g,np.ones(N(.01))/N(.01),'same')
def fit(*L):n=max(map(len,L));return[np.pad(x,(0,n-len(x)))for x in L]
def comb(x,ms,g,k=6):# a hollow metal chest
    y=np.concatenate([x,np.zeros(N(.12))]);d=N(ms/1000);o=y.copy()
    for i in range(1,k+1):o[d*i:]+=y[:-d*i]*g**i
    return o
def mk(x,i,v):
    s=SEMI[v][i];x=comp(x/np.abs(x).max());boss=i==11
    if v=='m':
        a=shift(x,s);b=shift(x,s-.35);c=shift(x,s-12);a,b,c=fit(a,b,c);y=a+.6*np.roll(b,N(.011))+(.30 if not boss else .55)*c;y=comb(y,5.2,.42);n=len(y);y=.80*y+.42*y*sin(62 if not boss else 38,n);y=sat(y/np.abs(y).max(),2.2);y=hp(y,130)+.5*bp(y,1800,5200);rt,g=.55,.30
    elif v=='g':
        a=shift(x,s,0,.94);c=shift(x,s-7,0,.94);a,c=fit(a,c);y=a+.55*np.roll(c,N(.014));y=comb(y,9.5,.34,4);y=sat(y/np.abs(y).max(),2.8);y=hp(y,90)+.45*bp(y,1500,4500);rt,g=1.5,.55
    else:
        a=shift(x,s);y=sat(bp(a/np.abs(a).max(),420,3300,3),3.2);n=len(y);y=y+bp(white(n),900,3000)*.012;p=N(.05);sq=bp(white(p),700,3400)*np.linspace(1,.2,p)*.14;y=np.concatenate([sq,y,np.zeros(N(.02)),sq[::-1]*.8]);rt,g=.35,.12
    m=Mix(len(y)/SR+rt);m.put(y/np.abs(y).max(),0,.8,0,.35);m.room(rt,5200,g=g,low=220);return finish(m.b,-14.5,low=0,tail=.05)
def soft(p,i): # the speaker's own voice: only the ends trimmed, a touch of doubling and a small steel room; the boss a little lower in a hall
    with wave.open(p)as f:x=np.frombuffer(f.readframes(f.getnframes()),np.int16)/32768
    x=hp(x.astype(float),80,3);h=N(.02);m=len(x)//h;r=np.sqrt((x[:m*h].reshape(m,h)**2).mean(1))+1e-7;db=20*np.log10(r/r.max());a=max(0,np.nonzero(db>-20)[0][0]-5);b=min(m,np.nonzero(db>-34)[0][-1]+9);x=x[a*h:b*h];n=len(x)
    x=x*np.minimum(1,np.minimum(np.arange(n)/N(.015),(n-np.arange(n))/N(.08)));x=comp(x/np.abs(x).max(),-16,2.);boss=i==11;big=i in(7,8,11)
    if boss:x=shift(x,-2.5,1)
    d=shift(x,-.12,1);x,d=fit(x,d);y=x+.22*np.roll(d,N(.013));rt=.9 if big else .4
    m=Mix(len(y)/SR+rt);m.put(y/np.abs(y).max(),0,.8,0,.25);m.room(rt,6500,g=.22 if big else .12,low=250);return finish(m.b,-14.5,low=0,tail=.05)
NAMES={1:'go_police',2:'go_dozer',3:'go_fork',4:'go_spike',5:'go_jet',6:'go_panzer',7:'merge',8:'fin',9:'win',10:'again',11:'boss'}
if __name__=='__main__' and sys.argv[2]=='soft':
    for i,k in NAMES.items():x=soft(f'{sys.argv[1]}/{i}.wav',i);wav(f'{sys.argv[3]}/{k}.wav',x);print(k,round(x.shape[1]/SR,2),round(loud(x),1),end=' | ')
    print();sys.exit()
if __name__=='__main__':
    d,v,o=sys.argv[1:4]
    for i in range(1,13):x=mk(load(f'{d}/{i}.wav'),i,v);wav(f'{o}/{i}.wav',x);print(v,i,round(x.shape[1]/SR,2),round(loud(x),1),end=' | ')
    print()
