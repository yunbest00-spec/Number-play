# run after combo.py: the fighter jet, the tank and the giant they become
import sys;sys.path[:0]=['p3','.']
from kit import *
from art import *
from PIL import Image as PI,ImageDraw as PD,ImageFont as PF
WHAT=sys.argv[1:] or ['jet','panzer','sky']
RS=np.random.RandomState
def hue(I,hc,hw,to,sat=1.,val=1.,smin=70,vmax=256,keep=.3):
    """repaint every colour within hw of hue hc (0..180, wraps round)"""
    h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV).astype(np.float32);d=(h[...,0]-hc+90)%180-90;w=np.clip((hw+4-np.abs(d))/4,0,1)*np.clip((h[...,1]-smin)/24,0,1)*(h[...,2]<vmax);n=h.copy();n[...,0]=(to+d*keep)%180;n[...,1]=np.clip(h[...,1]*sat,0,255);n[...,2]=np.clip(h[...,2]*val,0,255)
    N=cv2.cvtColor(n.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32);return (I*(1-w[...,None])+N*w[...,None]).astype(np.uint8)
def plate(w,h,base,seed=1,amp=1.,edge=1,bolts=0,lines=()):
    r=RS(seed);t=np.full((h,w,3),base,np.float32);t*=1+cv2.GaussianBlur(r.randn(h,w).astype(np.float32),(0,0),14)[...,None]*1.3*amp;t+=cv2.GaussianBlur(r.randn(h,w).astype(np.float32),(0,0),1.1)[...,None]*13*amp;t*=np.linspace(1.12,.80,h)[:,None,None];t=np.clip(t,8,248).astype(np.uint8)
    dk=tuple(int(q*.42) for q in base);lt=tuple(int(min(255,q*1.3+18)) for q in base)
    for a,b in lines:
        a=(int(a[0]*w),int(a[1]*h));b=(int(b[0]*w),int(b[1]*h));cv2.line(t,a,b,dk,2,cv2.LINE_AA);cv2.line(t,(a[0]+2,a[1]+2),(b[0]+2,b[1]+2),lt,1,cv2.LINE_AA)
    for _ in range(int(7*amp)):a=(r.randint(0,w),r.randint(0,h));b=(a[0]+r.randint(-22,22),a[1]+r.randint(-9,9));cv2.line(t,a,b,lt,1,cv2.LINE_AA)
    if bolts:
        for x in range(12,w-6,bolts):
            for y in(9,h-10):cv2.circle(t,(x,y),3,dk,-1,cv2.LINE_AA);cv2.circle(t,(x-1,y-1),1,lt,-1,cv2.LINE_AA)
    if edge:cv2.rectangle(t,(2,2),(w-3,h-3),dk,3);cv2.line(t,(5,6),(w-6,6),lt,2)
    return t
def text(t,s,xy,sz,col,rot=0,font='DejaVuSans-Bold.ttf'):
    im=PI.fromarray(t[:,:,::-1]);L=PI.new('L',im.size,0);PD.Draw(L).text(xy,s,fill=255,font=PF.truetype(font,sz),anchor='mm');L=L.rotate(rot,center=xy,resample=PI.BICUBIC) if rot else L;im.paste(tuple(col[::-1]),mask=L);return np.array(im)[:,:,::-1].copy()
def cutout(t,pl,edge=(30,32,38)):
    """texture + outline polygon -> picture with alpha, dark rim like the painted parts"""
    h,w=t.shape[:2];m=np.zeros((h,w),np.uint8);p=np.array(pl,np.int32);cv2.fillPoly(m,[p],255,cv2.LINE_AA);cv2.polylines(t,[p],True,edge,5,cv2.LINE_AA);return np.dstack([t,m])
