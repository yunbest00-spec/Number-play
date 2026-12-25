"""Figures of the night, second making: real skulls under the skin, mouths that open, wet hair, cloth with folds, and soft shadows worked in.
Every figure is a set of parts; a part has points, weights, colour (with its shadows) and a second shape for the scream."""
import sys,os,json,base64,subprocess;_a=sys.argv[1:];sys.argv=['x'];HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE+'/..');sys.path.insert(0,HERE+'/..')
from make_chars import *
from avatar import fuv,XB,YB,proxy,inorm,tris
from collections import defaultdict
G=lambda n:np.unique([i for f in F[n] for i,_ in f])
NB=13380
EXP=lambda n:'expression/units/asian/'+n
two=lambda p,w:[(p%'l',w),(p%'r',w)]
side=lambda p,w:[(p%'left',w),(p%'right',w)]
GAUNT=two('cheek/%s-cheek-volume-decr',1.)+two('cheek/%s-cheek-inner-decr',.8)+two('cheek/%s-cheek-bones-incr',.7)+[('head/head-fat-decr',.9),('forehead/forehead-temple-decr',.9),('neck/neck-scale-horiz-decr',.6),('chin/chin-width-decr',.4)]
SCREAM=[(EXP('mouth-open'),1.25)]+side(EXP('eye-%s-opened-up'),1.1)+side(EXP('eyebrows-%s-inner-up'),.8)+side(EXP('nose-%s-elevation'),.5)+[(EXP('neck-platysma'),1.),('chin/chin-jaw-drop-incr',.8)]
def figure(gender,ages,extra=(),scream=SCREAM,curl=.45,neck=0.,**k):
    a=morph(gender,ages,extra=have(list(extra)),**k);b=a.copy()
    for p,w in have(list(scream)): b=b+w*tgt(p)
    if neck: a,b=(longneck(x,neck) for x in(a,b))
    A,H=repose(a,curl);C,_=repose(b,curl);return A,C,H
def longneck(v,k):
    """the neck drawn out by k (units of a tenth of a metre)"""
    J=joints(v);y0=J['neck01____head'][1]-.1;y1=J['head____head'][1];t=np.clip((v[:,1]-y0)/(y1-y0),0,1)*np.clip((head+neck_+.6*W[:,2]*(v[:,1]>y0)),0,1);v=v.copy();hd=np.clip(head+neck_,0,1);v[:,1]+=k*np.where(v[:,1]>y1,hd,t)
    return v
neck_=neck
class Part:
    def __init__(s,tag): s.tag=tag;s.p=[];s.p2=[];s.uv=[];s.w=[];s.c=[];s.t=[];s.n=0;s.nr=[];s.ao=1.;s.occ=True;s.out=[]
    def add(s,p,uv,w,c,t,p2=None,nr=None):
        p=np.asarray(p,float);n=len(p);c=np.broadcast_to(np.asarray(c,float),(n,3)).copy();w=np.asarray(w,float);w=np.broadcast_to(w,(n,20)) if w.ndim==1 else w;t=np.asarray(t,int)
        s.p.append(p);s.p2.append(p if p2 is None else np.asarray(p2,float));s.uv.append(np.broadcast_to(np.asarray(uv,float),(n,2)).copy());s.w.append(w);s.c.append(c);s.t.append(t+s.n);s.nr.append(normals(p,t) if nr is None else nr);s.n+=n;s.out.append(1)
    def both(s,p,uv,w,c,t,p2=None,k=.6,nr=None,rings=5):
        """cloth with an inner side. Of a large piece only the part near an edge gets one: nobody sees the rest"""
        p=np.asarray(p,float);t=np.asarray(t,int);nr=normals(p,t) if nr is None else nr;s.add(p,uv,w,c,t,p2,nr);n=len(p);c=np.broadcast_to(np.asarray(c,float),(n,3));uv=np.broadcast_to(np.asarray(uv,float),(n,2));w=np.asarray(w,float);w=np.broadcast_to(w,(n,20)) if w.ndim==1 else w;p2=p if p2 is None else np.asarray(p2,float);ti=t
        if len(t)>700 and rings:
            e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1);u,ct=np.unique(e,axis=0,return_counts=True);m=np.zeros(n,bool);m[u[ct==1].ravel()]=True
            for _ in range(rings): m[t[m[t].any(1)].ravel()]=True
            ti=t[m[t].all(1)]
        if not len(ti): return
        ix,inv=np.unique(ti,return_inverse=True);s.add(p[ix],uv[ix],w[ix],c[ix]*k,inv.reshape(-1,3)[:,::-1],p2[ix],-nr[ix]);s.out[-1]=0
    def cat(s): return tuple(np.concatenate(x) for x in(s.p,s.p2,s.uv,s.w,s.c,s.t,s.nr))
# ---- skin: the faces of the body with all points chosen; uvhead = the picture of the head
def skin(P_,v,v2,sel,col,pic=None,flat=(.01,.01),inner=(.10,.03,.035),to=None):
    k={};q=[]
    for f in F['body']:
        if not all(sel[i] for i,_ in f): continue
        r=[]
        for i,t in f:
            key=(i,t) if pic else (i,0)
            if key not in k: k[key]=len(k)
            r.append(k[key])
        q.append(r)
    ids=np.array([i for i,_ in k]);p=v[ids];p2=v2[ids]
    if pic:
        U=VT[np.array([t for _,t in k])];uv=fuv(U);px,py=U[:,0]*1400,(1-U[:,1])*1400;o=(px<890)|(py>1200);uv=uv.copy();uv[o]=flat;c=np.ones((len(ids),3));c[o]=inner;c[o&(px<890)&(px>215)]=col
        X,dy=px,py-723
        if callable(pic): h=pic(X,np.abs(dy),np.sign(dy),p)*~o;n=normals(v,Tbody)[ids] if to is None else (p-to)/np.linalg.norm(p-to,axis=1)[:,None];p=p+n*h[:,None];p2=p2+n*h[:,None]*(.8 if to is None else 1)
    else: uv=np.tile(flat,(len(ids),1));c=col(p) if callable(col) else np.tile(np.array(col,float),(len(ids),1))
    P_.add(p,uv,W[ids],c,quads(q),p2);return ids
