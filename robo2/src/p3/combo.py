# run after kits.py: the excavator with a real digger arm, and the two new combined robots
import sys;sys.path[:0]=['p3','.']
from kit import *
from art import *
from faces import helm,raven
import art
WHAT=sys.argv[1:] or ['fork','gkong','nspike']
FK=cv2.imread('cut/fork_full.png',-1);_f=FK[:,:,:3].astype(np.float32)/255;FK[:,:,:3]=(255*np.clip(_f**.78*1.04,0,1)).astype(np.uint8)
BOOM=[(160,104),(168,84),(186,52),(188,40),(180,30),(179,20),(190,17),(206,18),(213,27),(228,30),(284,19),(292,8),(304,6),(312,16),(310,30),(298,36),(284,40),(232,61),(214,64),(200,64),(196,70),(174,104)]
STICK=[(306,32),(314,22),(326,22),(338,36),(332,48),(322,62),(303,105),(284,107),(300,70),(308,46)]
BUCK=[(330,8),(343,7),(372,9),(388,18),(398,28),(412,46),(410,66),(405,88),(399,100),(394,112),(389,117),(383,110),(378,100),(374,90),(366,74),(354,52),(349,34),(340,40),(332,30)]
def steel(w=96,h=96,base=(74,72,70),seed=3,bolts=1):
    r=np.random.RandomState(seed);t=np.full((h,w,3),base,np.float32);t+=cv2.GaussianBlur(r.randn(h,w).astype(np.float32),(0,0),7)[...,None]*90+cv2.GaussianBlur(r.randn(h,w).astype(np.float32),(0,0),1.2)[...,None]*16;t=np.clip(t,18,235).astype(np.uint8)
    for _ in range(9):a=r.randint(0,w,2);b=a+r.randint(-26,26,2);cv2.line(t,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),tuple(int(q+46) for q in base),1,cv2.LINE_AA)
    cv2.rectangle(t,(3,3),(w-4,h-4),tuple(int(q*.45) for q in base),2)
    if bolts:
        for x in(12,w-13):
            for y in(12,h-13):cv2.circle(t,(x,y),4,tuple(int(q*.4) for q in base),-1,cv2.LINE_AA);cv2.circle(t,(x-1,y-1),2,tuple(int(min(255,q*1.9)) for q in base),-1,cv2.LINE_AA)
    return t
