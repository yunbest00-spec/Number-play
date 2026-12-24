import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
r=np.random.default_rng(3);N=512
def sm(n,f,s=1): # tileable noise
    g=r.normal(size=(f,f));k=np.tile(g,(3,3));k=cv2.resize(k,(n*3,n*3),interpolation=cv2.INTER_CUBIC);return k[n:2*n,n:2*n]*s
def fbm(n=N,f=4,o=5): return sum(sm(n,f*2**i,.6**i) for i in range(o))/2
def save(n,im,q=86): cv2.imwrite(f'../img/{n}.jpg',np.clip(im*255,0,255).astype(np.uint8)[...,::-1],[1,q])
def col(c): return np.ones((N,N,3))*np.array(c)
y,x=np.mgrid[0:N,0:N]/N
def chips(im,n,cols,a,b):
    t=im.copy()
    for i in range(n):
        cx,cy=r.integers(0,N,2);R=r.uniform(a,b);k=r.integers(5,8);an=np.sort(r.uniform(0,6.28,k));p=np.stack([cx+np.cos(an)*R*r.uniform(.6,1.2,k),cy+np.sin(an)*R*r.uniform(.6,1.2,k)],1);c=np.array(cols[r.integers(len(cols))])*r.uniform(.85,1.1)
        for dx in(-N,0,N):
            for dy in(-N,0,N): 
                q=p+[dx,dy]
                if q.max()>0 and q.min()<N: cv2.fillPoly(t,[np.int32(q*16)],c.tolist(),cv2.LINE_AA,4)
    return t
# terrazzo 1.2m tile
t=chips(col((.62,.60,.56)),1500,[(.45,.42,.38),(.74,.72,.68),(.33,.31,.30),(.58,.48,.38),(.70,.66,.58)],1.5,5);t*=(1+.06*fbm(f=3))[...,None]
for a in(0,1): 
    e=np.minimum((y if a else x),1-(y if a else x));t*=(1-.35*np.exp(-(e/.0035)**2))[...,None]
