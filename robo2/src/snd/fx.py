# every sound of the game. python3 fx.py [names]  -> out/*.wav
import sys;from kit import *
S={}
def snd(name,lv,k=1,drive=None):
    def w(fn):
        for i in range(k):S[name+('_'+str(i+1)if k>1 else'')]=(fn,i,lv,drive)
        return fn
    return w
V='VCSL/**/'
nrm=lambda x:x/(np.abs(x).max()+1e-9)
def whoosh(d,a,b,c,q=1.7,at=.5,w=.2,hi=.35,src=None):
    n=N(d);f=gl([(0,a),(d*at,b),(d,c)],n);x=pink(n)if src is None else src(n);y=nrm(svf(svf(x,f,q,1),f*1.04,q*.7,1));z=nrm(svf(white(n),np.minimum(f*2.7,15000),1.1,1));return(y+z*hi)*bell(n,at,w)
def thump(a,b,d,drive=2.5,k=.3):n=N(d);return sat(sin(b+(a-b)*np.exp(-T(n)/(d*k*.4)),n)*env([(0,1),(d*.25,.8),(d,.001)],n),drive)
def crack(d,f=2500):n=N(d);return hp(white(n),f)*env([(0,1),(d*.12,.4),(d,.001)],n)*.4
def crunch(a,b,d,q=.8,drive=3):n=N(d);return sat(nrm(svf(white(n),gl([(0,a),(d,b)],n),q,1)),drive)*env([(0,1),(d*.15,.55),(d,.001)],n)
def fire(a,m,b,d,drive=2.2):n=N(d);x=nrm(brown(n))+nrm(white(n))*.35;y=nrm(svf(x,gl([(0,a),(d*.1,m),(d,b)],n),.6,0));return sat(y,drive)*env([(0,1),(d*.05,.95),(d*.3,.36),(d,.001)],n)
def crackle(d,rate,a,b,fall=1.):
    n=N(d);y=np.zeros(n)
    for _ in range(rng.poisson(rate*d)):
        t=d*rng.random()**fall;k=N(rng.uniform(.004,.03));i=N(t)
        if i+k<n:y[i:i+k]+=bp(white(k+40),a,b)[40:]*np.exp(-np.arange(k)/k*5)*rng.uniform(.2,1)*(1-t/d)
    return y/(np.abs(y).max()+1e-9)
metal=lambda k,r,d,h=300:hp(rec(V+k,r,d,fade=d*.6,mono=True),h)
# ---------- air
@snd('swing',-24,3)
def _(i):
    m=Mix(.32);r=[1,1.18,.88,1.08][i];m.put(whoosh(.24+i*.012,330*r,1500*r,420*r,1.7,.48),0,1);m.put(lp(pink(N(.24)),380)*bell(N(.24))*.25);return m.room(.3,5000,g=.12).b
@snd('swingB',-20,2)
def _(i):
    m=Mix(.62);r=[1,.86,1.14][i];m.put(whoosh(.40,150*r,820*r,190*r,1.9,.5,.2,.28),0,1,0,.5);m.put(whoosh(.34,420*r,1900*r,520*r,2.4,.55,.16,.2),.03,.42,0,.4);n=N(.42);m.put(nrm(lp(brown(n),170))*bell(n,.5,.24),0,.55);return m.room(.5,4200,g=.3).b
@snd('blade',-21,3)
def _(i):
    m=Mix(.6);r=[1,1.13,.92,1.06][i];m.put(whoosh(.23,700*r,3900*r,1100*r,2.6,.46,.17,.4),0,1,0,.4);x=metal('susCymb1_scrape_1.wav',1.25*r,.26,2800);n=len(x);m.put(x*bell(n,.4,.24),.0,.55,.1,.6);n=N(.42);m.put(modal(n,[2870*r,4210*r,6050*r,8300*r],[.5,.42,.3,.2],[.30,.26,.2,.14],.01)*np.minimum(1,T(n)/.02),.07,.16,0,.9);return m.room(.6,9000,g=.45,low=700).b
@snd('bladeB',-17,2)
def _(i):
    m=Mix(.95);r=[1,.9,1.1][i];m.put(whoosh(.36,300*r,2300*r,460*r,2.2,.46,.18,.4),0,1,0,.5);m.put(whoosh(.34,120,560*r,160,1.6,.5,.2,.1),0,.7);x=metal('susCymb1_scrape_1.wav',.92*r,.4,1700);m.put(x*bell(len(x),.42,.22),.02,.7,-.1,.7);n=N(.7);m.put(modal(n,[1540*r,2390*r,3710*r,5230*r,7100*r],[.5,.45,.35,.25,.15],[.6,.5,.4,.3,.2],.01)*np.minimum(1,T(n)/.03),.12,.20,.1,.9);n=N(.4);m.put(sat(saw(92*r,n)*.5+saw(138.6*r,n)*.4,2)*bell(n,.5,.2)*.0+svf(saw(gl([(0,85),(.2,170),(.4,95)],n),n),1500,.9,0)*bell(n,.48,.2),0,.20,0,.3);return m.room(.9,8000,g=.5,low=400).b
@snd('lance',-20,2)
def _(i):
    m=Mix(.5);r=[1,1.1,.92][i];m.put(whoosh(.2,500*r,2700*r,900*r,2.2,.36,.17,.4),0,1,0,.4);n=N(.30);f=gl([(0,130*r),(.09,460*r),(.3,210*r)],n);z=sat(svf(saw(f,n)+.6*saw(f*1.503,n),f*6,1.6,0),2.2)*(.62+.38*sin(f*.5,n))*env([(0,.25),(.06,1),(.14,.6),(.3,.001)],n);m.put(hp(z,240),0,.42,0,.3);return m.room(.4,6500,g=.3).b
