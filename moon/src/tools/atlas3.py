"""The two picture sheets of the furniture, 2048 px each (8 x 8 cells of 256).  python3 atlas3.py
sheet 1 = the cells of tex.py/tex2.py, drawn sharper, with real grain, wear and dirt; sheet 2 = things of the flats, the hospital and the park"""
import sys,os,re,math,random
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from tex3 import fb,S,mix,blur,scratches,blots,cracks,wrapdraw
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B=256
def F(s,b=1,serif=0): return ImageFont.truetype('/usr/share/fonts/opentype/noto/Noto%sCJK-%s.ttc'%('Serif' if serif else 'Sans','Bold' if b else 'Regular'),int(s),index=1)
def old_sheet():
    """runs the old drawing scripts at twice the size"""
    src=open('tex.py').read();i=src.index('# ---- prop atlas');head=src[:src.index("y,x=np.mgrid[0:N,0:N]/N")];X=src[i:].replace('(1024,1024),(235,235,235)','(2048,2048),(235,235,235)').replace('C=128','C=256').replace("A.save('../img/atlas.jpg',quality=90)",'')
    j=X.find("# ---- signs");X=X if j<0 else X[:j];g={'__name__':'x'};k=head+"\ny,x=np.mgrid[0:N,0:N]/N\nY,X=np.mgrid[0:N,0:N]\n"
    X=re.sub(r"\w+\.save\('\.\./img/[^)]*\)",'None',X);exec(compile(k+X,'tex','exec'),g);A=g['A']
    t=open('tex2.py').read();t=t[t.index('def cell('):t.index("A.save('../img/atlas.jpg'")].replace('128*K','256*K2').replace('im.width//K','im.width//K2').replace('im.height//K','im.height//K2').replace('(x*128,y*128)','(x*256,y*256)').replace('u=K','u=2*K2')
    h={'A':A,'Image':Image,'ImageDraw':ImageDraw,'ImageFilter':ImageFilter,'random':random,'math':math,'F':lambda s,b=1:F(s,b),'K2':2,'K':4};t=re.sub(r'(\d+)\*u',lambda m:f'({m.group(1)}*u)',t).replace('128*u','(128*u)') if 0 else t.replace("def cell(x,y,w,h,bg):\n    im=Image.new('RGB',(w*256*K2,h*256*K2),bg)","def cell(x,y,w,h,bg):\n    im=Image.new('RGB',(w*256*K2,h*256*K2),bg)")
    exec(compile(t,'tex2','exec'),h);return h['A']
def f_(w,h,f,b=1.5,seed=0,ax=1.,ay=1.):
    n=max(w,h);return fb(f,b,seed,ax=ax,ay=ay,n=n)[:h,:w]
def edge(w,h): y,x=np.mgrid[0:h,0:w];return np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)).astype(np.float32)
def age(a,kind,seed=1,k=1.):
    """years on a picture: m metal, w wood, p paper, g glass, c cloth, n plain"""
    h,w=a.shape[:2];n=max(w,h);lo,mi,hi=f_(w,h,3,1.7,seed),f_(w,h,14,1.4,seed+1),f_(w,h,90,.8,seed+2);e=edge(w,h);y=np.mgrid[0:h,0:w][0]/h
    a=a*(1+k*(.045*lo+.035*mi+.025*hi))[...,None];s=scratches(int(70*n/256),seed+3,(10,120),n=n,curve=.002)[:h,:w]
    if kind=='m':
        gl=blur_(a.mean(2),2);ln=np.clip((gl-a.mean(2))*6,0,1);ru=S(1.0,2.2,f_(w,h,12,1.2,seed+4)+1.3*S(20,0,e)+1.2*S(.80,1.,y)+.8*ln-.35);a=mix(a,(.30,.155,.075),ru*.72*k);a=a*(1-.16*S(.4,2.2,f_(w,h,18,1.,seed+5,ay=.08))*k)[...,None];a=a+(s*.10)[...,None]
    elif kind=='w': a=a*(1-.34*S(.5,2.2,lo+.4*mi)*k)[...,None];ch=S(1.7,1.9,f_(w,h,26,1.2,seed+4)+.8*S(10,0,e));a=mix(a,a*1.35+.05,ch*.8);a=a+(s*.09)[...,None];a=a*(1-.40*S(.90,1.,y))[...,None]
    elif kind=='p': st=S(.5,2.3,f_(w,h,3,1.5,seed+4)+.9*S(22,0,e)-.2);a=mix(a,a*np.array([.74,.62,.44]),st*.8);fo=np.exp(-((np.mgrid[0:h,0:w][1]-w*.5)/1.6)**2)*.16+np.exp(-((y*h-h*.52)/1.6)**2)*.14;a=a*(1-fo)[...,None];mo=S(1.7,2.5,f_(w,h,16,1.,seed+6)+.3*lo);a=mix(a,(.16,.15,.11),mo*.6)
    elif kind=='g': a=a*(1-.18*S(.2,2.,lo))[...,None]+(s*.07)[...,None];a=mix(a,(.36,.35,.31),S(.9,2.4,f_(w,h,7,1.3,seed+5))*.30)
    elif kind=='c': a=mix(a,a*np.array([.66,.58,.46]),S(.6,2.2,f_(w,h,4,1.4,seed+4))*.7)
    else: a=a+(s*.05)[...,None];a=a*(1-.22*S(.5,2.3,lo+.4*mi))[...,None]
    d=S(1.0,2.6,f_(w,h,5,1.3,seed+7)+.8*S(26,0,e));return np.clip(mix(a,(.115,.100,.080),d*.38*k),0,1)
