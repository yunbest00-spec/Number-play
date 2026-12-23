# the three stage maps, painted by numbers: terrain from noise, light from the north-west, landmarks at the stage places
import numpy as np,cv2,json
W,H=1360,560
P1=[(9,72),(20,46),(30,74),(40,42),(50,17),(61,36),(66,72),(79,80),(87,50),(90,17)]
P2=[(8,70),(18,38),(28,72),(38,30),(48,64),(59,30),(68,70),(78,34),(86,72),(92,28)]
P3=[(8,30),(17,66),(28,36),(38,72),(47,34),(57,68),(66,26),(75,62),(85,34),(92,70)]
rs=np.random.RandomState
def noise(seed,oct=6,s0=220,w=W,h=H,per=.52):
    r=rs(seed);o=np.zeros((h,w),np.float32);a=1
    for i in range(oct):
        s=max(2,int(s0/2**i));g=r.rand(h//s+3,w//s+3).astype(np.float32);o+=a*cv2.resize(g,((w//s+3)*s,(h//s+3)*s),interpolation=cv2.INTER_CUBIC)[:h,:w];a*=per
    o-=o.min();return o/o.max()
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
xy=lambda p:(p[0]*W/100,p[1]*H/100)
def near(p,r,wob=None):
    x,y=xy(p);d=np.hypot((X-x),(Y-y)*1.25);
    if wob is not None:d=d+(wob-.5)*r*1.1
    return np.clip(1-d/r,0,1)
def shade(h,k=9.):
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=5)*k;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=5)*k;n=1/np.sqrt(gx*gx+gy*gy+1);l=(gx*.55+gy*.62+1*.62)*n;return np.clip(.42+.78*l,0.12,1.5)
def mix(a,b,w):return a*(1-w[...,None])+np.array(b,np.float32)*w[...,None]
def add(I,col,w):return I+np.array(col,np.float32)*w[...,None]
hexc=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
def poly(I,pts,c,a=1.):
    o=I.copy();cv2.fillPoly(o,[np.round(np.array(pts)*16).astype(np.int32)],c,cv2.LINE_AA,4);I[:]=I*(1-a)+o*a
def line(I,a,b,c,w=2):cv2.line(I,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),c,w,cv2.LINE_AA)
def glow(I,x,y,r,c,k=1.):
    x0,x1,y0,y1=[int(v) for v in(max(0,x-r),min(W,x+r),max(0,y-r),min(H,y+r))]
    if x1<=x0 or y1<=y0:return
    d=np.hypot(X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y)/r;I[y0:y1,x0:x1]+=np.array(c,np.float32)*(np.clip(1-d,0,1)**2)[...,None]*k