@snd('servo',-25,2)
def _(i):
    m=Mix(.62);r=[1,1.16,.9][i];n=N(.42);f=gl([(0,150*r),(.1,330*r),(.3,360*r),(.42,190*r)],n)*(1+.012*sin(31,n));z=svf(saw(f,n)+saw(f*1.497,n)*.6+saw(f*2.01,n)*.3,1500,1.2,0)*env([(0,.1),(.05,1),(.33,.8),(.42,.001)],n);m.put(hp(z,200),0,.36,0,.3);m.put(hp(pink(n),2200)*env([(0,.05),(.05,.8),(.3,.6),(.42,.001)],n),0,.08);m.put(metal('BrakeDrum1_Hammer_v2*',.62*r,.2,180),.36,.5,0,.4);m.put(thump(120,60,.12),.36,.5);return m.room(.4,4500,g=.35).b
@snd('dash',-17,2)
def _(i):
    m=Mix(.85);r=[1,1.12][i];n=N(.6);f=gl([(0,700*r),(.08,3400*r),(.6,600*r)],n);x=svf(white(n),f,.7,1)*(.7+.3*nrm(lp(white(n),45)));m.put(nrm(x)*env([(0,.05),(.035,1),(.18,.5),(.6,.001)],n),0,1,0,.5);m.put(sat(nrm(svf(brown(n),gl([(0,900),(.6,220)],n),.8,0)),2.4)*env([(0,.1),(.03,1),(.2,.5),(.55,.001)],n),0,.9,0,.3);m.put(crack(.05,1500),0,.7);m.put(thump(150,55,.16),0,.6);return m.room(.7,6000,g=.4).b
@snd('spin',-14)# one long whirl: wind that turns round the robot
def _(i):
    d=1.35;n=N(d);t=T(n);rot=line([(0,4.2),(.4,7.2),(1,7.8),(d,4)],n);ph=2*np.pi*np.cumsum(rot)/SR;m=Mix(1.8);E=env([(0,.03),(.12,.7),(.3,1),(.95,1),(d,.004)],n);up=gl([(0,.62),(.35,1),(.95,1.12),(d,.6)],n)
    for k,(b,q,g,w)in enumerate([(430,2.2,1,.42),(980,3.2,.75,.5),(2300,2.4,.34,.45)]):
        a=ph+k*.5;f=b*up*(1+w*np.sin(a));y=nrm(svf(svf(pink(n),f,q,1),f,q*.8,1))*(.50+.50*np.sin(a))**1.2*E;p=.8*np.cos(a);m.put(np.array([y*np.cos((p+1)*np.pi/4),y*np.sin((p+1)*np.pi/4)])*1.3,0,g,0,.35)
    for b,g in((610,.30),(905,.2)):
        f=b*up*(1+.10*np.sin(ph));y=nrm(svf(svf(white(n),f,26,1),f,18,1))*(.45+.55*np.sin(ph+.7))**2*E;m.put(y,0,g,0,.6)
    m.put(nrm(lp(brown(n),150))*(.6+.4*np.sin(ph))*E,0,.7)
    for c in np.arange(.10,1.12,.128):m.put(whoosh(.15,900,3300,1200,2.6,.5,.2,.4),c,.30*min(1,c*3+.3),.7*(-1)**int(c*8),.4)
    return m.room(1.1,6500,g=.5).b
@snd('whirl',-17,2)
def _(i):
    d=.62;n=N(d);r=[1,1.12,.9][i];rot=line([(0,4),(.2,8.5),(d,5)],n);ph=2*np.pi*np.cumsum(rot)/SR-1;m=Mix(1.05);E=bell(n,.42,.25)
    for k,(b,q,g)in enumerate([(520,2.2,1),(1350,3,.75),(3100,2,.3)]):
        a=ph+k*.4;f=b*r*gl([(0,.7),(.25,1.15),(d,.6)],n)*(1+.45*np.sin(a));y=nrm(svf(svf(pink(n),f,q,1),f,q*.8,1))*(.55+.45*np.sin(a))*E;p=.75*np.cos(a);m.put(np.array([y*np.cos((p+1)*np.pi/4),y*np.sin((p+1)*np.pi/4)])*1.3,0,g,0,.4)
    f=760*r*gl([(0,.6),(.3,1.2),(d,.7)],n);m.put(nrm(svf(svf(white(n),f,22,1),f,14,1))*E*(.6+.4*np.sin(ph)),0,.3,0,.6);m.put(nrm(lp(brown(n),160))*E,0,.5);return m.room(.9,6500,g=.45).b
# ---------- blows
@snd('hit',-16,4,1.7)
def _(i):
    m=Mix(.5);r=[1,1.12,.9,1.05,.95][i];m.put(thump(205*r,62,.17,3),0,.95);m.put(crunch(3600*r,520,.11,.8,3.2),0,.72);m.put(crack(.03,2500),0,.6);k=['BrakeDrum1_Hammer_v3*','BrakeDrum2_Hammer1_v2*','BrakeDrum2_Hammer3_v3*','Anvil_Hit3*','BrakeDrum1_Hammer_v2*'][i];m.put(metal(k,[.95,1.1,.85,.8,1.2][i],.24,420),0,.50,0,.5);return m.room(.4,6500,g=.35).b