def blur_(a,s): return cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def materials():
    """the plain cells: they are multiplied with the colour of each thing"""
    n=B*2;o={};lo,mi,hi=fb(2,1.7,1,n=n),fb(12,1.4,2,n=n),fb(110,.8,3,n=n);s=scratches(150,4,(12,170),n=n,curve=.002);w=.915*(1+.028*lo+.020*mi+.018*hi)-.05*s-.10*S(1.5,2.6,fb(30,1.1,5,n=n));o['white']=np.dstack([w]*3)*np.array([1.,.995,.98])
    y,x=np.mgrid[0:n,0:n].astype(np.float32)/n
    def grain(seed,k=1.):
        r=np.random.default_rng(seed);g=fb(16,1.,seed,ax=.05,ay=1.,n=n);g2=fb(70,.8,seed+1,ax=.03,ay=1.,n=n);warp=blur(fb(3,1.8,seed+2,ax=.5,n=n),8);t=np.sin((y*9+.55*warp)*2*np.pi*1.)*.5;return k*(.075*g+.045*g2+.045*t)
    kn=np.zeros((n,n),np.float32)
    for cx,cy in((130,150),(390,380)): d=np.hypot((x*n-cx)/2.2,(y*n-cy));kn=np.maximum(kn,np.exp(-(d/9)**2)+.35*np.exp(-((d-15)/3)**2))
    g=grain(11);w=.90*(1+g)-.26*kn-.05*scratches(120,14,(12,150),n=n,curve=.002);o['wood']=np.dstack([w*1.0,w*.985,w*.955])
    g=grain(21,1.35);w=np.array([.445,.280,.172],np.float32)*(1+g)[...,None]*(1-.45*kn)[...,None];w=w+(.05*scratches(110,24,(12,140),n=n,curve=.002))[...,None];o['dwood']=w
    br=fb(60,.7,31,ax=.02,ay=1.,n=n);m=np.array([.60,.62,.635],np.float32)*(1+.045*br+.05*lo+.03*mi)[...,None];ru=S(1.55,2.5,fb(14,1.15,32,n=n)+.3*lo);m=mix(m,(.33,.18,.09),ru*.75);m=m+(.10*scratches(180,33,(12,200),n=n,curve=.001))[...,None];o['metal']=m
    c=.86*(1+.035*np.sin(x*n*np.pi/2.)*np.sin(y*n*np.pi/2.)+.035*np.sin(x*n*np.pi/4)+.04*lo+.035*mi+.05*fb(160,.5,41,n=n));c=np.dstack([c]*3);o['cloth']=mix(c,(.50,.45,.36),S(1.1,2.5,fb(4,1.4,42,n=n))*.5)
    return o
def books(seed):
    W,H=B*4,B*2;im=np.zeros((H,W,3),np.float32)+np.array([.028,.022,.018]);r=np.random.default_rng(seed);x=0;pal=[(.32,.075,.060),(.075,.125,.225),(.085,.175,.110),(.36,.265,.120),(.20,.090,.180),(.115,.105,.100),(.40,.350,.250),(.105,.200,.215),(.27,.130,.070),(.150,.135,.215)]
    while x<W-14:
        w=int(r.uniform(15,40));w=min(w,W-x);h=int(H*r.uniform(.70,.95));c=np.array(pal[int(r.integers(len(pal)))])*r.uniform(.75,1.35);t=(np.arange(w)+.5)/w*2-1;sh=(1-.62*np.abs(t)**2.4)[None,:,None];yy=np.linspace(0,1,h)[:,None,None];b=np.ones((h,w,3),np.float32)*c*sh*(.90+.20*r.random())
        k=r.random();g=np.array([.62,.50,.26]) if r.random()<.6 else np.array([.70,.67,.58])
        for q in((.10,.13),(.16,.17),(.84,.87)): b[int(h*q[0]):int(h*q[1])+1]=b[int(h*q[0]):int(h*q[1])+1]*.35+g*sh[0]*.55
        if w>18:
            z0=int(h*.24);z1=int(h*r.uniform(.45,.66));m0,m1=int(w*.28),int(w*.72)
            if k<.45:
                lab=np.array([.66,.62,.50])*r.uniform(.8,1.05);b[z0:z1,int(w*.14):int(w*.86)]=lab*sh[0,int(w*.14):int(w*.86)]
            yq=z0+7
            while yq<z1-9: L=int(r.uniform(5,12));b[yq:yq+L,m0:m1]*=.42 if k<.45 else 1.9;yq+=L+int(r.uniform(3,6))
            if r.random()<.7: y0=int(h*.90);b[y0-26:y0,int(w*.10):int(w*.90)]=np.array([.74,.72,.64])*sh[0,int(w*.10):int(w*.90)];b[y0-19:y0-16,m0:m1]*=.3;b[y0-11:y0-9,m0:m1]*=.3
        b*=(1+.10*fb(20,1.2,int(r.integers(1e6)),n=512)[:h,:w][...,None]);wr=S(.96,1.,yy)+S(.05,0,yy);b=b*(1-.25*wr)+wr*.10*np.array([.7,.62,.5]);im[H-h:H,x:x+w]=b;x+=w+int(r.choice([0,0,0,1,2,9],p=[.3,.25,.2,.1,.1,.05]))
    im=im*(1-.30*S(.9,2.2,fb(5,1.4,seed+9,n=W)[:H,:W]))[...,None];return cv2.resize(np.clip(im,0,1)**.82,(B*2,B),interpolation=cv2.INTER_AREA)