def breakout(P_,h,rim=(.72,.70,.64),deep=.10,mid=None,near=None):
    """cuts the last skin of a part open where h<0 (one number per point) and gives the edge its thickness"""
    p,p2,uv,w,c,nr=[x[-1] for x in(P_.p,P_.p2,P_.uv,P_.w,P_.c,P_.nr)];b=P_.n-len(p);t=P_.t[-1]-b;h=np.where(np.abs(h)<1e-3,1e-3,h);A=[p,p2,uv,w,c,nr];new=[[] for _ in A];idx={};n0=len(p);T_=[];E=[]
    def cut(i,j):
        k=(min(i,j),max(i,j))
        if k not in idx:
            u=h[k[0]]/(h[k[0]]-h[k[1]]);idx[k]=n0+len(idx)
            for a,q in zip(A,new): q.append(a[k[0]]*(1-u)+a[k[1]]*u)
        return idx[k]
    for f in t:
        s=h[f]>0
        if near is not None and near[f].any(): continue
        if s.all(): T_.append(f);continue
        if not s.any(): continue
        f=np.roll(f,-int(np.argmax(s if s.sum()==1 else ~s)));x,y=cut(f[0],f[1]),cut(f[0],f[2])
        if s.sum()==1: T_.append([f[0],x,y]);E.append((x,y))
        else: T_+=[[x,f[1],f[2]],[x,f[2],y]];E.append((y,x))
    for i,a in enumerate((P_.p,P_.p2,P_.uv,P_.w,P_.c,P_.nr)): a[-1]=np.concatenate([A[i],np.array(new[i])])
    P_.n=b+len(P_.p[-1]);P_.t[-1]=np.array(T_)+b;Q=P_.p[-1];Q2=P_.p2[-1];Wq=P_.w[-1];mid=Q[:n0][:,:].mean(0) if mid is None else np.array(mid);R=[];R2=[];Rw=[];Rt=[];Rc=[]
    for x,y in E:
        k=len(R)
        for i,d in((x,0),(y,0),(y,1),(x,1)): g=mid-Q[i];g=g/np.linalg.norm(g)*deep*d;R.append(Q[i]+g);R2.append(Q2[i]+g);Rw.append(Wq[i]);Rc.append(np.array(rim)*(1 if not d else .30))
        Rt+=[[k,k+1,k+2],[k,k+2,k+3]]
    P_.add(R,(.01,.01),np.array(Rw),np.array(Rc),np.array(Rt),np.array(R2));return np.array([Q[x] for x,_ in E])
Tbody=quads([[i for i,_ in f] for f in F['body'] if len(f)==4])
def eyeball(P_,v,v2,cells,k=1.,push=0.):
    """cells = picture window (u,v,w,h) of the left and the right eye"""
    for(s,sg),(u0,w0,sz,sv)in zip((('l',1),('r',-1)),cells):
        ix=G(f'helper-{s}-eye');c=v[ix].mean(0);c2=v2[ix].mean(0);r=np.ptp(v[ix][:,1])/2*k;P=[];U=[]
        for a in np.linspace(0,1.5,9):
            for b in np.linspace(0,2*np.pi,21): P.append(r*np.array([np.sin(a)*np.cos(b)-.02*sg,np.sin(a)*np.sin(b),np.cos(a)])+[0,0,push]);e=np.sin(a)*.485;U.append([u0+sz*(.5+e*np.cos(b)),w0+sv*(.5-e*np.sin(b))])
        q=[[i*21+j,(i+1)*21+j,(i+1)*21+j+1,i*21+j+1] for i in range(8) for j in range(20)];P=np.array(P);P_.add(c+P,U,bone('head'),(1,1,1),quads(q),c2+P)
def teeth(P_,v,v2,n=(12,11),ln=(.115,.10),col=(.62,.56,.42),gap=.16,seed=1,uv=(.01,.01),jag=.35,wide=1.,only=(1,1)):
    """single teeth along the two arches of the mouth"""
    r=np.random.default_rng(seed)
    for up,grp in((1,'helper-upper-teeth'),(0,'helper-lower-teeth')):
        if not only[1-up]: continue
        ix=G(grp);a=v[ix];b=v2[ix];z=np.median(a[:,2]);fr=a[:,2]>np.percentile(a[:,2],30);xs=a[:,0];hw=np.abs(xs).max()*.98*wide;yy=(a[fr][:,1].min() if up else a[fr][:,1].max());z0=a[:,2].max();z1=a[:,2].min();N_=n[1-up]
        near=np.argmin(np.abs(a[:,0])+np.abs(a[:,2]-z0));D=b[near]-a[near]
        for i in range(N_):
            x=(i+.5)/N_*2-1;X=hw*np.sin(x*1.45)/np.sin(1.45);zz=z0-.02-(z0-z1)*.92*(abs(x)**2.2);w=hw*2/N_*(1-gap)*(1.12-.45*abs(x)**1.5)*r.uniform(.86,1.1);L=ln[1-up]*(1+jag*r.uniform(-1,1))*(1.25 if 0.24<abs(x)<.42 and jag>.3 else 1);an=x*1.15;R=np.array([[np.cos(an),0,np.sin(an)],[0,1,0],[-np.sin(an),0,np.cos(an)]])
            t=np.linspace(0,1,5);ang=np.linspace(0,2*np.pi,9)[:-1];P=[]
            for u in t:
                k=(1-.10*u-.62*max(0,u-.72)**1.0*1.5) if jag>.3 else (1-.06*u-.35*max(0,u-.8))
                for q in ang: P.append([w*.5*k*np.sign(np.cos(q))*abs(np.cos(q))**.6,(-u if up else u)*L,.035*(1-.55*u)*np.sign(np.sin(q))*abs(np.sin(q))**.6])
            P=np.array(P);tl=r.normal()*.10*jag;P[:,0]+=P[:,1]*tl;P=P@R.T+[X,yy+(.05 if up else -.05),zz];q=[[a_*8+k,a_*8+(k+1)%8,(a_+1)*8+(k+1)%8,(a_+1)*8+k] for a_ in range(4) for k in range(8)];tq=quads(q);cp=[[32,32+k+1,32+k] if up else [32,32+k,32+k+1] for k in range(1,7)]
            nn=normals(P,tq);c0=P.mean(0)
            if ((P-c0)*nn).sum()<0: tq=tq[:,::-1];cp=[c[::-1] for c in cp]
            sh=np.repeat(np.linspace(.45,1.,5),8)[:,None];P_.add(P,uv,bone('head') if up else bone('jaw'),np.array(col)*r.uniform(.78,1.12)*sh,np.concatenate([tq,cp]),P+D)
