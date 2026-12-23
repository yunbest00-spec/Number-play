# the vehicles in true 3D: painted sheet metal wrapped round lofted bodies. run after sky.py
import sys;sys.path[:0]=['p3','.']
_a=sys.argv[1:];sys.argv=sys.argv[:1]+['none']
exec(open('p3/sky.py').read().split("# ---------- fighter jet")[0])
for _l in open('p3/sky.py').read().split('\n'):
    if _l.startswith('def olv('):exec(_l)
WHO=_a or ['props','police','fire','medi','racer','jet','copter','dozer','fork','tank']
BLU,WHT,ORG,NVY,YEL,BLK=(150,62,24),(232,228,224),(40,112,232),(70,40,24),(40,178,244),(40,38,36)
SS=2 # paintings are made twice as large and shrunk
class Paint:
    """a flank of a machine: x along the length, y down, all numbers in model units"""
    def __init__(s,w,h,c,seed=1,gloss=1.):
        s.w,s.h=w,h;W,H=int(w*SS),int(h*SS);y=np.linspace(0,1,H);prof=np.interp(y,[0,.10,.30,.46,.52,.72,1],[1.34,1.16,1.02,.70,.92,.86,.55]);prof=1+(prof-1)*gloss
        t=np.full((H,W,3),c,np.float32)*prof[:,None,None];r=RS(seed);t*=1+cv2.GaussianBlur(r.randn(H//4,W//4).astype(np.float32),(0,0),9).repeat(4,0).repeat(4,1)[:H,:W,None][:H,:W]*.5 if H%4==0 and W%4==0 else 1;s.t=np.clip(t,0,250).astype(np.uint8)
    def P(s,q):return np.round(np.array(q,float)*SS*8).astype(np.int32)
    def poly(s,q,c,a=1.):o=s.t.copy();cv2.fillPoly(o,[s.P(q)],c,cv2.LINE_AA,3);s.t=cv2.addWeighted(o,a,s.t,1-a,0) if a<1 else o
    def grad(s,q,c0,c1):
        m=np.zeros(s.t.shape[:2],np.uint8);cv2.fillPoly(m,[s.P(q)],255,cv2.LINE_AA,3);y=np.array(q)[:,1]*SS;k=np.clip((np.arange(s.t.shape[0])-y.min())/max(1,y.max()-y.min()),0,1)[:,None,None];g=np.array(c0,np.float32)*(1-k)+np.array(c1,np.float32)*k;a=(m/255.)[...,None];s.t=(s.t*(1-a)+g*a).astype(np.uint8)
    def rect(s,x,y,w,h,c,a=1.,r=0):s.poly(s.rr(x,y,w,h,r),c,a)
    def rr(s,x,y,w,h,r=0):
        if not r:return[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
        o=[]
        for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):o+=[(cx+r*np.cos(np.radians(a+i*22.5)),cy+r*np.sin(np.radians(a+i*22.5))) for i in range(5)]
        return o
    def line(s,a,b,c,w=1.5):cv2.line(s.t,tuple(s.P([a])[0]),tuple(s.P([b])[0]),c,max(1,int(w*SS)),cv2.LINE_AA,3)
    def seam(s,q):
        for a,b in zip(q[:-1],q[1:]):s.line((a[0]+1,a[1]+1),(b[0]+1,b[1]+1),(225,225,225),.6);s.line(a,b,(26,24,24),1.4)
    def circ(s,x,y,r,c,w=-1):cv2.circle(s.t,tuple(s.P([(x,y)])[0]),int(r*SS*8),c,-1 if w<0 else max(1,int(w*SS)),cv2.LINE_AA,3)
    def glass(s,q,lit=0):
        s.poly([(x,y) for x,y in q],(22,20,20));c=np.mean(q,0);q2=[(c[0]+(x-c[0])*.93,c[1]+(y-c[1])*.90) for x,y in q];s.grad(q2,(150,112,70),(48,30,18));x0=min(p[0] for p in q2);x1=max(p[0] for p in q2);y0=min(p[1] for p in q2);y1=max(p[1] for p in q2)
        o=s.t.copy();w=x1-x0
        for u,d in((.16,.16),(.40,.06)):cv2.fillPoly(o,[s.P([(x0+w*(u+.20),y0),(x0+w*(u+.20+d),y0),(x0+w*(u+d),y1),(x0+w*u,y1)])],(236,214,186),cv2.LINE_AA,3)
        m=np.zeros(s.t.shape[:2],np.uint8);cv2.fillPoly(m,[s.P(q2)],255,cv2.LINE_AA,3);a=(m/255.*.42)[...,None];s.t=(s.t*(1-a)+o*a).astype(np.uint8)
    def lamp(s,x,y,w,h,c):s.rect(x-1.5,y-1.5,w+3,h+3,(30,28,28),r=min(w,h)*.3);s.grad(s.rr(x,y,w,h,min(w,h)*.28),tuple(min(255,int(v*1.0+60)) for v in c),c);s.rect(x+w*.12,y+h*.14,w*.5,h*.22,(255,255,255),.8)
    def arch(s,x,y,r):s.circ(x,y,r,(18,17,17));s.circ(x,y,r,(70,66,64),2)
    def grille(s,x,y,w,h,n=5,c=(58,54,52)):
        s.rect(x,y,w,h,(20,19,19),r=2)
        for i in range(n):s.rect(x+2,y+h*(i+.28)/n,w-4,h/n*.42,c)
    def bolts(s,x0,x1,y,n):
        for i in range(n):x=x0+(x1-x0)*i/max(1,n-1);s.circ(x,y,1.7,(36,34,34));s.circ(x-.4,y-.5,.8,(220,220,220))
    def text(s,q,x,y,sz,c,rot=0,mir=0):s.txt=getattr(s,'txt',[])+[(q,x,y,sz,c)]
    def out(s,mir=0,k=1.):
        t=cv2.flip(s.t,1) if mir else s.t.copy()
        for q,x,y,sz,c in getattr(s,'txt',[]):t=text(t,q,(int((s.w-x if mir else x)*SS),int(y*SS)),int(sz*SS),c)
        return cv2.resize(t,None,fx=k/SS,fy=k/SS,interpolation=cv2.INTER_AREA)
def loft(K,name,Z,side,top,front,back,L,ty,seg=1):
    """Z: list of (z, half width low, half width of the roof, y floor, y belt, y roof). side/top/front: Paint. z runs from -L/2 (rear) to L/2; ty = height of the top of the side painting"""
    from kit import norms
    kS=1.5;sR,sL=side.out(0,kS),side.out(1,kS);tp=top.out(0,kS);iR,_=K.tile(sR);iL,_=K.tile(sL);iT,_=K.tile(tp);iF,_=K.tile(front.out(0,kS));iB,_=K.tile(back.out(0,kS));V=[];T=[];ti=[];P=[]
    def patch(pts,idx,uv,out):
        n,m=len(pts),len(pts[0]);b=len(V)
        for r in pts:
            for p in r:V.append(p);ti.append(idx);P.append(uv(p))
        for a in range(n-1):
            for c in range(m-1):
                q=[b+a*m+c,b+a*m+c+1,b+(a+1)*m+c+1,b+(a+1)*m+c]
                for t in((q[0],q[1],q[2]),(q[0],q[2],q[3])):
                    A=np.array([V[i] for i in t]);nn=np.cross(A[1]-A[0],A[2]-A[0])
                    if np.linalg.norm(nn)<1e-6:continue
                    g=A.mean(0);T.append(t if np.dot(nn,out(g))>0 else (t[0],t[2],t[1]))
    e=lambda v,hi:float(np.clip(v,1,hi-2))
    for sg,idx in((-1,iR),(1,iL)):
        R=[[(sg*wl*.90,yf,z),(sg*wl,yf+(yb-yf)*.16,z),(sg*wl*1.012,yf+(yb-yf)*.62,z),(sg*wl*.985,yb,z),(sg*(wl*.985+(wr-wl*.985)*.94),yb+(yt-yb)*.93,z),(sg*wr*.93,yt,z)] for z,wl,wr,yf,yb,yt in Z]
        patch(R,idx,lambda p:(e(((p[2]+L/2) if idx==iR else (L/2-p[2]))*kS,sR.shape[1]),e((ty-p[1])*kS,sR.shape[0])),lambda g:np.array([sg,.15,0.]))
    n=7;R=[[((c/(n-1)*2-1)*wr*.93,yt+(1-(c/(n-1)*2-1)**2)*min(5.,wr*.06),z) for c in range(n)] for z,wl,wr,yf,yb,yt in Z];wm=max(q[1] for q in Z)
    patch(R,iT,lambda p:(e((p[2]+L/2)*kS,tp.shape[1]),e((p[0]+wm)*kS,tp.shape[0])),lambda g:np.array([0,1.,0]))
    for j,idx,o in((0,iB,-1),(-1,iF,1)):
        z,wl,wr,yf,yb,yt=Z[j];S=K.tiles[idx].shape
        if yt-yf<3:continue
        R=[[(-wl*.90,yf,z),(wl*.90,yf,z)],[(-wl,yf+(yb-yf)*.4,z),(wl,yf+(yb-yf)*.4,z)],[(-wl*.985,yb,z),(wl*.985,yb,z)],[(-wr*.93,yt,z),(wr*.93,yt,z)]]
        patch(R,idx,lambda p:(e((p[0]*(o if o>0 else -1)+wm)/(2*wm)*S[1],S[1]),e((ty-p[1])/(ty-min(q[3] for q in Z))*S[0],S[0])),lambda g:np.array([0,.0,o*1.]))
    V=np.array(V,float);T=np.array(T);key={};
    for i,p in enumerate(V):key.setdefault((ti[i],*np.round(p,1)),[]).append(i)
    K.m[name]=(V,T,norms(V,T,[g for g in key.values() if len(g)>1]),np.array(ti),np.array(P))
def wheel(K,name,r,w,rim=(206,204,200),hub=(60,58,56),n=5):
    tr=np.full((48,180,3),(34,33,32),np.uint8)
    for x in range(0,180,12):cv2.line(tr,(x,0),(x+8,48),(14,14,14),3);
    cv2.line(tr,(0,24),(180,24),(14,14,14),3);f=np.full((160,160,3),(30,29,29),np.uint8);c=80
    cv2.circle(f,(c,c),76,(44,42,42),3,cv2.LINE_AA);cv2.circle(f,(c,c),54,tuple(int(v*.42) for v in rim),-1,cv2.LINE_AA);cv2.circle(f,(c,c),54,rim,6,cv2.LINE_AA)
    for i in range(n):
        a=i*2*np.pi/n;p=lambda q,d:(int(c+np.cos(a+q)*d),int(c+np.sin(a+q)*d));cv2.fillPoly(f,[np.array([p(-.30,16),p(-.17,52),p(.17,52),p(.30,16)],np.int32)],rim,cv2.LINE_AA);cv2.line(f,p(-.02,18),p(-.02,48),tuple(int(min(255,v*1.2)) for v in rim),2,cv2.LINE_AA)
    cv2.circle(f,(c,c),17,hub,-1,cv2.LINE_AA);cv2.circle(f,(c,c),17,tuple(int(v*.7) for v in rim),3,cv2.LINE_AA);cv2.circle(f,(c-3,c-3),6,rim,-1,cv2.LINE_AA)
    K.lathe(name,tr,w,[(0,r*.86),(.05,r*.97),(.18,r),(.82,r),(.95,r*.97),(1,r*.86)],rep=2,seg=22,axis='x',caps=(cv2.flip(f,1),f),off=-w/2)
def bar(K,name,sz,cols,off,base=(40,38,38)):
    # warning lights on the roof
    w,h,d=sz;t=np.full((40,160,3),base,np.uint8);n=len(cols)
    for i,c in enumerate(cols):x0=int(6+i*148/n);x1=int(6+(i+1)*148/n)-4;cv2.rectangle(t,(x0,4),(x1,35),c,-1);cv2.rectangle(t,(x0+2,7),(x1-2,16),tuple(int(min(255,v+110)) for v in c),-1)
    s=cv2.resize(t[:,8:40],(40,40));K.box(name,(w,h,d),t,B=t,S=s,U=t,bv=.22,off=off,taper=(.94,.7))
def simple(c,w=60,h=60,seed=1,**k):return plate(w,h,c,seed,.8,1,0,**k)
def decal(K,name,q,sz,c,bg,x,y,z,w=96,h=30):
    # lettering that reads the right way on both flanks
    t=text(np.full((h*3,w*3,3),bg,np.uint8),q,(w*3//2,h*3//2),sz*3,c);o=[]
    for s in(-1,1):n=f'{name}{s}';K.box(n,(w,h,2),t,B=t,S=t,U=t,bv=.1,tk=.6);turn(K,n,'y',90*s,off=(s*x,y,z));o.append(n)
    return o
def finish(K,L,h=230,extra=None):
    K.bones=[['body',None,0,0,0]]+(extra or []);R=L*.62;K.save(kit=1,box=[R,h,R*.55]);
def flat(w,h,c,seed=1):p=Paint(w,h,c,seed,.25);return p
RD=(38,30,196)
# ---------------- police car: low, long bonnet, blue with a white door band ----------------
if 'police' in WHO:
    L,ty=600,150;K=Kit('v_police',150,W=1024);s=Paint(L,ty,BLU,3);wx=(118,470);wy,wr0=118,38
    s.poly([(0,72),(600,86),(600,112),(0,108)],WHT);s.poly([(0,108),(600,112),(600,115),(0,112)],GLD);s.glass([(150,44),(196,8),(292,4),(292,44)]);s.glass([(300,4),(352,8),(424,50),(300,46)]);s.seam([(146,50),(140,110)]);s.seam([(296,6),(296,122)]);s.seam([(296,122),(150,122)]);s.seam([(296,122),(424,122),(432,56)])
    for x in(256,404):s.rect(x,60,24,5,(40,38,38),r=2);s.rect(x+1,60.5,20,2.4,(210,208,206))
    s.text('POLICE',232,92,24,(120,40,16));s.circ(372,93,12,(40,150,220));s.circ(372,93,8,(90,210,255));s.lamp(566,70,30,14,(230,240,250));s.lamp(2,66,22,16,(40,30,230));s.rect(0,126,600,24,(30,28,28))
    for x in wx:s.arch(x,wy,46)
    t=Paint(L,164,BLU,4,.3);t.rect(0,56,600,52,WHT,.95);t.glass([(424,14),(424,150),(350,138),(350,26)]);t.glass([(196,26),(196,138),(142,150),(142,14)]);t.seam([(432,10),(560,24),(560,140),(432,154)]);t.seam([(136,14),(40,20),(40,144),(136,150)]);
    f=Paint(164,130,BLU,5,.6);f.grille(44,74,76,24,4);f.lamp(6,58,32,16,(236,244,252));f.lamp(126,58,32,16,(236,244,252));f.rect(0,104,164,26,(34,32,32));f.rect(62,84,40,14,(240,240,240),r=2);b=Paint(164,130,BLU,6,.6);b.lamp(6,56,38,16,(40,30,230));b.lamp(120,56,38,16,(40,30,230));b.rect(56,66,52,18,(236,236,236),r=2);b.rect(0,104,164,26,(34,32,32))
    Z=[(-300,72,62,24,70,86),(-288,78,66,20,78,92),(-200,81,68,18,92,98),(-160,82,66,18,96,102),(-108,82,56,18,98,141),(-60,82,56,18,98,147),(0,82,56,18,98,148),(48,82,57,18,98,143),(124,82,66,18,97,101),(200,81,66,18,90,96),(270,78,62,18,78,84),(300,66,54,24,66,70)]
    loft(K,'hull',Z,s,t,f,b,L,ty);bar(K,'lb',(104,13,24),[(40,30,240),(40,30,240),(245,240,240),(250,110,30),(250,110,30)],(0,155,-4));K.box('sp',(150,6,28),simple((60,40,26)),bv=.3,off=(0,112,-284));K.box('spl',(6,16,16),simple(BLK),off=(-54,104,-282));K.box('spr',(6,16,16),simple(BLK),off=(54,104,-282))
    for q in(-1,1):K.box(f'mr{q}',(18,11,14),simple(BLU),bv=.3,off=(q*88,106,108))
    merge(K,'hull',['hull','lb','sp','spl','spr','mr-1','mr1']);wheel(K,'wh',wr0,30);K.put('hull','hull','body')
    E=[]
    for i,z in enumerate((wx[0]-300,wx[1]-300)):
        for q,n in((-1,'R'),(1,'L')):E.append([f'w{i}{n}','body',q*70,32,z]);K.put('wh','wh',f'w{i}{n}')
    finish(K,L,230,E)
# ---------------- fire engine: tall red box, silver shutters, ladder on the roof ----------------
if 'fire' in WHO:
    L,ty=640,214;K=Kit('v_fire',214,W=1024);s=Paint(440,190,RD,3)
    for i in range(4):
        x=14+i*106;s.rect(x-3,18,100,96,(26,24,24),r=3);s.grad(s.rr(x,21,94,90,2),(236,234,232),(150,146,144))
        for j in range(11):s.line((x+1,27+j*8),(x+93,27+j*8),(118,114,112),1);s.line((x+1,28.4+j*8),(x+93,28.4+j*8),(250,250,250),.6)
        s.rect(x+38,100,18,6,(50,48,46),r=2)
    s.rect(0,122,440,20,WHT)
    for i in range(22):s.poly([(i*20,122),(i*20+10,122),(i*20+20,142),(i*20+10,142)],(40,150,250))
    s.rect(0,4,440,8,GLD);s.rect(0,150,440,40,(40,36,38))
    for x in(100,200):s.arch(x,186,52)
    top=Paint(440,176,(150,146,144),5,.2);[top.line((10+i*22,8),(10+i*22,168),(108,104,102),1.2) for i in range(20)];fr=Paint(176,190,RD,6,.5);fr.grille(30,30,116,60,6);bk=Paint(176,190,RD,7,.5);bk.rect(24,24,128,104,(60,56,56),r=3);[bk.line((26,34+i*10),(150,34+i*10),(200,196,194),1.4) for i in range(10)];bk.lamp(6,132,24,18,(40,30,235));bk.lamp(146,132,24,18,(40,30,235))
    for i in range(9):bk.poly([(i*22-10,156),(i*22+2,156),(i*22+14,186),(i*22+2,186)],(40,200,250))
    K.box('box',(168,150,412),fr.out(),B=bk.out(),S=s.out(0,1.3),U=cv2.rotate(top.out(),cv2.ROTATE_90_CLOCKWISE),bv=.05,off=(0,120,-104))
    c=Paint(230,190,RD,9);c.glass([(20,30),(98,30),(98,88),(20,88)]);c.glass([(108,30),(170,30),(200,88),(108,88)]);c.seam([(103,24),(103,160)]);c.seam([(14,24),(14,160),(208,160)]);c.rect(0,104,230,20,WHT);c.rect(0,124,230,4,GLD);c.rect(76,96,18,5,(210,206,204),r=2);c.rect(120,96,18,5,(210,206,204),r=2);c.text('119',58,142,26,(240,240,245));c.rect(0,168,230,22,(40,36,38));c.arch(128,186,52);c.lamp(196,134,28,16,(232,242,252))
    t=Paint(230,172,RD,10,.25);t.rect(6,14,140,144,WHT,.9);t.seam([(150,6),(150,166)]);t.glass([(180,12),(222,20),(222,152),(180,160)]);f=Paint(172,190,RD,11,.6);f.glass([(10,22),(162,22),(166,90),(6,90)]);f.line((86,22),(86,90),(26,24,24),2);f.rect(0,102,172,16,WHT);f.grille(46,122,80,26,4,(170,166,164));f.lamp(8,124,30,20,(236,244,252));f.lamp(134,124,30,20,(236,244,252));f.rect(0,154,172,36,(196,192,190));f.rect(56,160,60,16,(240,240,240),r=2);f.text('119',86,168,16,(40,30,180))
    Z=[(-115,84,80,30,104,198),(-100,85,82,28,104,206),(20,85,82,28,104,206),(62,85,80,28,104,202),(100,84,74,28,100,108),(115,80,70,32,92,98)]
    loft(K,'cab',Z,c,t,f,bk,230,206);turn(K,'cab','x',0,off=(0,0,212));K.box('neck',(150,120,16),simple((52,48,50)),bv=.1,off=(0,110,100))
    bar(K,'lb',(140,18,30),[(40,30,240),(30,150,255),(245,240,240),(30,150,255),(40,30,240)],(0,216,190));K.box('chs',(130,22,610),simple((44,40,42),40,120),bv=.1,off=(0,34,-10));K.box('bmp',(176,26,20),simple((200,196,194)),bv=.25,off=(0,38,330))
    # ladder: two rails with rungs, twice, lying over the roof and reaching past the cab
    ld=np.full((90,460,3),(24,22,22),np.uint8);
    for y in(8,80):cv2.line(ld,(0,y),(460,y),(214,210,208),13)
    for x in range(12,460,26):cv2.line(ld,(x,8),(x,80),(196,192,190),7,cv2.LINE_AA)
    lt=cv2.rotate(ld,cv2.ROTATE_90_CLOCKWISE);rl=simple((206,202,200),120,20,4)
    for i,(w,l,z,y) in enumerate(((58,470,-20,232),(42,440,70,241))):
        K.box(f'ld{i}',(w-8,5,l),simple((160,156,154)),S=rl,U=lt,bv=.1,off=(0,y,z))
        for q in(-1,1):K.box(f'lr{i}{q}',(6,17,l),rl,S=rl,U=rl,bv=.15,off=(q*w/2,y+3,z))
    K.box('bsk',(70,34,44),simple((60,196,255)),bv=.12,off=(0,250,300));K.lathe('trn',simple((70,66,66)),22,[(0,40),(1,36)],caps=(None,dome()));turn(K,'trn','y',0,off=(0,196,-190));merge(K,'ladder',['ld0','ld1','lr0-1','lr01','lr1-1','lr11','bsk','trn'])
    turn(K,'ladder','x',-3.2,off=(0,0,0));merge(K,'hull',['box','cab','neck','lb','chs','bmp']);wheel(K,'wh',45,34,n=8);K.put('hull','hull','body');K.put('ladder','ladder','body');E=[]
    for i,z in enumerate((-210,-110,225)):
        for q,n in((-1,'R'),(1,'L')):E.append([f'w{i}{n}','body',q*72,45,z]);K.put('wh','wh',f'w{i}{n}')
    finish(K,680,330,E)
# ---------------- ambulance ----------------
if 'medi' in WHO:
    L,ty=560,206;K=Kit('v_medi',206,W=1024);s=Paint(L,ty,WHT,3);s.rect(0,118,560,24,(44,40,214));
    for i,c in enumerate(((44,40,214),(40,200,250),(90,150,30))*4):s.rect(i*31,118,31,24,c)
    s.rect(0,146,560,5,GLD);g=(92,150,28);s.rect(112,36,22,66,g,r=2);s.rect(90,58,66,22,g,r=2);s.glass([(214,30),(284,30),(284,84),(214,84)]);s.seam([(204,18),(204,160),(294,160),(294,18),(204,18)]);s.seam([(340,20),(340,166)]);s.glass([(384,60),(396,34),(444,34),(498,84),(384,84)]);s.seam([(372,28),(372,164),(484,164),(500,96)]);s.rect(392,98,22,5,(60,58,56),r=2);s.text('119',330,72,24,(44,40,214));s.lamp(6,24,18,18,(40,30,235));s.lamp(312,24,18,18,(40,30,235));s.lamp(522,104,32,16,(232,242,252));s.rect(0,170,560,36,(46,42,42))
    for x in(112,454):s.arch(x,170,48)
    t=Paint(L,168,WHT,5,.15);t.rect(60,66,150,36,g);t.rect(117,20,36,128,g);t.glass([(498,16),(498,152),(446,140),(446,28)]);t.seam([(504,16),(504,152)]);t.rect(8,8,330,8,(44,40,214));t.rect(8,152,330,8,(44,40,214))
    f=Paint(168,206,WHT,6,.5);f.rect(0,118,168,22,(44,40,214));f.grille(46,136,76,26,4);f.lamp(6,112,34,20,(236,244,252));f.lamp(128,112,34,20,(236,244,252));f.rect(0,170,168,36,(190,186,184));f.text('119',84,129,18,(250,250,250));b=Paint(168,206,WHT,7,.4);b.seam([(84,20),(84,166)]);b.glass([(18,34),(76,34),(76,84),(18,84)]);b.glass([(92,34),(150,34),(150,84),(92,84)]);b.lamp(4,130,18,30,(40,30,235));b.lamp(146,130,18,30,(40,30,235));b.rect(0,170,168,36,(190,186,184))
    for i in range(8):b.poly([(i*24-10,104),(i*24+2,104),(i*24+14,124),(i*24+2,124)],(44,40,214))
    Z=[(-280,82,80,30,120,198),(-270,84,82,26,120,204),(40,84,82,26,120,204),(54,84,78,26,120,198),(56,82,68,26,116,178),(110,82,68,26,116,178),(166,82,68,26,114,176),(224,81,70,26,112,122),(268,78,66,26,102,108),(280,70,60,32,90,96)]
    loft(K,'hull',Z,s,t,f,b,L,ty);bar(K,'lb',(120,16,28),[(40,30,240),(40,30,240),(245,240,240),(250,110,30),(250,110,30)],(0,186,86));bar(K,'lb2',(150,14,20),[(40,30,240),(245,240,240),(40,30,240)],(0,210,-250))
    for q in(-1,1):K.box(f'mr{q}',(16,24,10),simple(BLK),bv=.3,off=(q*92,132,190))
    merge(K,'hull',['hull','lb','lb2','mr-1','mr1']);wheel(K,'wh',42,32);K.put('hull','hull','body');E=[]
    for i,z in enumerate((112-280,454-280)):
        for q,n in((-1,'R'),(1,'L')):E.append([f'w{i}{n}','body',q*72,40,z]);K.put('wh','wh',f'w{i}{n}')
    finish(K,600,290,E)
# ---------------- racing car: a wedge on big wheels with a jet at the back ----------------
if 'racer' in WHO:
    L,ty=620,112;K=Kit('v_racer',150,W=1024);s=Paint(L,ty,RD,3);s.poly([(60,72),(610,92),(610,100),(60,88)],WHT);s.poly([(60,88),(610,100),(610,103),(60,92)],GLD);s.poly([(150,40),(330,36),(560,86),(500,86),(330,56),(150,58)],(250,250,250),.18);s.circ(150,74,17,WHT);s.circ(150,74,17,(30,28,28),1.5);s.text('1',150,74,24,(30,28,30));s.grille(204,54,46,20,4);s.seam([(260,40),(268,96)]);s.lamp(556,86,34,7,(236,244,252));s.rect(0,100,620,12,(28,26,26))
    t=Paint(L,120,RD,4,.25);t.poly([(200,48),(616,54),(616,66),(200,72)],WHT);t.poly([(200,58),(616,58),(616,62),(200,62)],GLD);t.seam([(420,14),(560,34),(560,86),(420,106)]);t.grille(100,30,60,60,6);f=Paint(120,112,RD,5,.6);f.rect(10,90,100,16,(20,18,18));b=Paint(120,112,RD,6,.6);b.grille(14,50,92,44,5)
    Z=[(-300,40,34,26,60,70),(-260,54,48,20,62,78),(-150,60,50,16,60,78),(-60,60,46,16,58,74),(60,56,40,16,54,66),(170,46,32,16,42,48),(270,34,24,16,28,32),(306,24,16,18,23,25)]
    loft(K,'hull',Z,s,t,f,b,L,ty);gl=glass(120,160,(120,214,255),(20,84,170));K.lathe('can',gl,190,[(0,3),(.14,20),(.36,30),(.62,29),(.86,17),(1,3)],rep=1,seg=20,axis='z',ell=(.95,1.0));turn(K,'can','x',6,off=(0,76,-60))
    K.lathe('jt',rings(200,180,[(70,64,62),WHT,RD,WHT,(60,56,54)]),190,[(0,24),(.05,34),(.16,38),(.80,38),(.92,33),(1,24)],rep=2,seg=20,axis='z',caps=(nozzle(),dome(96,(46,44,44))));turn(K,'jt','x',0,off=(0,104,-268))
    wg=simple(RD,200,60,8);wg[24:36]=WHT;K.box('wing',(190,8,52),simple((40,38,38)),S=simple(RD),U=wg,bv=.2,off=(0,150,-286))
    for q in(-1,1):K.box(f'wp{q}',(8,70,40),simple((40,38,38)),bv=.2,off=(q*46,116,-280));K.box(f'we{q}',(6,34,62),simple(RD),bv=.2,off=(q*96,148,-286));K.box(f'pod{q}',(34,34,170),simple((40,38,38)),B=vents(60,60),S=s.out()[40:100,150:330],U=simple(RD),bv=.2,off=(q*72,40,-60),taper=(.8,.9));K.box(f'ax{q}',(60,8,14),simple((60,58,58)),off=(q*62,38,196))
    fw=simple(RD,240,50,9);fw[18:28]=WHT;K.box('fw',(196,6,44),simple((40,38,38)),S=simple(RD),U=fw,bv=.2,off=(0,20,292))
    merge(K,'hull',['hull','can','jt','wing','fw']+[f'{n}{q}' for n in('wp','we','pod','ax') for q in(-1,1)]);wheel(K,'wh',46,44,GLD);wheel(K,'wf',38,34,GLD);K.put('hull','hull','body');E=[]
    for i,(z,x,r,w) in enumerate(((-196,86,46,'wh'),(196,90,38,'wf'))):
        for q,n in((-1,'R'),(1,'L')):E.append([f'w{i}{n}','body',q*x,r,z]);K.put(w,w,f'w{i}{n}')
    finish(K,640,230,E)
# ---------------- fighter: the same silver, red and gold as the robot ----------------
if 'jet' in WHO:
    K=Kit('v_jet',160,W=1024);bd=plate(320,420,SIL,3,.5,0,0,[((0,.22),(1,.22)),((0,.46),(1,.46)),((0,.70),(1,.70)),((.25,.12),(.25,1)),((.75,.12),(.75,1)),((.5,.3),(.5,1))]);bd[:44]=(96,90,88);bd[44:56]=RED;bd[250:262]=RED;bd[268:271]=GLD;r=RS(3)
    for _ in range(90):x,y=r.randint(4,316),r.randint(4,416);cv2.circle(bd,(x,y),1,(100,96,94),-1)
    K.lathe('bod',bd,600,[(0,30),(.05,36),(.30,42),(.55,40),(.74,31),(.88,18),(.97,6),(1,1)],rep=2,seg=22,axis='z',ell=(1.25,.92),caps=(nozzle(),None));turn(K,'bod','x',0,off=(0,70,-290))
    gl=glass(150,210,(70,190,255),(20,84,190));K.lathe('can',gl,170,[(0,3),(.16,18),(.42,28),(.66,26),(.88,14),(1,2)],rep=1,seg=18,axis='z',ell=(.86,1.0));turn(K,'can','x',7,off=(0,102,24))
    for q in(-1,1):
        K.box(f'in{q}',(46,52,250),vents(90,100),B=simple((60,56,54)),S=plate(300,70,SIL,5,1,1,26,[((.5,0),(.5,1))]),U=plate(60,300,SIL,6,1,1,0),bv=.18,off=(q*54,62,-90),taper=(.9,1));K.lathe(f'en{q}',rings(200,100,[GUN,SIL,GUN]),80,[(0,20),(.1,26),(.7,30),(1,26)],rep=2,seg=16,axis='z',caps=(nozzle(),None));turn(K,f'en{q}','x',0,off=(q*48,62,-290))
        t=wingtex('05') if q>0 else text(wingtex('')[:,::-1].copy(),'05',(210,138),62,(38,34,34));WP=[(6,20),(60,22),(330,96),(410,150),(408,176),(330,186),(120,206),(6,200)];pl=WP if q>0 else [(420-x,y) for x,y in WP]
        K.cut(f'wg{q}',cutout(t,pl),None,(6 if q>0 else 414,110),k=.62,d=6,r=.12,step=22,tk=.8,back=wingtex('',left=1)[:,::1 if q>0 else -1].copy());turn(K,f'wg{q}','x',-90,off=(q*66,62,-90))
        f=cutout(plate(150,180,RED,3,1,0,0,[((.1,.6),(.9,.6))]),[(10,172),(40,60),(84,8),(128,10),(136,172)]);K.cut(f'tl{q}',f,None,(74,172),k=.62,d=5,r=.2,step=16,back=f[:,:,:3].copy());turn(K,f'tl{q}','y',90,off=(0,0,0));turn(K,f'tl{q}','z',-q*16,off=(q*52,82,-250))
        e=cutout(plate(160,90,SIL,4,1,0,0),[(4,10),(150,50),(150,72),(4,82)] if q>0 else [(156,10),(10,50),(10,72),(156,82)]);K.cut(f'el{q}',e,None,(4 if q>0 else 156,46),k=.62,d=4,r=.2,step=16,back=e[:,:,:3].copy());turn(K,f'el{q}','x',-90,off=(q*66,58,-262))
        K.lathe(f'ms{q}',rings(120,120,[RED,WHT,WHT,(60,56,54)]),150,[(0,9),(.8,10),(1,1)],rep=1,seg=12,axis='z');turn(K,f'ms{q}','x',0,off=(q*150,44,-130))
    merge(K,'hull',['bod','can']+[f'{n}{q}' for n in('in','en','wg','tl','el','ms') for q in(-1,1)]);K.put('hull','hull','body');finish(K,640,240)
# ---------------- rescue helicopter ----------------
if 'copter' in WHO:
    L,ty=330,190;K=Kit('v_copter',240,W=1024);s=Paint(L,ty,ORG,3);s.rect(0,112,330,12,WHT);s.rect(0,124,330,66,NVY);s.glass([(24,42),(94,42),(94,98),(24,98)]);s.glass([(108,42),(178,42),(178,98),(108,98)]);s.glass([(196,40),(240,34),(318,102),(196,104)]);s.seam([(101,30),(101,170)]);s.seam([(186,28),(186,170)]);s.seam([(16,30),(16,170)]);s.rect(150,106,18,4,(40,38,38));s.text('RESCUE',84,142,24,(250,250,250));s.text('119',268,116,20,(250,250,250));s.bolts(20,310,178,16)
    t=Paint(L,140,ORG,4,.25);t.rect(20,20,150,100,(196,192,190),r=6);t.grille(34,34,50,72,6);t.grille(100,34,50,72,6);t.glass([(238,16),(300,34),(300,106),(238,124)]);f=Paint(140,190,ORG,5,.6);f.glass([(12,60),(128,60),(120,120),(20,120)]);f.line((70,60),(70,120),(30,28,28),2);f.rect(0,122,140,68,NVY);f.lamp(56,140,28,22,(236,250,255));b=Paint(140,190,ORG,6,.6);b.rect(0,122,140,68,NVY)
    Z=[(-165,34,28,70,120,150),(-140,56,48,46,116,172),(-80,66,58,34,112,184),(30,68,58,32,112,184),(76,67,54,32,108,176),(120,60,44,34,96,142),(150,44,32,44,84,110),(165,24,16,58,76,88)]
    loft(K,'cab',Z,s,t,f,b,L,ty);bm=rings(200,300,[ORG,ORG,WHT,ORG,ORG,ORG]);K.lathe('boom',bm,280,[(0,13),(.10,14),(.7,21),(1,30)],rep=2,seg=16,axis='z');turn(K,'boom','x',-3,off=(0,140,-420))
    fn=cutout(plate(130,190,ORG,3,1,0,0,[((.1,.55),(.9,.55))]),[(20,180),(8,70),(30,8),(70,6),(112,180)]);fn[60:80,:,:3]=WHT;K.cut('fin',fn,None,(66,150),k=.66,d=8,r=.3,step=16,back=fn[:,:,:3].copy());turn(K,'fin','y',90,off=(0,150,-420));K.box('stb',(120,6,34),simple(ORG),U=simple(ORG),bv=.25,off=(0,138,-372))
    K.box('gear',(76,34,150),simple((190,186,184)),B=vents(80,60),S=vents(150,50,n=4),U=simple((150,146,144)),bv=.25,off=(0,196,-50),taper=(.8,.8));K.lathe('mast',simple((70,66,64)),40,[(0,13),(.6,10),(.62,20),(1,16)],caps=(None,dome()));turn(K,'mast','y',0,off=(0,208,-30))
    for q in(-1,1):
        K.lathe(f'sk{q}',simple((206,202,200)),300,[(0,4),(.04,7),(.96,7),(1,4)],seg=10,axis='z');turn(K,f'sk{q}','x',0,off=(q*62,4,-150))
        for z in(-70,60):K.box(f'st{q}{z}',(8,44,10),simple((60,56,54)),off=(0,0,0));turn(K,f'st{q}{z}','z',q*24,off=(q*54,22,z))
        K.lathe(f'gn{q}',rings(80,120,[(60,56,54),SIL,(60,56,54)]),86,[(0,9),(.7,10),(.72,5),(1,5)],seg=10,axis='z',caps=(None,dome()));turn(K,f'gn{q}','x',0,off=(q*76,58,10))
    merge(K,'hull',['cab','boom','fin','stb','gear','mast']+[f'{n}{q}' for n in('sk','gn') for q in(-1,1)]+[f'st{q}{z}' for q in(-1,1) for z in(-70,60)])
    bl=np.full((28,300,3),(46,44,44),np.uint8);bl[:,262:300]=(40,200,250);bl[4:9]=(96,92,90)
    for i in range(4):K.box(f'bl{i}',(292,5,24),simple((46,44,44)),B=simple((46,44,44)),S=simple((46,44,44)),U=bl,bv=.3,off=(150,0,0));turn(K,f'bl{i}','y',i*90)
    merge(K,'rotor',[f'bl{i}' for i in range(4)])
    for i in range(3):K.box(f'tb{i}',(5,76,11),simple((60,58,58)),bv=.3,off=(0,0,0));turn(K,f'tb{i}','x',i*60)
    merge(K,'trot',[f'tb{i}' for i in range(3)]);K.put('hull','hull','body');K.put('rotor','rotor','rot');K.put('trot','trot','tr');finish(K,640,330,[['rot','body',0,250,-30],['tr','body',14,186,-428]])
# ---------------- crawler machines ----------------
def crawler(K,x,w,h,l,col,z=0):
    I=source('fork')[6];trd=quad(I,[(52,520),(120,512),(124,560),(40,566)],96,64);sd=plate(300,100,(58,56,54),13,1,1,0);n=7
    for i in range(n):cx=int(34+i*232/(n-1));cv2.circle(sd,(cx,56),18,(30,30,32),-1,cv2.LINE_AA);cv2.circle(sd,(cx,56),13,col,-1,cv2.LINE_AA);cv2.circle(sd,(cx,56),5,(36,38,40),-1,cv2.LINE_AA)
    for q in(-1,1):K.track(f'tk{q}',trd,sd,w,h,l,rep=9);turn(K,f'tk{q}','x',0,off=(q*x,0,z))
    return['tk-1','tk1']
if 'dozer' in WHO:
    K=Kit('v_dozer',240,W=1024);OR=(34,96,232);tr=crawler(K,76,48,92,400,OR,-20);s=Paint(250,104,OR,3);s.grille(30,20,90,56,6);s.rect(0,84,250,8,(40,38,38));s.bolts(10,240,98,12);f=vents(140,104,(120,116,112),7,(60,58,56))
    K.box('eng',(116,92,210),f,B=simple(OR),S=s.out(0,1.4),U=plate(110,200,OR,6,1,1,24,[((.5,0),(.5,1))]),bv=.12,off=(0,128,84),taper=(.9,.98));c=Paint(130,130,OR,8,.4);c.glass([(10,12),(120,12),(120,84),(10,84)]);c.seam([(65,10),(65,124)]);K.box('cab',(126,132,126),c.out(0,1.3),B=c.out(0,1.3),S=c.out(0,1.3),U=simple(OR),bv=.08,off=(0,176,-88),taper=(.88,.86));K.box('rf',(138,12,140),simple(YEL),bv=.3,off=(0,246,-86));bar(K,'lb',(60,12,18),[(30,150,255),(30,150,255)],(0,258,-86));K.box('und',(110,50,330),simple((54,50,50)),bv=.1,off=(0,62,-10))
    for q in(-1,1):K.lathe(f'ex{q}',simple((180,176,174)),70,[(0,8),(.8,8),(.82,11),(1,11)],seg=12,caps=(None,dome(96,(20,20,20))));turn(K,f'ex{q}','y',0,off=(q*34,170,100));K.box(f'arm{q}',(16,22,230),simple((60,56,54)),bv=.2,off=(q*110,54,130));K.lathe(f'ram{q}',simple((214,210,208)),74,[(0,11),(.5,11),(.52,7),(1,7)],seg=10,axis='z');turn(K,f'ram{q}','x',20,off=(q*44,110,176))
    F=source('fork')[0];hz=quad(F[:,:,:],[(158,197),(240,194),(240,206),(158,210)],300,40);bl=plate(320,190,(176,172,170),11,1,1,0,[((0,.3),(1,.3)),((0,.6),(1,.6))]);bl[150:188,3:317]=cv2.resize(hz,(314,38));PRF=[(-40*np.cos(a)+40,78-160*(a+1.15)/2.3) for a in np.linspace(-1.15,1.15,11)];shell(K,'bld',bl,PRF,310,th=13);turn(K,'bld','y',0,off=(0,86,246))
    K.box('rip',(20,90,20),simple((60,56,54)),bv=.2,off=(0,60,-236));merge(K,'hull',tr+decal(K,'dc','GIGA',24,(36,34,34),(34,92,216),59,150,134,84,30)+['eng','cab','rf','lb','und','bld','rip']+[f'{n}{q}' for n in('ex','arm','ram') for q in(-1,1)]);K.put('hull','hull','body');finish(K,620,320)
if 'fork' in WHO:
    K=Kit('v_fork',300,W=1024);tr=crawler(K,72,46,84,360,YEL);s=Paint(300,110,YEL,3);s.grille(20,22,80,46,5);s.grille(112,22,50,30,4);s.rect(0,88,300,10,(40,38,38));s.bolts(10,290,104,14)
    for i in range(16):s.poly([(i*20-8,88),(i*20+2,88),(i*20+12,98),(i*20+2,98)],YEL)
    K.lathe('ring',simple((60,56,54)),20,[(0,58),(1,58)],caps=(None,dome()));turn(K,'ring','y',0,off=(0,82,-10));K.box('hse',(150,96,250),simple(YEL),B=vents(140,90,n=6),S=s.out(0,1.3),U=plate(150,240,YEL,6,1,1,24,[((.5,0),(.5,1)),((0,.5),(1,.5))]),bv=.10,off=(0,150,-60));K.box('cw',(154,64,46),plate(150,60,(62,58,56),8,1,1,20),bv=.3,off=(0,136,-196))
    c=Paint(120,150,YEL,8,.4);c.glass([(8,10),(112,10),(112,100),(8,100)]);c.line((60,10),(60,100),(36,34,34),3);K.box('cab',(66,140,112),c.out(0,1.3),B=c.out(0,1.3),S=c.out(0,1.3),U=simple(YEL),bv=.08,off=(-40,190,50),taper=(.95,.86));bar(K,'lb',(44,12,18),[(30,150,255),(30,150,255)],(-40,268,40));merge(K,'hull',tr+decal(K,'dc','GIGA',26,(36,34,34),(36,160,220),76,160,-120,90,34)+['ring','hse','cw','cab','lb'])
    # the painted digger arm of the robot: boom up, stick down, bucket curled
    A=[(n,'arm') for n in()];digger(K,'d',1.0,170,1.45,52,42,96) if 0 else None
    bmS=plate(260,60,YEL,21,1,1,30);K.box('b1',(34,40,190),simple(YEL),S=bmS,U=bmS,bv=.14);turn(K,'b1','x',-52,off=(34,214,130));K.box('b2',(32,36,150),simple(YEL),S=bmS,U=bmS,bv=.14);turn(K,'b2','x',-14,off=(34,306,256));K.box('st',(28,170,34),plate(60,200,YEL,22,1,1,0),S=plate(60,200,YEL,23,1,1,24),bv=.14,taper=(1,1.3));turn(K,'st','x',-18,off=(34,240,336))
    for n,y,z in(('j1',150,72),('j2',284,190),('j3',316,322),('j4',160,362)):K.lathe(n,simple((66,62,60)),46,[(0,14),(1,14)],seg=14,axis='x',caps=(dome(),dome()));turn(K,n,'x',0,off=(11,y,z))
    for n,y,z,a,l in(('r1',206,166,-60,150),('r2',330,250,-6,130),('r3',246,366,70,130)):K.lathe(n,simple((214,210,208)),l,[(0,6),(.45,6),(.47,9),(1,9)],seg=10,axis='z');turn(K,n,'x',a,off=(34,y,z-l/2*np.cos(np.radians(a))))
    PRF=[(40,30),(8,34),(-26,14),(-40,-24),(-28,-60),(8,-78)];shell(K,'bk',plate(100,150,(78,74,72),24,1,1,0),PRF,84,th=9);
    for q in(-1,1):e=cutout(plate(120,130,(70,66,64),25,1,0,0),[(12,38),(46,16),(104,16),(96,60),(66,122),(20,96)]);K.cut(f'ck{q}',e,None,(60,62),k=.78,d=4,r=.2,step=14);turn(K,f'ck{q}','y',90,off=(q*42,-24,0))
    for i in range(4):K.box(f'tt{i}',(12,26,8),simple((190,186,184)),bv=.3,taper=(1,1),off=((i-1.5)*21,-86,16))
    merge(K,'bk',['bk','ck-1','ck1']+[f'tt{i}' for i in range(4)]);turn(K,'bk','x',14,off=(34,132,360));merge(K,'arm',['b1','b2','st','j1','j2','j3','j4','r1','r2','r3','bk']);K.put('hull','hull','body');K.put('arm','arm','body');finish(K,740,380)
if 'tank' in WHO:
    K=Kit('v_tank',220,W=1024);tr=crawler(K,86,54,88,470,tuple(int(v*1.3) for v in OLV));sk=olv(300,40,7,1,1,24)
    for q in(-1,1):K.box(f'sk{q}',(58,12,480),simple(OLV),S=sk,U=olv(60,300,8,1,1,0),bv=.2,off=(q*86,92,0))
    gp=olv(200,120,31,1,1,24,[((0,.5),(1,.5))]);cv2.circle(gp,(34,40),14,(30,34,34),-1,cv2.LINE_AA);cv2.circle(gp,(34,40),10,(150,226,255),-1,cv2.LINE_AA);cv2.circle(gp,(166,40),14,(30,34,34),-1,cv2.LINE_AA);cv2.circle(gp,(166,40),10,(150,226,255),-1,cv2.LINE_AA)
    K.box('hl',(124,70,450),gp,B=vents(130,70,(62,84,80),4),S=olv(300,60,32,1,1,24),U=olv(120,300,33,1,1,26,[((0,.3),(1,.3)),((0,.75),(1,.75))]),bv=.2,off=(0,82,0));K.box('gl',(170,14,90),gp,U=gp,S=simple(OLV),bv=.2);turn(K,'gl','x',34,off=(0,96,214))
    tt=olv(320,90,41,1,0,36,[((0,.75),(1,.75))]);K.lathe('tur',tt,72,[(0,82),(.10,92),(.62,80),(.86,60),(1,50)],rep=1,seg=26,ell=(.92,1.16),caps=(None,dome(96,OLV)));turn(K,'tur','y',0,off=(0,110,-20));K.box('mnt',(56,42,60),simple(OLV),bv=.25,off=(0,148,84));K.lathe('gun',rings(120,300,[GUN,OLV,OLV,OLV,OLV]),290,[(0,16),(.80,13),(.81,21),(.98,21),(1,14)],seg=16,axis='z',caps=(None,dome(96,(24,24,24))));turn(K,'gun','x',-2,off=(0,150,100));K.lathe('hat',olv(100,30,9,1,1,0),16,[(0,28),(.7,28),(1,22)],caps=(None,dome(96,OLV)));turn(K,'hat','y',0,off=(-28,180,-40));K.lathe('mg',simple((50,48,46)),90,[(0,5),(1,4)],seg=8,axis='z');turn(K,'mg','x',0,off=(-28,206,-30))
    merge(K,'hull',tr+decal(K,'dc','06',28,(214,226,226),OLV,78,142,-24,58,34)+['sk-1','sk1','hl','gl','tur','mnt','gun','hat','mg']);K.put('hull','hull','body');finish(K,760,260)
# ---------------- things that stand in the street, all in one file: one bone each, white paint is tinted in the game ----------------
if 'props' in WHO:
    K=Kit('v_props',150,W=1024);PW=(236,234,232)
    L,ty=560,160;s=Paint(L,ty,PW,3);wy=128
    s.glass([(120,56),(168,12),(268,8),(268,56)]);s.glass([(278,8),(322,12),(396,58),(278,57)]);s.seam([(114,62),(110,122)]);s.seam([(273,10),(273,132)]);s.seam([(273,132),(124,132)]);s.seam([(273,132),(396,132),(404,66)]);s.line((10,96),(550,96),(120,118,116),1.6)
    for x in(230,374):s.rect(x,72,24,5,(70,68,66),r=2)
    s.lamp(526,78,30,16,(214,240,252));s.lamp(2,74,24,18,(40,30,220));s.rect(0,136,560,24,(40,38,38))
    for x in(110,440):s.arch(x,wy,46)
    t=Paint(L,164,PW,4,.3);t.glass([(396,14),(396,150),(322,138),(322,26)]);t.glass([(168,26),(168,138),(112,150),(112,14)]);t.seam([(404,10),(530,24),(530,140),(404,154)])
    f=Paint(164,140,PW,5,.6);f.grille(48,80,68,22,4);f.lamp(6,70,34,18,(236,244,252));f.lamp(124,70,34,18,(236,244,252));f.rect(0,116,164,24,(40,38,38));f.rect(60,100,44,13,(240,240,240),r=2);b=Paint(164,140,PW,6,.6);b.lamp(6,68,34,20,(40,30,220));b.lamp(124,68,34,20,(40,30,220));b.rect(56,82,52,16,(240,240,240),r=2);b.rect(0,116,164,24,(40,38,38))
    Z=[(-280,74,62,26,82,94),(-266,80,66,22,88,100),(-170,82,68,20,100,106),(-116,82,60,20,104,148),(-60,82,60,20,104,156),(10,82,60,20,104,157),(46,82,60,20,104,152),(118,82,66,20,102,106),(200,81,66,20,94,98),(262,78,62,22,82,88),(280,68,54,28,70,74)]
    loft(K,'car',Z,s,t,f,b,L,ty);wheel(K,'cw',38,28);C=['car']
    for z in(-170,160):
        for q in(-1,1):V=K.m['cw'];n=f'cw{z}{q}';K.m[n]=tuple(np.array(a) for a in V);turn(K,n,'x',0,off=(q*70,34,z));C.append(n)
    merge(K,'car',C)
    # small lorry: white cab, dark tarpaulin box
    c=Paint(180,170,PW,8);c.glass([(18,18),(96,18),(140,76),(18,76)]);c.seam([(10,12),(10,140),(120,140)]);c.rect(24,92,22,5,(70,68,66),r=2);c.arch(96,146,44);c.lamp(152,96,24,18,(214,240,252));c.rect(0,150,180,20,(40,38,38));t=Paint(180,160,PW,9,.2);f=Paint(160,170,PW,10,.6);f.glass([(8,20),(152,20),(154,76),(6,76)]);f.grille(44,104,72,22,4);f.lamp(6,100,32,18,(236,244,252));f.lamp(122,100,32,18,(236,244,252));f.rect(0,144,160,26,(40,38,38))
    loft(K,'tcab',[(-90,78,72,30,112,184),(-20,78,72,26,112,188),(10,78,70,26,112,184),(56,78,68,26,106,116),(84,76,64,28,96,104),(90,70,58,34,88,94)],c,t,f,f,180,196);turn(K,'tcab','x',0,off=(0,0,190))
    bx=Paint(360,170,(150,142,138),11,.6)
    for i in range(10):bx.line((18+i*36,8),(18+i*36,150),(96,90,88),2);bx.line((21+i*36,8),(21+i*36,150),(196,190,186),1)
    bx.rect(0,0,360,8,PW);bx.rect(0,150,360,20,PW);K.box('tbox',(168,160,350),bx.out()[:,:260],S=bx.out(0,1.2),U=simple((150,144,140),200,360,4),bv=.05,off=(0,130,-84));K.box('tch',(120,20,540),simple((44,42,42)),bv=.1,off=(0,40,0));C=['tcab','tbox','tch']
    for z in(-180,196):
        for q in(-1,1):V=K.m['cw'];n=f'tw{z}{q}';K.m[n]=tuple(np.array(a) for a in V);turn(K,n,'x',0,off=(q*68,36,z));C.append(n)
    merge(K,'van',C)
    # oil drum
    d=np.full((260,420,3),PW,np.uint8);d=Paint(210,130,PW,12,0).t
    for y in(6,44,86,122):cv2.line(d,(0,y*2),(420,y*2),(110,106,104),7);cv2.line(d,(0,y*2-5),(420,y*2-5),(255,255,255),2)
    for x in(105,315):cv2.fillPoly(d,[np.array([(x,96),(x+42,166),(x-42,166)],np.int32)],(40,200,250),cv2.LINE_AA);cv2.polylines(d,[np.array([(x,96),(x+42,166),(x-42,166)],np.int32)],True,(24,22,22),5,cv2.LINE_AA);cv2.line(d,(x,118),(x,144),(24,22,22),8);cv2.circle(d,(x,156),5,(24,22,22),-1)
    K.lathe('drum',d,210,[(0,70),(.02,74),(.32,72),(.34,76),(.36,72),(.64,72),(.66,76),(.68,72),(.98,74),(1,68)],rep=1,seg=26,caps=(None,cv2.circle(dome(96,(150,146,144)),(30,30),8,(60,58,56),-1)));turn(K,'drum','y',0,off=(0,0,0))
    # traffic cone
    c=np.full((120,60,3),(30,100,255),np.uint8);c[34:58]=(245,245,245);c[74:92]=(245,245,245);K.lathe('cone',c,150,[(0,52),(.08,46),(.96,12),(1,8)],rep=3,seg=20,caps=(None,dome(96,(24,22,22))));K.box('cb',(130,12,130),simple((40,40,44)),bv=.2,off=(0,6,0));merge(K,'cone',['cone','cb'])
    # steel supply crate and freight container
    def face(w,h,n=0):
        q=Paint(w,h,PW,13,.5)
        for i in range(1,4):q.line((0,h*i/4),(w,h*i/4),(110,106,102),3);q.line((0,h*i/4+2),(w,h*i/4+2),(255,254,252),1)
        for x,y,a,b in((0,0,w,14),(0,h-14,w,14),(0,0,14,h),(w-14,0,14,h),(w/2-7,0,14,h)):q.rect(x,y,a,b,(150,146,142));q.line((x+1,y+1),(x+1+(a if a>b else 0),y+1+(b if b>a else 0)),(252,250,248),1.2);q.line((x+(a if a<b else 0),y+(b if b<a else 0)),(x+a,y+b),(70,68,66),1.6)
        for x in(7,w/2,w-7):
            for y in(7,h*.35,h*.65,h-7):q.circ(x,y,3,(70,68,66));q.circ(x-1,y-1,1.2,(240,240,240))
        return q.out()
    K.box('crate',(170,170,170),face(150,150),B=face(150,150),S=face(150,150),U=face(150,150),bv=.06,off=(0,85,0))
    q=Paint(420,170,PW,14,.3);[(q.line((14+i*20,12),(14+i*20,158),(120,116,114),5),q.line((19+i*20,12),(19+i*20,158),(252,250,248),2)) for i in range(20)];q.rect(0,0,420,10,(170,166,164));q.rect(0,160,420,10,(110,106,104));q.rect(150,58,120,48,(250,250,250));q.text('EARTH',210,82,30,(60,56,52))
    e=Paint(170,170,PW,15,.3);e.seam([(85,6),(85,164)]);[(e.line((x,10),(x,160),(70,66,64),4),e.rect(x-6,84,12,14,(70,66,64))) for x in(34,64,106,136)];K.box('cont',(170,170,420),e.out(),B=e.out(),S=q.out(0,1.2),U=cv2.rotate(q.out(),cv2.ROTATE_90_CLOCKWISE),bv=.03,off=(0,85,0))
    E=[]
    for n in('van','drum','cone','crate','cont'):E.append([n,'body',0,0,0]);K.put(n,n,n)
    E.append(['car','body',0,0,0]);K.put('car','car','car');finish(K,600,230,E)
