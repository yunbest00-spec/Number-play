"""the music for taking a picture: short strokes, drums and two held sounds in one file. The game itself puts them together, beat by beat, faster and faster (js/hunt.js)"""
import sys
src=open(__file__.replace('hunt.py','sound.py')).read().split("for n in(sys.argv[1:]")[0];exec(src)
rng=np.random.default_rng(77)
def bow1(m,sec,att,dec,bright,noise,seed,voices=6,det=.10,glide=0.):
    """one short stroke of several strings"""
    r=np.random.default_rng(seed);t=T(sec);o=np.zeros((len(t),2))
    for v in range(voices):
        fr=f(m+r.normal()*det)*(1+.010*np.exp(-t*55)+glide*t);ph=np.cumsum(fr)/SR+r.random();x=2*(ph%1)-1
        d=int(r.uniform(0,.007)*SR);x=np.concatenate([np.zeros(d),x])[:len(t)];o+=pan(x,r.uniform(-.7,.7))/voices
    n=r.normal(size=len(t));nb=bp(n,min(900,f(m)*3),7000)*np.exp(-t*60)*noise+bp(n,1800,6500)*np.exp(-t*(dec*.8))*noise*.18
    e=np.minimum(1,t/att)*np.exp(-np.maximum(0,t-att)*dec);out=[]
    for c in(0,1):
        y=o[:,c]*e;b=lp(y,bright)+bp(y,280,520)*.5+bp(y,900,1500)*.45+bp(y,2300,3300)*.30;out.append(b+nb*e)
    return np.stack(out,1)
def tail(x,cut=.06):
    k=int(cut*SR);x=x.copy();x[-k:]*=np.linspace(1,0,k)[:,None]**1.5;x[:40]*=np.linspace(0,1,40)[:,None];return x
def norm(x,p): return x/np.abs(x).max()*p
def lo(seed): # celli and basses, dry and hard
    a=bow1(38,.42,.005,14,2200,.7,seed,8,.07)*.8+bow1(26,.42,.008,12,700,.2,seed+3,4,.05)*.32+bow1(50,.42,.004,16,4600,.7,seed+5,6,.08)*1.05
    return tail(norm(np.tanh(rev(a,.7,.20,2600,seed)[:int(.52*SR)]*1.6),.80),.14)
def mi(seed): # violas on the same notes two octaves higher: what a small loudspeaker can show
    a=bow1(62,.30,.003,19,6500,.9,seed,6,.07)+bow1(74,.30,.003,24,8000,.8,seed+3,4,.06)*.35
    return tail(norm(np.tanh(rev(a,.7,.20,5200,seed)[:int(.42*SR)]*1.7),.78),.14)
def hi(): # violins, a half tone apart
    a=bow1(74,.40,.004,12,6500,.5,31,5,.07)+bow1(75,.40,.004,12,6500,.5,37,5,.07)*.95+bow1(62,.40,.005,14,3200,.3,41,3,.06)*.35
    return tail(norm(np.tanh(rev(a,1.1,.30,5200,4)[:int(.75*SR)]*1.3),.70),.25)
def shriek():
    r=np.random.default_rng(8);t=T(.95);o=0
    for k in range(5):
        m=86+k*.9+r.normal()*.2;fr=f(m)*(1-.32*(t/.95)**1.6)*(1+.012*np.sin(2*np.pi*(7+k)*t+k));x=2*((np.cumsum(fr)/SR+r.random())%1)-1;o=o+pan(x,-.8+.4*k)
    o=np.stack([hp(o[:,c],900) for c in(0,1)],1)*(np.minimum(1,t/.02)*np.exp(-t*3.2))[:,None]*(.75+.25*np.sin(2*np.pi*17*t))[:,None]
    o+=np.stack([bp(r.normal(size=len(t)),2500,8000)*np.exp(-t*6)*.8]*2,1);return tail(norm(rev(o,1.6,.38,6000,12)[:int(1.5*SR)],.60),.5)
def drum(): # large and far down
    r=np.random.default_rng(2);t=T(1.0);x=np.sin(2*np.pi*(43*t+62*(1-np.exp(-t*26))/26))*np.exp(-t*5.2)*1.3+np.sin(2*np.pi*(86*t+60*(1-np.exp(-t*40))/40))*np.exp(-t*12)*.5+lp(r.normal(size=len(t)),900)*np.exp(-t*38)*1.3+bp(r.normal(size=len(t)),700,4200)*np.exp(-t*60)*1.0+np.sin(2*np.pi*310*t)*np.exp(-t*34)*.35
    return tail(norm(np.tanh(rev(x,1.3,.26,1800,7)[:int(1.35*SR)]*1.35),.92),.5)