def tongue(P_,v,v2,col=(.16,.05,.06),uv=(.01,.01)):
    ix=G('helper-tongue');mp={i:k for k,i in enumerate(ix)};q=[[mp[i] for i,_ in f] for f in F['helper-tongue'] if len(f)==4];P_.add(v[ix],uv,bone('jaw'),col,quads(q),v2[ix])
# ---- pictures of a face: everything in the units of the unfolded head. X runs from the forehead to the chin, d from the middle outwards
class Face:
    def __init__(s,skin,seed=1,n=1024):
        s.n=n;t=(np.arange(n)+.5)/n;s.X,Y=np.meshgrid(np.interp(t,XB[1],XB[0]),np.interp(t,YB[1],YB[0]),indexing='ij');s.X=s.X.astype(np.float32);s.Y=(Y-723).astype(np.float32);s.d=np.abs(s.Y);s.sg=np.sign(s.Y);s.r=np.random.default_rng(seed)
        s.im=np.ones((n,n,3),np.float32)*np.array(skin,np.float32);s.sk=np.array(skin);s.h=np.zeros((n,n),np.float32);s.lo=s.noise(18);s.mid=s.noise(60);s.hi=s.noise(340)
        e=np.clip((1345-s.X)/40,.12,1)*np.clip((150-s.d)/40,.12,1);s.im*=(1+.10*s.lo+.05*s.mid*e+.035*s.hi*e)[...,None];s.h+=(.075*s.hi+.10*s.mid)*e
    def noise(s,k,sy=1.): return cv2.resize(s.r.normal(size=(max(2,int(k*sy)),k)).astype(np.float32),(s.n,s.n),interpolation=cv2.INTER_CUBIC)
    def g(s,x,d,sx,sd,both=True): return np.exp(-((s.X-x)/sx)**2-(((s.d if both else s.Y)-d)/sd)**2)
    def mix(s,m,c,k=1.): m=np.clip(m*k,0,1)[...,None];s.im=s.im*(1-m)+np.array(c,np.float32)*m
    def mul(s,m,c): s.im*=1-np.clip(m,0,1)[...,None]*(1-np.array(c,np.float32))
    def px(s,x,y): return(float(np.interp(723+y,*YB)*s.n),float(np.interp(x,*XB)*s.n))
    def eyes(s,dark=.8,col=(.10,.07,.09),size=1.,down=1.):
        """hollows round the eyes, deepest at the inner corner"""
        e=((s.X-1174)/(15*size))**2+((s.d-47)/(25*size))**2;s.mix(np.exp(-e**1.1),col,dark);s.mix(s.g(1194,44,13*down,23*size),col,dark*.62);s.mix(s.g(1170,26,14,9),col,dark*.5);s.mix(np.exp(-((np.sqrt(((s.X-1174)/6)**2+((s.d-46.5)/15)**2)-1.05)/.22)**2),(.02,.012,.015),.9);s.h-=1.6*np.exp(-e)
    def lips(s,col,k=.8,hw=24,crack=.5):
        u=np.clip(s.d/hw,0,1.3);b=np.clip(1-u**2,0,1);m=np.clip((s.X-(1271.5-17*b**.72))/3,0,1)*np.clip(((1273.5+21*b**.62)-s.X)/4,0,1)*np.clip((hw+.5-s.d)/3.5,0,1);s.mix(m,col,k);s.mix(np.exp(-((s.X-1273)/2.4)**2)*np.clip((hw+3-s.d)/5,0,1),np.array(col)*.2,.9)
        l=np.clip(np.sin(s.Y*1.9+s.mid*1.5+s.X*.05)-.55,0,1)*2*m;s.mix(l,np.array(col)*.35,crack);s.h-=l*.8*crack
    def nostrils(s,k=.8): s.mix(s.g(1235,8.6,3.0,4.0),(.03,.02,.02),k)
    def folds(s,k=.6):
        """wrinkles: from the nose to the mouth, the forehead, under the eyes, round the mouth"""
        def line(fx,a,b,w,dp):   # fx(d) = where the crease runs
            m=np.exp(-((s.X-fx(s.d)-s.mid*1.2)/w)**2)*np.clip((s.d-a)/6,0,1)*np.clip((b-s.d)/8,0,1);s.mul(m*dp,s.sk*[.42,.34,.34]);s.h-=m*1.6*dp;m2=np.exp(-((s.X-fx(s.d)-w*2.0)/w)**2)*np.clip((s.d-a)/6,0,1)*np.clip((b-s.d)/8,0,1);s.h+=m2*.8*dp
        line(lambda d:1238+(d-14)*1.65,14,46,2.2,k);line(lambda d:1199+((d-45)/13)**2*-2.2,28,64,1.5,k*.9);line(lambda d:1205+((d-45)/15)**2*-2.6,26,68,1.6,k*.7)
        for i,x in enumerate((1098,1108,1119,1129)): line(lambda d,x=x:x+5*np.sin(d*.05+i),-9,70-6*i,1.5,k*.62)
        line(lambda d:1150+0*d,1,9,9,0);s.mul(np.exp(-((s.d-7)/2.0)**2)*np.clip((s.X-1130)/8,0,1)*np.clip((1162-s.X)/8,0,1)*k,s.sk*.35)
        for i in range(9): line(lambda d,i=i:1240+i*4.2+0*d,99,0,1,0)
    def veins(s,k=.5,n=16,col=(.10,.12,.20),starts=None,w=1.):
        M=np.zeros((s.n,s.n),np.float32);r=s.r
        def run(x,y,a,l,th,lev):
            p=[s.px(x,y)]
            for i in range(int(l)):
                a+=r.normal()*.34;x+=np.cos(a)*3.0;y+=np.sin(a)*3.0;p.append(s.px(x,y))
                if lev<3 and r.random()<.16: run(x,y,a+r.choice([-1,1])*r.uniform(.5,1.),l*.55,th*.62,lev+1)
            cv2.polylines(M,[np.int32(np.array(p)*16)],False,float(min(1,.35+th*.3)),max(1,int(round(th*w))),cv2.LINE_AA,4)
        st=starts or [(1172,sg*r.uniform(62,74),sg*r.uniform(.2,1.4)) for sg in(-1,1) for _ in range(3)]+[(1196,sg*r.uniform(24,62),r.uniform(-.5,.7)) for sg in(-1,1) for _ in range(3)]+[(1088,sg*r.uniform(5,70),r.uniform(-.4,.4)) for sg in(-1,1) for _ in range(2)]
        for x,y,a in(st*4)[:n]: run(x,y,a,r.uniform(9,20),r.uniform(1.6,3.2),0)
        B_=cv2.GaussianBlur(M,(0,0),1.3);s.mix(B_,col,k);s.mix(cv2.GaussianBlur(M,(0,0),7)*1.6,col,k*.35);s.h+=B_*1.2*k;return M
    def tears(s,k=.9,n=5,col=(.018,.014,.016),ln=(60,150),w=(1.4,4.6),x0=1181,spread=11,at=47):
        """dark streaks that have run down from the eyes"""
        M=np.zeros((s.n,s.n),np.float32);r=s.r
        for sg in(-1,1):
            for i in range(n):
                y=sg*(at+r.uniform(-1,1)*spread);x=x0;L=r.uniform(*ln);th=r.uniform(*w);p=[];q=0
                while q<L: x+=2.6;y+=r.normal()*.55+sg*(.10 if x>1230 else 0);q+=2.6;p.append((*s.px(x,y),th*(1-.65*q/L)*(1+.25*np.sin(q*.23+i))))
                for a,b in zip(p[:-1],p[1:]): cv2.line(M,(int(a[0]*16),int(a[1]*16)),(int(b[0]*16),int(b[1]*16)),float(np.clip(1.15-.9*p.index(a)/len(p),.25,1)),max(1,int(round(a[2]))),cv2.LINE_AA,4)
        M=cv2.GaussianBlur(M,(0,0),.9);s.mix(M,col,k);s.mix(cv2.GaussianBlur(M,(0,0),5),col,k*.45);return M
    def cracks(s,n=8,k=1.,col=(.03,.025,.025),w=3.4,box=((1090,1320),(-95,95)),dep=3.2,seeds=None):
        M=np.zeros((s.n,s.n),np.float32);r=s.r
        def run(x,y,a,l,th):
            p=[s.px(x,y)]
            for i in range(int(l)):
                a+=r.normal()*.22+(r.choice([-1,1])*r.uniform(.5,1.1) if r.random()<.16 else 0);x+=np.cos(a)*r.uniform(3,7);y+=np.sin(a)*r.uniform(3,7);p.append(s.px(x,y))
                if th>1 and r.random()<.22: run(x,y,a+r.choice([-1,1])*r.uniform(.6,1.3),l*.5,th*.55)
            for i in range(len(p)-1): cv2.line(M,tuple(int(c*16) for c in p[i]),tuple(int(c*16) for c in p[i+1]),1.,max(1,int(round(th*(1-.7*i/len(p))))),cv2.LINE_AA,4)
        for i in range(n):
            x,y=seeds[i%len(seeds)] if seeds else(r.uniform(*box[0]),r.uniform(*box[1]));run(x,y,r.uniform(0,6.28),r.uniform(8,18),w*r.uniform(.6,1.1))
        s.mix(M,col,k);s.h-=cv2.GaussianBlur(M,(0,0),1.0)*dep;s.h+=np.clip(cv2.GaussianBlur(M,(0,0),3.2)-M,0,1)*1.1;return M
    def scalp(s,col,hl=1084,k=1.):
        d=(hl-s.X)-((s.d/88)**2.6)*20*(s.X>1040)+s.lo*2.5;hm=np.maximum(np.clip(d/16,0,1),np.maximum(np.clip((s.d-148)/22,0,1)*np.clip((1172+(s.d-150)*.55-s.X)/18,0,1),np.clip((s.d-222)/14,0,1)*np.clip((1235-s.X)/20,0,1)));s.mix(np.where(((s.X-1187)/38)**2+((s.d-199)/25)**2<1.15,0,hm),col,k)
    def brows(s,col,k=.8,tilt=0,n=90,wd=3.2,x=1149,ln=(4,9),b=(20,62)):
        M=np.zeros((s.n,s.n),np.float32);r=s.r
        for sg in(-1,1):
            for i in range(n):
                t=r.random();d=b[0]+(b[1]-b[0])*t;c=x-3.4*np.sin(t*2.4)+tilt*(t-.35);x0=c+r.uniform(-1,1)*wd*(1-.55*t);L=r.uniform(*ln);an=.75-1.0*t;cv2.line(M,tuple(int(c_*16) for c_ in s.px(x0,sg*d)),tuple(int(c_*16) for c_ in s.px(x0-np.sin(an)*L*.5,sg*(d+np.cos(an)*L))),float(r.uniform(.5,1)),2,cv2.LINE_AA,4)
        s.mix(cv2.GaussianBlur(M,(0,0),.7),col,k)
    def normal(s,k=1.):
        h=cv2.GaussianBlur(s.h,(0,0),.8);gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*s.n/1024*6*k;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*s.n/1024*6*k;n=np.dstack([-gx,-gy,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return n*.5+.5
    def done(s): s.im[:26,:26]=1.;s.h[:30,:30]=0;return np.clip(s.im,0,1)
def eyepic(kind,n=256,seed=1):
    """two eyes side by side: a dead one looks at nobody, or straight at you"""
    out=[]
    for j in range(2):
        r=np.random.default_rng(seed+j);y,x=np.mgrid[0:n,0:n]/(n/2)-1;R=np.hypot(x,y);a=np.arctan2(y,x);nz=cv2.resize(r.normal(size=(20,20)),(n,n),interpolation=cv2.INTER_CUBIC)
        K=kind[j] if isinstance(kind,(list,tuple)) else kind
        if K=='black': im=np.ones((n,n,3))*np.array([.012,.010,.012])*(1+.6*np.clip(nz,0,1))[...,None]
        else:
            w={'white':(.70,.70,.64),'pin':(.80,.78,.72),'milk':(.55,.60,.58),'red':(.74,.64,.60),'yellow':(.62,.52,.28)}[K];im=np.ones((n,n,3))*np.array(w)*(1+.06*nz)[...,None];im*=(1-.62*np.clip(R-.42,0,1)**1.1*1.4)[...,None]
            V_=np.zeros((n,n),np.float32)
            for _ in range(26):
                t=r.uniform(0,6.28);q=.98;p=[]
                while q>(.36 if K!='milk' else .7): p.append(((np.cos(t)*q+1)*n/2,(np.sin(t)*q+1)*n/2));q-=.045;t+=r.normal()*.07
                cv2.polylines(V_,[np.int32(np.array(p)*16)],False,float(r.uniform(.4,1)),1,cv2.LINE_AA,4)
            V_=cv2.GaussianBlur(V_,(0,0),.8);im=im*(1-V_[...,None]*.55)+np.array([.34,.10,.10])*V_[...,None]*.55
            if K=='milk': m=np.clip((.50-R)*8,0,1)[...,None];im=im*(1-m*.6)+np.array([.36,.44,.44])*m*.6
            elif K!='white':
                ri={'pin':.13,'red':.30,'yellow':.34}[K];m=np.clip((ri-R)*26,0,1)[...,None];ir={'pin':(.01,.01,.01),'red':(.05,.02,.02),'yellow':(.16,.09,.02)}[K];im=im*(1-m)+np.array(ir)*(1+.7*np.sin(a*31+nz))[...,None]*m;m=np.clip((ri*(.5 if K!='pin' else 1)-R)*30,0,1)[...,None];im=im*(1-m)
        out.append(im)
    return np.clip(np.concatenate(out,1),0,1)
CELLS=((0,0,.5,1),(.5,0,.5,1))
# ---- finer nets
def cc(p,q,attrs,it=1):
    """Catmull-Clark; attrs are carried along with the same weights"""
    p=np.asarray(p,float);q=np.asarray(q,int)
    for _ in range(it):
        n=len(p);m=len(q);A=[p]+list(attrs);fp=[a[q].mean(1) for a in A];e=np.sort(np.concatenate([q[:,[i,(i+1)%4]] for i in range(4)]),1);u,iv,ct=np.unique(e,axis=0,return_inverse=True,return_counts=True);iv=iv.ravel();ne=len(u);fi=np.tile(np.arange(m),4);out=[]
        bd=ct==1;vb=np.zeros(n,bool);vb[u[bd].ravel()]=True;val=np.bincount(q.ravel(),minlength=n).clip(1)[:,None]
        for a,f in zip(A,fp):
            s=np.zeros((ne,a.shape[1]));np.add.at(s,iv,f[fi]);mid=(a[u[:,0]]+a[u[:,1]])/2;ep=np.where(bd[:,None],mid,(a[u[:,0]]+a[u[:,1]]+s)/4)
            F_=np.zeros_like(a);np.add.at(F_,q.ravel(),np.repeat(f,4,0));F_/=val;R_=np.zeros_like(a);rc=np.zeros(n)
            for k in(0,1): np.add.at(R_,u[:,k],mid);np.add.at(rc,u[:,k],1)
            R_/=rc.clip(1)[:,None];vp=(F_+2*R_+(val-3)*a)/val
            B_=np.zeros_like(a);bc=np.zeros(n)
            for k in(0,1): np.add.at(B_,u[bd][:,k],mid[bd]);np.add.at(bc,u[bd][:,k],1)
            vp=np.where(vb[:,None],(B_/bc.clip(1)[:,None]+a)/2,vp);out.append(np.concatenate([vp,ep,f]))
        E_=iv.reshape(4,m).T+n;C_=np.arange(m)+n+ne;q=np.concatenate([np.stack([q[:,i],E_[:,i],C_,E_[:,i-1]],1) for i in range(4)]);p=out[0];attrs=out[1:]
    return p,q,attrs
ridge=lambda x:1-2*np.abs(x)
def wear(v,v2,sel,off,sub=1,sm=3,groups=('helper-tights',),shape=None):
    """a piece of clothing cut from the body: points, squares, weights, second shape"""
    fs=[[i for i,_ in f] for g in groups for f in F[g] if len(f)==4];fs=[f for f in fs if all(sel[i] for i in f)];ids=np.unique(fs);mp={i:k for k,i in enumerate(ids)};q=np.array([[mp[i] for i in f] for f in fs]);p=v[ids];w=W[ids];n=normals(p,quads(q));o=off(p) if callable(off) else np.full(len(p),off);p=p+n*o[:,None];p=smooth(p,q,sm,border(q))
    if shape: p=shape(p,w)
    p,q,(w,)=cc(p,q,[w],sub);return p,q,w
def folds(p,q,amp=.10,seed=0,vert=(1.,.26,1.),f=(2.6,6.2),keep=None):
    """cloth hangs in ridges that run downwards, finer creases between them"""
    n=normals(p,quads(q));s=p*np.array(vert);a=.62*ridge(noise3(s,f[0],seed)*1.5)+.38*ridge(noise3(s,f[1],seed+1)*1.5)-.35;a=amp*a;return p+n*(a if keep is None else a*keep)[:,None]
def rings(p,w,H,s,amp=.07,seed=0,parts=('arm','fore'),f=7.):
    """creases round a sleeve, thickest at the elbow"""
    a,b,c=H[B['arm'+s]],H[B['fore'+s]],H[B['hand'+s]];m=w[:,[B[k+s] for k in parts]].sum(1);d1=(b-a)/np.linalg.norm(b-a);t=(p-a)@d1;L=np.linalg.norm(b-a);el=np.exp(-((t-L)/1.0)**2)+.45*np.exp(-((t-L*1.8)/1.3)**2)+.22;r=p-a-np.outer(t,d1);l=np.linalg.norm(r,axis=1).clip(.05);n=r/l[:,None];x=t*f+2.6*noise3(p*[1,.5,1],1.3,seed)+1.4*np.arctan2(n[:,0],n[:,2]);return p+n*(amp*m*el*(ridge(np.sin(x)*.5)-.1))[:,None]
def robe(sf,ya,yb,grow,n1=26,n2=112,out=.06,fold=.32,nf=9,seed=0,rag=0.,gap=0.,legw=.7,e=1.25,sway=None,rows=None,wb='hips',hem=None):
    """cloth that hangs from a line round the body; deep uneven folds that open towards the hem"""
    r=np.random.default_rng(seed);an=np.linspace(gap,2*np.pi-gap,n2);R=np.array([sf(ya,a) for a in an])
    for _ in range(4): R=(np.roll(R,1)+R+np.roll(R,-1))/3 if not gap else np.convolve(np.pad(R,1,'edge'),[1/3]*3,'valid')
    ph=r.uniform(0,6.28,6);k=[nf,nf*1.7,nf*.55,nf*2.6];k=[int(round(x)) for x in k];P=[];Wt=[];S_=[]
    for i in range(n1):
        s=i/(n1-1)
        for j,a in enumerate(an):
            q=a+.10*np.sin(a*3+ph[4])+.05*s*np.sin(a*5+ph[5]);f=.50*ridge(.5*np.sin(q*k[0]/2*2+ph[0]))+.22*np.sin(q*k[1]+ph[1])+.25*np.sin(q*k[2]+ph[2])+.10*np.sin(q*k[3]+ph[3]+s*2);rad=R[j]+out+grow*s**e+fold*f*min(1,s*1.35)**.85;y=ya+(yb-ya)*s
            if rag: y+=rag*(.5+.5*np.sin(j*2.37+ph[1])*np.sin(j*.71+ph[2]))*max(0,(s-.72)/.28)**1.5*(1 if j%3 else 1.6)
            if hem is not None: y+=hem(a)*s**3
            P.append([sf.cx+rad*np.sin(a),y,sf.cz+rad*np.cos(a)]);b=s*legw;t=np.clip(.5+np.sin(a)*1.2,0,1);Wt.append(bone(wb)*(1-b)+b*(t*bone('thighL')+(1-t)*bone('thighR')));S_.append(s)
    P=np.array(P);q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)])
    if not gap: P[np.arange(n1)*n2+n2-1]=P[np.arange(n1)*n2]
    return P,q,np.array(Wt),np.array(S_)
