# the ghosts of the park and the old graveyard (chapter 4): python3 ghosts7.py swing pond crow bier dark mound last
from ghosts6 import *
from ghosts6 import _g
import inspect
li=lambda *c:np.array(c)**2.2   # colours of the net are light, those of the pictures are not
def heads(v): hd=v[(head>.6)&(np.arange(len(v))<NB)];return hd,(hd.max(0)+hd.min(0))/2,(hd.max(0)-hd.min(0))/2
def mk_swing():
    """the child on the swing: a raincoat on a night without rain, and a smile that hangs upside down"""
    v,v2,H=figure('female',{'child':1.},[('head/head-scale-horiz-incr',.25),('mouth/mouth-scale-horiz-incr',.9)]+two('eyes/%s-eye-scale-incr',1.35)+two('eyes/%s-eye-height2-incr',1.2),SCREAM+[('mouth/mouth-scale-horiz-incr',1.2)],weight='average',neck=.45)
    S,C,E_,D,h_,M=parts6();sk=(.62,.645,.65);lin=(.37,.40,.405);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.0));skin(S,v,v2,hand+fore>.82,handcol(lin,H,.45));skin(C,v,v2,(leg>.6)&(v[:,1]<yw-1.4)&(v[:,1]>y0+1.0),lambda p:np.array(lin)*(1+.26*noise3(p,3.4,6))[:,None]);eyeball(E_,v,v2,CELLS,1.08);grin(D,S,v,v2,hw=112,rise=66,n=22,L=(11,10),open=(13,34),shut=(5.4,6.4),col=(.62,.60,.50),jag=.08,gap=.10,seed=22)
    f=Face(sk,501);f.eyes(.95,(.09,.06,.10),1.2,1.25);f.lips((.24,.09,.12),.8,26,.5);f.nostrils(.8);f.veins(.55,18,(.15,.17,.28));f.scalp((.030,.026,.026),1090);f.brows((.05,.045,.045),.55,-8);u=np.clip(f.d/112,0,1.1);f.mix(np.exp(-((f.X-(1273-66*u**1.7))/8)**2)*(f.d<114),(.15,.04,.055),.9);f.tears(.7,5,(.10,.13,.15),(60,170),(2,6))
    bx=(-3.0,3.0,y0+.4,ny+.6);cl=Cloth(bx,503,col=(.60,.455,.045));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;cl.line((0,ny+.2),(0,y0+1.6),(.40,.30,.03),5,0,.9);[cl.dot((.12,ny-.7-i*.74),10,(.10,.10,.10)) for i in range(5)]
    for sx in(-1,1): cl.line((sx*.42,yw+.10),(sx*1.12,yw+.22),(.36,.27,.03),7,0,.9)
    cl.damp(.36,(.42,.40,.32));cl.spots(50,(.20,.15,.05),.55,(8,70));cl.spots(12,(.075,.060,.040),.6,(14,46),box=(.05,.95,.5,1.));cl.drips(60,(.30,.24,.06),.45,(0,.6),(80,460),(2,7))
    sf,_=topwear(C,v,H,cl,off=.23,amp=.05,cut=.7,rk=.07,wide=.20);rp,rq,rw,rs=robe(sf,yw+.4,y0+2.0,.95,20,112,.05,.20,7,5,-.04,legw=.80);dress(C,rp,rq,rw,cl);collar(C,v,H,li(.52,.39,.04),r0=.66,dr=.05,h=.10,gap=.30)
    shoe(C,v,li(.46,.07,.06),li(.14,.05,.05),.16,.12);p,q,w=wear(v,None,(leg>.6)&(v[:,1]<y0+1.45)&(v[:,1]>y0+.1),lambda p:np.full(len(p),.20),1,6);C.both(p,LO,w,li(.46,.07,.06)*(1+.14*noise3(p,3,2))[:,None],quads(q),k=.35)
    # the hood: an arch from jaw to jaw that is drawn back over the head
    hd,hc,R_=heads(v);n1,n2=17,41;P=[]
    for i in range(n1):
        t=i/(n1-1);z=hc[2]+R_[2]*(.62-2.05*t);k=max(0,1-max(0,(t-.30)/.70)**2.6)**.5
        for j in range(n2): u=j/(n2-1)*2-1;an=u*2.55;x=R_[0]*1.30*np.sin(an)*(.04+.96*k);y=R_[1]*(1.30*np.cos(an)*(.04+.96*k)+.20*np.exp(-(an/.5)**2)*(1-t)*k);lo=max(0,(abs(u)-.80)/.20);P.append([hc[0]+x*(1-.10*lo),hc[1]+y+.06-.10*lo,z-(.55*max(0,abs(u)-.55)*(1-t))])
    P=np.array(P);q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);nn=normals(P,quads(q));q=q if (nn*(P-hc)).sum(1).mean()>0 else q[:,::-1];P=P+normals(P,quads(q))*(.045*noise3(P,1.7,4)+.04*ridge(noise3(P*[1,.5,1],2.0,6)*1.4))[:,None];lo=np.clip((hc[1]-.75*R_[1]-P[:,1])/.5,0,1)[:,None];wt=bone('head')*(1-.45*lo)+bone('chest')*.45*lo
    C.both(P,LO,wt,li(.60,.455,.045)*(1+.12*noise3(P,2.4,3)-.45*np.clip(noise3(P,1.2,8),0,1))[:,None],quads(q),k=.30);tube(C,P[:n2],.045,bone('head'),li(.48,.36,.03),6)
    longhair(h_,v,H,solid_of(S,C),110,(1.0,2.6),91,.0,.80,(.05,.12),(.020,.018,.019),.03,.05,hl=1096,seg=11,tips=.10,gap=(-.30,.52),fringe=(1.2,2.4))
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['pin','pin'],seed=91),cl.done()),1.32,dict(skin=dict(r=.42),body=dict(r=.55))
def mk_pond():
    """she stands on the bottom of the pond. The water has kept her"""
    v,v2,H=figure('female',{'young':.55,'old':.45},GAUNT[:4]+FING+two('eyes/%s-eye-scale-incr',1.1),SCREAM+[('chin/chin-jaw-drop-incr',1.3),('mouth/mouth-scale-horiz-incr',.6)],weight='average',neck=.95)
    S,C,E_,D,h_,M=parts6();sk=(.52,.60,.55);lin=(.265,.33,.295);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.4));skin(S,v,v2,hand+fore>.55,handcol(lin,H,.75));skin(S,v,v2,(leg>.6)&(v[:,1]<yw-3.4),lambda p:np.array(lin)*(1-.6*np.clip((y0+1.2-p[:,1:2])/1.2,0,1))*(1+.3*noise3(p,3.4,6))[:,None]);eyeball(E_,v,v2,CELLS,1.0);teeth(S,v,v2,col=(.36,.38,.28),jag=.45);tongue(S,v,v2,(.03,.045,.04))
    f=Face(sk,511);f.eyes(1.,(.05,.085,.085),1.45,1.5);f.lips((.10,.15,.17),.9,26,1.);f.nostrils();f.folds(.8);f.veins(.95,40,(.07,.15,.16));f.scalp((.022,.026,.022),1080);f.mix(np.clip(f.noise(70)*.8-.35,0,1),(.20,.29,.17),.6);f.mix(np.clip(f.noise(160)*.9-1.0,0,1),(.09,.13,.06),.8)
    for k in range(7): x0=-18+k*6;f.mix(np.exp(-((f.Y-x0-3*np.sin(f.X*.05+k))/(2.0+.6*(k%3)))**2)*np.clip((f.X-1276)/8,0,1)*np.clip((1352-f.X+8*(k%4))/30,0,1),(.010,.016,.014),.95)
    bx=(-3.4,3.4,y0+.3,ny+.4);cl=Cloth(bx,513,col=(.50,.55,.45));cl.damp(.60,(.42,.50,.36));cl.spots(80,(.16,.21,.11),.6,(10,110));cl.spots(20,(.055,.070,.045),.7,(12,60));cl.drips(110,(.17,.22,.13),.55,(0,.6),(120,620),(2,9))
    sf,_=topwear(C,v,H,cl,off=.12,amp=.13,cut=.7,rk=.15,sleeve=.9,wide=.05);rp,rq,rw,rs=robe(sf,yw+1.5,y0+1.1,.42,28,112,.02,.42,12,5,-.55,legw=.92);dress(C,rp,rq,rw,cl);collar(C,v,H,li(.46,.51,.42),r0=.66,dr=.05,h=.08,gap=.55)
    sol=solid_of(S,C);longhair(h_,v,H,sol,460,(6.5,11.5),93,.05,.62,(.10,.24),(.016,.020,.017),.05,.05,hl=1086,seg=18,tips=.10,gap=(-.62,-.06),stiff=.40);longhair(h_,v,H,sol,34,(5.0,9.5),94,.0,.7,(.16,.34),(.050,.105,.030),.09,.07,hl=1080,seg=16,tips=.25)
    # weeds over the shoulders and the arms
    g=np.random.default_rng(6)
    for i in range(30):
        s=g.choice((-1,1));a=jt(H,'armL' if s>0 else 'armR');p=a+np.array([-s*g.uniform(0,.9),g.uniform(.15,.42),g.uniform(-.3,.5)]);L=g.uniform(1.4,4.2);pts=[p+np.array([s*.10*np.sin(t*5+i),-L*t,.10+.10*np.sin(t*7+i)+.18*min(1,t*3)]) for t in np.linspace(0,1,9)];tube(C,pts,g.uniform(.018,.045),bone('chest'),np.array([.060,.120,.035])*g.uniform(.5,1.3),4)
    nails(S,v,(.10,.13,.08),.36)
    return [S,C,E_,h_],v,H,(f.done(),f.normal(),eyepic('milk',seed=95),cl.done()),1.70,dict(skin=dict(r=.26),body=dict(r=.55),hair=dict(r=.26))
