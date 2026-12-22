import numpy as np,cv2
from PIL import Image
rng=np.random.default_rng(11)
def noise(n,octs=(4,8,16,32),seed=0,wrap=False):
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32);a=1;t=0
    for k in octs:
        g=r.random((k,k)).astype(np.float32);g=np.pad(g,2,mode='wrap');u=cv2.resize(g,None,fx=n/k,fy=n/k,interpolation=cv2.INTER_CUBIC);p=int(2*n/k);o+=a*u[p:p+n,p:p+n];t+=a;a*=.55
    return o/t
def samp(N,u,v):return cv2.remap(N,(u%1*N.shape[1]).astype(np.float32),(v%1*N.shape[0]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ramp(t,st):
    t=np.clip(t,0,1)[...,None];o=np.zeros(t.shape[:2]+(3,))
    for (p0,c0),(p1,c1) in zip(st,st[1:]):
        k=np.clip((t-p0)/(p1-p0),0,1);m=(t>=p0)&(t<=p1 if p1==1 else t<p1);o=np.where(m,np.array(c0)*(1-k)+np.array(c1)*k,o)
    return o
FIRE=[(0,(38,22,34)),(.22,(96,30,34)),(.4,(214,60,20)),(.6,(255,140,28)),(.8,(255,224,110)),(1,(255,255,240))]
PLAS=[(0,(20,16,60)),(.22,(60,30,140)),(.4,(120,60,240)),(.6,(110,150,255)),(.8,(170,230,255)),(1,(255,255,255))]
ICE=[(0,(20,60,110)),(.25,(40,120,190)),(.5,(110,210,250)),(.75,(200,245,255)),(1,(255,255,255))]
n=176;y,x=np.mgrid[0:n,0:n]/(n-1)*2-1;r=np.hypot(x,y);th=np.arctan2(y,x)/(2*np.pi)
N1=noise(512,seed=1);N2=noise(512,(6,12,24,48),2);N3=noise(512,(3,6,12),3)
def boom(F=20,seed=0):
    fr=[]
    for f in range(F):
        p=f/(F-1);R=.96*(1-(1-min(1,p*1.25))**3)*.92+.12
        a=samp(N1,x*.35+seed*.37+.5,y*.35+.5-p*.12);b=samp(N2,x*.6+a*.35-p*.05,y*.6+a*.35+seed*.21+p*.10)
        puff=(b-.5)*1.25+(a-.5)*.7;d=1-r/R+puff*.62
        hole=sm(.25,1,p)*(1.15-r/R*.55)*.95;dens=d-hole*.62
        A=sm(.0,.16,dens)*(1-sm(.72,1,p));heat=np.clip(d*1.35+.35-p*1.45+(b-.5)*.9,0,1)
        if p<.12: heat=np.maximum(heat,1-p*3);A=np.maximum(A,sm(1,.5,r/(R*1.0)))
        fr.append((A,heat))
    return fr
def sheet(fr,cols,st=None,white=False,name='',q=84):
    rows=(len(fr)+cols-1)//cols;h=fr[0][0].shape[0];S=np.zeros((rows*h,cols*h,4),np.uint8)
    for i,(A,H) in enumerate(fr):
        c=np.full(A.shape+(3,),255.) if white else ramp(H,st);j,k=divmod(i,cols);S[j*h:j*h+h,k*h:k*h+h]=np.dstack([c,A*255]).clip(0,255).astype(np.uint8)
    Image.fromarray(S).save(f'dist/a/{name}.webp',quality=q,method=6,alpha_quality=80);return S
B=boom();sheet(B,5,FIRE,name='x_boom');sheet(boom(20,3),5,PLAS,name='x_plas');
# ice burst: shards
fr=[]
for f in range(12):
    p=f/11;A=np.zeros((n,n));H=np.zeros((n,n))
    for k in range(13):
        a=k/13+.03*np.sin(k*7);L=(.5+.45*((k*.618)%1))*(1-(1-min(1,p*2.2))**3);ca,sa=np.cos(a*2*np.pi),np.sin(a*2*np.pi);u=x*ca+y*sa;v=-x*sa+y*ca
        w=.085*(1-u/max(L,.01))*np.clip(u*9,0,1);m=(u>0)&(u<L)&(np.abs(v)<w);e=np.clip((w-np.abs(v))*60,0,1)*m;A=np.maximum(A,e);H=np.maximum(H,e*(.45+.55*(v>0)))
    g=np.exp(-(r/(.3+.5*p))**2*2)*(1-p)**1.2;A=np.maximum(A*(1-sm(.55,1,p)),g*.8);H=np.maximum(H,g);fr.append((A,H))
sheet(fr,4,ICE,name='x_ice')
# electric burst (white, tinted in game)
fr=[]
for f in range(8):
    c=np.zeros((n*2,n*2),np.uint8);rr=np.random.default_rng(40+f)
    for k in range(9):
        a=rr.random()*6.28;L=(.45+.5*rr.random())*n;px,py=n+np.cos(a)*10,n+np.sin(a)*10
        for s in range(7):
            a2=a+rr.normal()*.75;qx,qy=px+np.cos(a2)*L/7,py+np.sin(a2)*L/7;cv2.line(c,(int(px),int(py)),(int(qx),int(qy)),255,max(1,int(6-s*.7)),cv2.LINE_AA);px,py=qx,qy
    c=cv2.resize(c,(n,n),interpolation=cv2.INTER_AREA)/255.;g=cv2.GaussianBlur(c,(0,0),5)*1.8;A=np.clip(c+g*.7+np.exp(-(r/.22)**2)*.9,0,1)*(1-f/9);fr.append((A,A))
sheet(fr,4,white=True,name='x_zap')
# flame tongue, loops
fr=[]
for f in range(16):
    p=f/16;yy=(1-(y+1)/2);sx=samp(N1,x*.3+.2,yy*.5-p)*.9-.45;w=(.62*np.sin(np.clip(yy*1.02,0,1)**.62*np.pi)**.8+.02);d=1-np.abs(x+sx*yy*1.3)/np.maximum(w,.02)+(samp(N2,x*.4,yy*.7-p)-.5)*1.5*yy
    d=np.where((yy<=0)|(yy>1),-1,d);A=sm(.0,.35,d)*sm(1,.72,yy);H=np.clip(d*.9+.32-yy*.42,0,1);fr.append((A,H))
sheet([(cv2.resize(a.astype(np.float32),(96,96)),cv2.resize(h.astype(np.float32),(96,96))) for a,h in fr],8,[(0,(200,40,16)),(.3,(255,96,16)),(.6,(255,190,50)),(1,(255,255,220))],name='x_flame')
# slash: textured crescent sweeping clockwise from -1.35 to +1.35 rad around +x
m=256;Y,X=np.mgrid[0:m,0:m]/(m-1)*2-1;rr=np.hypot(X,Y);a=np.arctan2(Y,X);fr=[];T=noise(512,(8,16,64,128),9)
for f in range(9):
    p=f/8;head=-1.45+3.1*(1-(1-min(1,p*1.5))**2);tail=-1.45+3.1*sm(.25,1.15,p)
    k=np.clip((a-tail)/max(head-tail,.05),0,1);ins=(a>tail)&(a<head)
    th=.52*np.sin(k*np.pi*.92+.12)**.8*(1-.35*p);inner=.96-th;q=(rr-inner)/np.maximum(th,.01)
    s=samp(T,rr*2.2,a*.08+.3);A=np.where(ins&(q>0)&(q<1),(np.clip(q,0,1)**1.5)*(.55+.9*s)*(.25+.75*k),0);edge=np.exp(-((rr-.945)/.018)**2)*ins*(k**.6);A=np.clip(A*1.1+edge,0,1)*(1-sm(.6,1.02,p));fr.append((cv2.GaussianBlur(A.astype(np.float32),(0,0),.7),A))
sheet(fr,3,white=True,name='x_slash')
# impact flash
fr=[]
for f in range(6):
    p=f/5;A=np.zeros((n,n));L=.35+.65*(1-(1-p)**3)
    for k in range(10):
        ang=k/10*2*np.pi+(k%3)*.13;LL=L*(1 if k%2==0 else .55);u=x*np.cos(ang)+y*np.sin(ang);v=-x*np.sin(ang)+y*np.cos(ang);w=.062*(1-p*.75)*np.clip(1-u/LL,0,1);A=np.maximum(A,np.where((u>LL*p*.75)&(u<LL),np.clip((w-np.abs(v))*50,0,1),0))
    A=np.maximum(A,np.exp(-(r/(.30*(1-p)+.02))**2));ringg=np.exp(-((r-L*.62)/.035)**2)*(1-p)*.8;fr.append((np.clip(A+ringg,0,1),A))
sheet(fr,3,white=True,name='x_hit')
th=np.arctan2(y,x)/(2*np.pi)
rg=np.exp(-((r-.86)/.045)**2)+np.exp(-((r-.70)/.12)**2)*.45*(.4+1.2*samp(N2,r*.3,th*3))+np.where(r<.86,(r/.86)**5*.22,0);sheet([(np.clip(rg,0,1),rg)],1,white=True,name='x_ring')
import os;print({k:os.path.getsize('dist/a/'+k)//1024 for k in os.listdir('dist/a') if k[:2]=='x_'})
o=Image.new('RGB',(1500,1230),(30,34,52))
for f,(X0,Y0,s) in {'x_boom':(0,0,.75),'x_plas':(670,0,.75),'x_ice':(0,540,.8),'x_zap':(570,540,.7),'x_flame':(1070,540,.55),'x_slash':(1070,660,.5),'x_hit':(0,970,.7),'x_ring':(400,970,1)}.items():
    i=Image.open(f'dist/a/{f}.webp').convert('RGBA');i=i.resize((int(i.width*s),int(i.height*s)));o.paste(i,(X0,Y0),i)
o.save('/tmp/fx.jpg')
