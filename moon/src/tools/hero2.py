"""heroes + night guard (replaces hero() in make_chars.py)"""
from chars import *
from scipy.spatial import ConvexHull
B={k:i for i,k in enumerate(BONES)}
fs=lambda ks:W[:,[B[k] for k in ks]].sum(1)
arm=fs(['armL','foreL','armR','foreR']);fore=fs(['foreL','foreR']);hand=fs(['handL','handR']);foot=fs(['footL','footR']);shin=fs(['shinL','shinR']);head=fs(['head','jaw']);neck=fs(['neck']);leg=fs(['thighL','thighR','shinL','shinR','footL','footR'])
AR=[B[k] for k in('armL','foreL','handL','armR','foreR','handR')]
WU=lambda n:np.tile(WHITE,(n,1))
def sneaker(m,v,H,s,col,sole,acc):
    i=np.arange(15328,18002);i=i[W[i,B['foot'+s]]>.5];f=v[i];y0=v[:13380,1].min()-.10;bn=bone('foot'+s)
    h=f[ConvexHull(f[:,[0,2]]).vertices][:,[0,2]];c=h.mean(0);a=np.arctan2(h[:,1]-c[1],h[:,0]-c[0]);o=np.argsort(a);h=h[o]
    seg=np.concatenate([h,h[:1]]);l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(seg,axis=0),axis=1))]);t=np.linspace(0,l[-1],37)[:-1];q=np.stack([np.interp(t,l,seg[:,k]) for k in(0,1)],1)
    for _ in range(5): q=(np.roll(q,1,0)+2*q+np.roll(q,-1,0))/4
    d=(q-c);d/=np.linalg.norm(d,axis=1,keepdims=True);P=[]
    for y,o_ in((y0,.05),(y0+.05,.10),(y0+.24,.09),(y0+.30,.02)): P+=[[x,y,z] for x,z in q+d*o_]
    n=36;Q=np.array([[k*n+j,(k+1)*n+j,(k+1)*n+(j+1)%n,k*n+(j+1)%n] for k in range(3) for j in range(n)]);t=quads(Q);P=np.array(P)
    nr=normals(P,t);cc=np.array([P[:,0].mean(),0,P[:,2].mean()]);
    if ((P-cc)*nr)[:,[0,2]].sum()<0: t=t[:,::-1]
    col_=np.tile(np.array(sole),(len(P),1));col_[2*n:]*=.9;m.add(P,WU(len(P)),bn,col_,t)
    bt=[[len(P)-1,0,0]];m.add(np.vstack([P[:n],[c[0],y0,c[1]]]),WU(n+1),bn,np.array(sole)*.4,[[j,(j+1)%n,n] for j in range(n)])
    p,qd,w=garment(v,W[:,B['foot'+s]]>.30,.075,sm=8,sub=1);p[:,1]=np.maximum(p[:,1],y0+.22);p[:,1]=np.minimum(p[:,1],y0+1.05)
    zt,zh=p[:,2].max(),p[:,2].min();k=np.tile(np.array(col,float),(len(p),1));k[p[:,2]>zt-.62]=np.array(sole)*.95;k[(p[:,2]<zh+.45)&(p[:,1]>y0+.45)]=acc
    m.add(p,WU(len(p)),w,k,quads(qd))
    cx=np.median(p[:,0])
    for z in(zt-.72,zt-.90,zt-1.08):
        j=(np.abs(p[:,2]-z)<.10)&(p[:,1]<y0+.80);
        if not j.any(): continue
        yy=p[j][:,1].max();xc=p[j][:,0].mean();tube(m,[[xc-.24,yy-.10,z],[xc-.1,yy+.02,z],[xc+.1,yy+.02,z],[xc+.24,yy-.10,z]],.028,bn,(.95,.95,.93),5)