@snd('cut',-16.5,3,1.6)
def _(i):
    m=Mix(.62);r=[1,1.1,.92,1.18][i];n=N(.16);m.put(nrm(svf(white(n),gl([(0,7800*r),(.16,2300*r)],n),1.5,1))*env([(0,1),(.02,.55),(.16,.001)],n),0,.85,0,.4);m.put(thump(230,75,.11,3),0,.7);m.put(metal(['Anvil_Hit1*','Anvil_Hit2*','Anvil_Hit3*','BrakeDrum2_Hammer3_v3*'][i],[1.5,1.62,1.4,1.7][i],.34,900),0,.42,0,.7);m.put(crackle(.32,150,3000,11000,1.6),.02,.30,0,.4);m.put(crunch(2600,700,.07),0,.4);return m.room(.6,9000,g=.4,low=500).b
@snd('hitB',-12,3,2.3)
def _(i):
    m=Mix(1.1);r=[1,.88,1.1,.95][i];m.put(thump(165*r,44,.34,3.6),0,1.1);m.put(crunch(2900*r,260,.24,.7,3.6),0,.85,0,.4);m.put(crack(.05,1800),0,.75);m.put(metal(['BrakeDrum1_Hammer_v3*','BrakeDrum2_Hammer3_v3*','Anvil_Hit2*','BrakeDrum2_Hammer1_v2*'][i],[.60,.55,.5,.66][i],.6,240),0,.62,-.1,.6);m.put(metal('Anvil_Hit1*',.7*r,.4,500),.006,.24,.15,.6);m.put(rec(V+'BDrumNew_hit_v7_rr%d*'%(i%2+1),1.2,.5,fade=.3),0,.7,0,.3);m.put(crackle(.4,60,900,5000,1.5),.03,.25);return m.room(.9,5500,g=.42).b
@snd('tick',-26,3)
def _(i):
    m=Mix(.16);r=[1,1.2,.86,1.1][i];m.put(crunch(4200*r,1500,.04,1,2),0,.7);m.put(metal(['BrakeDrum2_Hammer3_v2*','Anvil_Hit3*','BrakeDrum1_Hammer_v2*','BrakeDrum2_Hammer1_v2*'][i],1.7*r,.07,1100),0,.45);m.put(thump(260,120,.05),0,.5);return m.b
