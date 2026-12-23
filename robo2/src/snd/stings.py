# short pieces of music: critical, finisher, combine, victory
from band import *
S={}
def snd(name,lv,k=1,drive=None):
    def w(fn):
        for i in range(k):S[name+('_'+str(i+1)if k>1 else'')]=(fn,i,lv,drive)
        return fn
    return w
def rev(x,d,fade=.012):x=np.atleast_2d(x)[:,:N(d)][:,::-1].copy();n=x.shape[1];return x*np.minimum(1,(n-np.arange(n))/N(fade))*(np.arange(n)/n)**.6
def chord(root,d,vel=122):return width(amp(gm(30,[root,root+7,root+12],d,vel,.35),5),amp(gm(29,[root,root+7,root+12],d,vel,.35),6))
def drum(m,t,g=1.):
    m.put(gm(116,[36,43],.5,125,.8),t,.8*g,0,.4);m.put(gm(47,[33,45],.5,122,.9),t,.8*g,0,.4);m.put(rec(BD,1.05,.9,fade=.6),t,.9*g,0,.25);m.put(gm(16,[36,38],.3,125,.4,128),t,.7*g,0,.3)
def tutti(m,t,d,top,root=33,g=1.,maj=0):# whole orchestra on one chord
    th=root+12+(4 if maj else 3);low=[root+12,root+19,root+24]
    m.put(gm(61,top,d,124,.35),t,.95*g,-.12,.45);m.put(gm(56,top,d,120,.3),t+.006,.55*g,.25,.45);m.put(gm(57,low,d,124,.3),t,.75*g,.2,.4);m.put(gm(60,[root+24,th+12,root+31],d,122,.4),t,.55*g,-.35,.5);m.put(gm(58,[root,root+12],d,120,.3),t,.6*g,0,.3);m.put(chord(root,d),t,.42*g,0,.12);m.put(gm(48,[q+12 for q in top]+[th+12],d,118,.5),t,.42*g,0,.5);m.put(gm(34,root,d,122,.2),t,.6*g)
@snd('critUp',-18,2)
def _(i):
    m=Mix(1.1);m.put(rev(rec(C2,1.15,.52),.5),0,.55,0,.35)
    for k,q in enumerate((93,100,105)[:3]):m.put(gm(9,q+(0,2)[i]*0,.12,110,.6),.02+k*.035,.45,.3,.7)
    n=N(.5);m.put(svf(white(n),gl([(0,500),(.5,7000)],n),2.2,1)*env([(0,.03),(.42,1),(.5,.02)],n),0,.32,0,.4);y=gm(61,[[64,71],[64,69]][i],.42,105,.06);k=y.shape[1];m.put(y*(np.arange(k)/k)**1.6,.02,.65,0,.4);y=gm(47,40,.05,90,.02)
    for a in np.arange(.04,.44,.045):m.put(gm(47,40,.04,int(50+150*a),.08),a,.5,0,.3)
    return m.room(1,8000,g=.4,low=250).b
@snd('critHit',-12,3,2.0)
def _(i):
    m=Mix(2.4);drum(m,0);tutti(m,0,.42,([69,76,81],[72,76,81],[69,72,76])[i]);m.put(gm(55,[57,69],.35,118,.3),0,.42,0,.4);m.put(gm(52,[69,72,76],.5,120,.8),0,.40,0,.6);m.put(rec(C1,1,1.7,fade=1.4),0,.36,.2,.3);m.put(rec(C2,.9,1.5,fade=1.3),.012,.25,-.35,.3);return m.room(1.6,6500,g=.55).b
@snd('fin',-10.5,1,2.2)# three blows that climb to a bright major chord
def _(i):
    m=Mix(4.6)
    for t,d,root,top,g,mj in((0,.2,29,[69,72,77],.85,1),(.24,.2,31,[71,74,79],.9,1),(.48,1.75,33,[73,76,81],1.12,1)):drum(m,t,g);tutti(m,t,d,top,root,g,mj)
    m.put(gm(52,[69,73,76,81],1.8,122,1),.48,.62,0,.6);m.put(gm(55,[57,69],.4,120,.4),.48,.4,0,.4);m.put(rec(C1,1,3,fade=2.4),.48,.5,.25,.3);m.put(rec(C2,.92,2.8,fade=2.4),.49,.36,-.35,.3);m.put(rec(C2,1.1,.5,fade=.4),0,.25,0,.3)
    for k in range(26):m.put(gm(47,45,.05,int(64+k*2),.12),.62+k*.062,.42,0,.35)
    drum(m,2.28,1.05);tutti(m,2.28,.45,[73,76,81],33,1.05,1);return m.room(2.0,6500,g=.55).b
@snd('merged',-12,1,1.7)
def _(i):
    m=Mix(3.8)
    for k,(q,l)in enumerate(((64,.10),(69,.10),(73,.10))):m.put(gm(61,[q,q-12],l,118,.15),k*.11,.85,0,.4);m.put(gm(38 if 0 else 16,38,.05,80+k*15,.2,128),k*.11,.5,0,.3)
    drum(m,.34,1.1);tutti(m,.34,.62,[73,76,81],33,1.05,1);drum(m,1.06,.8);tutti(m,1.06,.18,[74,78,81],38-12+12,.8,1);drum(m,1.27,.8);tutti(m,1.27,.18,[74,78,81],38,.8,1);drum(m,1.48,1.15);tutti(m,1.48,.95,[76,81,85],33,1.1,1);m.put(gm(52,[69,73,76],1.1,118,.8),1.48,.5,0,.6);m.put(rec(C1,1,1.6,fade=1.2),.34,.4,.2,.3);m.put(rec(C2,.95,2.1,fade=1.8),1.48,.42,-.2,.3);return m.room(1.8,6500,g=.5).b
