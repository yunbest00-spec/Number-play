# people of the story and the things they need: pupils, a teacher, a metalgon child, sleep tower, light pillar. run after cars.py
import sys;sys.path[:0]=['p3','.']
_t=sys.argv[1:];sys.argv=sys.argv[:1]+['none']
exec(open('p3/cars.py').read())
SKIN=(176,208,248)
def soft_tile(w,h,c,seed=1,top=1.12,bot=.72):
    y=np.linspace(top,bot,h)[:,None,None];t=np.clip(np.full((h,w,3),c,np.float32)*y,0,250).astype(np.uint8);return t
def headtile(hair,iris,hairline=.40,fringe=1,glass=0):
    # half a face: the left edge is the middle of the face, the lathe mirrors it
    W,Ht=360,240;t=soft_tile(W,Ht,SKIN,1,1.06,.86)
    ey=132;ex=52
    cv2.ellipse(t,(ex,ey),(17,24),0,0,360,(250,250,250),-1,cv2.LINE_AA);cv2.ellipse(t,(ex-1,ey+2),(12,20),0,0,360,iris,-1,cv2.LINE_AA);cv2.ellipse(t,(ex-1,ey+4),(7,12),0,0,360,(24,18,20),-1,cv2.LINE_AA);cv2.circle(t,(ex-5,ey-7),6,(255,255,255),-1,cv2.LINE_AA)
    cv2.ellipse(t,(ex,ey-2),(19,25),0,198,342,(30,24,28),5,cv2.LINE_AA);cv2.line(t,(ex-16,ey-36),(ex+16,ey-39),tuple(int(v*.6) for v in hair),6,cv2.LINE_AA)
    cv2.ellipse(t,(ex+20,ey+34),(15,8),0,0,360,(150,160,246),-1,cv2.LINE_AA);cv2.ellipse(t,(0,ey+44),(15,9),0,0,180,(70,60,150),-1,cv2.LINE_AA);cv2.ellipse(t,(0,ey+18),(4,3),0,0,360,(140,170,226),-1,cv2.LINE_AA)
    if glass:cv2.circle(t,(ex,ey),29,(50,40,40),4,cv2.LINE_AA);cv2.line(t,(0,ey-6),(ex-28,ey-4),(50,40,40),4,cv2.LINE_AA);cv2.line(t,(ex+28,ey-6),(ex+90,ey-14),(50,40,40),4,cv2.LINE_AA)
    pts=[(0,0),(W,0),(W,Ht)]+[(W-60,Ht)]+[(150,Ht-60),(118,150),(104,96)]
    if fringe:pts+=[(84,int(Ht*hairline)+4),(66,int(Ht*hairline)-12),(48,int(Ht*hairline)+8),(28,int(Ht*hairline)-10),(10,int(Ht*hairline)+6),(0,int(Ht*hairline)-4)]
    else:pts+=[(70,int(Ht*.30)),(0,int(Ht*.26))]
    m=np.zeros((Ht,W),np.uint8);cv2.fillPoly(m,[np.array(pts,np.int32)],255,cv2.LINE_AA);ht=soft_tile(W,Ht,hair,2,1.5,.7);r=RS(5)
    for _ in range(46):x=r.randint(0,W);cv2.line(ht,(x,0),(x+r.randint(-14,14),Ht),tuple(int(min(250,v*(.8 if r.rand()<.5 else 1.35))) for v in hair),2,cv2.LINE_AA)
    a=(m/255.)[...,None];t=(t*(1-a)+ht*a).astype(np.uint8);cv2.polylines(t,[np.array(pts[3:],np.int32)],False,tuple(int(v*.45) for v in hair),3,cv2.LINE_AA);return t