def top(m,v,H,tex,yhi,hem,off=.13,wr=.055,cuff=.42,cuffc=(.5,.5,.5),seed=5,extra=None,short=False,neckmax=.75):
    sel=(hand<.97)&(head<.05)&(neck<neckmax)&((v[:,1]>hem-.45)|(arm+fore>.5))
    p,q,w=garment(v,sel,off,wr,4,seed);ta=w[:,AR].sum(1);t=ta<.4
    p[t,1]=np.maximum(p[t,1],hem);p=clamp_arm(p,w,H,cuff,short)
    xx=.45*np.ptp(v[:13380,0]);ylo=hem-1.0;from make_chars import guv
    uvf=lambda p:guv(p,-xx,xx,ylo,yhi);m.add(p,uvf(p),w,np.ones((len(p),3)) if extra is None else extra(p,w),quads(q));return p,q,w,uvf,Surf(p[t],0,H[B['spine']][2]),xx,ylo
def cuffs(m,H,col,r=(.33,.36,.345,.31),back=.46):
    for s in 'LR':
        a,b=H[B['fore'+s]],H[B['hand'+s]];d=(b-a)/np.linalg.norm(b-a);tube(m,[b-d*back,b-d*(back-.05),b-d*.10,b-d*.03],r,bone('fore'+s),col,14)