class Cloth:
    """picture of the clothes: the left half is the front, the right half the back. box = x0,x1 (half widths) and y0,y1 of the figure"""
    def __init__(s,box,seed=1,n=1024,col=(1,1,1)): s.box=box;s.n=n;s.r=np.random.default_rng(seed);s.im=np.ones((n,n,3),np.float32)*np.array(col,np.float32);g=lambda k:cv2.resize(s.r.normal(size=(k,k)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC);s.n1=g(14);s.n2=g(48);s.n3=g(300);s.im*=(1+.07*s.n1+.06*s.n2+.05*s.n3)[...,None];y,x=np.mgrid[0:n,0:n];s.im*=(1+.03*np.sin(x*1.57)*np.sin(y*1.57))[...,None];s.y=1-(y+.5)/n;s.u=((x+.5)/n*2)%1
    def uv(s,p,back): x0,x1,y0,y1=s.box;u=np.clip((p[:,0]-x0)/(x1-x0),.004,.996);u=np.where(back,1-u,u);t=np.clip((y1-p[:,1])/(y1-y0),.03,.997);return np.stack([u*.5+.5*back,t],1)
    def at(s,x,y,back=0): x0,x1,y0,y1=s.box;u=(x-x0)/(x1-x0);u=1-u if back else u;return(int((u*.5+.5*back)*s.n),int((y1-y)/(y1-y0)*s.n))
    def mix(s,m,c,k=1.): m=np.clip(m*k,0,1)[...,None];s.im=s.im*(1-m)+np.array(c,np.float32)*m
    def mul(s,m,c): s.im*=1-np.clip(m,0,1)[...,None]*(1-np.array(c,np.float32))
    def damp(s,upto=.35,c=(.34,.32,.28),k=.95): e=upto*(1+.30*s.n1+.10*s.n2);s.mul(np.clip((e-s.y)/(upto*.55),0,1)*k,c);s.mul(np.exp(-((s.y-e)/.012)**2)*.35,(.5,.44,.36))
    def spots(s,n=40,c=(.30,.27,.20),k=.6,r=(6,46),soft=.35,box=(0,1,0,1)):
        M=np.zeros((s.n,s.n),np.float32)
        for _ in range(n): x,y=s.r.uniform(box[0],box[1])*s.n,s.r.uniform(box[2],box[3])*s.n;a=s.r.uniform(*r);cv2.ellipse(M,(int(x),int(y)),(int(a),int(a*s.r.uniform(.5,1.3))),float(s.r.uniform(0,180)),0,360,float(s.r.uniform(.4,1)),-1,cv2.LINE_AA)
        M=cv2.GaussianBlur(M,(0,0),r[1]*soft*.25)*(1+.6*s.n2);s.mix(np.clip(M-.12,0,1),c,k)
    def drips(s,n=60,c=(.42,.44,.42),k=.5,y=(.0,.6),L=(60,420),w=(1,5)):
        M=np.zeros((s.n,s.n),np.float32)
        for _ in range(n):
            x=s.r.uniform(0,s.n);y0=s.r.uniform(*y)*s.n;l=s.r.uniform(*L);t=s.r.uniform(*w)
            for i in range(24): a=i/24;cv2.line(M,(int(x+2*np.sin(a*5)),int(y0+l*a)),(int(x+2*np.sin(a*5+.2)),int(y0+l*(a+1/24))),float(1-a*.75),max(1,int(t*(1-.5*a))),cv2.LINE_AA)
        s.mix(cv2.GaussianBlur(M,(0,0),1.0),c,k)
    def line(s,a,b,c,w=2,back=0,k=1.): M=np.zeros((s.n,s.n),np.float32);cv2.line(M,s.at(*a,back),s.at(*b,back),1.,w,cv2.LINE_AA);s.mix(M,c,k)
    def dot(s,a,r,c,back=0): cv2.circle(s.im,s.at(*a,back),r,tuple(float(x) for x in c),-1,cv2.LINE_AA)
    def done(s): s.im[:26,:26]=1.;return np.clip(s.im,0,1)
def dress(P_,p,q,w,pic,col=(1,1,1),p2=None,both=True,k=.42):
    """puts a piece on the figure. Front and back take their own half of the picture"""
    p=np.asarray(p,float);n=normals(p,quads(q));fb=(n[q].mean(1)[:,2]<0).astype(int);mp={};P=[];Q=[]
    for f,b in zip(q,fb):
        r=[]
        for i in f:
            key=(int(i),int(b))
            if key not in mp: mp[key]=len(mp);P.append(key)
            r.append(mp[key])
        Q.append(r)
    P=np.array(P);uv=pic.uv(p[P[:,0]],P[:,1]) if pic else np.tile((.01,.01),(len(P),1));c=col(p[P[:,0]]) if callable(col) else np.tile(np.array(col,float),(len(P),1));t=quads(np.array(Q))
    (P_.both if both else P_.add)(p[P[:,0]],uv,w[P[:,0]],c,t,None if p2 is None else p2[P[:,0]],**({'k':k} if both else {}),nr=n[P[:,0]])
# ---- hair
def hairpic(path='../img/hr_wet.webp',n=1024,seed=4):
    A=np.zeros((n,n),np.float32);L=np.full((n,n),.30,np.float32);r=np.random.default_rng(seed)
    for c in range(4):
        x0=c*n//4
        cl=[r.uniform(.12,.88) for _ in range(7)]   # wet hair hangs together in thin strings
        for k in range(118):
            a=r.uniform(.04,.96);m=min(cl,key=lambda q:abs(q-a)+r.uniform(0,.12));b=m+(a-m)*r.uniform(.12,.62);e=r.uniform(.58,1.0) if k>26 else 1.;amp=r.uniform(-6,6);ph=r.uniform(0,6);w=r.choice([1,1,1,2,2,3]);br=r.uniform(.16,1.)**1.3;p=[]
            for i in range(41): t=i/40*e;x=x0+(a+(b-a)*t**1.6)*n/4+amp*np.sin(t*5+ph);p.append((x,t*n))
            p=np.int32(np.array(p)*16);cv2.polylines(A,[p],False,1.,int(w)+1,cv2.LINE_AA,4);cv2.polylines(L,[p],False,float(br),int(w),cv2.LINE_AA,4)
    y=np.mgrid[0:n,0:n][0]/n;A=np.clip(A,0,1)*np.clip(y*14,0,1);L=L*(.55+.45*np.exp(-((y-.16)/.10)**2)+.25*np.exp(-((y-.62)/.16)**2));im=np.dstack([np.clip(L,0,1)*255]*3+[A*255]).astype(np.uint8);cv2.imwrite(path,im,[cv2.IMWRITE_WEBP_QUALITY,80])
class Skull(Head):
    def scalp(s,hl=1085):
        px,dy=s.px[:,0],np.abs(s.px[:,1]-723);m=(px<hl-2-((dy/88)**2.6)*20*(px>1040))|((dy>150)&(px<1160+(dy-150)*.5)&(((px-1187)/38)**2+((dy-199)/25)**2>1.3))|((dy>224)&(px<1230));return m&(px>897)&(s.px[:,1]>250)&(s.px[:,1]<1195)
def longhair(P_,v,H,solid,n=190,length=(4.5,6.5),seed=3,part=0.,cover=.35,width=(.14,.30),col=(.040,.038,.044),clear=.07,mess=.05,hl=1085,g=(0,-1.,0),stiff=.46,seg=16,back=.0,seecov=None,free=False,hb=None,tips=.30,curl=0.,fringe=None,pick_=None,gap=None):
    """every lock starts at the scalp, falls, and is pushed out by whatever lies under it. solid = (points, normals) of the figure.
    cover = share of the front locks that fall over the face; part = where the parting is; g = which way is down"""
    r=np.random.default_rng(seed);h=Skull(v);m=h.scalp(hl);R=h.hp[m];sc=h.sc;pick=[int(r.integers(len(R)))];dm=np.linalg.norm(R-R[pick[0]],axis=1)
    while len(pick)<min(n,len(R)): k=int(np.argmax(dm*r.uniform(.72,1.28,len(dm))));pick.append(k);dm=np.minimum(dm,np.linalg.norm(R-R[k],axis=1))
    sp,sn=solid;tree=cKDTree(sp);g=np.array(g,float);g/=np.linalg.norm(g);ny=H[B['neck']][1];c=h.c;allp=[]
    if pick_ is not None: pick=[k for k in pick if pick_(R[k],c,sc)]
    for k in pick:
        p=R[k]+r.normal(size=3)*.04;_,_,nn=h.rad(p);front=np.clip((p[2]-c[2]-.05*sc)/(.7*sc),0,1);sx=np.sign(p[0]-part*sc+r.normal()*.05) or 1;over=front>.25 and r.random()<cover
        if over and gap and gap[0]*sc<p[0]<gap[1]*sc: continue   # one eye looks out
        away=np.array([sx*(.55+.5*r.random()),-.25,-.55*(1-.2*front)]) if not over else np.array([p[0]*.25+r.normal()*.12,-.75,.42]);d=away-nn*(away@nn)*.96;d/=np.linalg.norm(d);L=r.uniform(*(fringe if fringe and over else length));q=[];N_=[];ss=np.array([min(.24,L/seg)]*6+[(L-6*min(.24,L/seg))/(seg-6)]*(seg-5))
        ph=r.uniform(0,6)
        for i in range(seg+1):
            q.append(p.copy());out=p-np.array([c[0],p[1],c[2]-.25*sc]);out/=max(np.linalg.norm(out),1e-6);_,_,hn=h.rad(p);t=np.clip((c[1]-.6*sc-p[1])/(.9*sc),0,1);nn=hn*(1-t)+out*t;N_.append(nn/np.linalg.norm(nn));st=ss[i];d=d*stiff+g*(1-stiff)*(.30+min(1.,i/4)*.95)+r.normal(size=3)*mess*(.4+i/seg);d+=curl*np.array([np.sin(i*1.1+ph),0,np.cos(i*1.1+ph)]);d/=np.linalg.norm(d);p=p+d*st
            if not free or i<5:
                for _ in range(2):
                    dd,ii=tree.query(p,k=3);w=1/(dd+.02);w/=w.sum();sd=((p-sp[ii])*sn[ii]).sum(1)@w;e=clear*(1+.8*r.random()*(k%3))
                    if dd[0]<1.1 and sd<e: a=(sn[ii]*w[:,None]).sum(0);a/=max(np.linalg.norm(a),1e-6);p=p+a*(e-sd);d=d-a*min(0,d@a)*.9
        q=np.array(q);q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4;wd=r.uniform(*width);u0=int(r.integers(0,4))/4;P=[];U=[];Nn=[];Wt=[]
        for i in range(seg+1):
            t=i/seg;dr=q[min(i+1,seg)]-q[max(i-1,0)];s=np.cross(dr,N_[i]);s/=max(np.linalg.norm(s),1e-6);w=wd*(.62 if over else 1)*(.55+.45*min(1,t*5))*(1-(1-tips)*max(0,(t-.45)/.55)**1.3);kh=np.clip((q[i][1]-(ny-.35))/1.6,0,1) if hb is None else hb
            for x in(-.5,0,.5): P.append(q[i]+s*w*x+N_[i]*(w*.10 if x==0 else 0));U.append([u0+.25*(x*.94+.5),t]);Nn.append(N_[i]+s*x*1.1);Wt.append(kh*bone('head')+(1-kh)*bone('chest'))
        Q=np.array([[i*3+k_,i*3+k_+1,i*3+k_+4,i*3+k_+3] for i in range(seg) for k_ in range(2)]);Nn=np.array(Nn);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True);P_.add(P,U,np.array(Wt),np.array(col)*r.uniform(.6,1.5),quads(Q),None,Nn);allp.append(q)
    return allp