def person(K,n,hair,iris,top,pants,shoe,H=300,bag=None,girl=0,teacher=0,arms='down',stripe=None,cap=None,long=0,coat=None,glass=0):
    k=H/300;P=[];L=lambda a,*b,off=(0,0,0),r=('y',0),**kw:(K.lathe(f'{n}{a}',*b,**kw),turn(K,f'{n}{a}',r[0],r[1],off=tuple(v*k for v in off)),P.append(f'{n}{a}'))
    hd=headtile(hair,iris,glass=glass,fringe=1);hr=46 if not teacher else 40;hy=206 if not teacher else 214
    L('hd',hd,96*k,[(0,8*k),(.08,24*k),(.22,(hr-6)*k),(.42,hr*k),(.62,(hr+1)*k),(.82,(hr-8)*k),(.94,22*k),(1,4*k)],rep=1,seg=22,ell=(1,.96),off=(0,hy-10,0))
    if girl:
        ht=soft_tile(60,60,hair,3,1.3,.7)
        for q in(-1,1):L(f'pt{q}',ht,70*k,[(0,6*k),(.3,17*k),(.7,15*k),(1,3*k)],seg=10,off=(q*50,hy-20,-14),r=('z',q*14))
        for q in(-1,1):L(f'pb{q}',soft_tile(20,20,(90,90,250)),12*k,[(0,12*k),(1,12*k)],seg=8,off=(q*47,hy+44,-12))
    elif cap is None:L('hr',soft_tile(80,60,hair,3,1.3,.8),40*k,[(0,(hr+4)*k),(.5,(hr-4)*k),(.85,24*k),(1,6*k)],seg=16,off=(0,hy+44,-3))
    if long:L('lh',soft_tile(100,80,hair,3,1.2,.7),104*k,[(0,20*k),(.12,40*k),(.6,46*k),(1,40*k)],seg=14,ell=(1.02,.62),off=(0,hy-52,-20))
    if cap is not None:
        ct=soft_tile(120,70,cap,3,1.35,.85);cv2.rectangle(ct,(0,58),(120,70),(240,240,240),-1);L('cp',ct,50*k,[(0,(hr+6)*k),(.35,(hr+6)*k),(.7,(hr-6)*k),(.92,22*k),(1,5*k)],rep=2,seg=20,off=(0,hy+48,-2));K.box(f'{n}vz',(74*k,6*k,44*k),soft_tile(40,40,tuple(int(v*.75) for v in cap)),bv=.35);turn(K,f'{n}vz','x',9,off=(0,(hy+52)*k,58*k));P.append(f'{n}vz')
        stt=np.zeros((60,60,4),np.uint8);sp=[(30+26*np.cos(-np.pi/2+i*np.pi/5)*(1 if i%2==0 else .45),30+26*np.sin(-np.pi/2+i*np.pi/5)*(1 if i%2==0 else .45)) for i in range(10)];cv2.fillPoly(stt,[np.array(sp,np.int32)],(60,210,255,255));K.cut(f'{n}st',stt,None,(30,30),k=.5*k,d=4,r=.3,step=6);turn(K,f'{n}st','x',-12,off=(0,(hy+72)*k,47*k));P.append(f'{n}st')
    L('nk',soft_tile(20,20,SKIN,1,.8,.7),20*k,[(0,13*k),(1,13*k)],seg=8,off=(0,hy-22,0))
    tt=soft_tile(200,110,top,2,1.12,.74)
    if stripe is not None:cv2.rectangle(tt,(0,46),(200,66),stripe,-1)
    cv2.line(tt,(0,0),(0,110),tuple(int(v*.5) for v in top),4)
    bw=32 if not teacher else 36
    L('bd',tt,(84 if not teacher else 98)*k,[(0,(bw+3)*k),(.1,(bw+2)*k),(.5,(bw-1)*k),(.8,(bw+1)*k),(.94,(bw-8)*k),(1,14*k)],rep=1,seg=16,ell=(1.05,.74),off=(0,(hy-14)-(84 if not teacher else 98)-2,0))
    if coat is not None:L('ct',soft_tile(160,90,coat,2,1.1,.8),64*k,[(0,46*k),(.5,40*k),(1,36*k)],rep=1,seg=16,ell=(1.05,.8),off=(0,(hy-14)-98-54,0))
    leg=hy-14-(84 if not teacher else 98)
    if girl or teacher==2:L('sk',soft_tile(120,60,pants,2,1.1,.7),46*k,[(0,44*k),(.8,33*k),(1,31*k)],seg=16,ell=(1.05,.86),off=(0,leg-34,0))
    for q in(-1,1):
        L(f'lg{q}',soft_tile(40,80,SKIN if girl else pants,2,1.05,.7),(leg-12)*k,[(0,12*k),(.5,13*k),(1,16*k)],seg=10,off=(q*17,10,0));K.box(f'{n}sh{q}',(26*k,16*k,44*k),soft_tile(30,30,shoe),bv=.3,off=(q*17*k,8*k,7*k));P.append(f'{n}sh{q}')
        if arms=='up':L(f'ar{q}',soft_tile(40,70,top,2,1.05,.8),62*k,[(0,5*k),(.08,12*k),(1,10*k)],seg=10,off=(q*34,hy-34,0),r=('z',-q*150 if 0 else -q*28));L(f'hn{q}',soft_tile(20,20,SKIN),20*k,[(0,8*k),(.5,11*k),(1,5*k)],seg=8,off=(q*62,hy+20,0))
        else:L(f'ar{q}',soft_tile(40,70,top,2,1.05,.8),68*k,[(0,10*k),(.86,13*k),(.97,9*k),(1,2*k)],seg=10,off=(q*(bw+14),hy-34-62,0),r=('z',q*9));L(f'hn{q}',soft_tile(20,20,SKIN,1,.95,.8),20*k,[(0,6*k),(.5,11*k),(1,7*k)],seg=8,off=(q*(bw+18),hy-34-78,2))
    if bag:K.box(f'{n}bg',(60*k,70*k,30*k),soft_tile(60,60,bag,3,1.1,.7),bv=.3,off=(0,(hy-58)*k,-36*k));P.append(f'{n}bg')
    merge(K,n,P)