def hero(name,gender,hoodie,pants,shoe,hstyle,hcol,skin,lip,iris,extra,height,stripe,shirt):
    from make_chars import fabric,finish,bangs
    v=morph(gender,{'child':.82,'young':.18},extra=extra);v=grow_head(v,.085);v,H=repose(v,.42)
    m=Mesh();m.skin=skin;hm=Mesh();yw=H[0][1];tg=v[15328:18002];cr=tg[np.abs(tg[:,0])<.12][:,1].min();ny=H[B['neck']][1]+.06;nz=H[B['neck']][2];m.shirt=(ny-.02,shirt)
    body_part(m,v,(head+neck+W[:,B['chest']]>.6)&(v[:,1]>H[B['neck']][1]-.95),(1,1,1),True);body_part(m,v,hand+fore>.75,np.array(skin)*.96);eyes(m,v)
    hem=max(yw-.55,cr+.16);yhi=H[B['neck']][1]+.6
    xx=.45*np.ptp(v[:13380,0]);G=fabric(hoodie,2);yy=np.linspace(yhi,hem-1.0,512)[:,None,None];sy=H[B['chest']][1]+.90
    for y0_,h_,c_ in((sy,.135,stripe),(sy-.25,.036,stripe)): G=np.where(np.abs(yy-y0_)<h_,np.array(c_)*(G/np.array(hoodie)),G)
    G=G.copy();G[(yy[:,0,0]<hem-.40)]*=.74
    cv2.line(G,(256,0),(256,512),(.09,.09,.10),4,cv2.LINE_AA);cv2.line(G,(251,0),(251,512),(.62,.62,.62),1,cv2.LINE_AA)
    for sx in(-1,1): cv2.line(G,(256+sx*70,360),(256+sx*46,418),tuple(np.array(hoodie)*.45),3,cv2.LINE_AA)
    def off(p): return .115+.06*np.exp(-((p[:,1]-yw)/.7)**2)
    p,q,w,uvf,sf,_,_=top(m,v,H,G,yhi,hem,off,.05,.52)
    cone(m,sf,hem+.06,hem-.52,-.05,(1,1,1),.35,7,uvf=uvf,out=.012,wr=0);cuffs(m,H,np.array(hoodie)*.70,back=.60)
    a=np.linspace(0,2*np.pi,29);tube(m,[[.60*np.sin(i),ny+.13-.12*np.cos(i),nz+.11+.55*np.cos(i)] for i in a],.115,bone('chest')*.8+bone('neck')*.2,np.array(hoodie)*.88,10)
    P=[];n1,n2=10,19
    for i in range(n1):
        for j in range(n2):
            s=i/(n1-1);b=(j/(n2-1)-.5)*np.pi*1.25;rr=.56+.38*np.sin(s*np.pi)**.8+.1*s;P.append([rr*np.sin(b)*(1.1-.25*s),ny+.30-1.12*s**1.2-.1*np.cos(b*2)*s,nz+.05-(rr*np.cos(b)*(.75+.5*np.sin(s*np.pi)))])
    q=np.array([[i*n2+j,i*n2+j+1,(i+1)*n2+j+1,(i+1)*n2+j] for i in range(n1-1) for j in range(n2-1)]);add2(m,P,WU(len(P)),bone('chest'),np.array(hoodie)*.86,quads(q)[:,::-1])
    for s in(-1,1):
        tube(m,[sf.at(y,s*th,.03) for y,th in((ny-.25,.32),(ny-.6,.28),(ny-1.0,.24))],.022,bone('chest'),(.88,.88,.86),5);e_=sf.at(ny-1.02,s*.24,.03);box(m,e_,[.055,.12,.055],bone('chest'),(.75,.75,.74))
    y0=v[:13380,1].min();ank=y0+.62
    p,q,w=garment(v,(leg+W[:,0]>.5)&(v[:,1]<yw+.25)&(v[:,1]>ank-.45)&(arm<.05),lambda p:.075+.085*np.clip((yw-p[:,1])/6,0,1),.045,4,9);p[:,1]=np.maximum(p[:,1],ank)
    c=np.tile(np.array(pants),(len(p),1));c*=(1+.12*noise3(p,3,4))[:,None];c[p[:,1]<ank+.2]*=.8;m.add(p,WU(len(p)),w,c,quads(q))
    for s in 'LR': sneaker(m,v,H,s,shoe,(.88,.88,.86),stripe)
    cy=H[B['chest']][1];cb=bone('chest')*.65+bone('spine')*.35;bz=nz-.92;bc=np.array(stripe)
    box(m,[0,cy+.36,bz-.33],[1.85,2.35,.88],cb,bc*.62+.03,bev=.35);box(m,[0,cy-.2,bz-.84],[1.42,1.05,.36],cb,bc*.47+.03,bev=.35);box(m,[0,cy+1.02,bz-.64],[1.5,.10,.40],cb,(.08,.08,.09),bev=.4)
    tube(m,[[-.3,cy+1.5,bz-.25],[-.18,cy+1.78,bz-.25],[.18,cy+1.78,bz-.25],[.3,cy+1.5,bz-.25]],.05,cb,bc*.4+.03,6)
    tube(m,[[.62,cy+.95,bz-.80],[.66,cy+.62,bz-.88]],.018,cb,(.8,.8,.8),5);box(m,[.67,cy+.48,bz-.90],[.24,.24,.20],cb,(.93,.72,.12) if name=='girl' else (.75,.12,.10),bev=.9)
    for s in(-1,1):
        pts=[[s*.62,cy+1.5,bz+.1],[s*.64,ny+.10,nz-.35],[s*.66,ny+.13,nz+.02],[s*.67,ny-.03,nz+.42]]+[sf.at(y,s*th,.045) for y,th in((ny-.42,.72),(ny-.8,.63),(ny-1.2,.60),(cy+.35,.68),(cy+.02,.88),(cy-.22,1.18),(cy-.36,1.55),(cy-.44,2.0),(cy-.48,2.45))]
        tube(m,pts,.085,cb,bc*.45+.04,8)
    hair(hm,v,hstyle,hcol)
    if hstyle['k']=='pony':
        fringe(hm,v,hcol,rows=3,n=34,end=1134,side=1206,w=.12,see=.25,seed=4,span=118);fringe(hm,v,hcol,hl=1092,rows=1,n=26,end=1140,side=1240,w=.075,see=.2,seed=8,lift=.075,span=126)
    else: fringe(hm,v,hcol,rows=3,n=30,sweep=26,end=1124,side=1150,w=.14,seed=5,span=112,lift=.07);fringe(hm,v,hcol,hl=1070,rows=2,n=26,sweep=34,end=1112,side=1140,w=.16,seed=6,span=112,lift=.12)
    f,_,_=face_tex(skin,np.array(hcol)*.75,lip,hl=hstyle.get('hl',1085),blush=.16 if gender=='female' else .11,arch=6.5 if gender=='female' else 2.6,brow=1. if gender=='female' else 1.15);finish(name,v,H,m,hm,f,G,eye_tex(iris),height,{'h':height})