class C2:
    """one cell of the second sheet, drawn four times as fine. All lengths in 1/256 of a cell"""
    def __init__(s,w,h,c=(200,196,186)): s.w,s.h=w*256,h*256;s.K=3;s.im=Image.new('RGB',(s.w*3,s.h*3),tuple(c));s.d=ImageDraw.Draw(s.im)
    def k(s,p): return [v*3 for v in p]
    def r(s,x,y,w,h,c,rad=0,ol=None,lw=1): s.d.rounded_rectangle(s.k((x,y,x+w,y+h)),rad*3,fill=c,outline=ol,width=int(lw*3)) if rad else s.d.rectangle(s.k((x,y,x+w,y+h)),fill=c,outline=ol,width=int(lw*3))
    def e(s,x,y,rx,ry,c=None,ol=None,lw=1): s.d.ellipse(s.k((x-rx,y-ry,x+rx,y+ry)),fill=c,outline=ol,width=int(lw*3))
    def l(s,p,c,w=1): s.d.line(s.k(p),fill=c,width=max(1,int(w*3)),joint='curve')
    def p(s,p,c): s.d.polygon(s.k(p),fill=c)
    def t(s,x,y,t,z,c=(30,28,26),a='mm',b=1,serif=0): s.d.text((x*3,y*3),t,font=F(z*3,b,serif),fill=c,anchor=a)
    def vt(s,x,y,t,z,c=(30,28,26),gap=1.12,serif=1): [s.t(x,y+i*z*gap,ch,z,c,serif=serif) for i,ch in enumerate(t)]
    def soft(s,v): s.im=s.im.filter(ImageFilter.GaussianBlur(v*3));s.d=ImageDraw.Draw(s.im)
    def a(s): return np.asarray(s.im.resize((s.w,s.h),Image.LANCZOS)).astype(np.float32)/255