if 1:
    K=Kit('v_town',300,W=1024)
    person(K,'boy',(40,34,40),(90,60,40),(220,120,50),(70,54,46),(240,240,240),bag=(50,60,220),stripe=(240,240,240))
    person(K,'girl',(34,54,96),(50,90,60),(90,190,250),(170,80,110),(80,70,220),girl=1,bag=(200,120,230))
    person(K,'boy2',(30,60,110),(60,70,70),(80,180,90),(110,80,60),(60,60,60),arms='up',stripe=(60,220,250))
    person(K,'teach',(40,56,92),(70,80,60),(170,150,240),(110,70,80),(60,50,120),H=364,teacher=2,long=1)
    person(K,'dad',(40,36,40),(60,60,60),(238,236,232),(70,58,52),(40,36,36),H=384,teacher=1,coat=(238,236,232),glass=1)
    person(K,'hero',(34,34,46),(120,70,40),(200,96,40),(74,56,48),(240,240,240),cap=(196,92,36),bag=(40,150,250),stripe=(250,250,250))
    # a child of the metalgon star: small, round, one big light for a face
    def mk():
        P=[];A=(150,120,130);st=plate(120,100,A,4,1,1,24)
        fc=soft_tile(240,120,(120,96,104),1,1.2,.7);cv2.circle(fc,(0,64),40,(30,22,26),-1,cv2.LINE_AA);cv2.circle(fc,(0,64),31,(240,220,120),-1,cv2.LINE_AA);cv2.circle(fc,(0,64),20,(255,250,220),-1,cv2.LINE_AA);cv2.circle(fc,(0,64),44,(210,190,196),4,cv2.LINE_AA)
        for n,a in(('hd',(fc,84,[(0,14),(.12,36),(.35,50),(.65,50),(.88,32),(1,8)])),):K.lathe('mk'+n,*a,rep=1,seg=20,ell=(1,.94),caps=(dome(),dome()));turn(K,'mk'+n,'y',0,off=(0,122,0));P.append('mk'+n)
        for q in(-1,1):
            K.lathe(f'mke{q}',st,16,[(0,17),(1,12)],seg=12,axis='x',caps=(dome(),dome()));turn(K,f'mke{q}','x',0,off=(q*54-8,164,0));P.append(f'mke{q}')
            K.box(f'mka{q}',(18,56,18),st,bv=.25,off=(q*44,84,4));K.box(f'mkh{q}',(24,20,26),soft_tile(30,30,(90,72,80)),bv=.3,off=(q*46,50,8));K.box(f'mkl{q}',(24,44,26),st,bv=.25,off=(q*18,30,0));K.box(f'mkf{q}',(30,16,46),soft_tile(30,30,(90,72,80)),bv=.3,off=(q*18,8,8));P+=[f'mka{q}',f'mkh{q}',f'mkl{q}',f'mkf{q}']
        ch=plate(100,90,A,6,1,1,0);cv2.circle(ch,(50,42),15,(40,30,34),-1,cv2.LINE_AA);cv2.circle(ch,(50,42),10,(130,110,90),-1,cv2.LINE_AA);K.box('mkb',(64,66,44),ch,B=st,S=st,U=st,bv=.22,off=(0,88,0),taper=(.92,.92));P.append('mkb');merge(K,'mkid',P)
    mk()
    # the machine that keeps people asleep: black spire, violet rings, a lamp full of stolen warmth
    def tower():
        P=[];D=(64,48,56);V=(230,90,190);b=plate(200,120,D,7,1,1,30)
        def l(n,*a,off=0,**k):K.lathe('tw'+n,*a,**k);turn(K,'tw'+n,'y',0,off=(0,off,0));P.append('tw'+n)
        l('b',b,46,[(0,150),(.7,138),(1,104)],rep=3,seg=12,off=0);ring=np.full((30,200,3),V,np.uint8);ring[:6]=(255,190,240);l('r0',ring,14,[(0,108),(1,104)],rep=2,seg=20,off=46);sp=rings(200,260,[D,(90,68,80),D,V,D,(90,68,80),D]);l('s',sp,330,[(0,92),(.15,66),(.55,48),(.85,40),(1,46)],rep=2,seg=8,off=56)
        l('r1',ring,16,[(0,70),(1,70)],rep=2,seg=20,off=196);l('r2',ring,16,[(0,60),(1,60)],rep=2,seg=20,off=290);lamp=soft_tile(80,80,(120,190,255),1,1.4,1.0);l('lm',lamp,96,[(0,30),(.25,54),(.6,56),(1,8)],rep=2,seg=16,off=388)
        for i in range(4):
            a=i*90;K.box(f'twc{i}',(26,190,34),soft_tile(40,80,D,3,1.3,.7),bv=.2,taper=(.3,.3));turn(K,f'twc{i}','z',-16,off=(66,428,0));turn(K,f'twc{i}','y',a);P.append(f'twc{i}');K.box(f'twf{i}',(110,40,40),b,bv=.2,off=(150,20,0));turn(K,f'twf{i}','y',a);P.append(f'twf{i}')
        merge(K,'tower',P)
    tower()
    # the shield post the pupils hide behind, and the pillar of light
    def post():
        P=[];b=plate(120,90,(160,110,60),7,1,1,30);K.lathe('psb',b,40,[(0,90),(.6,84),(1,56)],rep=2,seg=12,caps=(None,dome()));turn(K,'psb','y',0);P.append('psb');K.lathe('pss',rings(100,120,[WHT,(210,130,60),WHT,(210,130,60)]),150,[(0,40),(.5,28),(1,34)],rep=2,seg=12);turn(K,'pss','y',0,off=(0,36,0));P.append('pss');K.lathe('psl',soft_tile(80,80,(255,220,130),1,1.3,1.0),84,[(0,26),(.3,48),(.7,48),(1,14)],rep=2,seg=16);turn(K,'psl','y',0,off=(0,184,0));P.append('psl');merge(K,'post',P)
    post()
    E=[[n,'body',0,0,0] for n in('boy','girl','boy2','teach','dad','hero','mkid','tower','post')]
    for q in E:K.put(q[0],q[0],q[0])
    finish(K,520,620,E)