@snd('level',-19)
def _(i):
    m=Mix(1.5)
    for k,q in enumerate((72,76,79,84)):m.put(gm(9,q+12,.06,112,.5),k*.055,.5,-.3+k*.2,.5);m.put(gm(46,q,.06,112,.5),k*.055,.8,-.3+k*.2,.4)
    m.put(gm(61,[67,72,76],.2,112,.25),.17,.7,0,.4);m.put(gm(9,[96,100],.2,105,.7),.2,.35,.2,.6);return m.room(1,9000,g=.35,low=300).b
@snd('evo',-13,1,1.4)
def _(i):
    m=Mix(3.0)
    for k,q in enumerate((60,64,67,72,76,79,84,88,91,96)):m.put(gm(46,q,.06,118,.7),k*.032,.8,-.6+k*.13,.4)
    m.put(rev(rec(C2,1.1,.4),.38),0,.4,0,.3);drum(m,.36,1);tutti(m,.36,.26,[72,77,81],29,.9,1);drum(m,.68,.9);tutti(m,.68,.95,[72,76,79],36,1,1);m.put(gm(52,[67,72,76,79],1.1,118,.9),.68,.6,0,.6);m.put(gm(9,[96,100,103],.3,115,.9),.68,.35,0,.6);m.put(rec(C1,1,1.9,fade=1.5),.68,.36,0,.3);return m.room(1.7,7500,g=.5).b
@snd('ready',-19)
def _(i):
    m=Mix(1.4);m.put(gm(61,[67,71],.08,105,.12),0,.6,0,.4);m.put(gm(61,[72,76],.2,112,.2),.10,.8,0,.4);m.put(gm(9,[91],.05,110,.3),0,.4,0,.5);m.put(gm(9,[96],.2,115,.7),.10,.5,0,.5);m.put(thump(150,60,.12),.10,.35);return m.room(.9,8000,g=.35,low=250).b
@snd('win',-12,1,1.5)
def _(i):
    m=Mix(6.4);q=.176
    L=[(0,.9,[64,69,73]),(1,.9,[64,69,73]),(2,.9,[64,69,73]),(3,2.6,[69,73,76]),(6,1.7,[66,69,74]),(8,.9,[69,73,76]),(9,2.6,[71,74,78]),(12,.9,[71,76,80]),(13,.9,[71,76,80]),(14,.9,[71,76,80]),(15,9,[73,76,81])]
    R={0:33,1:33,2:33,3:33,6:38,8:33,9:35,12:40-12,13:40-12,14:40-12,15:33}
    for b,l,c in L:tutti(m,b*q,l*q,c,R[b],.8 if b<15 else 1.05,b not in(9,));drum(m,b*q,.55 if b<15 else 1.1)
    for k in range(8):m.put(gm(16,38,.04,int(50+k*8),.12,128),(12+k*.375)*q,.5,0,.3)
    m.put(gm(52,[69,73,76,81],9*q,118,1.2),15*q,.55,0,.6);m.put(gm(9,[93,97,100],.4,112,1),15*q,.35,0,.6);m.put(rec(C1,1,3,fade=2.6),15*q,.45,.2,.3);m.put(rec(C2,1,1,fade=.8),3*q,.3,0,.3);m.put(rec(C2,.93,2.6,fade=2.3),15*q+.01,.35,-.3,.3)
    for k in range(18):m.put(gm(47,[33,45],.05,int(70+k*3),.12),(16+k*.4)*q,.35,0,.3)
    return m.room(2.1,6800,g=.5).b
@snd('lose',-17)
def _(i):
    m=Mix(4.6)
    for t,d,c,r in((0,.42,[57,60,64],33),(.5,.42,[55,59,62],31),(1.0,.42,[53,57,60],29),(1.5,1.7,[52,56,59],28)):m.put(gm(57,c,d,100,.4),t,.8,0,.5);m.put(gm(60,[q+0 for q in c],d,96,.5),t,.6,-.2,.5);m.put(gm(58,r+12,d,100,.4),t,.6,0,.4);m.put(gm(47,r+12,.3,96,.8),t,.7,0,.4);m.put(gm(49,[q+12 for q in c],d,84,.8),t,.4,.2,.5)
    return m.room(2.2,4500,g=.6).b
@snd('alarm',-13,1,1.6)# a great enemy is coming: two blasts of the war horn over a klaxon
def _(i):
    m=Mix(2.6)
    for t,g in((0,1.),(.82,1.15)):
        m.put(gm(58,[28,35],.62,125,.4),t,.9*g,0,.4);m.put(gm(57,[40,41,47],.62,125,.4),t,.8*g,.2,.4);m.put(gm(60,[52,53],.62,122,.4),t,.6*g,-.3,.5);m.put(chord(28,.6),t,.4*g,0,.2);drum(m,t,.9*g);n=N(.62);f=gl([(0,392),(.3,415),(.62,370)],n);m.put(hp(svf(sat(saw(f,n)+saw(f*1.5,n)*.6,2.2),1900,1.4,0),300)*env([(0,.1),(.05,1),(.5,.8),(.62,.01)],n),t,.20*g,0,.7)
    return m.room(1.6,5200,g=.5).b