def guard():
    from make_chars import fabric,finish
    v=morph('male',{'young':.35,'old':.65},weight={'average':.6,'min':.4});v,H=repose(v,.75);m=Mesh();m.skin=(.035,.035,.04);yw=H[0][1];tg=v[15328:18002];cr=tg[np.abs(tg[:,0])<.12][:,1].min();ny=H[3][1]+.1;nz=H[3][2];m.shirt=(ny-.05,(.55,.60,.66))
    nav=(.075,.10,.165)
    vg=v.copy();body_part(m,vg,hand+fore>.75,(.80,.80,.77))
    hem=max(yw-.35,cr+.16);yhi=H[3][1]+.6;G=fabric(nav,3)
    cv2.line(G,(256,0),(256,512),tuple(np.array(nav)*.4),4,cv2.LINE_AA)
    for y in range(110,470,62): cv2.circle(G,(262,y),6,(.62,.50,.22),-1,cv2.LINE_AA)
    for sx in(-1,1):
        cv2.rectangle(G,(256+sx*62-30,178),(256+sx*62+30,236),tuple(np.array(nav)*.5),3,cv2.LINE_AA);cv2.rectangle(G,(256+sx*62-30,170),(256+sx*62+30,186),tuple(np.array(nav)*.75),-1)
    cv2.rectangle(G,(172,146),(222,160),(.82,.80,.74),-1);cv2.circle(G,(318,150),11,(.66,.54,.24),-1,cv2.LINE_AA)
    p,q,w,uvf,sf,_,_=top(m,v,H,G,yhi,hem,.12,.06,.5);cone(m,sf,hem+.05,hem-.75,.02,(1,1,1),.35,7,uvf=uvf,out=.012,wr=0);cuffs(m,H,np.array(nav)*1.25,r=(.42,.45,.43,.40),back=.6)
    for s in(-1,1): box(m,[s*1.45,ny-.13,nz-.05],[.85,.09,.42],bone('chest')*.5+bone('clavL' if s>0 else 'clavR')*.5,(.60,.49,.22),R=axr(np.array([0,0,1.]),-s*.33),bev=.4)
    a=np.linspace(0,2*np.pi,29);
    col=[[.70*np.sin(i),ny+.02-.12*np.cos(i),nz+.12+.62*np.cos(i)] for i in a];up=[[.60*np.sin(i),ny+.50-.20*np.cos(i),nz+.10+.54*np.cos(i)] for i in a];P=np.array(col+up);q=np.array([[j,j+1,29+j+1,29+j] for j in range(28)]);add2(m,P,WU(len(P)),bone('chest')*.7+bone('neck')*.3,np.array(nav)*1.25,quads(q))
    tube(m,up,.045,bone('chest')*.7+bone('neck')*.3,np.array(nav)*1.5,6);P=np.array([[.64*np.sin(i),ny+.05,nz+.11+.56*np.cos(i)] for i in a]+[[0,ny-.05,nz+.11]]);m.add(P,WU(len(P)),bone('chest'),(.006,.006,.008),[[j,j+1,29] for j in range(28)])
    for s in(-1,1): box(m,[s*.30,ny+.02,nz+.80],[.26,.16,.04],bone('chest'),(.60,.49,.22),bev=.4)
    tube(m,[sf.at(yw+.42,i,.07) for i in np.linspace(0,2*np.pi,30)],.115,bone('hips')*.6+bone('spine')*.4,(.045,.04,.04),8);b_=sf.at(yw+.42,0,.17);box(m,b_,[.42,.30,.10],bone('hips')*.6+bone('spine')*.4,(.62,.52,.26),bev=.4)
    k=sf.at(yw+.10,1.25,.20);tube(m,[[k[0]+.0,k[1]+.28*np.cos(i),k[2]+.28*np.sin(i)] for i in np.linspace(0,2*np.pi,19)],.025,bone('hips'),(.7,.62,.4),5)
    for j in range(7): z_=k[2]-.20+.07*j;box(m,[k[0]+.03*(j%2),k[1]-.52-.05*(j%3),z_],[.03,.46,.10],bone('hips'),((.62,.54,.32),(.55,.56,.58))[j%2],bev=.5)
    y0=v[:13380,1].min();ank=y0+.55;p,q,w=garment(v,(leg+W[:,0]>.5)&(v[:,1]<yw+.4)&(v[:,1]>ank-.4)&(arm<.05),lambda p:.10+.10*np.clip((yw-p[:,1])/6,0,1),.05,4,9);p[:,1]=np.maximum(p[:,1],ank)
    c=np.tile(np.array(nav)*.72,(len(p),1));c[(np.abs(p[:,2]-H[12][2])<.10)&(np.abs(p[:,0])>H[12][0])]=[.42,.35,.17];m.add(p,WU(len(p)),w,c,quads(q))
    for s in 'LR': sneaker(m,v,H,s,(.035,.033,.033),(.03,.03,.03),(.05,.05,.05))
    h=v[(head>.9)&(np.arange(len(v))<13380)];hy=h[:,1].max();c=np.array([0,hy-.50,h[:,2].mean()-.02]);rx,rz=np.ptp(h[:,0])/2*1.02,np.ptp(h[:,2])/2*1.02;P=[];C=[];prof=[(0,1.03),(.30,1.05),(.34,1.09),(.55,1.24),(.78,1.33),(.88,1.28),(.93,1.0),(.95,.5),(.95,.02)];n=33
    for y,r_ in prof:
        for a_ in np.linspace(0,2*np.pi,n): P.append(c+[rx*r_*np.sin(a_),y+(.10*np.cos(a_) if y>.5 else 0),rz*r_*np.cos(a_)]);C.append((.62,.50,.22) if y in(.30,.34) and abs(a_-np.pi)>2.6 else (.03,.035,.05) if y<=.30 else np.array(nav)*.95)
    q=np.array([[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(len(prof)-1) for j in range(n-1)]);m.add(P,WU(len(P)),bone('head'),np.array(C),quads(q))
    P=[]
    for i in range(6):
        for a_ in np.linspace(-1.15,1.15,17): r_=1.02+.42*(i/5)*np.cos(a_*1.2)**.6;P.append(c+[rx*r_*np.sin(a_),.06-.30*(i/5)**1.3*np.cos(a_),rz*r_*np.cos(a_)])
    q=np.array([[i*17+j,i*17+j+1,(i+1)*17+j+1,(i+1)*17+j] for i in range(5) for j in range(16)]);add2(m,P,WU(len(P)),bone('head'),(.022,.022,.028),quads(q)[:,::-1])
    box(m,c+[0,.52,rz*1.25],[.34,.40,.08],bone('head'),(.70,.58,.28),bev=.7)
    # dark lining under the floating cap
    m.add(np.vstack([[c+[rx*1.02*np.sin(i),.10,rz*1.02*np.cos(i)] for i in np.linspace(0,2*np.pi,33)],[c+[0,.28,0]]]),WU(34),bone('head'),(.008,.008,.010),[[j+1,j,33] for j in range(32)])
    f=np.ones((1890,1000,3))*.03;ys=min(x[:,1].min() for x in m.p);sc=1.78/(v[:13380,1].max()-ys);finish('guard',v,H,m,None,f,G,eye_tex((.9,.9,.9)),1.78,{'h':1.78})
