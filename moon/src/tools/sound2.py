"""more sound made from nothing: the old door, and the quiet night music of the first screen"""
import sys;_a=sys.argv[1:]
sys.argv=['sound.py','none'];globals_=globals()
src=open(__file__.replace('sound2.py','sound.py')).read().split("for n in(sys.argv[1:]")[0];exec(src)
def creak():
    """stick and slip: many small knocks, faster and slower, each one rings in the wood"""
    r=np.random.default_rng(23);dur=2.75;o=np.zeros(int(4.2*SR));t=.10;tw=np.array([0,.25,.7,1.0,1.35,1.8,2.3,2.75]);rate=np.array([26,58,96,44,70,150,190,40.]);amp=np.array([.12,.55,.8,.30,.55,1.,.75,.0]);gl=np.array([.80,.92,1.08,.95,1.0,1.22,1.36,1.1])
    modes=((286,.55,.020),(512,1.,.017),(845,.95,.013),(1270,.85,.010),(1835,.70,.008),(2590,.42,.006),(3520,.24,.005),(4700,.12,.004))
    while t<dur:
        f=np.interp(t,tw,rate)*(1+.16*r.normal());a=np.interp(t,tw,amp)*r.uniform(.55,1.);g=np.interp(t,tw,gl)*(1+.012*r.normal());n=int(.05*SR);q=np.arange(n)/SR;x=0
        for fr,k,d in modes: x=x+k*np.sin(2*np.pi*fr*g*q+r.uniform(0,.6))*np.exp(-q/d)
        i=int(t*SR);o[i:i+n]+=x*a;t+=1/max(14,f)
    t=T(.5);k=np.sin(2*np.pi*(74*t+18*(1-np.exp(-t*30))/30))*np.exp(-t*13)*3.2+bp(r.normal(size=len(t)),180,1400)*np.exp(-t*34)*2.4;put_=int(2.86*SR);o[put_:put_+len(k)]+=k
    x=rev(np.tanh(hp(o,150)*.42),1.9,.36,3600,6);save('creak',x[:int(4.1*SR)],.90,'96k',.02)
def night():
    """slow notes far apart over a held low tone and wind; the first screen and the class room menu"""
    beat=60/50;L=32*beat;o=np.zeros((int((L+9)*SR),2));r=np.random.default_rng(31)
    seq=[(0,62),(1.5,65),(3,69),(5,68),(8,62),(9.5,65),(11,72),(13,69),(16,60),(17.5,63),(19,68),(21,67),(24,58),(25.5,61),(27,65),(29,64)]
    for i,(b,m) in enumerate(seq):
        put(o,pan(glass(m+12,4.2,.30),.45*np.sin(i*1.7)),max(0,b*beat+r.normal()*.012))
        if i%4==2: put(o,pan(glass(m+24,3.2,.09),-.5),b*beat+.42)
    for i,m in enumerate((38,38,36,34)): put(o,bow(m,8*beat*1.18,.62,i+5),i*8*beat);put(o,pan(bow(m+15 if i!=2 else m+16,8*beat*1.12,.20,i+60),-.45),i*8*beat+.8);put(o,pan(bow(m+19,8*beat*1.1,.15,i+90),.5),i*8*beat+1.6)
    w=wind(len(o),12);w=w if w.ndim>1 else np.stack([w,np.roll(w,700)],1);o+=w[:len(o)]*(.16/np.sqrt((w**2).mean()))*.28
    save('night',loopify(rev(o,4.6,.5,3800,9),L,4.),.80,'96k')
for n in(_a or ['creak','night']): globals()[n]()