@snd('hurt',-15,2,1.5)
def _(i):
    m=Mix(.75);r=[1,.9][i];m.put(thump(180*r,52,.24,3.4),0,1);m.put(crunch(2300*r,300,.2,.8,4),0,.9,0,.4);m.put(metal('BrakeDrum1_Hammer_v3*',.74*r,.4,300),0,.55,0,.5);n=N(.3);z=nrm(bp(sat(saw(98*r,n)*.6+white(n)*.5,4)*(rng.random(n//220+1)>.42).repeat(220)[:n],600,5200));m.put(z*env([(0,.8),(.1,.5),(.3,.001)],n),.03,.32,0,.3);return m.room(.6,5000,g=.35).b
@snd('clang',-11.5,2,1.9)
def _(i):
    m=Mix(1.7);r=[1,.9][i];m.put(thump(140*r,40,.4,3.2),0,1);m.put(metal('BrakeDrum1_Hammer_v3*',.5*r,1.1,150),0,.75,-.15,.7);m.put(metal('Anvil_Hit1*',.62*r,1.2,350),.004,.55,.2,.8);m.put(metal('BrakeDrum2_Hammer3_v3*',.42*r,1.1,150),.012,.5,.1,.7);m.put(crunch(3400,300,.14,.8,3),0,.8,0,.4);n=N(.22);m.put(hp(pink(n),3000)*env([(0,.02),(.04,.6),(.22,.001)],n),.11,.12,0,.5);m.put(rec(V+'BDrumNew_hit_v7_rr1*',1,.6,fade=.35),0,.6);return m.room(1.5,6000,g=.5).b
@snd('clank',-15,3,1.5)
def _(i):
    m=Mix(.85);r=[1,1.14,.9][i];m.put(thump(170*r,60,.2,3),0,.8);m.put(metal(['BrakeDrum2_Hammer1_v2*','BrakeDrum1_Hammer_v2*','BrakeDrum2_Hammer3_v2*'][i],.72*r,.6,260),0,.8,0,.7);m.put(metal('Anvil_Hit3*',.8*r,.4,700),.07,.3,0,.7);m.put(crunch(3000,600,.07),0,.5);return m.room(.9,6000,g=.45).b
@snd('stomp',-17,3,1.8)
def _(i):
    m=Mix(.6);r=[1,.9,1.08][i];m.put(thump(115*r,38,.3,3.4),0,1);m.put(crunch(900*r,160,.16,.7,3),0,.7);m.put(metal('BrakeDrum1_Hammer_v2*',.5*r,.22,200),.0,.28,0,.5);m.put(crackle(.22,90,500,3200,1.4),.02,.25);return m.room(.6,3500,g=.35).b
# ---------- fire and thunder
def blast(m,s,r=1.,g=1.):
    m.put(crack(.09*s**.3,1200),0,1.1*g,0,.3);m.put(fire(5600*r,1900*r,210*r,.95*s,2.6),0,1.15*g,0,.55);m.put(fire(2600*r,900*r,130,1.25*s,3.2),.015,.75*g,.15,.3);m.put(thump(120*r,31,.62*s**.7,3),0,.95*g);m.put(rec(V+'BDrumNew_hit_v7_rr2*',1.05*r,.7*s,fade=.4),0,.55*g);m.put(crackle(1.1*s,75,500,4200,1.3),.08*s,.34*g,-.2,.5);m.put(crackle(1.0*s,45,1500,9000,1.2),.12*s,.17*g,.35,.5)
@snd('boomS',-13,3,2.0)
def _(i):m=Mix(1.0);blast(m,.44,[1.12,1.28,.98,1.2][i]);return m.room(.8,4800,g=.32).b
@snd('boom',-10,3,2.8)
def _(i):m=Mix(2.2);blast(m,1,[1,.88,1.12,.95][i]);return m.room(1.7,4200,g=.42).b
@snd('ko',-8,1,2.6)
def _(i):
    m=Mix(4.2);blast(m,1.1,1.1,.75);q=Mix(4);blast(q,2.0,.82,1.25);m.put(q.b,.13,1,0,.3);m.put(rec(V+'gong_fff.wav',.62,3.2,fade=2.2),.10,.42,0,.3);m.put(thump(82,23,1.5,2.4),.13,.9);m.put(rec(V+'cymbal_crash1_ff3.wav',.8,2.6,fade=2),.13,.26,0,.3);return m.room(3.0,4200,g=.5).b
@snd('quake',-12.5,2,2.2)
def _(i):
    d=1.35;n=N(d);m=Mix(2);r=[1,.9][i];E=env([(0,1),(.1,.8),(.5,.5),(d,.002)],n);m.put(sat(nrm(svf(brown(n),gl([(0,700*r),(d,170)],n),.9,0))*(.6+.4*nrm(lp(white(n),17))),3)*E,0,1,0,.3);m.put(thump(105*r,30,.6,3),0,1);m.put(crunch(2200*r,240,.24,.7,3.5),0,.9,0,.4);m.put(crackle(1.2,150,250,2600,1.1),.03,.62,-.25,.4);m.put(crackle(1.1,90,600,5200,1.),.1,.34,.3,.4);return m.room(1.2,3800,g=.35).b
@snd('dig',-15,3)# steel teeth through earth and gravel
def _(i):
    d=.62;n=N(d);m=Mix(1.05);r=[1,1.12,.9][i];g=np.clip(nrm(lp(np.abs(white(n))**3,55)),0,1)
    m.put(nrm(svf(pink(n),gl([(0,900*r),(.2,2200*r),(d,700)],n),.9,1))*(.35+.65*g)*env([(0,.2),(.05,1),(.3,.6),(d,.002)],n),0,.95,0,.4);m.put(crackle(.6,260,500,3600,1.),.02,.75,0,.4);m.put(thump(135*r,44,.3,3),0,.85);x=metal('susCymb1_scrape_1.wav',.5*r,.3,500);m.put(x*bell(len(x),.35,.24),0,.55,0,.5);m.put(metal('BrakeDrum1_Hammer_v3*',.55*r,.35,200),.01,.42,0,.5);return m.room(.7,5200,g=.32).b
@snd('zap',-14,3,1.8)
def _(i):
    d=.62;n=N(d);m=Mix(1.15);r=[1,1.15,.88,1.05][i];k=N(.0035);g=np.repeat(rng.random(n//k+1)**2.2,k)[:n];g=lp(g,900);m.put(crack(.05,1500),0,1.3,0,.5);m.put(nrm(svf(white(n),gl([(0,9000),(.12,3600*r),(d,1300)],n),.8,1))*(.12+.88*g)*env([(0,1),(.05,.75),(.2,.3),(d,.001)],n),0,1,0,.6);b=sat(saw(118*r,n)+.5*saw(236*r,n),5)*g;m.put(bp(b,350,4200)*env([(0,.9),(.2,.35),(.45,.001)],n),0,.30,0,.4);m.put(fire(3000,900,160,.7,2.8),.004,.8,0,.5);m.put(thump(150,40,.3,3),0,.7);return m.room(1.1,7000,g=.42,low=250).b
@snd('flame',-23,3)
def _(i):
    d=.42;n=N(d);r=[1,1.14,.9,1.05][i];x=nrm(svf(brown(n),gl([(0,700*r),(.12,1500*r),(d,500)],n),.7,0))*(.55+.45*nrm(lp(white(n),26)));m=Mix(.5);m.put(sat(x,2.2)*bell(n,.4,.27),0,1);m.put(nrm(svf(white(n),3400*r,.7,1))*(.4+.6*np.abs(nrm(lp(white(n),40))))*bell(n,.4,.25),0,.22);m.put(crackle(d,40,1200,6000,1),0,.16);return m.b
@snd('launch',-22,3)
def _(i):
    d=.55;n=N(d);r=[1,1.15,.9][i];m=Mix(.75);m.put(thump(210*r,80,.1,3),0,.8);m.put(crunch(2400,700,.05),0,.7);m.put(nrm(svf(white(n),gl([(0,900*r),(.12,3200*r),(d,1500*r)],n),1,1))*env([(0,.4),(.05,1),(.2,.45),(d,.001)],n),0,.8,0,.4);m.put(sat(nrm(lp(brown(n),420)),2)*env([(0,.5),(.06,1),(d,.001)],n),0,.5);return m.room(.5,6000,g=.3).b
@snd('shot',-21,3)# enemy shell: a muffled "thoom"
def _(i):
    m=Mix(.55);r=[1,1.12,.9][i];n=N(.3);m.put(thump(330*r,85,.16,3),0,1);m.put(crunch(1700*r,380,.12,1,3),0,.75,0,.4);f=gl([(0,1450*r),(.22,330*r)],n);m.put(svf(fold(sin(f,n)+.5*sin(f*1.41,n),2.2),1900,1.2,0)*env([(0,.7),(.04,.5),(.26,.001)],n),0,.32,0,.5);return m.room(.5,4500,g=.35).b
@snd('gun',-26,3)
def _(i):m=Mix(.2);r=[1,1.12,.9][i];m.put(crunch(3000*r,900,.05,1,3),0,.9);m.put(crack(.02,2500),0,.7);m.put(thump(240*r,95,.07,3),0,.8);m.put(metal('BrakeDrum2_Hammer3_v2*',1.7*r,.06,1000),.0,.25);return m.room(.2,6000,g=.2).b
@snd('laser',-16,2)
def _(i):
    d=.75;n=N(d);r=[1,.88][i];m=Mix(1.2);f=gl([(0,780*r),(.07,210*r),(d,120*r)],n);y=sat(saw(f,n)+saw(f*1.007,n)+.7*saw(f*.5,n)+.4*sin(f*5.02,n),2.6);y=svf(y,gl([(0,6500),(.2,2600),(d,700)],n),1.3,0)*(.72+.28*np.sign(sin(47,n)));m.put(y*env([(0,.6),(.015,1),(.3,.6),(d,.001)],n),0,.62,0,.5);m.put(nrm(svf(white(n),gl([(0,8000),(d,1500)],n),1.4,1))*env([(0,1),(.06,.5),(d,.001)],n),0,.5,0,.6);m.put(thump(170,50,.25,3),0,.8);m.put(crack(.04),0,.8);return m.room(1,6500,g=.4).b
@snd('laser2',-24,2)
def _(i):d=.2;n=N(d);r=[1,1.12][i];m=Mix(.4);f=gl([(0,1500*r),(d,300*r)],n);m.put(svf(sat(saw(f,n)+saw(f*1.01,n),2),gl([(0,6000),(d,900)],n),1.2,0)*env([(0,1),(.05,.5),(d,.001)],n),0,.5,0,.5);m.put(crunch(6000,1500,.08,1.2,2),0,.6);return m.room(.4,7000,g=.4).b
@snd('beam',-13)
def _(i):
    d=1.05;n=N(d);m=Mix(1.7);E=env([(0,.02),(.14,.5),(.17,1),(.85,.9),(d,.004)],n);f=gl([(0,55),(.15,110),(d,104)],n);y=sum(saw(f*k*(1+q),n)*g for k,q,g in((1,.0,1),(1,.007,.9),(2.003,-.004,.8),(3,.003,.55),(4.01,0,.4)));y=svf(sat(y,2.2),gl([(0,500),(.17,3800),(d,2600)],n),1.1,0)*(.75+.25*sin(33,n));m.put(np.array([y,vdelay(y,170+90*sin(1.7,n))])*E,0,.55,0,.4);m.put(nrm(svf(white(n),gl([(0,1200),(.17,4300),(d,3200)],n),1,1))*(.6+.4*nrm(lp(white(n),60)))*E,0,.5,0,.5);m.put(crackle(.85,120,2500,9500,1),.16,.3,0,.4);m.put(thump(140,40,.4,3),.15,.9);m.put(crack(.06),.15,.9);m.put(nrm(lp(brown(n),220))*E,0,.5);return m.room(1.2,6500,g=.4).b
@snd('drill',-13)
def _(i):
    d=1.0;n=N(d);m=Mix(1.5);f=gl([(0,48),(.18,168),(.8,190),(d,90)],n);E=env([(0,.1),(.12,.9),(.8,1),(d,.004)],n);am=.55+.45*sin(f*.5,n);y=sat(svf(saw(f,n)+.7*saw(f*2.01,n)+.5*saw(f*3.02,n),2400,1,0),3);m.put(y*am*E,0,.5,0,.3);z=0
    for k,(q,g)in enumerate(((1180,1),(1870,.9),(2960,.8),(4400,.6))):z=z+nrm(svf(white(n),q*gl([(0,.7),(.2,1),(d,1.05)],n),14,1))*g
    m.put(z*(.35+.65*np.abs(sin(f*.75,n)))*E,0,.42,0,.5);m.put(crackle(.85,190,1800,9000,1),.1,.42,0,.4);x=rec(V+'Ratchet1_Fast*',1.5,.8,mono=True);m.put(hp(x,600)*bell(len(x),.5,.4),.08,.35);m.put(nrm(lp(brown(n),200))*E,0,.5);return m.room(.8,6500,g=.35).b
@snd('ice',-17,2,1.2)
def _(i):
    m=Mix(1.3);r=[1,1.12,.9][i]
    for k in range(9):m.put(modal(N(.5),np.array([2650,4120,6530,8900])*r*rng.uniform(.72,1.35),[.5,.4,.3,.2],[.35,.25,.18,.12],.02),.015*k**1.15,.18*(1-k*.07),rng.uniform(-.7,.7),.8)
    n=N(.6);m.put(nrm(svf(white(n),gl([(0,9000),(.1,5200),(.6,2300)],n),1.3,1))*env([(0,.3),(.03,1),(.6,.001)],n),0,.5,0,.6);m.put(crackle(.5,170,2500,12000,1.4),.01,.55,0,.5);m.put(crunch(4200,900,.09),0,.6);m.put(thump(190,70,.15),0,.45);return m.room(1.2,10000,g=.5,low=600).b
@snd('water',-14,1,1.7)
def _(i):
    d=1.2;n=N(d);m=Mix(1.7);m.put(thump(150,45,.35,3),0,.8);m.put(nrm(svf(white(n),gl([(0,900),(.12,4200),(d,900)],n),.7,1))*env([(0,.4),(.06,1),(.4,.4),(d,.002)],n)*(.7+.3*nrm(lp(white(n),30))),0,.9,0,.5);m.put(sat(nrm(lp(brown(n),500)),2)*env([(0,1),(.4,.35),(d,.002)],n),0,.7)
    for _ in range(46):
        t=.12+rng.random()**1.3*.9;k=N(rng.uniform(.03,.09));f0=rng.uniform(420,1900);m.put(sin(gl([(0,f0),(k/SR,f0*rng.uniform(1.2,1.9))],k),k)*np.hanning(k),t,.055*(1.1-t),rng.uniform(-.8,.8),.4)
    return m.room(1,6000,g=.35).b
@snd('sonic',-18,2)
def _(i):
    d=.6;n=N(d);r=[1,.88][i];m=Mix(1);f=gl([(0,1250*r),(.1,760*r),(d,520*r)],n)*(1+.10*sin(21,n));y=svf(fold(sin(f,n)+.55*sin(f*1.497,n)+.3*sin(f*2.76,n),1.8),2600,1.1,0)*(.55+.45*sin(21,n))*env([(0,.2),(.03,1),(.3,.5),(d,.001)],n);m.put(y,0,.6,0,.7);m.put(nrm(svf(pink(n),f*1.6,3,1))*env([(0,.2),(.03,1),(d,.001)],n),0,.5,0,.5);m.put(thump(150,60,.2),0,.5);return m.room(1,5000,g=.5).b
# ---------- machines
def siren(d,rate,a,b,E):
    n=N(d);t=T(n);w=lp(np.where((t*rate%1)<.5,a,b).astype(float),45);w[:300]=a;y=sat(saw(w,n)*.6+sin(w,n)*.8,1.8);y=bp(y,650,3600)+.25*bp(y,1300,1900);return nrm(y)*env(E,n)
@snd('siren',-18)
def _(i):
    m=Mix(1.9);y=siren(1.25,2.9,960,770,[(0,.05),(.05,1),(1,.85),(1.25,.01)]);n=len(y);d=700-560*bell(n,.5,.3)*1.;m.put(vdelay(y,d),0,.8,-.1,.9);return m.room(1.4,4800,g=.6,low=350).b
@snd('siren1',-24,2)
def _(i):
    n=N(.34);m=Mix(.75);f=gl([(0,620),(.16,1180),(.34,760)],n)*(1,.94)[i];y=bp(sat(saw(f,n)*.5+sin(f,n),1.6),600,3400);m.put(y*bell(n,.45,.28),0,.6,0,.9);n=N(.3);m.put(nrm(svf(pink(n),1400,1.4,1))*bell(n,.3,.25),0,.35);return m.room(.7,4500,g=.5,low=350).b
@snd('skid',-15,2)
def _(i):
    m=Mix(1.05);r=[1,1.1][i];x=rec('Starter-Kit-Racing/audio/skid.ogg',1.0*r,.62,at=.25+i*.4,fade=.25);n=x.shape[1];m.put(x*np.minimum(1,np.arange(n)/N(.02))*env([(0,.6),(.05,1),(.3,.7),(.62,.001)],n),0,.8,0,.4);y=rec('Starter-Kit-Racing/audio/engine-motorcycle.ogg',1,1.2,mono=True);n=N(.6);f=gl([(0,1.0),(.14,2.3*r),(.6,1.7)],n);u=np.cumsum(f)%(len(y)-2);k=u.astype(int);y=y[k]*(1-(u-k))+y[k+1]*(u-k);m.put(sat(nrm(y),2)*env([(0,.4),(.06,1),(.35,.6),(.6,.001)],n),0,.75,0,.3);m.put(whoosh(.5,300,1900*r,500,1.4,.32,.2),0,.6,0,.4);m.put(thump(130,55,.12),0,.4);return m.room(.6,6000,g=.3).b
@snd('track',-16,2)
def _(i):
    m=Mix(1.0);r=[1,.9][i];y=rec('Starter-Kit-Racing/audio/engine.ogg',1,1.4,mono=True);n=N(.62);f=gl([(0,.7),(.16,1.25*r),(.62,.85)],n);u=np.cumsum(f)%(len(y)-2);k=u.astype(int);y=y[k]*(1-(u-k))+y[k+1]*(u-k);m.put(sat(nrm(y),2.6)*env([(0,.5),(.06,1),(.4,.6),(.62,.001)],n),0,.9,0,.3)
    for k in range(9):m.put(metal(['BrakeDrum2_Hammer1_v2*','BrakeDrum1_Hammer_v2*'][k%2],(1.0+.2*(k%3))*r,.07,350),.02+k*.058,.34*(1-k*.06),.2*(-1)**k,.4)
    m.put(nrm(lp(brown(n),260))*env([(0,.3),(.08,1),(.62,.001)],n),0,.7);m.put(thump(110,45,.2,3),0,.6);return m.room(.5,4000,g=.3).b
@snd('engine',-13)
def _(i):
    d=2.0;m=Mix(2.7);n=N(d);f=gl([(0,.75),(.35,2.1),(.55,1.3),(1.2,3.1),(d,3.4)],n);E=env([(0,.2),(.1,.9),(.5,.6),(1.2,1),(1.7,.9),(d,.004)],n)
    for k,(p,g)in enumerate((('engine.ogg',1.),('engine-motorcycle.ogg',.8))):
        y=rec('Starter-Kit-Racing/audio/'+p,1,1.4,mono=True);u=np.cumsum(f*(.8,1)[k])%(len(y)-2);j=u.astype(int);y=y[j]*(1-(u-j))+y[j+1]*(u-j);m.put(sat(nrm(y),2.4)*E,0,.8*g,(-.2,.2)[k],.3)
    m.put(nrm(svf(pink(n),gl([(0,400),(d,2600)],n),1,1))*E,0,.4,0,.4);return m.room(1,5000,g=.3).b
@snd('merge',-13)# energy gathers, locks turn
def _(i):
    d=1.25;n=N(d);m=Mix(2);E=env([(0,.02),(.9,.8),(1.2,1),(d,.01)],n);f=gl([(0,65),(1.2,520),(d,540)],n);y=svf(sat(saw(f,n)+saw(f*1.008,n)+saw(f*1.5,n)*.6,2),gl([(0,300),(1.2,6500),(d,7000)],n),1.4,0);m.put(np.array([y,vdelay(y,190+100*sin(2.3,n))])*E,0,.42,0,.5);m.put(nrm(svf(white(n),gl([(0,300),(1.2,7500),(d,8000)],n),1.6,1))*E,0,.6,0,.5)
    for k,a in enumerate((.04,.38,.68)):m.put(metal('BrakeDrum1_Hammer_v3*',.6+.1*k,.35,200),a,.5,(-.3,.3,0)[k],.6);m.put(thump(150,55,.2),a,.6);x=metal('Ratchet2_Crank*',.9+.2*k,.22,500);m.put(x,a+.05,.3,(.3,-.3,0)[k],.5)
    m.put(crackle(1,70,2500,9000,.7),.2,.25);return m.room(1.2,6500,g=.4).b
@snd('gate',-20)
def _(i):n=N(.6);m=Mix(1.1);m.put(whoosh(.6,250,1500,3200,2,.6,.24,.4),0,.8,0,.6);f=gl([(0,170),(.6,520)],n);m.put(svf(fold(sin(f,n)+.4*sin(f*2.02,n),1.7),1800,1,0)*bell(n,.55,.26),0,.4,0,.7);return m.room(1,6000,g=.5).b
@snd('warn',-22,2)# alarm of the enemy, low and mechanical
def _(i):
    m=Mix(.42)
    for a in(0,.105):n=N(.085);f=(620,560)[i];m.put(svf(sat(saw(f,n)+.7*saw(f*1.5,n),1.5),2100,1.3,0)*env([(0,.4),(.008,1),(.06,.6),(.085,.001)],n),a,.5,0,.6)
    return m.room(.35,3500,g=.45,low=300).b
@snd('saw',-24,3)
def _(i):n=N(.17);r=[1,1.15,.88][i];m=Mix(.26);z=sum(nrm(svf(white(n),q*r,18,1))*g for q,g in((2100,1),(3350,.9),(5200,.6)));m.put(z*(.4+.6*np.abs(sin(95*r,n)))*env([(0,.5),(.02,1),(.17,.001)],n),0,.6);m.put(crackle(.15,220,3500,11000,1.2),0,.35);m.put(thump(220,110,.05),0,.4);return m.room(.2,8000,g=.2).b
@snd('roar',-12,1,1.8)# a machine beast: diesel growl through a big throat
def _(i):
    d=1.35;n=N(d);m=Mix(2.4);f=gl([(0,58),(.18,104),(.7,92),(d,46)],n)*(1+.05*nrm(lp(white(n),14)));E=env([(0,.05),(.10,.9),(.55,1),(1.0,.55),(d,.004)],n);src=sat(saw(f,n)+.8*saw(f*.5,n)+.5*saw(f*1.505,n)+nrm(pink(n))*.7,2.6)*(.55+.45*np.abs(nrm(lp(white(n),36))));o=0
    for (a,b,c),q,g in(((330,760,300),6,1),((800,1240,700),8,.8),((2100,2700,1900),9,.42)):o=o+nrm(svf(src,gl([(0,a),(.3,b),(d,c)],n),q,1))*g
    m.put(sat(o,2.2)*E,0,1,0,.5);m.put(nrm(lp(src,260))*E,0,.7);y=rec('Starter-Kit-Racing/audio/engine.ogg',.8,1.3,mono=True);k=len(y);m.put(y*E[:k],0,.45,0,.3);m.put(nrm(svf(white(n),gl([(0,900),(.3,2600),(d,900)],n),1,1))*E,0,.22,0,.4);return m.room(1.8,4200,g=.5).b
# ---------- small bells and buttons
def bellt(f,d,a=1,mod=2.4,br=1.):n=N(d);t=T(n);return(np.sin(2*np.pi*f*t+br*np.sin(2*np.pi*f*mod*t)*np.exp(-t*16))*np.exp(-t*5.2/d)+.35*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*9/d))*np.minimum(1,t/.002)*a
@snd('gem',-27)
def _(i):m=Mix(.4);m.put(bellt(1318.5,.22,1,2.76,.7),0,.6,0,.5);m.put(bellt(2637,.12,.4,1.5,.5),.012,.4,0,.5);return m.room(.5,9000,g=.4,low=700).b
@snd('gear',-24,2)
def _(i):m=Mix(.5);f=(1.,1.12)[i];m.put(metal('Anvil_Hit3*',2.6*f,.12,1800),0,.5,0,.5);m.put(bellt(1975*f,.2,1,3.3,1.2),0,.4,0,.5);m.put(bellt(2637*f,.26,1,3.3,1.),.055,.45,0,.5);return m.room(.5,10000,g=.4,low=800).b
def harp(ns,st,vel=95,prog=46,d=.9):
    m=Mix(st*len(ns)+d+.8)
    for k,q in enumerate(ns):m.put(gm(prog,q,d*.5,vel,.6),k*st,1,-.5+k/max(1,len(ns)-1),.5)
    return m
@snd('pick',-19)
def _(i):m=harp([76,81,88],.05,110,9,.5);m.put(whoosh(.2,900,3500,1500,2,.4),0,.12);return m.room(.8,9000,g=.4,low=500).b
@snd('heal',-18)
def _(i):m=harp([60,64,67,72,76,79,84,88],.045,105,46,1.0);m.put(gm(52,[72,76,79],.55,85,.7),.05,.45,0,.5);m.put(gm(9,[96],.3,70,.5),.36,.4,.3,.6);return m.room(1.4,8000,g=.4,low=300).b
K='kenney-interface-sounds/**/'
@snd('ui',-21)
def _(i):m=Mix(.3);m.put(rec(K+'click_003.wav'),0,.8);m.put(rec(K+'select_002.wav'),0,.35);return m.b
@snd('ok',-17)
def _(i):m=Mix(.8);m.put(rec(K+'confirmation_001.wav'),0,.6,0,.3);m.put(metal('BrakeDrum2_Hammer1_v2*',1.0,.18,300),0,.45,0,.4);m.put(thump(170,70,.12),0,.6);return m.room(.6,7000,g=.3).b
@snd('no',-20)
def _(i):m=Mix(.45);[m.put(svf(sat(saw(118,N(.1))+saw(121,N(.1)),2),900,1,0)*env([(0,.5),(.01,1),(.07,.7),(.1,.001)],N(.1)),a,.6,0,.3)for a in(0,.13)];return m.room(.3,3000,g=.3).b
@snd('upg',-15)# a part is bolted on
def _(i):
    m=Mix(1.5)
    for k in range(4):m.put(metal('Ratchet2_Crank*',1.1+.12*k,.09,400),k*.06,.5,0,.4)
    m.put(metal('BrakeDrum1_Hammer_v3*',.8,.5,250),.27,.7,0,.6);m.put(thump(160,55,.2),.27,.8);m.put(gm(9,[88,93],.2,100,.6),.30,.6,0,.6);m.put(gm(61,[69,76,81],.16,100,.3),.28,.5,0,.5);return m.room(1,8000,g=.4).b
# ---- the arcade machine. slot goes round: the game repeats the middle third (SLP seconds long) for as long as the wheel turns
SLP=1.6
@snd('slot',-21)
def _(i):
    m=Mix(SLP*3);n=N(SLP*3)
    for k in range(96):# wooden reel flicking past the stopper, a heavier click on each beat
        t=k*.05;h=k%4==0;m.put(metal('Ratchet2_Crank*',1.55+(.0,.10,.05,.14)[k%4],.045,700),t,.62 if h else .40,(-.25,.25)[k%2],.15);m.put(crunch(2600,900,.022,1,2),t,.30 if h else .16);h and m.put(thump(190,95,.05),t,.42)
    f=110*(1+.012*np.sin(2*np.pi*T(n)*5/SLP));pk=np.tile(pink(N(SLP)),3)[:n];m.put(svf(saw(f,n)+.5*saw(f*2.0,n),760,1.,0)*(.8+.2*np.sin(2*np.pi*T(n)*20)),0,.13,0,.1);m.put(bp(pk,900,3800)*(.6+.4*np.sin(2*np.pi*T(n)*20)),0,.05)
    A1=[72,76,79,84,88,84,79,76,74,77,81,86,89,86,81,77]# bright bells running up and down
    E=[(r*SLP+k*.1,.09,[q,q+12]if k%4==0 else q,96 if k%4==0 else 74)for r in range(3)for k,q in enumerate(A1)];m.put(part(9,E,SLP*3,hum=0),0,.42,.15,.35);m.put(part(11,E,SLP*3,hum=0),0,.34,-.15,.3)
    return m.room(.6,8000,g=.3,low=500).b
@snd('lever',-17)# the arm comes down, a spring, the wheels start
def _(i):
    m=Mix(.75)
    for k in range(5):m.put(metal('Ratchet2_Crank*',.80+.07*k,.08,300),k*.045,.55,0,.3)
    m.put(metal('BrakeDrum1_Hammer_v3*',.9,.3,200),.24,.7,0,.5);m.put(thump(150,60,.16),.24,.8);n=N(.4);m.put(svf(saw(gl([(0,70),(.4,130)],n),n),900,1,0)*env([(0,.05),(.3,.8),(.4,.001)],n),.26,.3);return m.room(.6,5000,g=.35).b
@snd('reel',-15)# the wheel locks
def _(i):m=Mix(.7);m.put(metal('BrakeDrum2_Hammer1_v2*',1.05,.25,260),0,.8,0,.4);m.put(thump(200,70,.13,3),0,.9);m.put(crunch(3400,700,.05),0,.5);m.put(bellt(1568,.45,1,3.3,1.),.03,.45,0,.5);return m.room(.6,8000,g=.35).b
@snd('coins',-16)# coins tumble into the tray
def _(i):
    m=Mix(2.1);r=np.random.default_rng(4);t=0.
    for k in range(26):
        f=r.uniform(2300,4300);m.put(bellt(f,r.uniform(.12,.30),1,r.choice([2.76,3.3,5.4]),1.6),t,.34*(1-k/40),r.uniform(-.5,.5),.4);m.put(metal('Anvil_Hit3*',r.uniform(2.4,3.6),.07,1800),t,.30,r.uniform(-.4,.4),.3);t+=r.uniform(.02,.07)*(1+k/22)
    m.put(gm(9,[84,88,91,96],.5,96,.6),0,.55,0,.5);return m.room(.8,11000,g=.4,low=700).b
if __name__=='__main__':
    import stings,time
    S.update(stings.S);W=sys.argv[1:]
    for k,(fn,i,lv,dr)in S.items():
        if W and not any(k.split('_')[0]==w or k==w for w in W):continue
        t0=time.time();x=finish(fn(i),lv,drive=dr);wav(f'out/{k}.wav',x);print(k,round(x.shape[1]/SR,2),'s peak',round(np.abs(x).max(),2),'phone',round(loud(x),1),'t',round(time.time()-t0,1))