save('terrazzo',t*.92)
# wood floor planks 1.6 m
t=np.zeros((N,N,3));pl=8
for i in range(pl):
    y0,y1=i*N//pl,(i+1)*N//pl;o=r.integers(0,N);c=np.array([.56,.40,.26])*r.uniform(.82,1.12)
    g=cv2.resize(r.normal(size=(24,5)),(N,y1-y0),interpolation=cv2.INTER_CUBIC);g2=cv2.resize(r.normal(size=(y1-y0,14)),(N,y1-y0),interpolation=cv2.INTER_CUBIC)
    g2=(g2+g2[:,::-1])/2;t[y0:y1]=c*(1+.07*g2)[...,None]; s=o;t[y0:y1]=np.roll(t[y0:y1],s,1);t[y0:y1,s%N:(s%N)+2]*=.5;t[y0:y0+1]*=.5
    h=(o+N//2)%N;t[y0:y1,:h]*=r.uniform(.88,1.1)
save('wood',t*(1+.05*fbm(f=2))[...,None])
save('vinyl',col((.60,.64,.62))*(1+.05*fbm(f=6))[...,None]*(1+.05*(r.random((N,N))>.9))[...,None])
def tiles(c,k,gr,b,var=.05):
    t=np.zeros((N,N,3))
    for i in range(k):
        for j in range(k): t[i*N//k:(i+1)*N//k,j*N//k:(j+1)*N//k]=np.array(c)*r.uniform(1-var,1+var)
    X=(x*k)%1;Y=(y*k)%1;e=np.minimum(np.minimum(X,1-X),np.minimum(Y,1-Y));m=np.clip(1-e/b,0,1)[...,None];return (t*(1-m)+np.array(gr)*m)*(1+.07*fbm(f=3))[...,None]
save('tile',tiles((.22,.23,.24),4,(.42,.42,.41),.022,.12));t=tiles((.70,.71,.70),4,(.45,.45,.44),.014)
drip=np.clip(cv2.resize(r.random((1,40)),(N,1),interpolation=cv2.INTER_LINEAR)-.55,0,1)*np.clip(1-y*1.2,0,1);save('wtile',t*(1-.5*drip)[...,None])
# painted plaster, full 3 m high image: beige dado, cream above, dark skirting, grime
def paint(lo,hi):
    h=1-y; t=np.where((h<.37)[...,None],np.array(lo),np.array(hi));t=np.where((h<.045)[...,None],np.array((.20,.20,.21)),t)*(1+.05*fbm(f=4)+.02*r.normal(size=(N,N)))[...,None]
    t*=(1-.35*np.exp(-((h-.045)/.05)**2)*(h>.045)*(.7+.6*fbm(f=6)))[...,None];g=np.clip(fbm(f=3)-.22,0,1);t*=(1-.42*g*np.clip((h-.62)*4,0,1))[...,None];t[np.abs(h-.37)<.002]*=.7
    for _ in range(5):
        a,b=r.uniform(0,1,2);p=[(a*N,b*N)]
        for k in range(14): p.append((p[-1][0]+r.normal()*7,p[-1][1]+r.uniform(2,9)))
        cv2.polylines(t,[np.int32(p)],False,(.35,.33,.30),1,cv2.LINE_AA)
    return t
save('paint',paint((.52,.48,.41),(.70,.68,.61)))
# wood panel wall, 2 m x 3 m
h=1-y;c=np.array([.62,.46,.30]);g=cv2.resize(r.normal(size=(5,170)),(N,N),interpolation=cv2.INTER_CUBIC);t=c*(1+.07*g+.04*fbm(f=2))[...,None]
for a in(0,.5): t*=(1-.6*np.exp(-((np.abs(((x-a+.5)%1)-.5))/.003)**2))[...,None]
for b in(.36,.72): t*=(1-.6*np.exp(-((h-b)/.002)**2))[...,None]
t=np.where((h<.045)[...,None],np.array((.2,.15,.11)),t);save('panel',t)
# reclaimed brick 1.5m
t=col((.60,.56,.50))*(1+.08*fbm(f=20,o=3))[...,None];rw=20;cl=6
for i in range(rw):
    for j in range(-1,cl+1):
        x0=(j+(i%2)*.5)/cl*N;y0=i/rw*N;c=np.array([[.46,.24,.17],[.40,.20,.15],[.52,.34,.26],[.36,.27,.23],[.55,.46,.38]][r.choice(5,p=[.35,.25,.2,.1,.1])])*r.uniform(.8,1.15);cv2.rectangle(t,(int(x0)+2,int(y0)+2),(int(x0+N/cl)-3,int(y0+N/rw)-3),c.tolist(),-1)
save('brick',np.clip(t*(1+.13*fbm(f=16,o=4))[...,None],0,1))
t=col((.70,.70,.68))*(1+.03*fbm(f=4))[...,None];t=chips(t,900,[(.40,.40,.39),(.48,.48,.47)],.6,2.4);e=np.minimum(np.minimum(x,1-x),np.minimum((y*2)%1,1-(y*2)%1)/2);t*=(1-.45*np.exp(-(e/.004)**2))[...,None];st=np.clip(fbm(f=2)-.45,0,1);save('ceil',t*(1-np.array([.25,.4,.6])*st[...,None]))
s=(x*8)%1;t=np.where((s<.55)[...,None],np.array([.42,.40,.37]),np.array([.03,.03,.03]))*(1+.05*fbm())[...,None];t*=(1-.5*np.exp(-((s-.55)/.05)**2)*(s<.55))[...,None];save('slat',t)
save('trim',col((.40,.29,.20))*(1+.08*cv2.resize(r.normal(size=(4,120)),(N,N),interpolation=cv2.INTER_CUBIC))[...,None],80)
# ---- prop atlas 1024 (8x8 cells of 128)
A=Image.new('RGB',(1024,1024),(235,235,235));C=128;d=ImageDraw.Draw(A)
def F(s,b=True): return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'%('Bold' if b else 'Regular'),s,index=1)
def put(im,cx,cy,w=1,h=1): A.paste(im.resize((C*w,C*h),Image.LANCZOS),(cx*C,cy*C))
def arr(a): return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
gr=lambda w,h,a=.08:1+a*cv2.resize(r.normal(size=(24,4)),(w,h),interpolation=cv2.INTER_CUBIC)
put(arr(np.ones((128,128,3))*.9*gr(128,128)[...,None]),1,0);put(arr(np.array([.45,.28,.17])*gr(128,128,.14)[...,None]),2,0);put(arr(np.array([.62,.64,.66])*gr(128,128,.012)[...,None]),3,0)
put(arr(np.ones((128,128,3))*(.88+.05*r.normal(size=(128,128,1)))),4,0)
def books():
    im=Image.new('RGB',(512,256),(18,14,11));q=ImageDraw.Draw(im);X=0
    while X<512:
        w=int(r.integers(9,26));h=int(r.integers(180,250));c=[(150,40,34),(34,62,110),(40,92,70),(190,160,90),(205,200,188),(90,60,110),(60,60,66),(176,104,40)][r.integers(8)];c=tuple(int(v*r.uniform(.6,1)) for v in c);q.rectangle([X,256-h,X+w-2,256],fill=c);q.rectangle([X+2,256-h+14,X+w-4,256-h+22],fill=tuple(min(255,int(v*1.5)) for v in c));q.rectangle([X+3,216,X+w-5,236],fill=(210,208,200));X+=w
    return im
put(books(),0,1,2,1);put(books(),2,1,2,1)
b=arr(np.array([.05,.17,.13])*(1+.18*np.clip(cv2.resize(r.normal(size=(10,30)),(768,256),interpolation=cv2.INTER_CUBIC),-1,2))[...,None]);q=ImageDraw.Draw(b)
q.text((40,30),'12월 24일',font=F(26,0),fill=(150,165,158));q.text((40,70),'떠드는 사람: 3번, 3번, 3번',font=F(24,0),fill=(140,155,148));q.text((420,120),'뒤돌아보지 마',font=F(44,0),fill=(150,160,156));q.line([420,178,690,184],fill=(140,150,146),width=3);put(b,0,2,3,1)
l=arr(np.array([.30,.40,.44])*(1+.05*r.normal(size=(512,256))[...,None]*.3));q=ImageDraw.Draw(l);q.rectangle([6,6,249,505],outline=(30,38,42),width=5);q.line([128,8,128,504],fill=(20,26,30),width=4)
for s in(0,1):
    for i in range(6): q.rectangle([28+s*122,40+i*13,104+s*122,45+i*13],fill=(24,30,34))
    q.rectangle([52+s*122,120,82+s*122,140],fill=(200,196,180));q.rectangle([104+s*28,250,112+s*28,290],fill=(170,175,178))
put(l,4,1,1,2)
v=Image.new('RGB',(256,512),(24,58,84));q=ImageDraw.Draw(v);q.rectangle([14,20,184,360],fill=(190,225,240))
for i in range(5):
    q.rectangle([14,20+i*68+58,184,20+i*68+66],fill=(60,80,90))
    for j in range(7): c=[(190,40,40),(240,190,40),(40,140,80),(230,230,235),(60,80,170)][(i*3+j)%5];q.rounded_rectangle([20+j*23,34+i*68,38+j*23,76+i*68],4,fill=c)
q.rectangle([196,60,244,200],fill=(12,22,30));q.rectangle([202,70,238,92],fill=(110,240,160));q.rectangle([30,400,226,470],fill=(8,12,16));q.text((52,366),'달그늘 매점',font=F(24),fill=(220,235,240));put(v,5,1,1,2)
def notice(title,rows,bg,fg=(40,36,30)):
    im=Image.new('RGB',(512,256),(120,86,54));q=ImageDraw.Draw(im);q.rectangle([10,10,501,245],fill=(150,120,84))
    q.rectangle([24,20,300,236],fill=bg);q.text((36,28),title,font=F(28),fill=(130,24,20));
    for i,t in enumerate(rows): q.text((36,74+i*30),t,font=F(19,0),fill=fg)
    for k in range(4): X=318+(k%2)*88;Y=24+(k//2)*108;q.rectangle([X,Y,X+76,Y+94],fill=[(215,205,180),(180,200,205),(210,180,170),(196,205,176)][k]);[q.line([X+8,Y+16+u*12,X+66-r.integers(0,26),Y+16+u*12],fill=(110,104,94),width=2) for u in range(6)]
    return im
put(notice('밤 10시 이후 출입 금지',['교내에 남은 학생은 즉시','경비실로 연락하십시오.','','엔진 소리가 들리면','절대 뛰지 마십시오.'],(228,222,204)),6,0,2,1)
put(notice('분실물 안내',['휴대폰 1대 (주인 없음)','갤러리에 모르는 사진 8장','체육복 (이름표: 3번)','','찾아가지 마세요'],(214,222,220)),6,1,2,1)
put(notice('도서관 이용 수칙',['1. 조용히 합니다.','2. 책은 제자리에 둡니다.','3. 천장을 보지 않습니다.','4. 사서 선생님이 부르면','   대답하지 않습니다.'],(232,226,206)),6,2,2,1)
p=Image.new('RGB',(256,256),(30,26,36));q=ImageDraw.Draw(p);q.ellipse([80,40,176,136],fill=(206,196,160));q.polygon([(0,256),(60,150),(120,190),(180,140),(256,230),(256,256)],fill=(10,9,14));q.text((40,196),'겨울 밤 축제',font=F(30),fill=(220,206,170));put(p,3,2)
c=Image.new('RGB',(256,256),(120,120,118));q=ImageDraw.Draw(c);q.ellipse([4,4,252,252],fill=(30,30,32));q.ellipse([16,16,240,240],fill=(225,224,216))
for i in range(12): a=i*np.pi/6;q.line([128+88*np.sin(a),128-88*np.cos(a),128+104*np.sin(a),128-104*np.cos(a)],fill=(20,20,20),width=6)
q.line([128,128,128,58],fill=(15,15,15),width=9);q.line([128,128,124,40],fill=(15,15,15),width=6);put(c,5,0)
l=arr(np.array([.60,.62,.64])*gr(256,512,.06)[...,None]);q=ImageDraw.Draw(l);q.line([128,0,128,512],fill=(20,22,24),width=5);q.rectangle([84,150,122,196],fill=(200,60,40));q.rectangle([134,150,172,196],fill=(220,180,40));put(l,0,3,1,2)
t=Image.new('RGB',(512,512),(66,42,26));q=ImageDraw.Draw(t)
for i in range(3):
    q.rectangle([18,18+i*160,494,166+i*160],fill=(20,24,28))
    for j in range(6):
        X=52+j*78;Y=160+i*160;c=[(150,120,50),(130,132,136),(120,78,44)][(i+j)%3]
        if (i*2+j)%4: q.polygon([(X-18,Y-90),(X+18,Y-90),(X+8,Y-44),(X-8,Y-44)],fill=c);q.rectangle([X-4,Y-46,X+4,Y-20],fill=c);q.rectangle([X-16,Y-20,X+16,Y-2],fill=(40,28,20))
        else: q.rectangle([X-24,Y-70,X+24,Y-6],fill=(170,160,140));q.rectangle([X-18,Y-64,X+18,Y-12],fill=(60,66,72))
q.line([256,10,256,500],fill=(50,32,20),width=8);put(t,1,3,2,2)
def art(k):
    im=np.ones((256,256,3))*[(.70,.68,.60),(.16,.18,.24),(.62,.55,.44)][k]*(1+.06*r.normal(size=(256,256,1)));im=arr(im);q=ImageDraw.Draw(im)
    if k==0: [q.line([128+np.sin(a)*8*s,20+s*24,128+np.sin(a+1)*60,20+s*26+40],fill=(40,36,34),width=3) for s in range(8) for a in np.linspace(0,6,5)];q.ellipse([88,40,168,140],outline=(30,28,26),width=4)
    if k==1: q.rectangle([100,60,156,256],fill=(8,8,10));q.ellipse([110,30,146,70],fill=(8,8,10));q.ellipse([200,20,230,50],fill=(200,196,170))
    if k==2: [q.ellipse([int(a),int(b),int(a)+34,int(b)+20],outline=(60,20,16),width=3) for a,b in r.integers(10,210,(18,2))]
    return im
for k in range(3): put(art(k),3+k,3)
s=np.ones((512,256,3))*.72;s[:]*=1;sa=arr(s);q=ImageDraw.Draw(sa);q.polygon([(0,0),(256,0),(256,190),(110,240),(0,180)],fill=(126,112,138));q.polygon([(110,240),(256,190),(256,512),(150,512)],fill=(112,110,114));put(sa,3,4,1,2)
s=arr(np.array([.55,.57,.58])*gr(512,256,.05)[...,None]);q=ImageDraw.Draw(s);[q.rectangle([10+i*126,30,120+i*126,226],outline=(60,64,66),width=4) for i in range(4)];put(s,4,4,2,1)
s=Image.new('RGB',(256,256),(196,160,112));q=ImageDraw.Draw(s)
for i in range(2):
    for j in range(2): q.rectangle([10+j*124,10+i*124,122+j*124,122+i*124],fill=[(108,142,160),(168,176,150)][(i+j)%2],outline=(70,56,40),width=4);q.rectangle([50+j*124,30+i*124,84+j*124,44+i*124],fill=(225,222,210))
put(s,6,3)
pp=Image.new('RGB',(256,256),(220,212,192));q=ImageDraw.Draw(pp)
for w,(X,Y) in{'예':(20,16),'아니오':(150,16)}.items(): q.text((X,Y),w,font=F(30),fill=(40,20,20))
for a in np.linspace(0,18,260): pass
pts=[(128+np.cos(a)*(10+a*4.5),140+np.sin(a)*(10+a*4.2)) for a in np.linspace(0,19,300)];q.line(pts,fill=(150,14,14),width=4);put(pp,7,3)
def door(c,w):
    a=arr(np.array(c)*cv2.resize(r.normal(size=(4,60)),(256,512),interpolation=cv2.INTER_CUBIC)[...,None]*.06+np.array(c));q=ImageDraw.Draw(a);q.rectangle([5,5,250,506],outline=(64,44,28),width=5);q.line([5,250,250,250],fill=(84,60,40),width=5);q.rectangle([172,60,212,222],fill=(10,16,24) ,outline=(60,42,28),width=5);q.rectangle([26,220,38,320],fill=(180,184,186));q.line([5,470,250,470],fill=(70,50,32),width=3);return a
put(door((.60,.44,.29),1),6,4,1,2);put(door((.36,.37,.40),1),7,4,1,2)
# second set for the two-floor school
sh=np.ones((256,256,3))*.60;yy=np.arange(256);sh*=(.80+.20*np.abs(np.sin(yy/256*np.pi*14))**.5)[:,None,None];sh*=(1-.55*((yy*14/256)%1>.90))[:,None,None];put(arr(sh*gr(256,256,.04)[...,None]),0,6)
def sign(w,h,bg,rows,edge=None):
    im=Image.new('RGB',(w,h),bg);q=ImageDraw.Draw(im)
    if edge: q.rectangle([6,6,w-7,h-7],outline=edge,width=8)
    for t,y,z,c in rows: f=F(z);q.text(((w-q.textlength(t,font=f))/2,y),t,font=f,fill=c)
    return im
put(sign(512,256,(214,176,44),[('출입 금지',44,96,(28,24,18)),('밤에는 열리지 않습니다',164,36,(60,40,14))],(28,24,18)),1,6,2,1)
put(notice('이 학교의 세 가지 약속',['하나. 밤에 부르는 소리에','      대답하지 않기','둘. 거울을 세 번 보지 않기','셋. 볼펜을 놓지 않기'],(226,216,196)),3,6,2,1)
put(notice('오늘의 급식',['보리밥, 미역국','갈치구이, 깍두기','요구르트','','* 한 그릇은 남겨 두세요'],(222,226,212)),5,6,2,1)
h=np.zeros((256,512,3));Y,X=np.mgrid[0:256,0:512];g=np.clip(1-((Y-250)/190.)**2,0,1);h[:]=np.array([1.,.62,.28]);h*=(.30+.9*g)[...,None];im=arr(h);q=ImageDraw.Draw(im);[q.rectangle([x,0,x+5,256],fill=(40,26,16)) for x in range(0,512,102)]
for x,w,t in((60,46,120),(150,60,90),(300,50,140),(420,56,100)): q.rounded_rectangle([x,256-t,x+w,262],8,fill=(46,28,18))
q.ellipse([232,96,272,142],fill=(30,18,12));q.polygon([(214,256),(224,150),(280,150),(292,256)],fill=(30,18,12));put(im,0,7,2,1)
f1=Image.new('RGB',(256,256),(14,14,16));q=ImageDraw.Draw(f1);q.text((84,-4),'1',font=F(170),fill=(255,74,40));q.polygon([(200,60),(228,110),(172,110)],fill=(120,30,18));put(f1,2,7)
tp=np.where(((X[:256,:256]+Y[:256,:256])//40%2)[...,None]>0,np.array([.86,.68,.10]),np.array([.08,.08,.08]));im=arr(tp);q=ImageDraw.Draw(im);q.rectangle([26,70,230,186],fill=(236,232,220));q.text((58,84),'고장',font=F(68),fill=(150,20,16));put(im,3,7)
tg=Image.new('RGB',(256,256),(222,222,220));q=ImageDraw.Draw(tg);q.rectangle([40,24,216,96],fill=(52,86,140));q.text((66,34),'800번',font=F(42),fill=(240,240,240));q.rectangle([40,116,216,232],fill=(196,204,206));q.ellipse([92,132,164,204],fill=(120,136,150));put(tg,4,7)
cb=arr(np.array([.62,.47,.30])*gr(256,256,.06)[...,None]);q=ImageDraw.Draw(cb);q.rectangle([112,0,144,256],fill=(196,172,120));q.rectangle([8,8,248,248],outline=(96,70,44),width=5);put(cb,5,7)
bt=Image.new('RGB',(256,256),(26,28,32));q=ImageDraw.Draw(bt);q.rounded_rectangle([20,20,236,236],26,fill=(40,46,54));q.polygon([(144,44),(84,140),(124,140),(108,214),(174,112),(132,112)],fill=(120,240,150));put(bt,6,7)
put(sign(256,256,(236,232,222),[('야간',34,72,(150,20,16)),('폐쇄',124,72,(150,20,16))],(150,20,16)),7,7)
A.save('../img/atlas.jpg',quality=90)
# signs sheet: 4 columns x 4 rows
S=Image.new('RGB',(1024,512),(20,30,46));q=ImageDraw.Draw(S)
for i,tx in enumerate(['5-1','1학년','다목적실','화장실','보건실','행정실','도서관','식당','비상구','승강기','교무실','경비실']):
    X,Y=(i%4)*256,(i//4)*128;q.rounded_rectangle([X+4,Y+4,X+251,Y+123],16,fill=(10,120,66) if i==8 else (222,222,214));f=F(62);f=F(52) if len(tx)>3 else f;w=q.textlength(tx,font=f);q.text((X+128-w/2,Y+16),tx,font=f,fill=(235,255,240) if i==8 else (34,52,88))
S.save('../img/signs.jpg',quality=88)