def tom(): # a dry skin struck with the hand
    r=np.random.default_rng(4);t=T(.40);x=np.sin(2*np.pi*(128*t+70*(1-np.exp(-t*45))/45))*np.exp(-t*17)+np.sin(2*np.pi*214*t)*np.exp(-t*30)*.4+bp(r.normal(size=len(t)),900,4600)*np.exp(-t*55)*1.7+np.sin(2*np.pi*520*t)*np.exp(-t*42)*.4
    return tail(norm(np.tanh(rev(x,.8,.20,3000,9)[:int(.55*SR)]*1.3),.75),.2)
def tick(a,b,d):
    t=T(.12);x=(np.sin(2*np.pi*a*t)*np.exp(-t*d)+np.sin(2*np.pi*b*t+.5)*np.exp(-t*d*1.3)*.7+bp(np.random.default_rng(int(a)).normal(size=len(t)),2500,9000)*np.exp(-t*260)*.8)
    return tail(norm(rev(x,.35,.16,7000,15)[:int(.22*SR)],.5),.08)
def brass(): # many low horns pushing the same wrong chord
    r=np.random.default_rng(14);t=T(1.5);o=np.zeros((len(t),2))
    for m,g in((26,.55),(27,.35),(38,.9),(44,.6),(50,.5),(51,.35)):
        for v in range(3): ph=np.cumsum(f(m+r.normal()*.06)*(1+.004*np.sin(2*np.pi*5.1*t+v+m)))/SR+r.random();o+=pan((2*(ph%1)-1)*g,r.uniform(-.7,.7))
    e=np.minimum(1,t/.05)*np.exp(-np.maximum(0,t-.16)*2.6);out=[]
    dk=np.exp(-np.maximum(0,t-.10)*4.5)*np.minimum(1,t/.07)
    for c in(0,1): y=o[:,c];out.append((lp(y,260)*.6+lp(y,1500)*dk*1.0+bp(y,900,3200)*dk*.8)*e)
    x=np.tanh(np.stack(out,1)*.55);return tail(norm(rev(x,2.0,.30,2200,16)[:int(1.95*SR)],.85),.6)
def hit(): # the air is sucked in, then everything at once: the picture is taken
    r=np.random.default_rng(21);o=np.zeros((int(3.0*SR),2));s=T(.34);put(o,bp(r.normal(size=len(s)),500,6500)*(s/.34)**3.2*.5,0)
    put(o,drum()*1.15,.34);put(o,brass()*.8,.34);put(o,hi()*.8,.34);t=T(2.2)
    for k,q in enumerate((61,62.5,68,74.1,75)): put(o,pan(np.sin(2*np.pi*f(q)*t*(1-.004*t)+np.sin(2*np.pi*f(q)*2.76*t)*.7*np.exp(-t*3))*np.exp(-t*2.1)*.12,(-1)**k*.6),.34)
    return tail(norm(np.tanh(rev(o,2.2,.25,4200,22)[:int(3.0*SR)]*1.2),.95),1.2)
def suck(): # a whisper that runs backwards
    r=np.random.default_rng(33);n=int(1.1*SR);t=np.arange(n)/SR;w=0
    for k,(c,b) in enumerate(((1450,500),(2600,900),(3900,1100))): w=w+bp(r.normal(size=n),c-b/2,c+b/2)*np.clip(np.sin(2*np.pi*(4.2+k)*t+k*2),0,1)**.8*(1,.7,.4)[k]
    x=np.stack([w,np.roll(w,300)],1)*((t/1.1)**2.4)[:,None];return tail(norm(rev(x[::-1],1.4,.6,5000,34)[:n][::-1],.40),.03)
def bye(): # the same key, only now it is a major chord: somebody may go home
    o=np.zeros((int(3.6*SR),2))
    for k,(a,m,v) in enumerate(((0,74,.5),(.13,81,.42),(.27,86,.40),(.42,90,.42),(.60,93,.30),(1.05,98,.16))): put(o,pan(glass(m,2.6,v),(-1)**k*.4),a)
    put(o,bow(50,3.2,.40,7),0);put(o,pan(bow(57,3.0,.26,8),-.4),.1);put(o,pan(bow(66,3.0,.22,9),.4),.2);return tail(norm(rev(o,3.0,.5,5200,61)[:int(3.6*SR)],.62),1.4)
