# instruments and mixing desk for the music
from kit import *
def amp(x,d=4.):# a loud guitar amplifier
    y=np.atleast_2d(x).mean(0);y=y/(np.abs(y).max()+1e-9);y=hp(y,110,2);y=sat(y+.5*bp(y,700,1800),d);y=lp(hp(y,95,2),3900,4);return y+.35*bp(y,1500,3200)
def width(l,r):n=min(len(l),len(r));return np.array([l[:n],r[:n]])
class Song:
    def __init__(s,bpm,t0,total):s.q=60/bpm;s.t0=t0;s.total=total;s.m=Mix(total);s.k=0
    t=lambda s,b:s.t0+b*s.q
    # notes: list of (beat, length in beats, note or chord, velocity)
    def ev(s,L):return[(s.t(b),max(.03,l*s.q),n,v)for b,l,n,v in L if s.t(b)>=-.001 and s.t(b)<s.total]
    def add(s,prog,L,g=1.,pan=0.,send=.25,bank=0,cents=0,hum=.004,fx=None,at=0.):
        s.k+=1;x=part(prog,s.ev(L),s.total,bank,cents,hum,s.k)
        if fx:x=fx(x)
        s.m.put(x,at,g,pan,send);return s
    def gtr(s,L,g=1.,send=.08,d=4.):
        E=s.ev(L);s.k+=1;a=amp(part(30,E,s.total,0,-6,.004,s.k),d);b=amp(part(29,[(t+.007,l,n,v)for t,l,n,v in E],s.total,0,7,.005,s.k+50),d*1.15);s.m.put(width(a,b*1.05),0,g*.5,0,send);s.m.put(width(b,a),.011,g*.16,0,send);return s
    def rec(s,p,b,g=1.,pan=0.,send=.3,rate=1.,d=None,fade=.4,at=0.,off=0.):s.m.put(rec(p,rate,d,at=at,fade=fade),s.t(b)+off,g,pan,send);return s
def melody(L,b=0,tp=0,v=112,ov=.96):
    o=[]
    for n,l in L:
        if n:o.append((b,l*ov,n+tp if not isinstance(n,(list,tuple))else[q+tp for q in n],v))
        b+=l
    return o
C1='VCSL/**/cymbal_crash1_ff3.wav';C2='VCSL/**/cymbal_crash1_ff2.wav';CR='VCSL/**/susCymb1_cresc_1.5s.wav';BD='VCSL/**/BDrumNew_hit_v7_rr1*';BD2='VCSL/**/BDrumNew_hit_v7_rr2*';GO='VCSL/**/gong_fff.wav'
def master(m,rms,rt=1.5,tone=6500,g=.55,drive=1.25,ceil=.95):
    m.room(rt,tone,.018,g,180);x=np.array([hp(c,42)for c in m.b]);x=x+.12*np.array([hp(c,5200)for c in x]);x=x/np.sqrt((x**2).mean())*rms;x=np.tanh(x*drive)/drive;l,r=x[0].astype(np.float32).copy(),x[1].astype(np.float32).copy();import kit;kit._l.limit(l,r,len(l),ceil,200,.0006);return np.array([l,r],float)