def box(I,x,y,w,h,c,top=1.35,lit=None,d=.5):
    # upright block seen from above: left face lit, right face dark
    f=lambda k:tuple(float(min(255,v*k)) for v in c);q=w*d;poly(I,[(x-w,y-q),(x,y),(x,y-h),(x-w,y-q-h)],f(1.0));poly(I,[(x+w,y-q),(x,y),(x,y-h),(x+w,y-q-h)],f(.60));poly(I,[(x-w,y-q-h),(x,y-h),(x+w,y-q-h),(x,y-2*q-h)],f(top))
    if lit:
        r=rs(int(x*7+y))
        for j in range(1,int(h//7)):
            for s in(-1,1):
                for i in range(1,max(2,int(w//5))):
                    if r.rand()<.6:px=x+s*i*5;py=y-abs(i*5)*d-j*7;cv2.rectangle(I,(int(px-1),int(py-2)),(int(px+1),int(py)),lit,-1)
def cone(I,x,y,w,h,c,cap=None,capc=(245,250,255)):
    r=rs(int(x+y*3));n=7;L=[(x-w+w*i/n+(r.rand()-.5)*w*.07,y-h*i/n+(r.rand()-.5)*h*.06) for i in range(n)];R=[(x+w-w*i/n+(r.rand()-.5)*w*.07,y+w*.10*0-h*i/n+(r.rand()-.5)*h*.06) for i in range(n)]
    f=lambda k:tuple(float(min(255,v*k)) for v in c);m=[(x+(r.rand()-.5)*w*.18,y+w*.16-(h+w*.16)*i/n) for i in range(n)];poly(I,L+[(x,y-h)]+m[::-1],f(1.12));poly(I,R+[(x,y-h)]+m[::-1],f(.58))
    if cap:
        g=1-cap;z=[(x-w*(cap)+0,y-h*g),(x-w*cap*.5,y-h*(g-.10)),(x-w*cap*.12,y-h*(g+.05)),(x,y-h*(g-.12)),(x,y-h)];poly(I,z,capc);z=[(x+w*cap,y-h*g),(x+w*cap*.5,y-h*(g-.09)),(x+w*cap*.2,y-h*(g+.05)),(x,y-h*(g-.12)),(x,y-h)];poly(I,z,tuple(v*.72 for v in capc))
def grid(I,c,k=.10):
    for x in range(0,W,85):I[:,x:x+1]=I[:,x:x+1]*(1-k)+np.array(c)*k
    for y in range(0,H,85):I[y:y+1]=I[y:y+1]*(1-k)+np.array(c)*k
def finish(I,name,v=.55):
    d=np.hypot((X-W/2)/(W*.62),(Y-H/2)/(H*.66));I*=(1-np.clip(d-.55,0,1)*v)[...,None];I=np.clip(I,0,255).astype(np.uint8);from PIL import Image;Image.fromarray(I).save(f'dist/a/{name}.webp',quality=80,method=6);Image.fromarray(I).save(f'/tmp/v10/{name}.png')
def sphere(I,x,y,r,tex,lx=-.55,ly=-.60,atm=None):
    x0,x1,y0,y1=int(max(0,x-r-2)),int(min(W,x+r+2)),int(max(0,y-r-2)),int(min(H,y+r+2));u=(X[y0:y1,x0:x1]-x)/r;v=(Y[y0:y1,x0:x1]-y)/r;d=u*u+v*v;z=np.sqrt(np.clip(1-d,0,1));l=np.clip(u*lx+v*ly+z*.58,0,1);a=np.clip((1-np.sqrt(d))*r*.7,0,1);c=tex(u/(.35+z*.65),v/(.35+z*.65),y0,y1,x0,x1)*(.10+1.15*l)[...,None]
    if atm is not None:c+=np.array(atm,np.float32)*(np.clip(1-z,0,1)**2.2*np.clip(l+.25,0,1))[...,None]
    I[y0:y1,x0:x1]=I[y0:y1,x0:x1]*(1-a[...,None])+c*a[...,None]
def stars(I,seed,n=900):
    r=rs(seed)
    for _ in range(n):x,y=r.randint(0,W),r.randint(0,H);b=r.rand()**3;I[y,x]+=np.array((200,215,255))*(.2+b);(b>.75) and glow(I,x,y,5+6*b,(150,180,255),.7)
# ---------- 1: the island we live on ----------
def m1():
    n=noise(5,7,300);n2=noise(9,6,120);e=1-np.maximum(np.abs(X/W-.5)*2.02,np.abs(Y/H-.5)*2.05)**3.2;h=n*.62+.42*np.clip(e,0,1)-.30
    for p,r,k in((P1[4],300,.42),(P1[7],190,.30),(P1[5],210,.20),(P1[3],200,.06)):h+=near(p,r,n2)*k*(.6+n2*.7)
    bay=near((33,96),230,n2)*.55;h-=bay;h-=near((56,62),130,n2)*.34;sea=.20;L=np.clip((h-sea)*22,0,1);s=shade(cv2.GaussianBlur(h,(0,0),1.6)*3.0)
    I=np.zeros((H,W,3),np.float32);dp=np.clip((sea-h)*3.4,0,1);I[:]=np.array((36,120,150));I=mix(I,(8,34,74),dp);I*=(.88+.24*noise(21,5,60))[...,None];foam=np.clip(1-np.abs(h-sea+.012)*70,0,1);I=mix(I,(170,225,230),foam*.7)
    G=np.zeros_like(I);G[:]=(74,112,62);G=mix(G,(52,86,50),np.clip(n2*1.6-.4,0,1));G=mix(G,(196,178,128),np.clip(1-(h-sea)*26,0,1))
    G=mix(G,(214,172,104),np.clip(near(P1[6],250,n2)*3,0,1));G=mix(G,(238,246,255),np.clip(near(P1[4],250,n2)*3.2,0,1));G=mix(G,(70,48,46),np.clip(near(P1[7],190,n2)*3,0,1));G=mix(G,(70,74,104),np.clip(near(P1[5],170,n2)*2.6,0,1)*.8);G=mix(G,(74,50,96),np.clip(near(P1[8],170,n2)*3,0,1));G=mix(G,(112,108,104),np.clip(near(P1[0],150,n2)*3,0,1)*.75);G=mix(G,(104,94,86),np.clip(near(P1[3],140,n2)*3,0,1)*.8)
    G*=s[...,None]*(.92+.2*noise(33,4,18))[...,None];I=I*(1-L[...,None])+G*L[...,None]
    r=rs(4)
    # forest dots
    for _ in range(2600):
        x,y=r.randint(0,W),r.randint(0,H)
        if h[y,x]>sea+.05 and all(np.hypot(x-xy(p)[0],(y-xy(p)[1])*1.25)>95 for p in P1):cv2.circle(I,(x+1,y+2),3,(26,46,30),-1,cv2.LINE_AA);cv2.circle(I,(x,y),3,(58+r.randint(0,24),104+r.randint(0,26),54),-1,cv2.LINE_AA)
    x,y=xy(P1[0]);L0=[(-62,-6,13,46),(-34,-26,12,66),(-2,-40,13,58),(30,-26,12,44),(58,-8,13,60),(-46,24,12,34),(44,24,12,36)]
    for a,b,w,hh in sorted(L0,key=lambda q:q[1]):box(I,x+a,y+b,w,hh,(92,104,140),lit=(255,214,130))
    x,y=xy(P1[1]);q=np.array([(x-150,y+92),(x-70,y+30),(x-20,y+8),(x+40,y+4),(x+110,y-22),(x+190,y-20)],np.int32);cv2.polylines(I,[q],False,(40,42,50),15,cv2.LINE_AA);cv2.polylines(I,[q],False,(96,100,112),11,cv2.LINE_AA);cv2.polylines(I,[q],False,(255,214,110),1,cv2.LINE_AA)
    x,y=xy(P1[2])
    for a,b in((-62,2),(58,-2)):line(I,(x+a,y+b),(x+a,y+b-54),(226,130,60),4);line(I,(x+a-18,y+b-50),(x+a+34,y+b-50),(226,130,60),4);line(I,(x+a+26,y+b-50),(x+a+26,y+b-26),(60,50,50),2)
    for i,c in enumerate(((190,70,60),(60,130,170),(210,160,60),(80,150,100))):box(I,x-30+i*20,y+38+(i%2)*6,9,11,c)
    x,y=xy(P1[3])
    for a,b,w,hh in((-44,-8,20,26),(4,-20,22,32),(48,-2,18,24)):box(I,x+a,y+b,w,hh,(120,104,96),lit=(255,170,80))
    for a,b in((-58,-22),(-30,-34),(34,-38)):
        box(I,x+a,y+b,5,50,(150,120,110));
        for i in range(5):glow(I,x+a+i*7,y+b-54-i*9,13+i*4,(120,116,120),.55)
    x,y=xy(P1[4])
    for a,b,w,hh in((-92,34,50,76),(88,38,56,82),(-34,20,60,104),(38,22,56,96)):cone(I,x+a,y+b,w,hh,(128,146,176),.55)
    x,y=xy(P1[5])
    for i in range(6):w=18-i*2.2;box(I,x,y+16-i*21,w,22,(92,98,150),lit=(255,235,120))
    glow(I,x,y-120,72,(255,225,90),.9);cv2.polylines(I,[np.array([(x+6,y-196),(x-10,y-166),(x+8,y-162),(x-4,y-124)],np.int32)],False,(255,250,190),3,cv2.LINE_AA)
    x,y=xy(P1[6])
    for a,b,w,hh in((-52,22,40,44),(34,6,54,62),(72,34,28,28)):f=(222,184,112);poly(I,[(x+a-w,y+b),(x+a+w*.12,y+b+w*.24),(x+a,y+b-hh)],f);poly(I,[(x+a+w,y+b-w*.05),(x+a+w*.12,y+b+w*.24),(x+a,y+b-hh)],(150,112,66))
    x,y=xy(P1[7]);cone(I,x,y+34,92,112,(96,66,64));poly(I,[(x-19,y-60),(x+19,y-60),(x+9,y-49),(x-9,y-49)],(255,150,50));glow(I,x,y-66,74,(255,110,40),1.0)
    for a in(-1,.2,1.1):cv2.polylines(I,[np.array([(x+a*6,y-56),(x+a*16,y-22),(x+a*22,y+8),(x+a*42,y+40)],np.int32)],False,(255,120,40),4,cv2.LINE_AA)
    for i in range(6):glow(I,x+i*10,y-90-i*11,22+i*5,(70,62,70),.5)
    x,y=xy(P1[8])
    for a,b,w,hh in((-52,10,13,58),(50,8,13,62),(-26,-12,14,84),(26,-14,14,88),(0,14,20,66)):box(I,x+a,y+b,w,hh,(92,62,128),lit=(255,120,250));cone(I,x+a,y+b-hh-w*.35,w*.9,26,(140,90,180))
    glow(I,x,y-20,90,(190,80,255),.45)
    x,y=xy(P1[9]);glow(I,x,y+10,110,(90,240,235),.35)
    for rr,c in((78,(40,54,88)),(70,(74,94,140)),(50,(110,136,190)),(26,(90,250,235))):cv2.ellipse(I,(int(x),int(y+(78-rr)*-.16)),(rr,int(rr*.34)),0,0,360,c,-1,cv2.LINE_AA)
    for i in range(9):a=i/9*6.283;cv2.circle(I,(int(x+np.cos(a)*62),int(y+np.sin(a)*19)),3,(255,110,150),-1,cv2.LINE_AA)
    # clouds
    c=np.clip(noise(77,6,200)*2.1-1.28,0,1);I=I*(1-c[...,None]*.42)+np.array((235,242,255))*c[...,None]*.42;grid(I,(120,220,255),.10);finish(I,'map1')
# ---------- 2: space ----------
def m2():
    n=noise(3,7,320);n2=noise(8,6,160);I=np.zeros((H,W,3),np.float32);I[:]=(7,9,26);I=add(I,(44,30,100),np.clip(n*1.8-.7,0,1));I=add(I,(20,70,110),np.clip(n2*1.8-.8,0,1));stars(I,2,1100)
    tx=lambda seed,a,b,sc=90:(lambda u,v,y0,y1,x0,x1:(lambda q:np.array(a,np.float32)*(1-q[...,None])+np.array(b,np.float32)*q[...,None])(cv2.remap(noise(seed,6,sc,600,600),((u+1.6)*180).astype(np.float32),((v+1.6)*180).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)))
    x,y=xy(P2[0]);sphere(I,x,y,86,tx(1,(150,154,166),(222,226,234)))
    r=rs(6)
    for _ in range(26):
        a=r.rand()*6.28;d=r.rand()**.6*70;q=4+r.rand()*11;cx,cy=x+np.cos(a)*d,y+np.sin(a)*d;cv2.ellipse(I,(int(cx),int(cy)),(int(q),int(q*.86)),0,0,360,(112,116,130),-1,cv2.LINE_AA);cv2.ellipse(I,(int(cx+q*.18),int(cy+q*.2)),(int(q*.86),int(q*.7)),0,0,360,(176,180,192),-1,cv2.LINE_AA)
    sh=np.clip(((X-x)*.55+(Y-y)*.6)/86,0,1)*(np.hypot(X-x,Y-y)<86);I*=(1-sh*.78)[...,None]
    x,y=xy(P2[1]);glow(I,x,y,120,(90,170,255),.35);cv2.ellipse(I,(int(x),int(y)),(84,30),-14,0,360,(58,70,100),15,cv2.LINE_AA);cv2.ellipse(I,(int(x),int(y-2)),(84,30),-14,0,360,(168,186,220),9,cv2.LINE_AA)
    for i in range(14):a=i/14*6.283;c,s=np.cos(a)*84,np.sin(a)*30;t=np.radians(-14);cv2.circle(I,(int(x+c*np.cos(t)-s*np.sin(t)),int(y-2+c*np.sin(t)+s*np.cos(t))),3,(255,236,160),-1,cv2.LINE_AA)
    for a in(-66,66):line(I,(x,y),(x+a,y-a*.25),(120,136,170),5)
    box(I,x,y+24,15,58,(170,184,214),lit=(130,230,255));
    for q in(-1,1):poly(I,[(x+q*14,y-34),(x+q*54,y-48),(x+q*54,y-34),(x+q*14,y-20)],(50,90,190))
    x,y=xy(P2[2]);r=rs(12);g=0
    for i in range(34):
        a=r.rand()*6.28;d=20+r.rand()*105;q=(5+r.rand()*19)*(1.15-d/200);cx,cy=x+np.cos(a)*d*1.15,y+np.sin(a)*d*.62;m=8;pts=[(cx+np.cos(j/m*6.283)*q*(.75+.4*r.rand()),cy+np.sin(j/m*6.283)*q*(.7+.4*r.rand())) for j in range(m)];poly(I,pts,(80,66,60));poly(I,[((p[0]-cx)*.72+cx-q*.16,(p[1]-cy)*.68+cy-q*.18) for p in pts],(156,132,112))
    x,y=xy(P2[3]);u=((X-x)*.92-(Y-y)*.39);v=((X-x)*.39+(Y-y)*.92);t=np.clip(u/330,0,1);w=np.exp(-(v/(12+u.clip(0)*.17))**2)*(u>0)*(1-t)**1.5*(.65+.7*noise(14,5,60));I=add(I,(120,215,255),w*.95);sphere(I,x,y,36,tx(4,(170,215,240),(240,252,255),60),atm=(120,200,255));glow(I,x,y,100,(150,225,255),.6)
    x,y=xy(P2[4]);sphere(I,x,y,82,tx(7,(150,62,36),(232,142,92),130),atm=(255,150,90));q=near(P2[4],1)*0;cap=np.clip(1-np.hypot((X-x+8)/34,(Y-y+72)/12),0,1);I=add(I,(200,190,185),np.clip(cap*2,0,.8))
    x,y=xy(P2[5])
    def ring(front):
        d=np.radians(-18);u=(X-x)*np.cos(d)+(Y-y)*np.sin(d);v=-(X-x)*np.sin(d)+(Y-y)*np.cos(d);e=np.hypot(u,v/.27);b=(np.clip((e-76)/5,0,1)*np.clip((132-e)/6,0,1))*(.62+.38*np.sin(e*.55)*np.sin(e*.21+1))*((v>0) if front else (v<=0));I[:]=I*(1-(b*.86)[...,None])+np.array((236,208,150))*(b*.86)[...,None]
    ring(0);sphere(I,x,y,56,lambda u,v,y0,y1,x0,x1:(np.array((214,176,116),np.float32)*(.86+.18*np.sin(v*13+u*.8)[...,None])),atm=(255,220,150));ring(1)
    x,y=xy(P2[6]);d=np.hypot((X-x),(Y-y)*1.2);a=np.arctan2(Y-y,X-x);sw=np.clip(1-d/170,0,1)**1.2*(.45+.75*noise(31,6,90))*(.7+.5*np.sin(a*2+d*.045));I=add(I,(255,90,205),sw*.85);I=add(I,(120,90,255),np.clip(1-d/120,0,1)*noise(35,6,70)*.8);glow(I,x,y,60,(255,200,240),.7)
    x,y=xy(P2[7]);r=rs(22)
    for i in range(20):
        a=r.rand()*6.28;d=14+r.rand()*92;cx,cy=x+np.cos(a)*d*1.1,y+np.sin(a)*d*.56;c=[(140,112,78),(96,104,118),(166,92,60),(120,128,110)][r.randint(0,4)]
        if r.rand()<.55:box(I,cx,cy+8,5+r.rand()*13,6+r.rand()*20,c)
        else:cv2.circle(I,(int(cx),int(cy)),int(7+r.rand()*8),tuple(v*.6 for v in c),4,cv2.LINE_AA);line(I,(cx-12,cy+6),(cx+13,cy-5),c,4)
    x,y=xy(P2[8]);d=np.radians(-12);u=(X-x)*np.cos(d)+(Y-y)*np.sin(d);v=-(X-x)*np.sin(d)+(Y-y)*np.cos(d);e=np.hypot(u,v/.36);b=np.exp(-((e-74)/26)**2)*(.55+.6*noise(41,5,50));I=add(I,(120,255,200),b*.75);I=add(I,(190,110,255),np.exp(-((e-112)/24)**2)*.5);e2=np.hypot(X-x,Y-y);I*=(1-np.clip((44-e2)/6,0,1))[...,None];I=add(I,(210,255,235),np.exp(-((e2-46)/3.4)**2)*.95);b=np.exp(-((e-74)/20)**2)*(v>0);I=add(I,(140,255,210),b*.45)
    x,y=xy(P2[9]);glow(I,x,y,140,(255,210,110),.5);cv2.ellipse(I,(int(x),int(y)),(56,78),0,0,360,(90,64,30),20,cv2.LINE_AA);cv2.ellipse(I,(int(x),int(y)),(56,78),0,0,360,(255,212,110),11,cv2.LINE_AA);q=np.clip(1-np.hypot((X-x)/50,(Y-y)/70),0,1);I=add(I,(150,110,255),np.clip(q*2.4,0,1)*(.5+.6*noise(51,5,40)));glow(I,x,y,44,(255,245,220),1.)
    for i in range(12):a=i/12*6.283;cv2.circle(I,(int(x+np.cos(a)*56),int(y+np.sin(a)*78)),5,(120,240,255),-1,cv2.LINE_AA)
    grid(I,(120,160,255),.07);finish(I,'map2',.35)
# ---------- 3: the metalgon star ----------
def m3():
    n=noise(15,7,260);n2=noise(19,6,120);h=n*.8+n2*.3
    for p,r,k in((P3[2],180,.25),(P3[4],220,.3),(P3[8],200,.25)):h+=near(p,r,n2)*k
    s=shade(cv2.GaussianBlur(h,(0,0),1.5)*3.6);I=np.zeros((H,W,3),np.float32);I[:]=(74,54,96);I=mix(I,(46,34,66),np.clip(n2*1.7-.4,0,1))
    for p,c,r in((0,(44,92,66),210),(1,(74,98,34),200),(2,(104,122,196),190),(3,(104,96,72),180),(4,(148,112,80),210),(5,(66,30,30),200),(6,(140,176,206),190),(7,(48,40,84),190),(8,(110,44,56),190),(9,(90,26,60),200)):I=mix(I,c,np.clip(near(P3[p],r,n2)*2.8,0,1))
    I*=s[...,None]*(.9+.22*noise(23,4,18))[...,None]
    ck=np.exp(-(np.abs(noise(61,5,170)-.5)*90)**2)*np.clip(noise(62,4,240)*2-.7,0,1);I=add(I,(210,70,255),ck*.8);I=add(I,(255,190,255),np.exp(-(np.abs(noise(61,5,170)-.5)*260)**2)*.5*np.clip(noise(62,4,240)*2-.7,0,1))
    r=rs(3);x,y=xy(P3[0])
    for i in range(54):
        a=r.rand()*6.28;d=r.rand()**.6*110;cx,cy=x+np.cos(a)*d*1.1,y+np.sin(a)*d*.7;q=9+r.rand()*9;line(I,(cx,cy+q),(cx,cy-q*.2),(66,70,80),3);poly(I,[(cx-q,cy+2),(cx,cy-q*1.9),(cx,cy+4)],(96,176,122));poly(I,[(cx+q,cy+2),(cx,cy-q*1.9),(cx,cy+4)],(40,96,68))
    x,y=xy(P3[1]);m=np.clip(near(P3[1],150,n2)*4-1.0,0,1);I=mix(I,(140,190,34),m*.85);I=add(I,(60,90,10),m*noise(66,5,40)*.8)
    for i in range(16):a=r.rand()*6.28;d=r.rand()*88;cv2.circle(I,(int(x+np.cos(a)*d*1.1),int(y+np.sin(a)*d*.55)),int(3+r.rand()*6),(214,255,110),1+(i%2),cv2.LINE_AA)
    for i in range(7):glow(I,x+r.randint(-90,90),y+r.randint(-50,30),46,(150,110,190),.25)
    x,y=xy(P3[2])
    for a,b,w,hh in((-66,18,14,66),(-36,2,18,98),(0,20,20,118),(38,6,16,86),(68,24,13,56),(-14,32,11,50),(30,36,10,40)):f=(150,176,255);t=a*.22;poly(I,[(x+a-w,y+b),(x+a,y+b+w*.6),(x+a+t,y+b-hh),(x+a-w+t,y+b-hh*.8)],f);poly(I,[(x+a+w,y+b),(x+a,y+b+w*.6),(x+a+t,y+b-hh),(x+a+w+t,y+b-hh*.74)],(84,96,190));line(I,(x+a,y+b+w*.6),(x+a+t,y+b-hh),(236,242,255),1)
    glow(I,x,y-30,110,(150,170,255),.4)
    x,y=xy(P3[3])
    def gear(cx,cy,R,c,k=.62):
        N=12;pts=[]
        for i in range(N*4):a=i/(N*4)*6.283;q=R*(1.16 if i%4<2 else .96);pts.append((cx+np.cos(a)*q,cy+np.sin(a)*q*k))
        poly(I,[(p[0],p[1]+9) for p in pts],tuple(v*.45 for v in c));poly(I,pts,c);cv2.ellipse(I,(int(cx),int(cy)),(int(R*.62),int(R*.62*k)),0,0,360,tuple(v*.6 for v in c),-1,cv2.LINE_AA);cv2.ellipse(I,(int(cx),int(cy)),(int(R*.24),int(R*.24*k)),0,0,360,(30,28,26),-1,cv2.LINE_AA)
    gear(x-50,y+6,44,(196,164,80));gear(x+36,y-20,54,(150,146,134));gear(x+62,y+40,34,(210,140,70))
    x,y=xy(P3[4])
    for a,b,w,hh in((-78,20,34,86),(-44,-14,26,70),(66,26,36,92),(34,-18,28,74)):box(I,x+a,y+b,w*.7,hh,(186,136,92),top=1.22)
    for i in range(5):cv2.ellipse(I,(int(x),int(y-26+i*15)),(int(44-i*3),7),0,20,320,(190,255,190),2,cv2.LINE_AA)
    x,y=xy(P3[5]);m=np.clip(near(P3[5],150,n2)*4-1.1,0,1);I=mix(I,(255,110,24),m);I=add(I,(120,110,40),m*np.clip(noise(71,5,50)*2-.8,0,1));I=mix(I,(48,20,20),m*np.clip(noise(72,5,36)*3-1.9,0,1));glow(I,x,y,170,(255,90,20),.4)
    x,y=xy(P3[6]);box(I,x,y+40,34,96,(130,166,196),lit=(120,240,255));box(I,x-46,y+44,15,64,(120,156,186));box(I,x+46,y+44,15,64,(120,156,186));cone(I,x,y-68,30,44,(190,225,250));
    for q in(-46,46):cone(I,x+q,y-26,15,28,(190,225,250))
    for i in range(-3,4):line(I,(x+i*9,y+30-abs(i)*4),(x+i*9,y-34-abs(i)*4),(40,60,84),2)
    x,y=xy(P3[7]);r=rs(5);B=[(a*24+(j%2)*12,j*13) for j in range(-3,4) for a in range(-3,4)]
    for a,b in B:hh=22+r.rand()*62*(1-abs(a)/150);box(I,x+a,y+b+10,10,hh,(62,54,104),lit=[(255,110,230),(110,230,255),(255,226,130)][r.randint(0,3)])
    glow(I,x,y-20,120,(230,80,255),.28)
    x,y=xy(P3[8])
    for a,b,w,hh in((-66,14,16,60),(66,14,16,60),(-34,-4,18,92),(34,-4,18,92),(0,16,28,84)):box(I,x+a,y+b,w,hh,(134,60,72),lit=(255,210,110));cone(I,x+a,y+b-hh-w*.35,w*.95,34,(220,170,70))
    glow(I,x,y-40,100,(255,190,80),.35)
    x,y=xy(P3[9]);glow(I,x,y,190,(255,50,110),.6)
    for i in range(10):a=i/10*6.283+.2;poly(I,[(x+np.cos(a)*112,y+np.sin(a)*66),(x+np.cos(a+.22)*54,y+np.sin(a+.22)*32),(x+np.cos(a-.22)*54,y+np.sin(a-.22)*32)],(66,34,62));line(I,(x+np.cos(a)*104,y+np.sin(a)*61),(x+np.cos(a)*56,y+np.sin(a)*33),(255,90,140),2)
    for rr,c in((58,(60,22,46)),(48,(150,30,70)),(34,(255,80,130)),(18,(255,226,236))):cv2.ellipse(I,(int(x),int(y)),(rr,int(rr*.66)),0,0,360,c,-1,cv2.LINE_AA)
    grid(I,(255,120,220),.07);finish(I,'map3',.5)
if __name__=='__main__':
    m1();m2();m3();json.dump([P1,P2,P3],open('src/mappos.json','w'))