def ring(x,sec,xf): return loopify(x,sec,xf)
def pad(sec): # a low tone that beats, something breathing, metal that is stroked far away
    xf=2.;n=int((sec+xf)*SR);t=np.arange(n)/SR;r=np.random.default_rng(41);d=0
    for m,g,b in((26,.50,.21),(26.16,.45,.17),(38.05,.28,.33),(39.03,.20,.27),(44.1,.13,.19)): d=d+g*np.sin(2*np.pi*f(m)*t+1.3*np.sin(2*np.pi*b*t))*(.55+.45*np.sin(2*np.pi*b*t+m))
    d=np.tanh(d*1.3)*.34;o=np.stack([d,np.roll(d,900)],1)
    for k,(at,m,s) in enumerate(((.2,63,4.6),(2.8,62,5.2),(5.4,68.3,4.4),(7.2,61.5,4.2))): put(o,pan(bow(m+12,s,.34,k+300),(-1)**k*.7),at)
    for k,(at,q) in enumerate(((1.3,1171),(4.7,1487),(7.9,1043))):
        c=T(2.6);x=sum(np.sin(2*np.pi*q*h*c+3*np.sin(2*np.pi*(5+h)*c))*g for h,g in((1,1),(1.51,.6),(2.27,.4)))*np.sin(np.pi*c/2.6)**2;put(o,pan(x*.085,(-1)**k*.8),at)
    br_=bp(r.normal(size=n),600,2600)*(np.clip(np.sin(2*np.pi*t/3.2),0,1)**2)*.16;o+=np.stack([br_,np.roll(br_,1500)],1);return norm(ring(rev(o,3.0,.45,3000,42)[:n],sec,xf),.62)
def trem(sec): # violins shaking on a cluster close to the bridge
    xf=.8;n=int((sec+xf)*SR);t=np.arange(n)/SR;r=np.random.default_rng(51);o=np.zeros((n,2))
    for m,g in((69,.8),(70,1.),(75,.8),(76,.55),(81,.35)):
        for v in range(3):
            ph=np.cumsum(f(m+r.normal()*.07)*(1+.003*np.sin(2*np.pi*5.7*t+v*2+m)))/SR+r.random();x=2*(ph%1)-1;e=.50+.50*np.abs(np.sin(np.pi*(12.5+v*.4)*t+r.random()*3))**.7;o+=pan(x*e*g,r.uniform(-.9,.9))
    o=np.stack([hp(o[:,c],700)*.7+bp(o[:,c],2400,5200)*.7 for c in(0,1)],1);nn=bp(r.normal(size=n),3000,9000)*.16;o+=np.stack([nn,np.roll(nn,200)],1);return norm(ring(rev(o,1.4,.35,6500,52)[:n],sec,xf),.55)
items=[('lo1',lo(1),0),('lo2',lo(6),0),('mi1',mi(3),0),('mi2',mi(9),0),('hi',hi(),0),('sk',shriek(),0),('dr',drum(),0),('dd',tom(),0),('t1',tick(2140,3310,95),0),('t2',tick(1610,2520,85),0),('br',brass(),0),('hit',hit(),0),('su',suck(),0),('bye',bye(),0),('pad',pad(9.6),1),('tr',trem(3.2),1)]
o=[np.zeros((int(.05*SR),2))];o[0][-24:]=.9*np.array([1,-1]*12)[:,None];at=.05;tab={}
def gap(s):
    global at
    o.append(np.zeros((int(s*SR),2)));at+=int(s*SR)/SR
gap(.10)
for n,x,l in items:
    L=len(x)/SR
    if l: # the sound goes on for a little before and after, so that the seam never falls on an edge
        k=int(.12*SR);x=np.concatenate([x[-k:],x,x[:k]]);tab[n]=[round(at+.12,5),round(L,5),1]
    else: tab[n]=[round(at,5),round(L,5)]
    o.append(x);at+=len(x)/SR;gap(.10)
x=np.concatenate(o);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','112k','../snd/hunt.mp3'],stdin=subprocess.PIPE);p.communicate(x.astype('<f4').tobytes())
import json
open('../js/huntmap.js','w').write('// where every sound sits in snd/hunt.mp3: start, length in seconds, 1 = goes round (made by tools/hunt.py)\nexport const HM='+json.dumps(tab,separators=(',',':')).replace('"','')+';\n')
print(round(at,1),'s',os.path.getsize('../snd/hunt.mp3')//1024,'KB',tab)