def mk_crow():
    """what stood in the field when the farmer had long gone"""
    v,v2,H=figure('male',{'old':1.},GAUNT[:2],SCREAM,weight='min',neck=.55)
    S,C,E_,D,h_,M=parts6();yw,y0,ny=base(v,H);bx=(-3.4,3.4,y0+.3,ny+.5);cl=Cloth(bx,521,col=(.255,.215,.165));y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2
    cl.mix((np.abs((x*9)%1-.5)<.07)*1.,(.36,.13,.09),.65);cl.mix((np.abs((y*17)%1-.5)<.07)*1.,(.36,.13,.09),.65);g=np.random.default_rng(3)
    for(cx,cy,s,c)in((.7,ny-1.6,.36,(.20,.24,.30)),(-.8,yw+.3,.42,(.33,.29,.18)),(.2,yw-1.6,.40,(.18,.20,.15))):
        a,b=cl.at(cx-s,cy+s),cl.at(cx+s,cy-s);cv2.rectangle(cl.im,a,b,c,-1,cv2.LINE_AA)
        for k in range(8):
            t=(k+.5)/8
            for p_,q_ in(((a[0]+(b[0]-a[0])*t,a[1]-6),(a[0]+(b[0]-a[0])*t,a[1]+7)),((a[0]-6,a[1]+(b[1]-a[1])*t),(a[0]+7,a[1]+(b[1]-a[1])*t))): cv2.line(cl.im,tuple(int(z) for z in p_),tuple(int(z) for z in q_),(.58,.54,.42),3,cv2.LINE_AA)
    cl.damp(.34,(.44,.40,.32));cl.spots(60,(.085,.070,.050),.55,(10,90));cl.drips(60,(.10,.085,.065),.5,(0,.6),(90,480),(2,8))
    sf,_=topwear(C,v,H,cl,off=.26,amp=.16,cut=1.0,rk=.16,sleeve=1.,wide=.10);trousers(C,v,H,li(.20,.175,.135),.26,.16,9,.9);collar(C,v,H,li(.25,.21,.16),r0=.70,dr=.20,h=.12,gap=.32,seed=2)
    straw=lambda k:li(.66,.52,.26)*k*4.2
    def tuft(c,d,n,L,sp,wt,r=.018):
        d=np.array(d,float);d/=np.linalg.norm(d);u=np.cross(d,[.3,.2,1.]);u/=np.linalg.norm(u);w_=np.cross(d,u)
        for i in range(n):
            a=g.uniform(0,6.28);r0=g.uniform(.02,.20);o=u*np.cos(a)+w_*np.sin(a);l=g.uniform(*L);b=g.uniform(.2,1.)*sp;e=np.array([0,-.10*l*l,0]);tube(C,[c+o*r0-d*.25,c+o*(r0+.05)+d*l*.35,c+o*(r0+b*.55)+d*l*.72+e*.5,c+o*(r0+b)+d*l+e],r,wt,straw(g.uniform(.45,1.25)),4)
    for s in 'LR':
        c=jt(H,'hand'+s);d=c-jt(H,'fore'+s);tuft(c-d/np.linalg.norm(d)*.12,d,46,(.7,1.7),.46,bone('hand'+s));tube(C,[c-d*.02+np.array([.26*np.cos(t)*0,.24*np.cos(t),.24*np.sin(t)]) for t in np.linspace(0,2*np.pi,17)],.040,bone('fore'+s),li(.46,.38,.22),5);c=jt(H,'foot'+s);tuft(c+[0,.35,0],[0,-1,.1],26,(.5,1.05),.30,bone('shin'+s))
    tuft(np.array([0,ny+.15,H[B['neck']][2]]),[0,.6,.2],54,(.5,1.1),.75,bone('chest'),.016)
    # the pole it stands on
    tube(C,[[0,yw+.4,-.10],[.02,(yw+y0)/2,-.06],[0,y0-.10,-.04]],.115,bone('hips'),li(.30,.23,.16),8)
    # the head is a sack, tied at the neck; the eyes are burnt into it
    hd,hc,R_=heads(v);R_=R_*np.array([1.20,1.10,1.10]);sack=li(.52,.43,.29);p,q=ell(hc,R_,54,36);n=normals(p,quads(q));dn=(p-hc)/R_;rg=.030*ridge(noise3(p*[1.5,.7,1.5],2.4,5)*1.4)*np.clip(-dn[:,1]*1.3+.2,.15,1);p=p+n*(.055*noise3(p,1.7,3)+rg)[:,None];p[:,1]-=.10*np.clip(-dn[:,1]-.75,0,1)
    f=Face(sack,523);co_=np.array(sack)*(1+.22*np.sin(p[:,0]*30)*np.sin(p[:,1]*30)+.22*noise3(p,2.2,4)-.62*np.clip(noise3(p,1.2,9)*1.5-.1,0,1))[:,None]
    on=lambda a,b,o=0.:hc+R_*np.array([np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)])*(1+o)
    eyes=[(.42,.10,.25,.19),(-.44,.16,.21,.25)]
    for a,b,rx,ry in eyes: c=on(a,b);dd=np.hypot((p[:,0]-c[0])/(rx*1.55),(p[:,1]-c[1])/(ry*1.55));k=np.exp(-dd**4)*(p[:,2]>hc[2]);p=p-n*(.16*k)[:,None];co_=co_*(1-.93*k)[:,None]
    C.add(p,LO,np.tile(bone('head'),(len(p),1)),co_,quads(q))
    for(a,b,rx,ry),cell in zip(eyes,CELLS):   # a point of light deep in each hole
        c=on(a,b,-.13);P=[];U=[];
        for i in range(7):
            for j in range(15): t=j/14*2*np.pi;r=i/6;P.append(c+np.array([r*.13*np.cos(t),r*.13*np.sin(t),.10*(1-r*r)]));U.append([cell[0]+cell[2]*(.5+.48*r*np.cos(t)),.5-.48*r*np.sin(t)])
        qq=np.array([[i*15+j,(i+1)*15+j,(i+1)*15+j+1,i*15+j+1] for i in range(6) for j in range(14)]);t=quads(qq);nn=normals(np.array(P),t);t=t if nn[:,2].mean()>0 else t[:,::-1];E_.add(P,U,bone('head'),(1,1,1),t)
    # the mouth: a long cut held together with wire; when it opens there is straw behind it like teeth
    P=[];P2=[];n1,n2=37,7
    for i in range(n1):
        s=i/(n1-1)*2-1;a=s*1.12;mid=-.44+.30*abs(s)**1.7+.03*np.sin(s*7)
        for j in range(n2): e=j/(n2-1)*2-1;w_=(1-abs(s)**2.4);P.append(on(a,mid+e*.030*w_,.014));P2.append(on(a,mid+e*(.40 if e<0 else .16)*w_,.018-.03*(1-e*e)*w_))
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);t=quads(q);P=np.array(P);P2=np.array(P2);nn=normals(P2,t);t=t if nn[:,2].mean()>0 else t[:,::-1];D.add(P,LO,bone('head'),(.006,.004,.003),t,P2)
    for i in range(24):
        s=((i+.5)/24*2-1)*.94;a=s*1.12;mid=-.44+.30*abs(s)**1.7+.03*np.sin(s*7);w_=(1-abs(s)**2.4);up=i%2==0;L_=g.uniform(.5,1.)*.24*w_+.02;m0=on(a,mid,.03);m1=on(a+g.normal()*.04,mid+(.17 if up else -.41)*w_,.03);dn_=np.array([g.normal()*.05,-L_ if up else L_,.02]);A=np.array([m0-[.022,0,0],m0+[.022,0,0],m0+[.018,.004,.01],m0-[.018,-.004,-.01]]);B_=np.array([m1-[.030,0,0],m1+[.030,0,0],m1+dn_+[.012,0,.01],m1+dn_-[.012,0,-.01]]);C.both(A,LO,bone('head'),straw(g.uniform(.7,1.3)),quads(np.array([[0,1,2,3]])),B_,k=.8)
    for i in range(11): s=(i/10*2-1)*.90;a=s*1.12;mid=-.44+.30*abs(s)**1.7+.03*np.sin(s*7);tube(C,[on(a+.05,mid+.085,.02),on(a,mid,.055),on(a-.05,mid-.085,.02)],.013,bone('head'),li(.13,.11,.10),5)
    tube(C,[np.array([.50*np.sin(t),ny+.42+.03*np.sin(t*3),H[B['neck']][2]+.10+.48*np.cos(t)]) for t in np.linspace(0,2*np.pi,33)],.055,bone('neck'),li(.42,.34,.19),6)
    # a hat of straw with a broken brim
    P=[];cc_=[];m=56;pr=((.0,1.30),(.42,1.27),(.60,1.16),(.68,.86),(.74,.60),(1.06,.52),(1.42,.44),(1.80,.33));tl=np.array([.10,0,-.14])
    for i,(r,h) in enumerate(pr):
        for j in range(m): a=j/m*2*np.pi;b=1+.05*np.sin(a*3+1)*(i>4)+.03*np.sin(a*8)*(i>5);cut=.72 if (i>5 and 38<j<44) else 1;q_=np.array([r*b*cut*np.sin(a)*R_[0]*.98,h*R_[1]*.92-(.10*np.sin(a*2+.6)+.12*np.cos(a))*(i>4)*(r-.7),r*b*cut*np.cos(a)*R_[0]*.98]);P.append(hc+q_+tl*[1,0,1]*0+np.array([0,.02*np.sin(a),0]));cc_.append(li(.52,.41,.21)*(1+.28*np.sin(r*60)+.12*g.normal())*(.30 if i==3 else 1))
    q=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(len(pr)-1) for j in range(m)]);P=np.array(P);nn=normals(P,quads(q));q=q if nn[:,1].mean()>0 else q[:,::-1];C.both(P,LO,np.tile(bone('head'),(len(P),1)),np.array(cc_),quads(q),k=.45)
    for i in range(26): a=g.uniform(0,6.28);r=R_[0]*.98*1.74;b=hc+np.array([r*np.sin(a),.33*R_[1]*.92,r*np.cos(a)]);tube(C,[b-[.14*np.sin(a),0,.14*np.cos(a)],b+[.10*np.sin(a),-.05,.10*np.cos(a)],b+[.22*np.sin(a+.3),-.16,.22*np.cos(a+.3)]],.014,bone('head'),straw(g.uniform(.6,1.1)),4)
    return [C,E_,D],v,H,(f.done(),f.normal(),eyepic(['pin','pin'],seed=97),cl.done()),1.78,dict(body=dict(r=.97))