def solid_of(*parts): return np.concatenate([x for P_ in parts for x,o in zip(P_.p,P_.out) if o]),np.concatenate([x for P_ in parts for x,o in zip(P_.nr,P_.out) if o])
# ---- soft shadows, and the file
def shade(parts,rays=120,dist=3.2,up=.35,gam=1.15,lo=.10,tmp='/tmp/g4ao'):
    os.makedirs(tmp,exist_ok=True);T_=[];Q_=[]
    for P_ in parts:
        p,_,_,_,_,t,n=P_.cat()
        if P_.occ: T_.append(p[t].reshape(-1,9))
        Q_.append(np.concatenate([p,n],1))
    np.concatenate(T_).astype('<f4').tofile(tmp+'/t.bin');np.concatenate(Q_).astype('<f4').tofile(tmp+'/p.bin');subprocess.run([HERE+'/ao',tmp+'/t.bin',tmp+'/p.bin',tmp+'/o.bin',str(rays),str(dist),str(up)],check=True);o=np.fromfile(tmp+'/o.bin','<f4');i=0
    for P_ in parts: P_.ao=np.clip(o[i:i+P_.n],0,1);P_.ao=lo+(1-lo)*np.clip(P_.ao*1.12,0,1)**gam;i+=P_.n
def save(name,parts,H,height,mats,top,extra=None,y0=None):
    """js/ch/<name>.js with the nets; the pictures lie beside the others. mats: tag -> settings the game reads (map, nm, r, two, cut)"""
    parts=[P_ for P_ in parts if P_.n];y0=min(x[:,1].min() for P_ in parts for x in P_.p) if y0 is None else y0;k=height/(top-y0);out={'name':name,'bones':np.round((H-[0,y0,0])*k,4).tolist(),'meshes':[],'h':height,'mats':mats};blob=b'';pad=lambda b:b+b'\0'*(-len(b)%4)
    for P_ in parts:
        p,p2,uv,w,c,t,n=P_.cat();p=(p-[0,y0,0])*k;d=(p2-[0,y0,0])*k-p;c=c*(P_.ao[:,None] if not np.isscalar(P_.ao) else P_.ao);o=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,o,1);ww/=ww.sum(1,keepdims=True);wi=np.round(ww*255).astype(int);wi[:,0]+=255-wi.sum(1);a=np.abs(p).max();rec=dict(tag=P_.tag,nv=len(p),ni=int(t.size),sc=float(a),off=len(blob));assert len(p)<65536,(P_.tag,len(p))
        b=pad((p/a*32767).astype('<i2').tobytes())+pad((np.clip(n,-1,1)*127).astype('i1').tobytes())+(np.clip(uv,0,1)*65535).astype('<u2').tobytes()+o.astype('u1').tobytes()+wi.astype('u1').tobytes()+pad((np.clip(c,0,1)**(1/2.2)*255).astype('u1').tobytes())+pad(t.astype('<u2').tobytes())
        if np.abs(d).max()>1e-4: m=np.abs(d).max();rec['mo']=len(blob)+len(b);rec['ms']=float(m);b+=pad((d/m*32767).astype('<i2').tobytes())
        for q,nq,cq in getattr(P_,'alts',[]):
            d=(q-[0,y0,0])*k-p;m=np.abs(d).max();rec.setdefault('alt',[]).append([len(blob)+len(b),float(m)]);b+=pad((d/m*32767).astype('<i2').tobytes())+pad((np.clip(nq,-1,1)*127).astype('i1').tobytes())+pad((np.clip(cq,0,1)**(1/2.2)*255).astype('u1').tobytes())
        blob+=b;out['meshes'].append(rec)
    if extra:
        if 'pts' in extra: extra=dict(extra);extra['pts']={a:[round(float(x),4) for x in (np.array(q)-[0,y0,0])*k] for a,q in extra['pts'].items()}
        out.update(extra)
    open(f'../js/ch/{name}.js','w').write('export const meta='+json.dumps(out)+';\nexport const data="'+base64.b64encode(blob).decode()+'";\n');print(name,[(x['tag'],x['nv'],x['ni']//3) for x in out['meshes']],len(blob)//1024,'KB')
def wrinkles(path='../img/cl_n.webp',n=512,seed=2):
    """fine creases of cloth for the light, the picture repeats in both directions"""
    r=np.random.default_rng(seed);fy,fx=np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n,indexing='ij')
    def oc(f,an=1.): q=np.hypot(fx,fy*an);w=np.exp(-((q-f)/(f*.45))**2);x=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*w).real;return x/x.std()
    h=1.5*(1-np.abs(oc(4.5,.8)).clip(0,2))+1.0*(1-np.abs(oc(9,.75)).clip(0,2))+.5*(1-np.abs(oc(19)).clip(0,2))+.10*oc(70);y,x=np.mgrid[0:n,0:n];h+=.10*np.sin(x*2*np.pi/4)*np.sin(y*2*np.pi/4);c=np.hypot(((x+n/2)%n-n/2),((y+n/2)%n-n/2));h*=np.clip((c-44)/40,0,1);gx=(np.roll(h,-1,1)-np.roll(h,1,1))*1.9;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*1.9;m=np.dstack([-gx,-gy,np.ones((n,n))]);m/=np.linalg.norm(m,axis=2,keepdims=True);pic(os.path.basename(path),m*.5+.5,72)
def pic(name,im,q=84): cv2.imwrite(f'../img/{name}',(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q])