def glass(w,h,c0,c1,seed=2):
    t=np.zeros((h,w,3),np.float32);y=np.linspace(0,1,h)[:,None,None];t[:]=np.array(c0)*(1-y)+np.array(c1)*y;t=np.clip(t,0,255).astype(np.uint8)
    cv2.fillPoly(t,[np.array([(int(w*.18),0),(int(w*.42),0),(int(w*.22),h),(0,h)],np.int32)],tuple(int(min(255,q*1.25+40)) for q in c0),cv2.LINE_AA)
    for x in(.0,.5,.995):cv2.line(t,(int(x*w),0),(int(x*w),h),(40,46,54),4)
    for v in(.34,.70):cv2.line(t,(0,int(v*h)),(w,int(v*h)),(40,46,54),4)
    return t
def vents(w,h,base=(64,62,60),n=6,rim=(196,200,206)):
    t=np.full((h,w,3),(20,18,18),np.uint8)
    for i in range(n):y=int(h*(i+.5)/n);cv2.rectangle(t,(8,y-int(h/n*.30)),(w-9,y+int(h/n*.18)),base,-1);cv2.line(t,(8,y-int(h/n*.30)),(w-9,y-int(h/n*.30)),tuple(int(q*1.9) for q in base),2)
    cv2.rectangle(t,(3,3),(w-4,h-4),rim,7);cv2.rectangle(t,(0,0),(w-1,h-1),(40,42,46),2);return t
def rings(w,h,cols):
    t=np.zeros((h,w,3),np.float32);n=len(cols)
    for i,c in enumerate(cols):t[int(h*i/n):int(h*(i+1)/n)]=c
    t*=(.70+.42*np.sin(np.linspace(0,np.pi,w)))[None,:,None];t=np.clip(t,0,250).astype(np.uint8)
    for i in range(1,n):cv2.line(t,(0,int(h*i/n)),(w,int(h*i/n)),(30,30,34),2)
    return t
SIL,RED,GLD,GUN,OLV,TAN=(206,200,194),(44,36,176),(58,168,236),(70,64,62),(50,92,88),(120,170,186)
def nozzle(n=96):
    t=np.full((n,n,3),(34,32,32),np.uint8);c=n//2
    for r,q in((.48,(96,92,90)),(.40,(30,28,30)),(.33,(40,90,230)),(.22,(90,190,255)),(.11,(220,250,255))):cv2.circle(t,(c,c),int(n*r),q,-1,cv2.LINE_AA)
    return cv2.GaussianBlur(t,(0,0),1.6)