def mk_bier():
    """one of the four who carry the bier: hemp from head to foot, and a cloth over the face"""
    v,v2,H=figure('male',{'young':.35,'old':.65},GAUNT+FING+OLD[:4]+two('eyes/%s-eye-scale-incr',1.15),SCREAM+[('chin/chin-jaw-drop-incr',1.),('mouth/mouth-scale-horiz-incr',.8)],weight='min',neck=.45)
    S,C,E_,D,h_,M=parts6();sk=(.60,.575,.50);lin=(.32,.30,.245);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.4));skin(S,v,v2,hand+fore>.74,handcol(lin,H,.6));eyeball(E_,v,v2,CELLS,1.02);teeth(S,v,v2,col=(.46,.42,.30),jag=.5,gap=.22);tongue(S,v,v2,(.05,.02,.022))
    f=Face(sk,531);f.eyes(1.,(.09,.06,.06),1.4,1.4);f.lips((.22,.13,.11),.8,24,1.);f.nostrils();f.folds(1.);f.folds(.9);f.veins(.6,18,(.18,.14,.17));f.brows((.20,.19,.175),.7,6);f.scalp((.13,.125,.115),1078,.8);f.tears(.75,5,(.045,.035,.034),(60,190),(2,6))
    bx=(-3.8,3.8,y0+.2,ny+.5);cl=Cloth(bx,533,col=(.585,.505,.325));N_=cl.n;yy,xx=np.mgrid[0:N_,0:N_];wv=(np.sin(xx*1.05)*.5+np.sin(yy*1.05)*.5)*.10+cv2.resize(cl.r.normal(size=(N_//2,24)).astype(np.float32),(N_,N_))*.035+cv2.resize(cl.r.normal(size=(24,N_//2)).astype(np.float32),(N_,N_))*.035;cl.im*=(1+wv)[...,None]
    cl.line((.35,ny+.1),(-.25,yw+.9),(.40,.34,.20),6,0,.9);cl.line((0,ny-.3),(0,ny-1.6),(.40,.34,.20),3,1,.9);cl.damp(.26,(.50,.44,.32));cl.spots(56,(.26,.21,.12),.5,(8,80));cl.drips(50,(.36,.29,.17),.4,(0,.6),(90,420),(2,6))
    sf,_=topwear(C,v,H,cl,off=.20,amp=.13,cut=.7,rk=.13,sleeve=.86,wide=.08);rp,rq,rw,rs=robe(sf,yw+.5,y0+1.0,.72,24,112,.03,.30,9,5,-.18,legw=.88);dress(C,rp,rq,rw,cl);collar(C,v,H,li(.56,.48,.31),r0=.64,dr=.08,h=.16,gap=.30)
    # wide sleeves, a rope of straw instead of a belt, wrapped legs
    for s,sg in(('L',1),('R',-1)):
        a,b=jt(H,'fore'+s),jt(H,'hand'+s);d=(b-a);L_=np.linalg.norm(d);d/=L_;P=[];Wt=[];n1,m=7,26;dn_=np.array([0,-1.,0]);dn_-=d*(dn_@d);dn_/=max(.05,np.linalg.norm(dn_));sd=np.cross(d,dn_)
        for i in range(n1):
            t=i/(n1-1)
            for j in range(m): an=j/m*2*np.pi;r=.27+.24*t;dp=max(0,np.cos(an))*(1.25*t**1.2);P.append(a+d*(L_*(-.22+1.08*t))+dn_*(r*np.cos(an)+dp)+sd*r*.72*np.sin(an));Wt.append(bone('fore'+s)*(.85)+bone('arm'+s)*.15 if t<.4 else bone('fore'+s))
        q=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n1-1) for j in range(m)]);P=np.array(P);P=P+np.stack([0*P[:,0],0*P[:,0],.04*noise3(P,2.5,3)],1);nn=normals(P,quads(q));cn=P-(a+(P-a)@d[:,None]*d);q=q if (nn*cn).sum(1).mean()>0 else q[:,::-1];C.both(P,LO,np.array(Wt),li(.57,.49,.315)*(1+.20*noise3(P,2.6,4)+.05*np.sin(P[:,1]*50))[:,None],quads(q),k=.4)
    rope=lambda pts,r,wt,k=1.:[tube(C,[p+np.array([.55*r*np.cos(i*1.1+o),.55*r*np.sin(i*1.1+o),0]) for i,p in enumerate(pts)],r*.72,wt,li(.52,.42,.24)*k,5) for o in(0,np.pi)]
    rope([np.array(sf.at(yw+.62+.03*np.sin(a*2),a,.17)) for a in np.linspace(0,2*np.pi,61)],.085,bone('hips')*.6+bone('spine')*.4);k0=np.array(sf.at(yw+.60,.25,.20));rope([k0+np.array([.05*np.sin(t*4),-1.9*t,.10*np.sin(t*2)]) for t in np.linspace(0,1,24)],.070,bone('hips'),.9);rope([k0+np.array([.16+.05*np.sin(t*4+1),-1.4*t,.10*np.sin(t*2)]) for t in np.linspace(0,1,20)],.070,bone('hips'),.8)
    p,q,w=wear(v,None,(leg>.6)&(v[:,1]<y0+2.2)&(v[:,1]>y0+.35),lambda p:.10+.035*np.sin(p[:,1]*17),1,3);C.add(p,LO,w,li(.53,.45,.29)*(1+.26*np.sin(p[:,1]*17))[:,None],quads(q));shoe(C,v,li(.44,.35,.20),li(.30,.24,.13),.12,.35)
    # the mourning cap: a tall band of hemp over a rope of straw
    hd,hc,R_=heads(v);rope([hc+np.array([R_[0]*1.13*np.sin(a),.42*R_[1]+.06*np.cos(a),R_[2]*1.10*np.cos(a)-.02]) for a in np.linspace(0,2*np.pi,57)],.085,bone('head'));rope([hc+np.array([R_[0]*1.10*sg,.38*R_[1]-1.5*t,.05+.12*t]) for sg in(1,) for t in np.linspace(0,1,16)],.05,bone('head')*.7+bone('chest')*.3,.9);rope([hc+np.array([-R_[0]*1.10,.38*R_[1]-1.3*t,.05+.12*t]) for t in np.linspace(0,1,16)],.05,bone('head')*.7+bone('chest')*.3,.9)
    P=[];n1,m=9,21
    for i in range(n1):
        t=i/(n1-1);z_=1.16*np.cos(np.pi*t);yy_=.42+.98*np.sin(np.pi*t)**.62
        for j in range(m): u=j/(m-1)*2-1;P.append(hc+np.array([u*R_[0]*.80*(1-.10*np.sin(np.pi*t)),R_[1]*yy_-.10*(u*u)*np.sin(np.pi*t)+.05*(abs((u*3)%1-.5)<.16),R_[2]*z_]))
    P=np.array(P);q=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(n1-1) for j in range(m-1)]);nn=normals(P,quads(q));q=q if nn[:,1].mean()>0 else q[:,::-1];C.both(P,LO,np.tile(bone('head'),(len(P),1)),li(.60,.52,.34)*(1+.16*noise3(P,3,3)+.06*np.sin(P[:,0]*44)-.40*(np.abs((((P[:,0]-hc[0])/(R_[0]*.8))*3)%1-.5)<.10))[:,None],quads(q),k=.45)
    # the cloth over the face hangs from the rope
    P=[];n1,m=16,23
    for i in range(n1):
        t=i/(n1-1)
        for j in range(m): a=(j/(m-1)-.5)*2*1.02;r=1.13+.05*np.sin(a*9+1)*t+.04*np.sin(a*4)*t-.02*np.exp(-((t-.45)/.2)**2);P.append(hc+np.array([R_[0]*r*np.sin(a),R_[1]*(.44-1.95*t)+.05*np.sin(a*7)*(i==n1-1),R_[2]*(r*np.cos(a)+.10*np.exp(-(a/.22)**2)*np.exp(-((t-.36)/.12)**2)*1.4)]))
    P=np.array(P);q=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(n1-1) for j in range(m-1)]);nn=normals(P,quads(q));q=q if nn[:,2].mean()>0 else q[:,::-1];wt=np.tile(bone('head')*.95+bone('chest')*.05,(len(P),1));M.both(P,LO,wt,li(.60,.53,.36)*(1+.16*noise3(P,2.6,4)+.05*np.sin(P[:,0]*52)-.55*np.clip(noise3(P,1.5,7)*1.4-.1,0,1))[:,None],quads(q),k=.45)
    longhair(h_,v,H,solid_of(S,C),110,(1.2,2.6),97,.3,.15,(.05,.12),(.17,.165,.15),.04,.08,hl=1076,seg=10,tips=.12)
    return [S,C,E_,h_,M],v,H,(f.done(),f.normal(),eyepic(['milk','pin'],seed=99),cl.done()),1.72,dict(skin=dict(r=.55),hair=dict(r=.6))