def paper(rows,title,w=2,h=1,bg=(222,214,190),tc=(130,24,20),seed=0,fr=(96,72,48)):
    c=C2(w,h,fr);r=random.Random(seed);W,H=c.w,c.h;c.r(9,9,W-18,H-18,(150,118,82));c.r(18,16,W*.60,H-32,bg);c.t(30,40,title,21,tc,'lm')
    for i,q in enumerate(rows): c.t(30,72+i*24,q,16.5,(38,34,30),'lm',0)
    for i in range(4):
        x=W*.60+34+(i%2)*(W*.40-60)/2;y=22+(i//2)*(H-40)/2;q=[(214,206,176),(176,196,204),(206,178,170),(190,204,176)][(i+seed)%4];c.r(x,y,(W*.40-74)/2,(H-62)/2,q);[c.l((x+8,y+14+j*11,x+8+r.uniform(20,50),y+14+j*11),(96,90,84),1.4) for j in range(6)];c.e(x+(W*.40-74)/4,y+4,3,3,(150,30,26))
    return age(c.a(),'p',seed+3,.9)
def sdoor(kind):
    """steel door of a flat: spy hole, lock with buttons, slot for the milk"""
    g=(74,86,88) if kind==0 else (96,58,50);c=C2(1,2,g);sh=lambda q,k:tuple(int(max(0,min(255,v*k))) for v in q);c.r(5,5,246,502,g,0,sh(g,.45),3)
    for y,h in((26,196),(300,180)):c.r(26,y,204,h,sh(g,.86));c.l((26,y+h,26,y,230,y),sh(g,.5),3);c.l((230,y,230,y+h,26,y+h),sh(g,1.35),3)
    c.e(128,132,11,11,(150,148,140));c.e(128,132,7.5,7.5,(16,18,20));c.e(126,130,2.2,2.2,(190,205,210));c.r(196,236,34,72,(26,28,31),4);c.r(201,242,24,16,(50,66,70));[c.e(206+i%3*7,268+i//3*8,2.3,2.3,(170,180,184)) for i in range(12)];c.r(204,318,16,46,(168,164,152),6);c.r(200,356,46,11,(182,178,166),5)
    c.r(80,452,96,30,sh(g,.6),0,sh(g,1.3),2);c.l((84,462,172,462),sh(g,.35),1.5)
    if kind==0:
        for x,y,q,t in((40,250,(212,206,120),'열쇠'),(96,262,(220,130,60),'배달'),(44,284,(228,226,214),'이사'),(118,240,(150,180,210),'가스')): c.r(x,y,34,19,q);c.t(x+17,y+9.5,t,10,(60,30,20))
        c.r(56,178,64,46,(228,222,200));c.t(88,192,'점검 안내',10.5,(140,30,24));[c.l((63,202+i*7,112-i*6,202+i*7),(110,104,96),1.2) for i in range(3)]
    else:
        for a in((20,120,236,330),(236,118,24,352)): c.l(a,(196,168,66),17);c.l(a,(120,30,22),2)
        c.r(66,196,124,56,(226,220,200));c.t(128,212,'출입 금지',17,(150,20,16));c.t(128,236,'열지 마시오',12,(60,50,44))
    return age(c.a(),'m',31+kind,1.)
def mail():
    c=C2(2,2,(58,62,64));n=0
    for j in range(5):
        for i in range(5):
            x,y=12+i*98,14+j*98;fl=[14,8,7,6,5][j] if j else 14;q=(118,124,124) if (i*3+j*5)%7 else (100,84,70);c.r(x,y,92,90,q,0,(30,32,34),2);c.r(x+12,y+12,68,11,(14,15,16));c.l((x+12,y+24,x+80,y+24),(176,178,176),1.6);c.r(x+24,y+34,44,21,(222,218,204));c.t(x+46,y+44,f'{[8,7,6,5,4][j]}0{i+1}',14.5,(34,34,40));c.e(x+46,y+74,6,6,(66,66,66));c.r(x+44.8,y+70,2.5,8,(20,20,20))
            if (i*5+j*3)%4==0: c.p((x+18,y+16,x+62,y+14,x+66,y-4,x+22,y-2),(226,222,206));c.p((x+30,y+17,x+76,y+15,x+72,y+1,x+34,y+2),(206,196,150))
            if i==3 and j==4: c.r(x+3,y+3,86,84,(12,12,13));c.p((x+20,y+20,x+70,y+16,x+74,y+60,x+24,y+64),(214,208,190))
    return age(c.a(),'m',41,1.1)
def tv():
    c=C2(2,1,(34,30,28));c.r(10,10,492,236,(24,22,22),18);c.r(24,20,388,214,(10,12,14),26);a=c.a();r=np.random.default_rng(5);y,x=np.mgrid[0:256,0:512];m=S(4,0,np.maximum(np.abs(x-218)-186,np.abs(y-127)-100));no=r.random((256,512));no=blur_(no,.7);no=(no-no.min())/np.ptp(no);b=.12+.42*no*(.6+.4*np.sin(y*.13))+.22*np.exp(-((y-150)/9)**2);fig=np.exp(-(((x-226)/26)**2+((y-92)/32)**2)**2)+np.exp(-(((x-226)/64)**4+((y-196)/62)**4));b=b*(1-.86*np.clip(fig,0,1));vg=np.clip(1-((x-218)/230)**4-((y-127)/125)**4,0,1);a=a*(1-m[...,None])+(b*vg)[...,None]*np.array([.80,1.,1.02])*m[...,None]
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(im);[d.ellipse((432,30+i*44,470,68+i*44),fill=(62,58,54),outline=(120,114,104),width=2) for i in range(2)];[d.line((428,132+i*9,480,132+i*9),fill=(8,8,8),width=4) for i in range(11)];return np.asarray(im).astype(np.float32)/255
def cal():
    c=C2(1,1,(226,220,200));c.r(0,0,256,40,(140,28,24));c.t(128,20,'12월',25,(236,228,206))
    for i,t in enumerate('일월화수목금토'): c.t(24+i*35,56,t,14,(160,40,30) if i==0 else (60,56,50))
    for k in range(31):
        i=(k+2)%7;j=(k+2)//7;x,y=24+i*35,80+j*35;c.t(x,y,str(k+1),16,(160,40,30) if i==0 or k==24 else (44,42,40),b=0)
        if k<24: c.l((x-10,y+9,x+10,y-9),(120,20,18),2.2)
    c.e(24+((24+2)%7)*35,80+((24+2)//7)*35,15,14,None,(170,20,16),3);return age(c.a(),'p',51)
def photo(n=4,cr=1):
    c=C2(1,1,(70,46,28));c.r(12,12,232,232,(40,26,16));c.r(20,20,216,216,(104,110,104));c.r(20,150,216,86,(76,70,58))
    for i,(x,y,s) in enumerate(((78,96,1.),(170,92,1.05),(104,140,.72),(154,146,.66))[:n]):
        c.p((x-34*s,236,x-28*s,y+30*s,x+28*s,y+30*s,x+34*s,236),[(38,42,58),(92,60,56),(120,112,86),(66,84,74)][i]);c.e(x,y,21*s,26*s,(190,160,136));c.p((x-22*s,y-4*s,x-18*s,y-30*s,x+18*s,y-30*s,x+22*s,y-4*s,x+14*s,y-16*s,x-14*s,y-16*s),(26,20,18))
        if cr:
            r=random.Random(i+7)
            for _ in range(16): a=r.uniform(0,6.28);c.l((x+math.cos(a)*17*s,y+math.sin(a)*20*s,x-math.cos(a+r.uniform(-.8,.8))*17*s,y-math.sin(a+r.uniform(-.8,.8))*20*s),(228,222,206) if r.random()<.6 else (30,26,24),1.8)
    return age(c.a(),'g',61+n)
def jagae():
    """lacquer wardrobe with mother of pearl"""
    c=C2(2,2,(20,13,12));r=random.Random(4)
    for x in(8,260): c.r(x,8,244,496,(24,15,13),0,(74,56,30),3);c.r(x+14,22,216,468,(16,11,11),0,(96,78,44),1.6)
    col=lambda:r.choice([(150,196,190),(196,170,206),(206,200,170),(140,170,206),(210,186,180)])
    for q in range(2):
        ox=30+q*252
        for i in range(5):
            x=ox+r.uniform(0,40);y=470-i*3;p=[x,y];a=-1.4+q*.2
            for j in range(11): a+=r.uniform(-.28,.28);x+=math.cos(a)*30;y+=math.sin(a)*30;x=min(max(x,ox-6),ox+192);p+= [x,y]
            c.l(p,(122,112,84),2.2)
            for j in range(2,len(p),2):
                for z in range(5):
                    b=r.uniform(0,6.28);R=r.uniform(6,15);X,Y=p[j]+math.cos(b)*R,p[j+1]+math.sin(b)*R;c.p((p[j],p[j+1],X-3*math.sin(b),Y+3*math.cos(b),p[j]+math.cos(b)*R*1.8,p[j+1]+math.sin(b)*R*1.8,X+3*math.sin(b),Y-3*math.cos(b)),col())
        X,Y=ox+(120 if q else 70),(130 if q else 200)   # a crane
        c.p((X-60,Y-26,X,Y,X-4,Y+10,X-50,Y-4),col());c.p((X+60,Y-30,X,Y,X+4,Y+10,X+52,Y-6),col());c.e(X,Y+6,16,8,(214,210,190));c.l((X+12,Y+2,X+30,Y-16,X+44,Y-14),(214,210,190),4);c.l((X-14,Y+8,X-52,Y+22),(200,190,170),2)
    for x in(238,262): c.e(x+6,262,9,16,(150,120,56),(210,180,96),2)
    return age(c.a(),'w',71,.8)
def ward():
    c=C2(2,2,(150,128,96))
    for i in range(3): x=6+i*168;c.r(x,6,164,500,(158,136,102),0,(70,54,36),3);c.r(x+18,24,128,300,(148,126,92),0,(98,78,52),2);c.r(x+18,346,128,140,(148,126,92),0,(98,78,52),2);c.r(x+(144 if i%2==0 else 10),246,9,62,(196,176,120),4)
    c.r(174+30,60,104,220,(58,72,76));c.p((174+30,60,174+94,60,174+44,280,174+30,280),(88,104,106));c.l((222,130,262,170,246,214,286,262),(190,200,200),1.4);c.l((262,170,300,150),(190,200,200),1.2);return age(c.a(),'w',81)
def fridge():
    c=C2(1,2,(196,196,184));c.r(6,6,244,150,(202,202,190),6,(80,80,74),3);c.r(6,162,244,342,(202,202,190),6,(80,80,74),3);c.r(18,64,9,74,(140,140,132),4);c.r(18,182,9,120,(140,140,132),4)
    for x,y,w,h,q,t in((70,30,60,44,(226,220,130),'엄마 늦어'),(150,40,70,52,(210,226,226),'우유 끊기'),(60,200,84,64,(230,222,206),'먼저 먹어'),(160,214,66,76,(224,190,180),'문 열지 마'),(84,290,70,58,(216,222,190),'누구세요')): c.r(x,y,w,h,q);c.t(x+w/2,y+h/2,t,13,(50,40,40),b=0);c.e(x+w/2,y+3,4,4,(170,40,36))
    return age(c.a(),'m',91,.8)
def wash():
    c=C2(1,1,(206,206,198));c.r(4,4,248,248,(208,208,200),5,(90,90,86),2);c.r(12,12,232,34,(60,66,74));[c.e(36+i*26,29,8,8,(170,172,170)) for i in range(3)];c.r(150,20,80,18,(20,40,36));c.t(190,29,'0:44',13,(110,230,170));c.e(128,150,84,84,(120,124,126));c.e(128,150,70,70,(20,24,28));c.e(128,166,58,48,(48,60,66));c.p((86,160,110,132,150,140,176,170,150,196,106,194),(120,46,44));c.e(104,122,16,24,(66,80,90));return age(c.a(),'m',95,.8)
def rng():
    c=C2(1,1,(70,72,74))
    for x,y in((70,84),(186,84),(70,190),(186,190)): c.e(x,y,46,46,(26,26,27));c.e(x,y,30,30,(70,70,70));c.e(x,y,19,19,(20,20,20));[c.l((x,y,x+math.cos(a)*50,y+math.sin(a)*50),(14,14,14),6) for a in(0,1.57,3.14,4.71)]
    return age(c.a(),'m',97)
def screen():
    """folding screen behind a table for the dead"""
    c=C2(2,2,(60,40,26));r=random.Random(9)
    for i in range(4):
        x=8+i*126;c.r(x,8,118,496,(206,194,160),0,(40,26,18),3);y=440;px=x+59+r.uniform(-14,14);p=[px,470]
        for j in range(9): px+=r.uniform(-16,16);y-=r.uniform(26,46);p+=[px,y]
        c.l(p,(48,40,34),7);c.l(p,(70,58,48),3)
        for j in range(4,len(p),2):
            a=r.uniform(-1,1);ex,ey=p[j]+r.choice([-1,1])*r.uniform(18,40),p[j+1]-r.uniform(8,30);c.l((p[j],p[j+1],ex,ey),(48,40,34),3)
            for q in range(4): fx,fy=p[j]+(ex-p[j])*r.random()+r.uniform(-7,7),p[j+1]+(ey-p[j+1])*r.random()+r.uniform(-7,7);[c.e(fx+math.cos(b)*5,fy+math.sin(b)*5,4,4,(150,44,44) if i%2 else (216,208,196)) for b in(0,1.26,2.5,3.8,5.)];c.e(fx,fy,2,2,(200,170,70))
        c.vt(x+100,60,['춘하추동','생로병사','이름없음','돌아오라'][i],17,(30,24,22))
    return age(c.a(),'p',101,.9)
def xray():
    c=C2(2,1,(24,26,28));a=c.a();y,x=np.mgrid[0:256,0:512].astype(np.float32);
    for k,ox in enumerate((18,266)):
        X,Y=x-ox,y-14;m=(X>0)&(X<228)&(Y>0)&(Y<228);b=np.zeros_like(x)+.10;u=(X-114)/114
        if k==0:
            b+=.55*np.exp(-((X-114)/8)**2)*(1+.3*np.sin(Y*.55))
            for i in range(8):
                for s in(-1,1): cy=40+i*22+ (np.abs(X-114)/80)**2*30;b+=.42*np.exp(-((Y-cy)/4.2)**2)*S(98,80,np.abs(X-114))*(np.sign(X-114)==s)
            b+=.30*np.exp(-(((X-96)/34)**2+((Y-130)/40)**2));b*=1-.35*S(60,20,np.abs(np.abs(X-114)-50))*S(20,60,Y)*S(210,160,Y)
        else:
            e=np.hypot((X-114)/72,(Y-104)/86);b+=.40*np.exp(-((e-1)/.10)**2)+.20*S(1,.7,e);
            for s in(-1,1): b*=1-.80*np.exp(-(((X-114-s*28)/18)**2+((Y-118)/16)**2)**2)
            b*=1-.7*np.exp(-(((X-114)/9)**2+((Y-148)/14)**2));b+=.35*np.exp(-((Y-178)/12)**2)*S(40,30,np.abs(X-114))*(.6+.4*np.sign(np.sin(X*.7)));b+=.5*np.exp(-(((X-150)/5)**2+((Y-60)/22)**2))
        a=np.where(m[...,None],np.clip(b,0,1)[...,None]*np.array([.62,.86,1.]),a)
    return np.clip(a,0,1)
def chart():
    c=C2(1,1,(104,74,48));c.r(22,26,212,218,(228,224,208));c.r(92,8,72,26,(150,152,152),5);c.t(128,56,'환자 기록',19,(40,50,80));[c.l((38,86+i*17,218-(i*37)%70,86+i*17),(90,96,110),2) for i in range(8)];c.t(70,226,'이름',13,(40,40,40));c.r(96,216,110,18,(26,24,24));return age(c.a(),'p',111,.8)
def mdrw():
    c=C2(1,1,(150,156,160));c.r(5,5,246,246,(156,162,166),6,(56,60,64),4);c.r(20,20,216,216,(148,154,158),4,(100,106,110),2);c.r(84,48,88,40,(222,218,200));c.t(128,68,'7',34,(30,30,34));c.r(70,150,116,18,(196,200,202),9,(70,74,78),2);c.r(108,166,40,24,(120,124,128));return age(c.a(),'m',121,1.05)
def ecg():
    c=C2(1,1,(40,44,48));c.r(14,14,228,190,(6,16,14),6);p=[]
    for x in range(20,236,2): t=(x-20)%74;p+=[x,112-(46 if 30<t<34 else -20 if 34<=t<38 else 8*math.exp(-((t-16)/5)**2)+9*math.exp(-((t-54)/7)**2))*(1 if x<150 else 0)]
    c.l(p,(90,240,150),3);c.t(196,44,'0',44,(240,90,70));c.t(52,34,'맥박',14,(120,200,160));[c.e(40+i*30,226,9,9,(120,40,36) if i==0 else (110,114,116)) for i in range(5)];return age(c.a(),'g',123,.6)
def emerg():
    c=C2(1,1,(150,20,18));c.t(128,110,'응급',84,(240,232,220));c.t(128,196,'EMERGENCY',30,(240,232,220));return age(c.a(),'m',125,.8)
def pills():
    c=C2(2,1,(196,200,196));r=random.Random(3)
    for j in range(3):
        x=8;c.r(0,80+j*84,512,5,(110,116,116))
        while x<494:
            w=r.choice([20,26,34,42]);h=r.randint(40,68);q=r.choice([(232,232,226),(120,70,34),(120,70,34),(196,214,220),(222,196,150),(180,60,54)]);w=min(w,500-x)
            if q==(120,70,34): c.r(x,80+j*84-h+10,w,h-10,q,4);c.r(x+3,80+j*84-h,w-6,11,(230,230,224),2);c.r(x+1,80+j*84-h*.55,w-2,h*.34,(226,222,204))
            else: c.r(x,80+j*84-h,w,h,q,1,(80,80,78),1);c.r(x+3,80+j*84-h*.7,w-6,7,(60,90,140));c.r(x+3,80+j*84-h*.48,w-10,3,(120,120,120))
            x+=w+r.choice([1,2,3,12])
    return age(c.a(),'g',131,.9)
def kid(k):
    c=C2(1,1,(226,220,202));r=random.Random(k*5+2);w=lambda p,q,z=3:[c.l([v+r.uniform(-1.6,1.6) for v in p],q,z) for _ in range(2)]
    if k==0:
        w((30,220,228,218),(90,140,70),5);w((60,218,60,130,130,130,130,218),(190,90,60));w((52,132,95,92,138,132),(190,60,50));[w((168+i*26,190,168+i*26,216),(50,60,150)) for i in range(3)];[c.e(168+i*26,178,9,10,None,(40,40,40),2.4) for i in range(3)];w((216,214,216,96),(20,20,20),12);c.e(216,84,15,17,(20,20,20));c.e(210,82,3,3,(230,40,30));c.e(222,82,3,3,(230,40,30));c.t(100,34,'우리 가족',22,(60,50,120));c.e(206,38,16,16,(230,200,70))
    else:
        for i in range(60): a=r.uniform(0,6.28);w((128+math.cos(a)*r.uniform(5,70),110+math.sin(a)*r.uniform(5,70),128+math.cos(a+1.9)*70,110+math.sin(a+1.9)*70),(24,22,26),3)
        c.e(104,100,12,14,(226,220,202));c.e(152,100,12,14,(226,220,202));c.t(128,222,'선생님이 안 자요',19,(150,30,26))
    return age(c.a(),'p',141+k,.9)
def digits(t):
    c=C2(1,1,(11,10,12));c.t(134 if len(t)<3 else 128,132,t,150 if len(t)<2 else 104 if len(t)<3 else 70,(255,74,42));return c.a()
def plates():
    c=C2(1,1,(40,42,44))
    for i,t in enumerate(('12가 2412','44나 4404','07다 1225')): c.r(12,14+i*82,232,64,(226,226,220) if i!=1 else (70,110,76),6,(30,30,30),3);c.t(128,46+i*82,t,42,(20,24,30) if i!=1 else (232,232,224))
    return age(c.a(),'m',151,1.)
def pmap():
    c=C2(2,1,(70,52,36));c.r(10,10,492,236,(178,186,150));c.t(150,32,'달그늘 공원 안내도',22,(40,54,40));c.e(120,150,64,40,(96,140,160));c.l((20,230,90,196,200,206,290,150,400,168,490,110),(206,196,160),12);c.l((290,150,300,60,420,46),(206,196,160),9)
    for x,y,t in((120,150,'연못'),(230,176,'놀이터'),(352,140,'정자'),(300,70,'산책로')): c.t(x,y,t,14,(30,34,30))
    c.r(392,60,96,60,(40,40,34));c.t(440,80,'▒▒ 묘지',17,(196,190,170));c.t(440,102,'출입 금지',13,(200,90,70));[c.e(400+i*20,190+(i%3)*12,8,5,(120,130,96)) for i in range(5)];return age(c.a(),'p',161)
def stone(k):
    c=C2(1,1,(122,122,116));t=['달그늘 무명인의 묘','장승 옆에 묻다','이름을 찾습니다'][k];n=5 if len(t)>8 else 4;cols=[t[i:i+n] for i in range(0,len(t),n)]
    a=c.a();y,x=np.mgrid[0:256,0:256];a=a*(1+.10*fb(8,1.3,171+k,n=256)+.06*fb(90,.7,175+k,n=256))[...,None];im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(im)
    for i,q in enumerate(cols):
        X=128+(len(cols)-1)*26-i*52
        for j,ch in enumerate(q):
            if ch==' ': continue
            for o,f in(((2,2),(170,168,158)),((0,0),(34,33,32))): d.text((X+o[0],38+j*44+o[1]),ch,font=F(38,1,1),fill=f,anchor='mm')
    a=np.asarray(im).astype(np.float32)/255;a=mix(a,(.20,.24,.14),S(.6,2.0,fb(5,1.4,181+k,n=256)+.8*S(.6,1.,y/256))*.62);a=mix(a,(.62,.62,.52),S(1.6,2.1,fb(18,1.1,185+k,n=256))*.5);c_=cracks(2,189+k,2.,(14,34),7,.06,n=256);return np.clip(a*(1-.7*c_)[...,None],0,1)
def lant():
    c=C2(1,1,(214,176,104));[c.r(0,i*32,256,2.5,(120,84,40)) for i in range(8)];c.t(128,128,'문',120,(60,20,16),serif=1);a=c.a();y,x=np.mgrid[0:256,0:256]/255.;a=a*(.55+.65*np.exp(-(((x-.5)/.42)**2+((y-.55)/.42)**2)))[...,None];return age(a,'p',191,.7)
def bier():
    c=C2(2,1,(60,20,26));cs=[(150,34,34),(40,70,120),(196,150,50),(40,104,70),(210,204,190)]
    for i in range(16): c.p((i*32,0,i*32+32,0,i*32+32,170,i*32+16,214,i*32,170),cs[i%5]);c.e(i*32+16,226,5,9,(196,160,70))
    c.r(0,0,512,20,(30,18,20));[c.e(16+i*32,10,6,6,(210,180,90)) for i in range(16)];[c.e(32+i*64,100,17,17,(214,200,170)) for i in range(8)];[c.t(32+i*64,100,'넋',19,(40,20,20),serif=1) for i in range(8)];return age(c.a(),'c',193,1.1)
def quilt():
    c=C2(2,1,(150,40,48));r=random.Random(5);[c.p((i*64-20,0,i*64+12,0,i*64+140,256,i*64+108,256),(132,32,42)) for i in range(-2,9)]
    for _ in range(26):
        x,y,s=r.uniform(20,490),r.uniform(20,236),r.uniform(12,24);[c.e(x+math.cos(a)*s*.6,y+math.sin(a)*s*.6,s*.5,s*.5,r.choice([(216,170,170),(226,206,186),(206,120,120)])) for a in(0,1.26,2.5,3.8,5.)];c.e(x,y,s*.3,s*.3,(206,170,60));c.e(x+s*1.3,y+s,s*.7,s*.3,(60,100,70))
    c.r(0,0,512,14,(206,190,150));c.r(0,242,512,14,(206,190,150));return age(c.a(),'c',195,1.)
def wallphotos():
    """a wall full of pictures of the same places; every one has somebody in it"""
    c=C2(2,1,(150,136,106));r=random.Random(12)
    for i in range(64):
        x,y=r.uniform(-10,470),r.uniform(-10,214);w,h=r.uniform(36,54),r.uniform(40,56);c.r(x,y,w,h,(222,216,200));q=r.randint(24,60);c.r(x+3,y+3,w-6,h-13,(q,q+4,q+8));X,Y=x+w/2+r.uniform(-8,8),y+h*.42;c.e(X,Y,4.6,5.6,(196,196,186));c.p((X-9,y+h-11,X-5,Y+5,X+5,Y+5,X+9,y+h-11),(q+34,q+34,q+36));c.e(X-1.8,Y-.5,1.2,1.5,(10,10,10));c.e(X+1.8,Y-.5,1.2,1.5,(10,10,10))
        if r.random()<.35: c.e(X,Y,13,14,None,(170,24,20),2)
    for i in range(15): c.l((r.uniform(0,512),r.uniform(0,256),r.uniform(0,512),r.uniform(0,256)),(150,24,22),1.3)
    return age(c.a(),'p',197,.8)
def moving():
    c=C2(1,1,(168,130,86));c.r(108,0,40,256,(198,176,126));c.t(128,96,'이사',58,(70,40,26));c.t(128,160,'파손 주의',30,(120,30,24));return age(c.a(),'p',199)
def curt():
    c=C2(1,1,(150,150,120))
    for i in range(8): c.r(i*32,0,16,256,(138,138,108))
    for i in range(4):
        for j in range(5): x,y=32+i*64+(j%2)*32,26+j*52;[c.e(x+math.cos(a)*7,y+math.sin(a)*7,6,6,(196,170,96)) for a in(0,1.57,3.14,4.71)];c.e(x,y,4,4,(120,70,40))
    return age(c.a(),'c',201,1.1)
def diary():
    c=C2(1,1,(210,196,150));[c.l((14,40+i*22,242,40+i*22),(150,150,170),1) for i in range(10)];r=random.Random(3)
    for i in range(9): x=20;y=34+i*22
    for i in range(9):
        x=20
        while x<228: w=r.uniform(6,26);c.l((x,34+i*22,x+w*.5,31+i*22,x+w,34+i*22),(40,40,70),2.4);x+=w+6
    c.t(128,20,'찾아 줘',22,(150,26,22));return age(c.a(),'p',203)
CELLS2={'sdoor':(0,0,1,2,lambda:sdoor(0)),'sdoor2':(1,0,1,2,lambda:sdoor(1)),'mail':(2,0,2,2,mail),'tv':(4,0,2,1,tv),'cal':(6,0,1,1,cal),'photo':(7,0,1,1,photo),
 'elev':(4,1,2,1,lambda:paper(['승강기에 없는 층 단추가','보여도 누르지 마십시오.','','작년에도 한 집이 비었습니다.'],'승강기 이용 안내',seed=1)),'apn':(6,1,2,1,lambda:paper(['밤 11시 이후 위층에서 나는','발소리는 신고하지 마십시오.','8층이 맨 위층입니다.'],'층간 소음 안내',seed=2)),
 'jagae':(0,2,2,2,jagae),'ward':(2,2,2,2,ward),'fridge':(4,2,1,2,fridge),'wash':(5,2,1,1,wash),'range':(5,3,1,1,rng),'screen':(6,2,2,2,screen),
 'xray':(0,4,2,1,xray),'chart':(2,4,1,1,chart),'mdrw':(3,4,1,1,mdrw),'ecg':(4,4,1,1,ecg),'emerg':(5,4,1,1,emerg),'pills':(6,4,2,1,pills),
 'hn1':(0,5,2,1,lambda:paper(['면회는 저녁 8시까지입니다.','환자가 이름을 물으면','대답하지 마십시오.'],'면회 안내',seed=3,bg=(214,222,214),fr=(110,120,116))),'hn2':(2,5,2,1,lambda:paper(['7번은 비워 두십시오.','열려 있으면 닫지 말고','당직실로 오십시오.'],'안치실 근무 수칙',seed=4,bg=(214,220,222),fr=(110,120,116))),'kid':(4,5,1,1,lambda:kid(0)),'kid2':(5,5,1,1,lambda:kid(1)),'floorB':(6,5,1,1,lambda:digits('B1')),'plate':(7,5,1,1,plates),
 'pmap':(0,6,2,1,pmap),'st1':(2,6,1,1,lambda:stone(0)),'st2':(3,6,1,1,lambda:stone(1)),'st3':(4,6,1,1,lambda:stone(2)),'lant':(5,6,1,1,lant),'bier':(6,6,2,1,bier),
 'quilt':(0,7,2,1,quilt),'wphoto':(2,7,2,1,wallphotos),'moving':(4,7,1,1,moving),'curt':(5,7,1,1,curt),'diary':(6,7,1,1,diary),'floorX':(7,7,1,1,lambda:digits('?'))}
def sheet2():
    A=np.ones((B*8,B*8,3),np.float32)*.7
    for n,(x,y,w,h,f) in CELLS2.items(): a=f();assert a.shape[:2]==(h*B,w*B),(n,a.shape);A[y*B:(y+h)*B,x*B:(x+w)*B]=a
    return A
def sheet1():
    A=np.asarray(old_sheet().convert('RGB')).astype(np.float32)/255;m=materials();at=lambda n,x,y,w=1,h=1:A[y*B:(y+h)*B,x*B:(x+w)*B]
    for n,(x,y) in dict(white=(0,0),wood=(1,0),dwood=(2,0),metal=(3,0),cloth=(4,0)).items(): A[y*B:(y+1)*B,x*B:(x+1)*B]=cv2.resize(m[n].astype(np.float32),(B,B),interpolation=cv2.INTER_AREA)
    A[B:2*B,0:2*B]=books(5);A[B:2*B,2*B:4*B]=books(8)
    KIND={(5,0,1,1):'p',(6,0,2,1):'p',(6,1,2,1):'p',(6,2,2,1):'p',(0,2,3,1):'n',(3,2,1,1):'p',(4,1,1,2):'m',(5,1,1,2):'m',(0,3,1,2):'m',(1,3,2,2):'g',(3,3,1,1):'p',(4,3,1,1):'p',(5,3,1,1):'p',(6,3,1,1):'w',(7,3,1,1):'p',(3,4,1,2):'m',(4,4,2,1):'m',(6,4,1,2):'w',(7,4,1,2):'m',(0,6,1,1):'m',(1,6,2,1):'m',(3,6,2,1):'p',(5,6,2,1):'p',(7,6,1,1):'p',(2,5,1,1):'g',(4,5,1,1):'p',(5,5,1,1):'n',(3,7,1,1):'p',(4,7,1,1):'p',(5,7,1,1):'p',(7,7,1,1):'p'}
    for i,((x,y,w,h),k) in enumerate(KIND.items()):
        a=at(0,x,y,w,h).copy()
        if k in'mw' and h==2: g=blur_(a.mean(2),6)-a.mean(2);a=a*(1-.5*np.clip(g*2.2,0,.5))[...,None]
        A[y*B:(y+h)*B,x*B:(x+w)*B]=age(a,k,300+i*11,.95)
    return A
if __name__=='__main__':
    for n,f,q in(('atlas',sheet1,80),('atlas2',sheet2,80)):
        if len(sys.argv)>1 and n not in sys.argv: continue
        a=f();cv2.imwrite(f'../img/{n}.webp',(np.clip(a,0,1)[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q]);print(n,os.path.getsize(f'../img/{n}.webp')//1024,'KB')