def dome(n=96,c=(60,58,56)):
    t=np.full((n,n,3),c,np.uint8);cv2.circle(t,(n//2,n//2),int(n*.36),tuple(int(q*1.7) for q in c),2,cv2.LINE_AA);cv2.circle(t,(n//2,n//2),int(n*.14),tuple(int(q*.5) for q in c),-1,cv2.LINE_AA);return t
def wingtex(n='05',w=420,h=230,left=0,base=SIL):
    t=plate(w,h,base,4+left,.8,0,0,[((.02,.42),(.95,.40)),((.34,0),(.30,1)),((.62,0),(.55,1)),((.05,.74),(.70,.70))])
    P=lambda q:np.array([(int(x*w),int(y*h)) for x,y in q],np.int32)
    cv2.fillPoly(t,[P([(.80,-.1),(1.1,-.1),(1.1,1.1),(.70,1.1)])],RED,cv2.LINE_AA);cv2.fillPoly(t,[P([(.765,-.1),(.79,-.1),(.69,1.1),(.665,1.1)])],GLD,cv2.LINE_AA);cv2.fillPoly(t,[P([(0,-.02),(1,.30),(1,.42),(0,.10)])],RED,cv2.LINE_AA)
    r=RS(9)
    for _ in range(60):x,y=r.randint(8,w-8),r.randint(8,h-8);cv2.circle(t,(x,y),1,(110,104,100),-1,cv2.LINE_AA)
    t=text(t,n,(int(w*.50),int(h*.60)),62,(38,34,34));return np.clip(t*np.linspace(1.06,.84,h)[:,None,None],0,255).astype(np.uint8)
def pj(I):return hue(I,114,17,177,1.08,.98,80)
def camo(I,m,seed=3,sc=26):
    # dark blotches over the green armour only
    n=cv2.GaussianBlur(RS(seed).randn(*I.shape[:2]).astype(np.float32),(0,0),sc);n/=n.std();a=np.clip((n-.35)*6,0,1)*m;b=np.clip((-n-.95)*6,0,1)*m;f=I.astype(np.float32);f=f*(1-a[...,None]*.42);return np.clip(f*(1-b[...,None])+f*np.array((.86,1.02,1.22))*b[...,None],0,255).astype(np.uint8)
def po(I,sc=26):
    J=hue(hue(I,177,14,38,.46,.80,60),114,18,38,.42,.72,70);h=cv2.cvtColor(J,cv2.COLOR_BGR2HSV).astype(np.float32);g=np.clip((h[...,1]-50)/30,0,1)*(np.abs(h[...,0]-38)<9);k=1-g[...,None];f=J.astype(np.float32);f=f*(1-k)+f*np.array((.74,.84,.82))*k;return camo(f.astype(np.uint8),g,sc=sc)
def bones(k,s,over={}):
    B=[[b[0],b[1],*[q*s for q in b[2:5]]] for b in DEF[k]['bones']]
    for b in B:
        if b[0] in over:
            for i,v in over[b[0]].items():b[2+i]=v
    return B
# ---------- fighter jet: a slim silver pilot. Canopy on the chest, intakes beside it, big swept wings, engines on the shins ----------
if 'jet' in WHAT:
    kp=.435;K=Kit('jet',620,W=1024);T=.50
    for n in('spine','pel','ua','fa','hand','th','shn','foot'):add(K,'police',n,k=kp,tk=T,paint=pj)
    add(K,'police','head',k=kp*1.06,tk=T*1.35,paint=pj);add(K,'police','neck',k=kp,tk=T,paint=pj);add(K,'police','chest',k=kp,tk=T,paint=pj);add(K,'police','collar',k=kp,tk=T,paint=pj)
    gl=glass(150,210,(70,190,255),(20,84,190));K.lathe('can',gl,142,[(0,2),(.10,17),(.30,28),(.55,31),(.80,24),(.94,12),(1,2)],rep=1,seg=20,ell=(1,.92));turn(K,'can','x',-14,off=(0,-52,52));K.box('cfr',(17,44,24),plate(40,80,RED,15),bv=.3,off=(0,-52,48));K.box('cft',(60,11,28),plate(100,30,GUN,16),bv=.3,off=(0,80,26));merge(K,'can',['can','cfr','cft'])
    v=vents(110,150);rd=plate(110,150,RED,5,1,1,22);sl=plate(110,150,SIL,6,1,1,22)
    for s in(-1,1):K.box(f'int{s}',(46,74,62),v,B=sl,S=rd,U=sl,bv=.16,taper=(.92,.90));turn(K,f'int{s}','z',s*7,off=(s*50,10,34))
    # shoulders: engine pods with an intake in front and a hot nozzle behind
    K.lathe('pod',rings(240,150,[SIL,RED,SIL,GUN]),118,[(0,20),(.05,33),(.22,37),(.70,39),(.92,34),(1,29)],rep=2,seg=20,axis='z',caps=(nozzle(),vents(96,96,n=5)));turn(K,'pod','x',0,off=(0,4,-62))
    K.box('padT',(62,14,92),plate(120,40,RED,7),S=plate(140,40,RED,8),U=plate(120,170,SIL,9,1,1,24,[((.5,0),(.5,1))]),bv=.3,off=(-4,42,0),taper=(.8,.86));merge(K,'sho',['pod','padT'])
    # shin engines cover the car wheels
    K.lathe('nac',rings(220,240,[GUN,SIL,SIL,RED,SIL]),150,[(0,17),(.05,25),(.20,30),(.62,31),(.90,25),(1,20)],rep=2,seg=18,caps=(nozzle(),dome()));turn(K,'nac','x',5,off=(-29,-132,-16))
    f=cutout(plate(130,190,RED,3,1,0,0,[((.1,.6),(.9,.6))]),[(8,184),(20,60),(76,6),(118,10),(112,184)]);K.cut('fin',f,None,(60,150),k=.62,d=4,r=.2,step=16);turn(K,'fin','y',90,off=(-44,-62,-52));merge(K,'nac',['nac','fin'])
    WP=[(6,30),(60,14),(300,44),(410,96),(408,120),(330,150),(250,170),(238,206),(150,214),(140,180),(40,196),(6,176)]
    for s,n in((-1,'wgR'),(1,'wgL')):
        t=wingtex('05',left=s>0);t=t if s>0 else t;pl=[(x,y) for x,y in WP]
        if s<0:t=text(wingtex('',left=0)[:,::-1].copy(),'05',(210,138),62,(38,34,34));pl=[(420-x,y) for x,y in WP]
        K.cut(n,cutout(t,pl),None,(14 if s>0 else 406,104),k=.60,d=6,r=.12,step=18,tk=.8,back=wingtex('',left=1)[:,::1 if s>0 else -1].copy())
    # back: two main engines and a spine plate
    for s in(-1,1):K.lathe(f'en{s}',rings(200,140,[GUN,SIL,GUN]),104,[(0,24),(.06,22),(.16,27),(.80,29),(1,18)],rep=2,seg=18,caps=(nozzle(),dome()));turn(K,f'en{s}','x',14,off=(s*27,-34,-62))
    K.box('bk',(74,86,38),plate(120,120,SIL,12,1,1,20,[((.5,0),(.5,1))]),S=plate(60,120,GUN,13),bv=.2,off=(0,34,-58));merge(K,'back',['en-1','en1','bk'])
    # pilot's visor: a glowing band over the eyes
    vs=np.zeros((40,240,3),np.float32);y=np.linspace(0,1,40)[:,None,None];vs[:]=np.array((255,236,150))*(1-y)+np.array((255,150,20))*y;vs[4:11,:]=(255,252,230);vs=np.clip(vs,0,255).astype(np.uint8);cv2.rectangle(vs,(0,0),(239,39),(60,50,40),4)
    K.lathe('vis',vs,15,[(0,28.5),(.16,31.5),(.84,31.5),(1,28.5)],rep=1,seg=24,ell=(1,1.10));turn(K,'vis','x',6,off=(0,30.5,3))
    K.bones=bones('police',kp,{'spR':{0:-114,1:62},'spL':{0:114,1:62},'wgR':{0:-46,1:62,2:-66},'wgL':{0:46,1:62,2:-66}})+[['sL','wrL',0,-62*kp,0]]
    for n,b,m in(('wgR','wgR',0),('wgL','wgL',0),('chest','chest',0),('collar','chest',0),('can','chest',0),('int-1','chest',0),('int1','chest',0),('back','chest',0),('spine','spine',0),('pel','pel',0),('head','head',0),('neck','head',0),('vis','head',0),('sho','spR',1),('ua','shR',1),('fa','elR',1),('hand','wrR',1),('th','hipR',1),('shn','knR',1),('nac','knR',1),('foot','anR',1)):K.put(n,n,b,m)
    K.save(hd=[84*kp,78*kp],ch=[205*kp,165*kp,112*kp],J=[['sh',20],['el',16],['hip',23],['kn',21],['an',19]],R=620,foot=[q*kp for q in(-95,-92,150,-200)])
# ---------- tank: olive heavy armour, road wheels and crawler tracks on the legs, turret on the back, steel helmet ----------
def olv(w,h,seed=1,*a,**k):t=plate(w,h,OLV,seed,*a,**k);return camo(t,np.ones((h,w),np.float32),seed+7,15)
def tracks(K,name,w,h,l,seed=13,rep=6):
    I=source('fork')[6];trd=quad(I,[(52,520),(120,512),(124,560),(40,566)],96,64);sd=olv(240,110,seed,1,1,0);cv2.rectangle(sd,(10,26),(230,86),(40,42,44),-1)
    for x in range(30,220,36):cv2.circle(sd,(x,56),17,(30,30,32),-1,cv2.LINE_AA);cv2.circle(sd,(x,56),12,tuple(int(q*1.25) for q in OLV),-1,cv2.LINE_AA);cv2.circle(sd,(x,56),5,(36,38,40),-1,cv2.LINE_AA)
    K.track(name,trd,sd,w,h,l,rep=rep)
def helmet(K,name,r,c=OLV,mark='06'):
    t=(olv(300,150,21,1,0,0,[((0,.80),(1,.80)),((.5,0),(.5,.8))]) if c is OLV else plate(300,150,c,21,1,0,0,[((0,.80),(1,.80)),((.5,0),(.5,.8))]));K.lathe(name+'d',t,r*1.02,[(0,r*1.16),(.07,r*1.18),(.10,r*1.05),(.42,r*.99),(.70,r*.80),(.90,r*.46),(1,r*.06)],rep=1,seg=22,ell=(.98,1.06));return name+'d'
if 'panzer' in WHAT:
    kd=.55;K=Kit('panzer',600,W=1024);T=.62
    for n in('pel','ua','fa','hand','th','shn','foot'):add(K,'dual',n,k=kd*(1.06 if n in('ua','fa','hand') else 1.04),tk=T,paint=po,**(dict(sy=.84) if n=='shn' else dict(sy=.98) if n=='th' else {}))
    add(K,'dual','sho',k=kd*1.22,tk=T*1.1,paint=po);add(K,'dual','head',k=kd*1.12,tk=T*1.5,paint=lambda I:hue(hue(I,114,18,38,.42,.72,130),177,16,38,.42,.72,90));add(K,'dual','spine',k=kd*1.2,tk=T,paint=po)
    h=helmet(K,'hm',57*kd*1.12);turn(K,h,'x',-9,off=(0,55,2))
    # hull: sloped front armour with a hatch, lamps and tow hooks over a broad block
    hull=olv(260,190,31,1,1,26,[((.0,.52),(1,.52)),((.30,.52),(.26,1)),((.70,.52),(.74,1))]);cv2.circle(hull,(130,50),30,(34,40,40),3,cv2.LINE_AA);cv2.line(hull,(110,50),(150,50),(34,40,40),4,cv2.LINE_AA)
    for x in(38,222):cv2.circle(hull,(x,44),17,(30,34,34),-1,cv2.LINE_AA);cv2.circle(hull,(x,44),13,(150,226,255),-1,cv2.LINE_AA);cv2.circle(hull,(x-4,40),5,(250,255,255),-1,cv2.LINE_AA)
    for i in range(9):cv2.fillPoly(hull,[np.array([(80+i*12,186),(86+i*12,186),(94+i*12,172),(88+i*12,172)],np.int32)],(40,190,240) if i%2 else (30,30,32),cv2.LINE_AA)
    hull=text(hull,'06',(130,128),50,(214,226,226));sd=olv(130,190,32,1,1,26,[((0,.4),(1,.4))]);tp=olv(260,130,33,1,1,30)
    K.box('hull',(176,104,104),hull,B=sd,S=sd,U=tp,bv=.20,off=(0,52,4),taper=(.96,.70));K.box('low',(140,44,92),plate(200,70,GUN,34,1,1,24),S=plate(120,70,GUN,35),bv=.25,off=(0,-8,2));sk=vents(200,60,(62,84,80),3,tuple(int(q*1.1) for q in OLV));K.box('grl',(128,30,20),sk,bv=.2,off=(0,8,52));merge(K,'chest',['hull','low','grl'])
    # turret on the back with a hatch ring, exhausts beside it
    tt=olv(420,110,41,1,0,40,[((0,.30),(1,.30))]);K.lathe('tur',tt,58,[(0,52),(.08,60),(.62,56),(.80,44),(1,38)],rep=1,seg=24,caps=(None,dome(96,OLV)),ell=(1.05,1));turn(K,'tur','x',-72,off=(0,64,-58))
    K.box('pack',(132,96,46),plate(160,120,GUN,42,1,1,22),B=vents(160,120,(58,78,74),6,OLV),S=plate(60,120,GUN,43),bv=.2,off=(0,38,-58));merge(K,'back',['tur','pack'])
    tracks(K,'trk',42,66,168);turn(K,'trk','x',-90,off=(-46,-92,-14))
    K.box('tb',(26,96,30),plate(40,120,GUN,44),bv=.2,off=(-26,-92,-10));merge(K,'trk',['trk','tb'])
    B=human(dict(hipY=348,hipX=58,hipO=2,spine=30,chest=34,neck=112,neckZ=8,shX=122,shY=84,ua=88,fa=104,th=126,sh=170,wgX=60,wgY=90,wgZ=-60))+[['sw','chest',-84,142,18],['cape','chest',0,104,-84]];K.bones=B
    for n,b,m in(('chest','chest',0),('back','chest',0),('spine','spine',0),('pel','pel',0),('head','head',0),(h,'head',0),('sho','spR',1),('ua','shR',1),('fa','elR',1),('hand','wrR',1),('th','hipR',1),('shn','knR',1),('trk','knR',1),('foot','anR',1)):K.put(n if n!=h else 'helm',n,b,m)
    K.save(hd=[60*kd*1.12,54*kd*1.12],ch=[104,92,66],J=[['sh',30],['el',24],['hip',26],['kn',26],['an',24]],R=620,foot=[-95*kd*1.04,-90*kd*1.04,150*kd*1.04,-140*kd*1.04])

# ---------- the two together: tank arms and legs, jet body and wings, two great cannons over the shoulders ----------
if 'sky' in WHAT:
    K=Kit('sky',690,W=1024);kd=.66;kp=.53;T=.56
    ps=lambda I:hue(hue(I,114,18,177,1.05,.95,90),177,12,177,1.,1.,90)
    for n in('ua','fa','hand','shn','foot'):add(K,'dual',n,k=kd*(1.08 if n in('ua','fa','hand') else 1.04),tk=T,paint=po,**(dict(sy=.84) if n=='shn' else {}))
    add(K,'dual','sho',k=kd*1.24,tk=T*1.1,paint=po);add(K,'dual','pel',k=kd*1.12,tk=T,paint=po);add(K,'dual','spine',k=kd*1.2,tk=T,paint=po);add(K,'dual','head',k=kd*1.10,tk=T*1.5,paint=ps)
    add(K,'police','th',k=kp*1.10,tk=T*.9,paint=pj);add(K,'police','chest',k=kp*1.12,tk=T,paint=pj);add(K,'police','collar',k=kp*1.12,tk=T,paint=pj)
    r0=57*kd*1.10;t=plate(300,150,SIL,21,1,0,0,[((0,.80),(1,.80))]);cv2.rectangle(t,(126,0),(174,150),RED,-1);cv2.rectangle(t,(116,0),(124,150),GLD,-1);cv2.rectangle(t,(176,0),(184,150),GLD,-1)
    K.lathe('hmd',t,r0*.92,[(0,r0*1.04),(.10,r0*1.06),(.42,r0*1.0),(.70,r0*.80),(.90,r0*.46),(1,r0*.06)],rep=1,seg=24,ell=(.98,1.05));turn(K,'hmd','x',-12,off=(0,62,0))
    K.box('crs',(13,34,58),plate(60,40,RED,17),bv=.3,off=(0,r0*.92+62,-6),taper=(.6,.55))
    for q in(-1,1):f=cutout(plate(110,120,GLD,18,1,0),[(6,112),(16,30),(60,6),(104,8),(76,60),(50,114)]);K.cut(f'ear{q}',f,None,(50,100),k=.42,d=6,r=.2,step=14);turn(K,f'ear{q}','y',-90,off=(q*r0*1.0,58,-4))
    merge(K,'helm',['hmd','crs','ear-1','ear1'])
    gl=glass(150,210,(70,190,255),(20,84,190));K.lathe('can',gl,176,[(0,2),(.10,21),(.30,34),(.55,38),(.80,29),(.94,14),(1,2)],rep=1,seg=20,ell=(1,.92));turn(K,'can','x',-14,off=(0,-62,70))
    v=vents(110,150);rd=plate(110,150,RED,5,1,1,22);sl=plate(110,150,SIL,6,1,1,22)
    for q in(-1,1):K.box(f'int{q}',(66,96,86),v,B=sl,S=rd,U=sl,bv=.16,taper=(.92,.90));turn(K,f'int{q}','z',q*7,off=(q*72,14,48))
    K.box('cfr',(20,54,30),plate(40,80,RED,15),bv=.3,off=(0,-64,64));merge(K,'can',['can','cfr','int-1','int1'])
    WP=[(6,30),(60,14),(300,44),(410,96),(408,120),(330,150),(250,170),(238,206),(150,214),(140,180),(40,196),(6,176)]
    for q,n in((-1,'wgR'),(1,'wgL')):
        t=wingtex('05') if q>0 else text(wingtex('')[:,::-1].copy(),'06',(210,138),62,(38,34,34));pl=WP if q>0 else [(420-x,y) for x,y in WP]
        K.cut(n,cutout(t,pl),None,(14 if q>0 else 406,104),k=.80,d=8,r=.12,step=18,tk=.8,back=wingtex('',left=1)[:,::1 if q>0 else -1].copy())
    for q in(-1,1):K.lathe(f'en{q}',rings(200,140,[GUN,SIL,GUN]),140,[(0,32),(.06,30),(.16,36),(.80,39),(1,24)],rep=2,seg=18,caps=(nozzle(),dome()));turn(K,f'en{q}','x',14,off=(q*37,-44,-86))
    K.box('bk',(120,120,56),plate(120,120,SIL,12,1,1,20,[((.5,0),(.5,1))]),S=plate(60,120,GUN,13),bv=.2,off=(0,50,-78));merge(K,'back',['en-1','en1','bk'])
    # the cannons: one mesh on a turning axle behind the neck
    P=[]
    for q in(-1,1):
        a=f'cb{q}';K.lathe(a+'a',camo(rings(260,220,[OLV,OLV,GUN,OLV,OLV]),np.ones((220,260),np.float32),5,16),250,[(0,30),(.08,36),(.30,37),(.34,28),(.80,25),(.82,33),(.98,33),(1,20)],rep=1,seg=20,axis='z',caps=(dome(),dome(96,(26,24,24))));turn(K,a+'a','x',0,off=(q*88,18,-78));K.box(a+'b',(66,56,96),olv(100,80,51+q,1,1,24),S=olv(140,80,53+q,1,1,24),bv=.2,off=(q*88,6,-40));P+=[a+'a',a+'b']
    K.lathe('axl',rings(80,120,[GUN,SIL,GUN]),210,[(0,17),(1,17)],rep=1,seg=14,axis='x',caps=(dome(),dome()));turn(K,'axl','x',0,off=(-105,0,-46));merge(K,'gun',P+['axl'])
    tracks(K,'trk',52,80,204);turn(K,'trk','x',-90,off=(-56,-112,-18));K.box('tb',(32,116,36),plate(40,120,GUN,44),bv=.2,off=(-32,-112,-12));merge(K,'trk',['trk','tb'])
    B=human(dict(hipY=420,hipX=70,hipO=2,spine=34,chest=66,neck=118,neckZ=8,shX=152,shY=82,ua=108,fa=126,th=150,sh=206,wgX=64,wgY=84,wgZ=-92))+[['sw','chest',0,150,-10],['cape','chest',0,118,-110]];K.bones=B
    for n,b,m in(('wgR','wgR',0),('wgL','wgL',0),('chest','chest',0),('collar','chest',0),('can','chest',0),('back','chest',0),('gun','sw',0),('spine','spine',0),('pel','pel',0),('head','head',0),('helm','head',0),('sho','spR',1),('ua','shR',1),('fa','elR',1),('hand','wrR',1),('th','hipR',1),('shn','knR',1),('trk','knR',1),('foot','anR',1)):K.put(n,n,b,m)
    K.save(hd=[60*kd*1.1,54*kd*1.1],ch=[118,112,80],J=[['sh',38],['el',30],['hip',30],['kn',30],['an',28]],R=820,foot=[-95*kd*1.04,-90*kd*1.04,150*kd*1.04,-140*kd*1.04])