def mk_dark():
    """the one that grows when one looks up at it"""
    v,v2,H=figure('male',{'young':.5,'old':.5},GAUNT+FING+two('armslegs/%s-hand-fingers-length-incr',1.)+two('eyes/%s-eye-scale-incr',2.2)+two('eyes/%s-eye-height2-incr',2.)+[('mouth/mouth-scale-horiz-incr',1.),('head/head-scale-vert-incr',.6)],SCREAM+[('mouth/mouth-scale-horiz-incr',1.2),('chin/chin-jaw-drop-incr',1.2)],weight='min',neck=1.5)
    S,C,E_,D,h_,M=parts6();sk=(.085,.088,.105);lin=(.030,.032,.040);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.7));skin(S,v,v2,hand+fore>.30,handcol(lin,H,.2));eyeball(E_,v,v2,CELLS,1.16);grin(D,S,v,v2,hw=120,rise=74,n=26,L=(15,14),open=(18,44),shut=(6.5,7.5),col=(.50,.49,.42),jag=.22,gap=.05,seed=31)
    f=Face(sk,541);f.eyes(1.,(.004,.004,.006),1.7,1.6);f.lips((.012,.010,.014),.9,26,.8);f.nostrils();f.folds(.9);f.veins(.7,34,(.020,.022,.036));f.scalp((.004,.004,.005),1100);u=np.clip(f.d/120,0,1.1);f.mix(np.exp(-((f.X-(1273-74*u**1.7))/10)**2)*(f.d<122),(.006,.004,.006),.9);f.mix(np.clip((f.d-96)/26,0,1),(.010,.010,.013),.9)
    bx=(-3.6,3.6,y0,ny+.4);cl=Cloth(bx,543,col=(.030,.031,.038));cl.spots(60,(.012,.012,.016),.6,(20,140));cl.drips(90,(.052,.054,.064),.4,(0,.7),(140,640),(2,8))
    sf,_=topwear(C,v,H,cl,off=.16,amp=.20,cut=.7,rk=.18,sleeve=.7,wide=.05)
    for k,(a_,g_,rg,fo) in enumerate(((1.4,.72,-1.5,.46),(.6,1.05,-1.2,.55))): rp,rq,rw,rs=robe(sf,yw+a_,y0+.3,g_,26,112,.02+.05*k,fo,10+3*k,5+k,rg,legw=.75);dress(C,rp,rq,rw,cl)
    # it frays upward like smoke
    g=np.random.default_rng(12);nz=H[B['neck']][2]
    for i in range(120):
        a=g.uniform(-np.pi,np.pi);y=g.uniform(yw-1.5,ny+.2);c=np.array(sf.at(max(y,yw+.4),a,.10)) if y>yw+.4 else np.array(sf.at(yw+.4,a,.35))-[0,yw+.4-y,0];L=g.uniform(.6,2.4);o=np.array([np.sin(a),0,np.cos(a)]);tube(C,[c,c+o*.12+[0,.30*L,0],c+o*(.18+.10*np.sin(i))+[.08*np.sin(i),.65*L,0],c+o*.10+[.16*np.sin(i),L,.10*np.cos(i)]],g.uniform(.010,.040),bone('chest') if y>yw else bone('hips'),(.016,.017,.022),3)
    longhair(h_,v,H,solid_of(S,C),330,(3.0,7.5),101,.0,.42,(.08,.20),(.009,.009,.011),.08,.12,hl=1100,seg=14,tips=.06,gap=(-.7,.7),stiff=.62);nails(S,v,(.010,.010,.012),.55)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['white','white'],seed=103),cl.done()),1.90,dict(skin=dict(r=.40))