def disc(n=96,rim=(60,58,56),mid=(120,118,116)):
    t=np.full((n,n,3),rim,np.uint8);c=n//2
    for r,k in((.47,.8),(.40,1.5),(.30,.75),(.22,1.35),(.12,.6)):cv2.circle(t,(c,c),int(n*r),tuple(int(min(255,q*k)) for q in mid),-1,cv2.LINE_AA)
    for i in range(8):a=i*np.pi/4;cv2.circle(t,(int(c+np.cos(a)*n*.35),int(c+np.sin(a)*n*.35)),max(2,n//30),(30,30,30),-1,cv2.LINE_AA)
    return t
def along(p,q):return np.degrees(np.arctan2(q[0]-p[0],q[1]-p[1]))
# the digger arm hangs straight down from its bone, front side = the side that looks up when the arm is raised
def digger(K,pre,kb,L,kw,wb,ws,wk,paint=None,tk=1.4,fat=1.45):
    A=FK.copy()
    if paint:A[:,:,:3]=paint(A[:,:,:3])
    K.cut(pre+'boom',A,BOOM,(167,98),k=kb,rot=along((167,98),(301,20)),d=wb/2,r=.14,step=9,back=bleed(A[:,:,:3],A[...,3]),tk=tk,sx=fat);turn(K,pre+'boom','y',-90)
    # stick: a tapered box beam with a steel shoe at the elbow and a dark sleeve at the bucket
    pl=quad(A,[(232,33),(286,22),(286,38),(236,57)],210,64);pl=cv2.rotate(pl,cv2.ROTATE_90_CLOCKWISE);cv2.line(pl,(4,0),(4,209),(40,60,80),2);cv2.line(pl,(59,0),(59,209),(40,60,80),2)
    for y in(18,70,140,192):cv2.line(pl,(6,y),(58,y),(30,60,90),2);cv2.circle(pl,(14,y+8),3,(40,40,40),-1,cv2.LINE_AA);cv2.circle(pl,(50,y+8),3,(40,40,40),-1,cv2.LINE_AA)
    dk=steel(64,64,(64,62,60),9);K.box(pre+'s1',(ws,L*.94,ws*1.28),pl,B=pl,S=pl,U=dk,bv=.16,taper=(.80,.62));turn(K,pre+'s1','x',180,off=(0,-L*.50,0));K.box(pre+'s2',(ws*1.16,L*.17,ws*1.5),dk,B=dk,S=dk,U=dk,bv=.2);turn(K,pre+'s2','x',0,off=(0,-L*.03,0));K.box(pre+'s3',(ws*.98,L*.12,ws*1.02),dk,B=dk,S=dk,U=dk,bv=.2);turn(K,pre+'s3','x',0,off=(0,-L*.92,0));merge(K,pre+'stick',[pre+'s1',pre+'s2',pre+'s3'])
    # bucket: two cheeks, a bent back plate, a floor lip and teeth
    side=bleed(A[:,:,:3],A[...,3]);parts=[]
    for i,x in enumerate((-wk/2,wk/2)):
        n=f'{pre}ck{i}';K.cut(n,A,BUCK,(335,22),k=kw,rot=0,d=4.5*kw/1.4,r=.10,step=10,back=side,tk=tk);turn(K,n,'y',-90,off=(x,0,0));parts.append(n)
    pr=lambda x,y:((x-335)*kw,-(y-22)*kw);st=quad(A,[(350,13),(382,18),(392,64),(364,62)],110,150);PF=[pr(*q) for q in((331,9),(344,7),(372,9),(388,18),(398,28),(411,46),(409,66),(404,88),(398,100))];shell(K,pre+'sh',st,PF,wk,th=6*kw/1.4,tk=1.);parts.append(pre+'sh')
    tt=steel(40,60,(128,132,136),5,0)
    for i in range(4):
        x=(i-1.5)*wk*.27;n=f'{pre}t{i}';K.box(n,(wk*.13,34*kw/1.4,13*kw/1.4),tt,bv=.25,taper=(1,1));z,y=pr(394,103);turn(K,n,'x',-14,off=(x,y-8*kw/1.4,z));parts.append(n)
    merge(K,pre+'bucket',parts)
if 'fork' in WHAT:
    K=Kit('fork',582,W=1024);T=.95
    U,S=164,200
    for n in('spine','pel','head','th','shn','foot'):add(K,'fork',n,tk=T)
    add(K,'fork','chest',tk=T,sx=1.08,sy=1.04,d=70);add(K,'fork','sho',k=1.2,tk=1.1)
    for n in('ua','fa','hand'):add(K,'fork',n,k=1.2,tk=1.1);turn(K,n,'y',0,sc=(-1,1,1))
    digger(K,'d',1.06,S,1.62,56,46,122)
    d=disc();K.lathe('piv',steel(64,64,(66,64,62),8,0),62,[(-.62,28),(-.62,36),(-.5,41),(.5,41),(.62,36),(.62,28)],axis='x',caps=(d,d));K.lathe('piv2',steel(64,64,(66,64,62),8,0),50,[(-.66,18),(-.66,26),(.66,26),(.66,18)],axis='x',caps=(d,d))
    # engine house on the back
    F,_,_,_,_,_,_=source('fork');lv=quad(F[...,None][:,:,:,0],[(297,120),(320,112),(332,140),(306,150)],120,110);yl=quad(F[...,None][:,:,:,0],[(232,33),(282,24),(282,38),(236,56)],130,80);hz=quad(F[...,None][:,:,:,0],[(158,197),(240,194),(240,206),(158,210)],150,40)
    K.box('eng',(112,86,64),yl,B=lv,S=yl,U=steel(90,60,(60,58,56),4),bv=.18,off=(0,30,-62));K.box('ewt',(124,30,58),hz,B=hz,S=steel(60,40,(60,58,56),6),bv=.2,off=(0,-20,-64))
    J0=DEF['fork'];B=[b[:] for b in J0['bones'] if b[0]!='boom']
    for b in B:
        if b[0]=='elR':b[3]=-U
        if b[0]=='wrR':b[3]=-S
        if b[0] in('shR','spR'):b[3]=82;b[2]=-120
        if b[0] in('shL','spL'):b[3]=78;b[2]=116
        if b[0]=='elL':b[3]=-100
        if b[0]=='wrL':b[3]=-120
    K.bones=B
    for n,b,m in(('chest','chest',0),('spine','spine',0),('pel','pel',0),('head','head',0),('eng','chest',0),('ewt','chest',0),('sho','spR',1),('ua','shL',0),('fa','elL',0),('hand','wrL',0),('th','hipR',1),('shn','knR',1),('foot','anR',1),('dboom','shR',0),('dstick','elR',0),('dbucket','wrR',0),('piv','shR',0),('piv2','elR',0),('piv2','wrR',0)):K.put(n if n!='piv2' else 'piv2'+b,n,b,m)
    K.save(hd=J0['hd'],ch=J0['ch'],J=[['shL',24],['elL',18],['hip',25],['kn',22],['an',24]],R=640,foot=J0['foot'])
def huem(a,sa=1.,lu=1.):
    c=np.cos(np.radians(a))*sa;n=-np.sin(np.radians(a))*sa;m=np.array([.299+.701*c+.168*n,.299-.299*c-.328*n,.299-.3*c+1.25*n,.587-.587*c+.330*n,.587+.413*c+.035*n,.587-.588*c-1.05*n,.114-.114*c-.497*n,.114-.114*c+.292*n,.114+.886*c-.203*n]).reshape(3,3).T*lu
    return lambda I:(np.clip((I[:,:,::-1].astype(np.float32)/255)@m.T,0,1)*255).astype(np.uint8)[:,:,::-1].copy()
if 'gkong' in WHAT:
    # bulldozer body, excavator legs and right arm, dozer blade on the left fist, both pairs of tracks as shoulder towers
    K=Kit('gkong',660,W=1024);T=1.
    add(K,'dozer','chest',k=1.30,tk=T);add(K,'fork','spine',k=1.35,tk=T);add(K,'fork','pel',k=1.30,tk=T);helm(K,'gkong',50,52)
    add(K,'fork','sho',name='shoR',k=1.75,tk=1.2);add(K,'dozer','sho',name='shoL',k=1.22,tk=1.2);turn(K,'shoL','y',0,sc=(-1,1,1))
    for n in('ua','fa','hand'):add(K,'dozer',n,k=1.18,tk=T);turn(K,n,'y',0,sc=(-1,1,1))
    for n in('th','shn','foot'):add(K,'fork',n,k=1.28,tk=T)
    U,S=212,258;digger(K,'d',1.37,S,2.10,74,60,160)
    d=disc();K.lathe('piv',steel(64,64,(66,64,62),8,0),80,[(-.62,36),(-.62,46),(-.5,53),(.5,53),(.62,46),(.62,36)],axis='x',caps=(d,d));K.lathe('piv2',steel(64,64,(66,64,62),8,0),64,[(-.66,24),(-.66,34),(.66,34),(.66,24)],axis='x',caps=(d,d))
    F=source('fork')[0];hz=quad(F[:,:,:],[(158,197),(240,194),(240,206),(158,210)],240,40);lv=quad(F,[(297,120),(320,112),(332,140),(306,150)],120,110)
    # blade: curved steel plate with a striped edge
    bl=steel(260,200,(150,156,162),11);bl[158:198,3:257]=cv2.resize(hz,(254,40));cv2.line(bl,(3,156),(256,156),(40,40,44),3)
    for y in(50,100):cv2.line(bl,(6,y),(254,y),(96,100,106),3)
    cz=[(34*np.cos(a)-34*np.cos(1.15)*0-2,-150*(a+1.15)/2.3) for a in np.linspace(-1.15,1.15,11)];PF=[(-(34*np.cos(a))+34,86-172*(a+1.15)/2.3) for a in np.linspace(-1.15,1.15,11)];shell(K,'blade',bl,PF,250,th=13)
    rib=steel(60,40,(70,68,66),12);
    for i,x in enumerate((-118,118)):K.box(f'rb{i}',(16,176,34),rib,B=rib,S=rib,U=rib,bv=.2,off=(x,0,14))
    K.box('rbm',(150,40,40),rib,B=rib,S=rib,U=rib,bv=.2,off=(0,0,-14));merge(K,'blade',['blade','rb0','rb1','rbm']);turn(K,'blade','x',90,off=(0,-92,6))
    # shoulder towers: crawler tracks standing upright
    I=source('fork')[6];trd=quad(I,[(52,520),(120,512),(124,560),(40,566)],96,64);sd=steel(240,110,(62,60,58),13)
    for x in range(30,220,36):cv2.circle(sd,(x,56),15,(34,34,36),-1,cv2.LINE_AA);cv2.circle(sd,(x,56),10,(120,118,116),-1,cv2.LINE_AA);cv2.circle(sd,(x,56),4,(40,40,42),-1,cv2.LINE_AA)
    K.track('trk',trd,sd,58,84,236,rep=7);turn(K,'trk','x',-90,off=(0,-60,-42))
    K.box('eng',(150,118,84),lv,B=lv,S=quad(F,[(232,33),(282,24),(282,38),(236,56)],130,80),U=rib,bv=.18,off=(0,40,-80))
    B=human(dict(hipY=382,hipX=78,hipO=2,spine=80,chest=22,neck=146,neckZ=40,shX=186,shY=112,ua=150,fa=164,th=128,sh=150,wgX=104,wgY=150,wgZ=-74))
    for b in B:
        if b[0]=='elR':b[3]=-U
        if b[0]=='wrR':b[3]=-S
        if b[0]=='shR':b[2]=-192;b[3]=118
    B+=[['cape','chest',0,150,-100]];K.bones=B
    for n,b,m in(('chest','chest',0),('spine','spine',0),('pel','pel',0),('head','head',0),('eng','chest',0),('trk','wgR',1),('shoR','spR',0),('shoL','spL',0),('ua','shL',0),('fa','elL',0),('hand','wrL',0),('blade','wrL',0),('th','hipR',1),('shn','knR',1),('foot','anR',1),('dboom','shR',0),('dstick','elR',0),('dbucket','wrR',0),('piv','shR',0),('piv2','elR',0),('piv2','wrR',0)):K.put(n if n!='piv2' else 'piv2'+b,n,b,m)
    K.save(hd=[39,43],ch=[150,118,100],J=[['shL',44],['elL',36],['hip',32],['kn',28],['an',30]],R=800,foot=[-102,-77,92,-105])
if 'nspike' in WHAT:
    # black general in police armour: car hood on the chest, doors as wings, wheels on the shins, blade in the right hand, drill on the left
    K=Kit('nspike',640,W=1024);T=1.;pt=lambda I:recol(I,116,179,107,sat=1.12,val=1.10,smin=36);kp=.435
    # white paint becomes black steel, the blue stays; the cape goes to midnight blue
    def pw(I):
        h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV).astype(np.float32);w=np.clip((72-h[...,1])/30,0,1)*np.clip((h[...,2]-70)/50,0,1);h[...,2]=h[...,2]*(1-w)+w*(16+h[...,2]*.30);h[...,0]=np.where(w>.5,113,h[...,0]);h[...,1]=np.where(w>.5,70,h[...,1]);return cv2.cvtColor(np.clip(h,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    def pc(I):
        h=cv2.cvtColor(pt(I),cv2.COLOR_BGR2HSV).astype(np.float32);t=(h[...,0]>85)&(h[...,0]<130)&(h[...,1]>60);h[...,2]=np.where(t,h[...,2]*.46,h[...,2]);h[...,0]=np.where(t,112,h[...,0]);return cv2.cvtColor(np.clip(h,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    # flat teal turns navy, the bright blue light lines stay
    def pn(I):
        h=cv2.cvtColor(pt(I),cv2.COLOR_BGR2HSV).astype(np.float32);t=np.clip((175-h[...,1])/30,0,1)*((h[...,0]>85)&(h[...,0]<130)&(h[...,1]>50));h[...,2]*=1-.42*t;h[...,1]=np.clip(h[...,1]*(1+.35*t),0,255);h[...,0]=np.where(t>.3,114,h[...,0]);return cv2.cvtColor(np.clip(h,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    add(K,'spike','chest',k=1.08,tk=T,paint=pt);add(K,'spike','spine',k=1.05,tk=T,paint=pt);add(K,'spike','pel',k=1.12,tk=T,paint=pn);helm(K,'nspike',31,50);add(K,'spike','cape',k=1.12,tk=.8,paint=pc);raven(K)
    add(K,'spike','uaR',k=1.10,tk=T,paint=pn);add(K,'spike','uaL',k=1.10,tk=T,paint=pn);add(K,'spike','drill',k=1.24,tk=T,paint=pn);add(K,'spike','th',k=1.14,tk=T,paint=pn)
    add(K,'police','chest',name='hood',k=kp*1.02,tk=.52,z=26,d=96,b=40,paint=pw);add(K,'police','wgR',k=kp*1.18,tk=.5,paint=pw);add(K,'police','wgL',k=kp*1.18,tk=.5,paint=pw);add(K,'police','fa',k=kp*1.12,tk=.5,paint=pw);add(K,'police','hand',k=kp*1.12,tk=.5,paint=pw);add(K,'police','shn',k=kp*1.08,tk=.5,paint=pw);add(K,'police','foot',k=kp*1.08,tk=.5,paint=pw)
    B=human(dict(hipY=386,hipX=60,hipO=4,spine=18,chest=32,neck=126,neckZ=8,shX=112,shY=96,ua=98,fa=104,th=128,sh=168,wgX=80,wgY=108,wgZ=-34))
    for b in B:
        if b[0]=='wrL':b[3]=-150
    B+=[['sw','wrR',0,-28,0],['cape','chest',4,104,-58]];K.bones=B
    for n,b,m in(('cape','cape',0),('chest','chest',0),('hood','chest',0),('spine','spine',0),('pel','pel',0),('head','head',0),('uaR','shR',0),('uaL','shL',0),('drill','elL',0),('fa','elR',0),('hand','wrR',0),('wgR','wgR',0),('wgL','wgL',0),('th','hipR',1),('shn','knR',1),('foot','anR',1),('talon','anR',1),('collar','chest',0),('plume','shL',0)):K.put(n,n,b,m)
    K.save(hd=[47,47],ch=[122,86,60],J=[['sh',26],['elR',22],['elL',24],['hip',27],['kn',25],['an',24]],R=640,foot=[-95*kp*1.08,-92*kp*1.08,150*kp*1.08,-200*kp*1.08])
if 'spike' in WHAT or len(sys.argv)<2:
    # the general after he changes sides: violet light turns blue, gold trim stays gold. The boss keeps the old picture
    from PIL import Image as PI
    I=np.array(PI.open('dist/a/p3_spike.webp').convert('RGB'))[:,:,::-1].copy();I=recol(I,116,179,107,sat=1.12,val=1.12,smin=36);PI.fromarray(I[:,:,::-1]).save('dist/a/p3_hspike.webp',quality=88,method=6)
    D=json.load(open('src/p3.json'));o=D.get('bspike') or D['spike'];o=dict(o);o['tex']='p3_spike';o.pop('bin',None);D['bspike']=o;D['spike']={**o,'tex':'p3_hspike','bin':'p3_spike'};json.dump(D,open('src/p3.json','w'),separators=(',',':'));print('spike repainted')
