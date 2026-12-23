import sys;sys.path[:0]=['p3','.']
from kit import *
from PIL import Image as PI
circ=lambda x,y,r,n=28:[(x+np.cos(a)*r,y+np.sin(a)*r) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
def human(b):
    B=[['pel',None,0,b['hipY'],0],['spine','pel',0,b['spine'],0],['chest','spine',0,b['chest'],0],['head','chest',0,b['neck'],b.get('neckZ',0)]]
    for s,k in(('R',-1),('L',1)):B+=[['sh'+s,'chest',k*b['shX'],b['shY'],b.get('shZ',0)],['sp'+s,'chest',k*b['shX'],b['shY'],b.get('shZ',0)],['el'+s,'sh'+s,0,-b['ua'],0],['wr'+s,'el'+s,0,-b['fa'],0],['hip'+s,'pel',k*b['hipX'],b['hipO'],0],['kn'+s,'hip'+s,0,-b['th'],0],['an'+s,'kn'+s,0,-b['sh'],0]]
    return B
dr=src('e_drone');sc=src('e_scorp');bt=src('e_beetle');gr=src('e_gorilla');rh=src('e_rhino');bs=src('e_boss');fk=src('fork_full',1);mt=src('e_mantis')
# the watching eye: ball turned so that the lens looks straight ahead
def eyeback():
    B=cv2.GaussianBlur(calm(bleed(dr[:,:,:3],dr[...,3])),(0,0),6);return B
BALL=circ(198,178,127);EB=eyeback()
# single leg with knee, scorpion blades
LEG=[(372,318),(380,300),(420,262),(425,248),(445,246),(455,262),(470,268),(515,320),(530,335),(548,395),(540,399),(520,365),(508,345),(495,330),(462,290),(452,282),(430,285),(400,305),(385,317)]
FL=[(304,208),(326,207),(327,245),(326,256),(348,286),(344,291),(325,275),(310,255),(304,235)];FR=[(386,210),(402,203),(413,248),(409,268),(396,283),(386,288),(383,283),(398,262),(396,242)]
DOME=[(116,112),(122,85),(140,55),(175,25),(220,6),(262,2),(300,10),(345,30),(385,65),(405,100),(412,135),(405,160),(385,150),(355,152),(330,160),(300,170),(270,162),(235,165),(205,165),(170,150),(135,140)]
if 1:# ---- spider
    K=Kit('spider',190)
    K.cut('ball',dr,BALL,(198,178),k=.50,d=127*.50,r=.5,step=20,back=EB,tk=.72,bk=.5)
    K.cut('dome',bt,DOME,(264,110),k=.62,d=92,b=92,r=.62,step=18,tk=.72,bk=.6)
    K.cut('leg',sc,LEG,(380,308),k=1.0,d=11,r=.6,step=9,tk=.95,bk=.5)
    K.cut('fl',bt,FL,(316,212),k=1.0,d=10,r=.6,step=8);K.cut('fr',bt,FR,(394,210),k=1.0,d=10,r=.6,step=8)
    K.bone('body',None,0,96,20);K.bone('eye','body',0,4,26,0,17,0);K.bone('ab','body',0,34,-78,-24,0,0)
    for i,a in enumerate((52,17,-18,-52)):
        for s in(1,-1):K.bone(f'l{i}{"L" if s>0 else "R"}','body',s*30*np.cos(np.radians(a)),-4,30*np.sin(np.radians(a))-10,0,-a if s>0 else a-180,0)
    K.bone('fL','eye',26,-40,34,-18,-17,6);K.bone('fR','eye',-26,-40,34,-18,-17,-6)
    K.put('eye','ball','eye');K.put('ab','dome','ab')
    for i in range(4):
        for s in'LR':K.put('leg','leg',f'l{i}{s}')
    K.put('fg','fr','fL');K.put('fg','fl','fR')
    K.save(kit=1,box=[235,250,95])
if 1:# ---- winged raider
    # wing: arm blade, three fans of torn sail, finger blades
    W,H=470,360;C=np.zeros((H,W,4),np.uint8)
    def stamp(art,pl,pv,at,rot,k=1.,dark=1.):
        m=(poly(art.shape[:2],pl)&(art[...,3]>90)).astype(np.uint8)*255;R=cv2.getRotationMatrix2D((float(pv[0]),float(pv[1])),-rot,k);R[:,2]+=(at[0]-pv[0],at[1]-pv[1]);F=bleed(art[:,:,:3],art[...,3]);t=cv2.warpAffine(F,R,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(m,R,(W,H))[...,None]/255.;C[:,:,:3]=np.clip(C[:,:,:3]*(1-a)+t*dark*a,0,255).astype(np.uint8);C[...,3]=np.maximum(C[...,3],(a[...,0]*255).astype(np.uint8))
    SAIL=[(300,262),(318,285),(350,330),(390,395),(410,440),(415,462),(402,448),(395,440),(385,445),(382,475),(365,455),(340,445),(330,420),(328,385),(320,345),(305,320),(298,290)]
    bs2=bs.copy();hh=cv2.cvtColor(bs2[:,:,:3],cv2.COLOR_BGR2HSV).astype(np.float32);hh[...,2]=np.clip(hh[...,2]*1.35+16,0,255);bs2[:,:,:3]=cv2.cvtColor(hh.astype(np.uint8),cv2.COLOR_HSV2BGR)
    BLADE=[(290,106),(300,92),(378,1),(392,1),(388,18),(330,88),(322,105),(308,118),(296,116)]
    wr=(178,52)
    for rot,k in((62,1.18),(34,1.30),(4,1.42),(-26,1.50),(-50,1.56)):stamp(bs2,SAIL,(302,266),wr,rot,k)
    stamp(bs2,SAIL,(302,266),(70,84),40,1.05,.9)
    for rot,k in((118,1.35),(152,1.30),(186,1.05)):stamp(dr,BLADE,(300,108),wr,rot-28,k*1.28)
    stamp(dr,BLADE,(300,108),(18,120),27,1.42)
    stamp(bt,FR,(394,210),(182,50),150,.8)
    cv2.imwrite('/tmp/wing.png',C)
    def lit(I,k,a=0):
        J=I.copy();f=J[:,:,:3].astype(np.float32);J[:,:,:3]=np.clip(255*(f/255)**.8*k+a,0,255).astype(np.uint8);return J
    gb=lit(gr,1.22);rb=lit(rh,1.12);K=Kit('bat',240)
    K.cut('wing',C,None,(18,120),k=.62,d=5,r=.5,step=20,tk=.62,bk=.8)
    K.cut('chest',gb,[(196,175),(225,150),(262,165),(300,165),(345,150),(345,190),(318,232),(285,262),(240,268),(205,235)],(270,205),k=.86,d=46,b=50,r=.6,step=13,tk=.9,bk=.6)
    K.cut('head',gb,[(250,85),(258,48),(280,30),(305,28),(326,42),(332,80),(330,125),(318,148),(290,156),(272,140),(262,120)],(292,150),k=1.22,d=62,b=58,r=.7,step=11,tk=1.1)
    K.cut('ear',rb,[(8,170),(10,120),(15,105),(24,112),(40,160),(58,196),(48,214),(25,214),(12,200)],(32,205),k=.80,rot=0,d=14,r=.6,step=5)
    K.cut('foot',sc,[(270,392),(300,385),(355,352),(378,400),(372,462),(312,505),(202,508),(215,480),(250,470),(285,440)],(355,380),k=.34,d=12,r=.6,step=14,tk=.6)
    K.bone('body',None,0,0,0,12,0,0);K.bone('head','body',0,24,24);K.bone('wL','body',34,22,-14,0,0,0);K.bone('wR','body',-34,22,-14,0,180,0)
    K.bone('eL','head',30,134,-8,-8,180,-30);K.bone('eR','head',-30,134,-8,-8,0,30);K.bone('fL','body',20,-44,6,30,90,0);K.bone('fR','body',-20,-44,6,30,90,0)
    K.put('wing','wing','wL');K.put('wing','wing','wR');K.put('chest','chest','body');K.put('head','head','head');K.put('ear','ear','eL');K.put('ear','ear','eR');K.put('foot','foot','fL');K.put('foot','foot','fR')
    K.save(kit=1,box=[330,300,250])
if 1:# ---- burrowing worm: barrels of the scorpion tail
    seg=quad(sc,[(393,104),(449,96),(444,172),(390,162)],72,96);K=Kit('worm',420)
    K.lathe('seg',seg,64,[(-.10,30),(.08,34),(.16,46),(.24,53),(.60,56),(.86,52),(.96,42),(1.04,30)],rep=2,seg=16,ell=(1,.94))
    K.cut('head',bt,[(300,190),(318,160),(355,151),(388,160),(402,185),(402,205),(386,215),(372,228),(365,235),(358,228),(345,236),(335,225),(318,212),(302,206)],(352,196),k=1.28,d=56,b=64,r=.62,step=10,tk=1.2,bk=.6)
    K.cut('fl',bt,FL,(316,212),k=1.35,d=14,r=.6,step=8);K.cut('fr',bt,FR,(394,210),k=1.35,d=14,r=.6,step=8)
    K.cut('fin',rh,[(8,170),(10,120),(14,103),(24,112),(40,160),(58,196),(48,214),(25,214),(12,200)],(32,205),k=.50,d=9,r=.6,step=5)
    K.bone('s0',None,0,-10,0)
    for i in range(1,7):K.bone(f's{i}',f's{i-1}',0,62,0)
    K.bone('head','s6',0,62,10);K.bone('fL','head',46,-22,34,0,0,0);K.bone('fR','head',-46,-22,34,0,0,0)
    for i in(1,2,3,4,5,6):K.bone(f'f{i}',f's{i}',0,40,-46,-62,90,0)
    for i in range(7):K.put('seg','seg',f's{i}')
    K.put('head','head','head');K.put('fg','fr','fL');K.put('fg','fl','fR')
    for i in(1,2,3,4,5,6):K.put('fin','fin',f'f{i}')
    K.save(kit=1,box=[360,560,190])
if 1:# ---- spiked wheel
    tread=quad(fk,[(50,498),(134,498),(112,548),(30,546)],84,84);K=Kit('wheel',270)
    # flank: ring of armour plates around the lens
    S=200;yy,xx=np.mgrid[0:S,0:S].astype(np.float32);dx,dy=xx-S/2+.5,yy-S/2+.5;rr=np.hypot(dx,dy)/(S/2);an=(np.arctan2(dy,dx)/(2*np.pi)+1)%1;strip=quad(rh,[(248,100),(352,92),(362,212),(240,222)],100,100);u=(an*10)%2;u=np.where(u>1,2-u,u)
    ring=cv2.remap(strip,(u*98).astype(np.float32),((1-(rr-.52)/.36).clip(0,1)*98).astype(np.float32),cv2.INTER_LINEAR);D=np.zeros((S,S,3),np.float32);D[:]=(46,40,42)
    D=np.where(((rr>.52)&(rr<.88))[...,None],ring,D);D=np.where(((rr>=.88))[...,None],np.array([58,52,54])*(1+.5*np.cos(an*2*np.pi*20))[...,None],D)
    for a in range(10):q=2*np.pi*(a+.0)/10;cv2.line(D,(int(S/2+np.cos(q)*S*.265),int(S/2+np.sin(q)*S*.265)),(int(S/2+np.cos(q)*S*.44),int(S/2+np.sin(q)*S*.44)),(14,10,16),3,cv2.LINE_AA)
    for r,c,t in((.525,(18,14,20),4),(.88,(20,16,22),4),(.90,(150,140,150),1)):cv2.circle(D,(S//2,S//2),int(r*S/2),c,t,cv2.LINE_AA)
    e=cv2.resize(dr[171-52:171+52,160-52:160+52,:3],(106,106),interpolation=cv2.INTER_CUBIC);m=np.hypot(*np.mgrid[-52.5:53.5,-52.5:53.5])<51;o=S//2-53;D[o:o+106,o:o+106]=np.where(m[...,None],e,D[o:o+106,o:o+106]);D=D.clip(0,255).astype(np.uint8);cv2.imwrite('/tmp/hub.png',D)
    K.lathe('tire',tread,76,[(0,84),(.10,95),(.24,100),(.76,100),(.90,95),(1,84)],rep=6,seg=36,axis='x',caps=(D,D),off=-38,v=[0,.1,.24,.76,.9,1])
    K.cut('horn',bs,[(162,4),(176,24),(196,44),(212,60),(226,78),(214,80),(196,66),(180,56),(168,34)],(222,78),k=.0001 if 0 else .9,rot=0,d=8,r=.6,step=9)
    K.cut('spk',rh,[(8,170),(10,120),(14,103),(24,112),(40,160),(58,196),(48,214),(25,214),(12,200)],(32,206),k=.62,d=16,b=16,r=.55,step=5)
    K.bone('ax',None,0,134,0);K.bone('body','ax')
    for i in range(8):a=i*45;K.bone(f'k{i}','body',0,np.cos(np.radians(a))*92,np.sin(np.radians(a))*92,a,0,0)
    K.put('tire','tire','body')
    for i in range(8):K.put('spk','spk',f'k{i}')
    del K.m['horn'];K.save(kit=1,box=[165,300,70])
if 1:# ---- siege tank
    tread=quad(fk,[(50,498),(134,498),(112,548),(30,546)],84,84);side=quad(fk,[(118,500),(188,505),(188,574),(118,580)],150,72);K=Kit('tank',230)
    sd=cv2.addWeighted(side,.9,np.full_like(side,24),.1,0)
    # flank with road wheels
    for x in(24,58,92,126):
        w=cv2.resize(fk[534:566,172:192,:3],(34,34));cv2.circle(sd,(x,40),17,(20,18,20),-1,cv2.LINE_AA);cv2.circle(sd,(x,40),14,(96,88,92),-1,cv2.LINE_AA);cv2.circle(sd,(x,40),10,(52,46,50),-1,cv2.LINE_AA);cv2.circle(sd,(x,40),4,(150,140,146),-1,cv2.LINE_AA)
    cv2.rectangle(sd,(0,0),(149,16),(58,50,56),-1);cv2.line(sd,(0,17),(149,17),(18,14,18),2)
    K.track('trk',tread,sd,58,78,232,rep=7)
    front=quad(gr,[(222,178),(326,176),(320,234),(236,238)],140,80);top=quad(rh,[(176,20),(262,24),(300,84),(214,92)],120,120);flank=quad(rh,[(250,120),(350,112),(362,212),(246,218)],140,90)
    K.box('hull',(120,66,196),front,None,flank,top,bv=.22,off=(0,0,0),taper=(.86,.86))
    K.box('skirt',(52,16,210),top[:60],None,flank[:40],top,bv=.4)
    K.cut('ball',dr,BALL,(198,178),k=.56,d=127*.56,r=.5,step=20,back=EB,tk=.72,bk=.5)
    can=quad(bs,[(140,58),(168,53),(180,88),(156,97)],40,72);cap=quad(bs,[(140,40),(166,37),(168,52),(139,57)],40,24);pipe=np.vstack([cap,can])
    K.lathe('gun',pipe,128,[(0,17),(.12,20),(.16,24),(.70,22),(.74,27),(.98,27),(1,19)],rep=2,seg=12,axis='z',caps=(None,np.full((20,20,3),20,np.uint8)))
    K.bone('body',None,0,0,0);K.bone('hull','body',0,82,0);K.bone('tL','body',86,0,0);K.bone('tR','body',-86,0,0);K.bone('sL','body',86,86,0);K.bone('sR','body',-86,86,0);K.bone('tur','hull',0,66,-16);K.bone('eye','tur',0,0,0,0,17,0);K.bone('gL','tur',70,8,-10);K.bone('gR','tur',-70,8,-10)
    K.put('trk','trk','tL');K.put('trk','trk','tR');K.put('sk','skirt','sL');K.put('sk','skirt','sR');K.put('hull','hull','hull');K.put('eye','ball','eye');K.put('gun','gun','gL');K.put('gun','gun','gR')
    K.save(kit=1,box=[230,260,110])
if 1:# ---- foot soldier: same skeleton as the heroes
    K=Kit('troop',330);AR=[(45,278),(75,262),(125,285),(160,300),(166,400),(128,425),(100,420),(75,380),(50,322)]
    K.cut('chest',gr,[(196,175),(225,140),(262,150),(300,150),(345,140),(348,190),(318,232),(285,262),(240,268),(205,235)],(272,262),k=.98,d=54,b=52,r=.55,step=14,bk=.6)
    K.cut('pel',bs,[(136,206),(160,214),(196,208),(240,212),(236,250),(216,286),(192,300),(172,284),(150,246)],(190,232),k=.78,d=36,b=36,r=.6,step=12,bk=.6)
    K.cut('ball',dr,BALL,(198,268),k=.40,d=127*.40,r=.5,step=22,back=EB,tk=.62,bk=.5)
    K.cut('fin',dr,[(290,106),(300,92),(378,1),(392,1),(388,18),(330,88),(322,105),(308,118),(296,116)],(302,108),k=.50,rot=-14,d=8,r=.6,step=12,tk=.7)
    K.cut('sho',gr,[(72,112),(80,85),(110,62),(150,55),(180,80),(192,115),(185,150),(150,174),(125,168),(100,166),(78,150)],(136,112),k=.72,d=44,b=44,r=.5,step=13,tk=.85,bk=.6)
    K.cut('ua',gr,[(98,170),(130,165),(180,180),(178,212),(165,248),(120,244),(98,232)],(140,176),k=.70,d=24,r=.7,step=12,sy=1.05)
    K.cut('fa',gr,AR,(118,268),k=.62,d=36,r=.55,step=13,tk=.85,bk=.6,rot=6)
    K.cut('hand',gr,[(98,440),(118,424),(180,426),(208,455),(210,485),(190,501),(110,501),(95,480)],(150,430),k=.60,d=30,r=.7,step=12)
    K.cut('th',rh,[(245,232),(290,222),(325,238),(366,255),(368,292),(345,322),(285,330),(262,300)],(305,236),k=.80,d=34,r=.6,step=13)
    K.cut('shn',rh,[(278,332),(345,322),(360,340),(362,376),(334,430),(258,424),(262,395),(270,360)],(315,328),k=.98,d=34,b=36,r=.6,step=13,rot=-10)
    K.cut('foot',rh,[(230,442),(262,414),(330,424),(338,456),(320,476),(226,474)],(290,420),k=.90,d=58,b=36,r=.5,step=12)
    K.cut('shield',rh,[(236,205),(238,165),(252,120),(285,92),(325,92),(362,125),(376,165),(366,205),(340,232),(300,226),(262,226)],(306,162),k=1.32,d=20,b=10,r=.55,step=16,tk=1.1,bk=.5)
    can=quad(bs,[(140,58),(168,53),(180,88),(156,97)],40,72);cap=quad(bs,[(140,40),(166,37),(168,52),(139,57)],40,24);pipe=np.vstack([cap,can])
    K.lathe('gun',pipe,150,[(0,20),(.10,27),(.16,32),(.72,29),(.76,37),(.98,37),(1,26)],rep=2,seg=12,axis='z',caps=(None,np.full((20,20,3),20,np.uint8)),off=-72)
    K.bones=human(dict(hipY=166,hipX=34,hipO=2,spine=26,chest=8,neck=98,neckZ=10,shX=82,shY=82,ua=56,fa=82,th=66,sh=78))
    K.bone('cape','chest',0,96,-52);K.bone('gd','wrL',0,-20,0);K.bone('gun','chest',-74,132,4);K.bone('hL','head',40,70,-8,-10,0,-38);K.bone('hR','head',-40,70,-8,-10,180,38);K.bone('sw','wrR',0,-24,0)
    P=[('chest','chest','chest',0),('pel','pel','pel',0),('head','ball','head',0),('fin','fin','hL',0),('fin','fin','hR',0)]
    for q in P:K.put(*q)
    for n,b in(('sho','spR'),('ua','shR'),('fa','elR'),('hand','wrR'),('th','hipR'),('shn','knR'),('foot','anR')):K.put(n,n,b,1)
    K.put('shield','shield','gd');K.put('gun','gun','gun')
    K.save(hd=[44,48],ch=[82,56,50],foot=[-32,-24,52,-46],J=[['sh',22],['el',17],['hip',20],['kn',18],['an',17]],R=300)