def mk_mound():
    """the bride in the mound. Somebody has built on the place that was hers"""
    v,v2,H=figure('female',{'young':1.},GAUNT[:3]+FING+[('head/head-oval',.8),('mouth/mouth-scale-horiz-decr',.6)]+two('eyes/%s-eye-scale-incr',.9),SCREAM+[('chin/chin-jaw-drop-incr',1.1),('mouth/mouth-scale-horiz-incr',.7)],weight='min',neck=.70)
    S,C,E_,D,h_,M=parts6();sk=(.80,.775,.725);lin=(.46,.44,.40);yw,y0,ny=base(v,H)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.0));skin(S,v,v2,hand+fore>.70,handcol(lin,H,.75));eyeball(E_,v,v2,CELLS,1.03);teeth(S,v,v2,col=(.05,.04,.04),jag=.25);tongue(S,v,v2,(.05,.015,.02))
    f=Face(sk,551);f.eyes(.85,(.10,.05,.07),1.1,1.15);f.nostrils(.7);f.folds(.35);f.veins(.55,18,(.16,.14,.24));f.brows((.035,.030,.030),.85,2);f.scalp((.012,.011,.012),1098);f.mix(np.exp(-(((f.X-1273)/9)**2+(f.d/15)**2)**2),(.46,.03,.035),.95)
    for x_,y_,r_ in((1118,0,11),(1208,-66,11.5),(1208,66,11.5)): f.mix(np.clip((r_-np.hypot(f.X-x_,f.Y-y_))/1.6+.5,0,1),(.50,.030,.035),.95)
    f.cracks(6,.55,(.30,.27,.24),2.2,seeds=None);f.tears(.85,5,(.020,.014,.016),(70,210),(2,6));f.mix(np.clip(f.noise(26)*.7-.45,0,1)*np.clip((1140-f.X)/60,0,1),(.16,.11,.07),.8)
    bx=(-4.0,4.0,y0+.1,ny+.5);cl=Cloth(bx,553,col=(.42,.030,.036));N_=cl.n;yy,xx=np.mgrid[0:N_,0:N_]/N_;wx=(xx*2%1);X_=np.abs(bx[0]+(bx[1]-bx[0])*wx)
    flowers(cl,64,((.62,.44,.10),(.70,.62,.50),(.16,.34,.32),(.62,.20,.26)),(10,24),(.08,.24,.14),.92,seed=9,box=(0,1,.34,1));cl.line((.38,ny+.1),(-.28,yw+1.2),(.62,.44,.10),8,0,.95)
    for k,c in enumerate(((.62,.44,.09),(.07,.20,.36),(.55,.14,.10),(.62,.60,.54))): cl.mix(((X_>2.35+k*.30)&(X_<2.65+k*.30+(2 if k==3 else 0)))*1.,c,.92)
    cl.damp(.52,(.24,.18,.12));cl.spots(70,(.13,.090,.055),.7,(10,110));cl.spots(30,(.060,.042,.028),.7,(10,50))
    sf,_=topwear(C,v,H,cl,off=.18,amp=.12,cut=.7,rk=.12,sleeve=.8,wide=.06)
    rp,rq,rw,rs=robe(sf,yw+1.7,y0+.5,1.55,26,112,.04,.36,12,5,-.10,legw=.70);dress(C,rp,rq,rw,cl);collar(C,v,H,li(.74,.70,.62),r0=.60,dr=.06,h=.20,gap=.30);collar(C,v,H,li(.12,.30,.18),r0=.72,dr=.08,h=.10,gap=.34)
    for s in 'LR':   # sleeves like flags with coloured bands, white at the end
        a,b=jt(H,'arm'+s),jt(H,'hand'+s);e_=jt(H,'fore'+s);n1,m=12,28;P=[];Wt=[];co_=[]
        for i in range(n1):
            t=i/(n1-1);c=a+(e_-a)*min(1,t*2.0) if t<.5 else e_+(b-e_)*((t-.5)*2.25);d=(e_-a) if t<.5 else (b-e_);d=d/np.linalg.norm(d);dn_=np.array([0,-1.,0]);dn_-=d*(dn_@d);dn_/=max(.06,np.linalg.norm(dn_));sd=np.cross(d,dn_)
            for j in range(m): an=j/m*2*np.pi;r=.36+.20*t;dp=max(0,np.cos(an))*1.9*np.clip((t-.12)/.5,0,1)**1.1;P.append(c+dn_*(r*np.cos(an)+dp)+sd*r*.62*np.sin(an));k=np.clip((t-.38)/.24,0,1);Wt.append(bone('arm'+s)*(1-k)+bone('fore'+s)*k);co_.append([(.42,.03,.036),(.42,.03,.036),(.42,.03,.036),(.42,.03,.036),(.60,.43,.09),(.60,.43,.09),(.07,.20,.36),(.07,.20,.36),(.52,.13,.10),(.60,.43,.09),(.64,.61,.54),(.64,.61,.54)][i])
        q=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n1-1) for j in range(m)]);P=np.array(P);co_=np.array(co_)**2.2*(1+.20*noise3(P,2.4,4)-.80*np.clip(noise3(P,1.1,8)*1.3-.15,0,1))[:,None];nn=normals(P,quads(q));cn=np.concatenate([P[i*m:(i+1)*m]-P[i*m:(i+1)*m].mean(0) for i in range(n1)]);q=q if (nn*cn).sum(1).mean()>0 else q[:,::-1];C.both(P,LO,np.array(Wt),co_,quads(q),k=.4)
    # hair drawn back into a knot with a long pin, ribbons, and the little black crown
    hd,hc,R_=heads(v);longhair(h_,v,H,solid_of(S,C),230,(1.1,1.9),105,0.,.04,(.10,.18),(.012,.011,.012),.03,.02,hl=1098,g=(0,-.35,-1.),stiff=.55,seg=10,tips=.12);kn=hc+np.array([0,-.55*R_[1],-R_[2]*1.10]);bun(h_,v,H,kn,.46,(.014,.012,.013),7,76);tube(C,[kn+[-1.35,.05,0],kn+[0,0,0],kn+[1.35,.05,0]],.060,bone('head'),li(.70,.54,.20),7)
    for sg in(-1,1):
        p,q=ell(kn+[sg*1.38,.05,0],(.13,.11,.11),10,7);C.add(p,LO,bone('head'),li(.55,.12,.10),quads(q));P=[kn+np.array([sg*(1.10+.10*np.sin(t*3)),-.05-3.1*t,.25+.95*min(1,t*2.2)]) for t in np.linspace(0,1,14)];Pa=np.concatenate([[p_-[.13,0,0],p_+[.13,0,0]] for p_ in P]);q=np.array([[i*2,(i+1)*2,(i+1)*2+1,i*2+1] for i in range(13)]);C.both(Pa,LO,bone('head')*.5+bone('chest')*.5,li(.40,.05,.06)*(1+.3*noise3(Pa,2,3))[:,None],quads(q),k=.6)
    top=hc+np.array([0,R_[1]*.93,.16*R_[2]]);P=[];m=24
    for i,(r,h) in enumerate(((.42,0),(.56,.16),(.62,.36),(.60,.50),(.0,.56))):
        for j in range(m): a=j/m*2*np.pi;s=1/max(abs(np.cos(((a+np.pi/6)%(np.pi/3))-np.pi/6)),.2)*.92;P.append(top+np.array([r*s*np.sin(a),h,r*s*np.cos(a)]))
    q=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(4) for j in range(m)]);P=np.array(P);nn=normals(P,quads(q));cn=P-(top+[0,.2,0]);q=q if (nn*cn).sum(1).mean()>0 else q[:,::-1];C.add(P,LO,bone('head'),li(.05,.045,.055),quads(q))
    for i in range(6): a=i/6*2*np.pi;p,q=ell(top+[.56*np.sin(a),.30,.56*np.cos(a)],(.085,.085,.085),8,6);C.add(p,LO,bone('head'),(li(.62,.12,.10),li(.72,.70,.62),li(.16,.40,.34))[i%3],quads(q))
    for k in range(4): p,q=ell(top+[0,.62+k*.12,0],(.075-.008*k,)*3,8,6);C.add(p,LO,bone('head'),(li(.72,.70,.62),li(.60,.10,.09))[k%2],quads(q))
    for sg in(-1,1): tube(C,[top+[sg*.30,.40,.50],top+[sg*.34,.10,.78],top+[sg*.36,-.55,.74]],.020,bone('head'),li(.70,.54,.20),4)
    longhair(h_,v,H,solid_of(S,C),16,(2.6,4.6),107,.0,.9,(.02,.05),(.010,.009,.010),.05,.10,hl=1092,tips=.12,seg=11,gap=(-.2,.6));nails(S,v,(.05,.035,.025),.36)
    return [S,C,E_,h_],v,H,(f.done(),f.normal(),eyepic(['black','black'],seed=109),cl.done()),1.64,dict(skin=dict(r=.45))
def mk_last():
    """what the log on his shoulders has hidden: the face of the guardian himself, an old man of wood"""
    import ghosts as g0
    src=inspect.getsource(g0.mk_stalker).replace('def mk_stalker','def mk_last_');i=src.index('    # ---- the face:');j=src.index('    # hair that still grows out of the crown');k=src.index('    rr=np.random.default_rng(8);an=np.r_[');l=src.index('    # the cape:')
    src=src.replace("[],muscle='max'","[(p_,w_*.42) for p_,w_ in SCREAM],muscle='max'").replace("figure('male',{'young':.5,'old':.5}","figure('male',{'young':.12,'old':.88}").replace(";skin(C,v,v,(head+neck>.6)&(v[:,1]<ny+1.2),fl*.4)","").replace("fl=np.array([.155,.150,.125])","fl=np.array([.150,.092,.046])")
    i=src.index('    # ---- the face:');j=src.index('    # hair that still grows out of the crown');k=src.index('    rr=np.random.default_rng(8);an=np.r_[');l=src.index('    # the cape:')
    face_="""    hd=v[(head>.9)&(np.arange(len(v))<NB)];cy=(hd[:,1].min()+hd[:,1].max())/2+.25;cz=hd[:,2].mean()+.10;RX,HY=1.24,2.50;hc_=(hd.max(0)+hd.min(0))/2;R_=(hd.max(0)-hd.min(0))/2
    wood=(.46,.35,.235);skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),np.array(wood)**2.2*1.15,socket(.8));eyeball(E_,v,v2,CELLS,1.0);tongue(S,v,v2,(.05,.03,.022))
    f=Face(wood,601);gr=f.noise(150,.045)*.55+f.noise(330,.05)*.45;f.im*=(1+.17*gr)[...,None];f.mix(np.clip(f.noise(40,.06)*.7-.35,0,1),(.24,.165,.10),.75);f.mix(np.clip(f.noise(60,.08)*.8-.75,0,1),(.64,.52,.36),.6);f.h+=gr*1.0
    f.eyes(.55,(.16,.10,.06),1.0,1.0);f.lips((.30,.17,.115),.7,22,.5);f.nostrils(.7);f.folds(1.);f.folds(.9);f.folds(.8);f.brows((.60,.56,.48),.95,4,n=150,wd=3.4,ln=(7,14));f.cracks(9,.9,(.055,.035,.022),3.0);f.scalp((.20,.14,.09),1072,.5)
    for x0,l0 in((-34,.9),(27,.7),(58,.8),(-71,.6)): f.mix(np.exp(-((f.Y-x0-5*np.sin(f.X*.03+x0))/1.5)**2)*np.clip((f.X-1050)/20,0,1)*np.clip((1050+300*l0-f.X)/40,0,1),(.045,.028,.018),.9)
    f.mix(np.clip(f.noise(26)*.8-.35,0,1)*np.clip((f.X-1268)/50,0,1),(.17,.215,.10),.65)
"""
    hair_="""    longhair(h_,v,H,sol,260,(2.2,5.2),121,.0,.0,(.07,.16),(.42,.40,.36),.04,.07,hl=1068,seg=12,tips=.12)
    rr=np.random.default_rng(9);an=rr.uniform(-1.15,1.15,150);ch_=hc_+np.array([0,-R_[1]*.80,0]);strands_(h_,[[R_[0]*.80*np.sin(a),ch_[1]+.30*abs(a)+rr.uniform(-.05,.10),hc_[2]+R_[2]*(.92*np.cos(a*.9))] for a in an],[[np.sin(a)*.35,-1,.55*np.cos(a)] for a in an],(1.1,2.7),(.06,.13),(.44,.42,.37),11,8,.55,.09,bone('head')*.75+bone('chest')*.25,.04);an=rr.choice((-1,1),70)*rr.uniform(.10,.50,70);strands_(h_,[[R_[0]*a*1.0,hc_[1]-R_[1]*.40+rr.uniform(-.03,.03),hc_[2]+R_[2]*(1.05-.5*a*a)] for a in an],[[np.sign(a)*1.1,-.55,.30] for a in an],(.7,1.5),(.04,.09),(.46,.44,.39),12,7,.62,.06,bone('head'),.04)
"""
    src=src[:i]+face_+src[j:k]+hair_+src[l:]
    m=src.index('    return [S,C,E_,h_,Z]');src=src[:m]+"    return [S,C,E_,h_,Z],v,H,(f.done(),f.normal(),eyepic(['yellow','yellow'],seed=123),cl.done()),2.12,dict(skin=dict(r=.80),hair=dict(r=.7),straw=dict(map='hr_wet.webp',r=.95,cut=1)),{'pts':{'lamp':lp}},cy+HY*.9\n"
    ns=dict(g0.__dict__);ns.update({n:x for n,x in globals().items() if not n.startswith('__')});exec(src,ns);return ns['mk_last_']()
if __name__=='__main__':
    _g.__dict__.update({k:x for k,x in globals().items() if k.startswith('mk_')})
    for k in lib._a: _g.make(k)
