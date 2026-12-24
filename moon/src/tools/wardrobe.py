"""clothes, shoes and bags for the shared body. Colours are masks: red = colour A, green = colour B, blue = neutral grey (linear)"""
from avatar import *
from scipy.spatial import ConvexHull
AR=[B[k] for k in('armL','foreL','handL','armR','foreR','handR')]
W1=(.5,.004);WU=lambda n:np.tile(W1,(n,1))     # white texel row at the top of every garment picture
A_=lambda k:np.array([k,0,0.]);B_=lambda k:np.array([0,k,0.]);N_=lambda k:np.array([0,0,k])
TW,TH=512,512
def blank(seed=2,grain=.05,knit=True):
    """mask picture: front half | back half, filled with colour A"""
    r=np.random.default_rng(seed);g=cv2.resize(r.normal(size=(64,80)),(2*TW,TH),interpolation=cv2.INTER_CUBIC)*grain+r.normal(size=(TH,2*TW))*.022
    if knit: y,x=np.mgrid[0:TH,0:2*TW];g=g+.03*np.sin(x*2.1)*np.sin(y*1.05)
    im=np.zeros((TH,2*TW,3));im[...,0]=1;return im,1+g
def fin(im,g): o=np.clip(im*g[...,None]*.92,0,1);o[:5]=1;return o
def planar(m,p,q,w,box_,shade=None,nrm=None):
    """front and back get their own half of the picture, split triangle by triangle"""
    x0,x1,y0,y1=box_;t=quads(q);n=normals(p,t) if nrm is None else nrm;f=(n[t][:,:,2].mean(1)>=-.04);c=np.ones((len(p),3)) if shade is None else shade
    for s,h in((f,0),(~f,1)):
        u=np.unique(t[s]);mp=np.zeros(len(p),int);mp[u]=np.arange(len(u));a=np.clip((p[u,0]-x0)/(x1-x0),0,1)
        if h: a=1-a
        m.add(p[u],np.stack([h*.5+.5*(.01+.98*a),np.clip(.012+.98*(y1-p[u,1])/(y1-y0),.012,1)],1),w[u],c[u],mp[t[s]],n[u])
def shell(v,H,hem,off,wr,cuff,seed=5,neckmax=.75,sm=4,short=False,sub=1):
    sel=(hand<.97)&(head<.05)&(neck<neckmax)&((v[:,1]>hem-.45)|(arm+fore>.5));p,q,w=garment(v,sel,off,wr,sm,seed,sub=sub);t=w[:,AR].sum(1)<.4;p[t,1]=np.maximum(p[t,1],hem);p=clamp_arm(p,w,H,cuff,short);drape(p,t,H);return p,q,w,Surf(p[t],0,H[B['spine']][2])
def drape(p,t,H):
    cz=H[B['spine']][2];y1=H[B['chest']][1]+.25;y0=H[0][1]+.35;i=np.where(t&(p[:,1]<y1))[0];ys=np.arange(p[i,1].min()-.15,y1+.3,.15);an=np.linspace(-np.pi,np.pi,73);R=[]
    for y in ys:
        b=p[i][np.abs(p[i,1]-y)<.22]
        if len(b)<8: R.append(None);continue
        h=b[ConvexHull(b[:,[0,2]]).vertices][:,[0,2]]-[0,cz];d=np.stack([np.sin(an),np.cos(an)],1);nx=np.roll(h,-1,0);r=np.zeros(len(an))
        for k in range(len(an)):
            for a,c in zip(h,nx):
                e=c-a;det=d[k][0]*-e[1]+d[k][1]*e[0]
                if abs(det)<1e-9: continue
                u=(a[0]*-e[1]+a[1]*e[0])/det;v_=(d[k][0]*a[1]-d[k][1]*a[0])/det
                if u>0 and -1e-6<=v_<=1+1e-6: r[k]=max(r[k],u)
        R.append(r)
    ok=[k for k,r in enumerate(R) if r is not None];ys=ys[ok];R=np.array([R[k] for k in ok]);R=(np.vstack([R[:1],R[:-1]])+R*2+np.vstack([R[1:],R[-1:]]))/4
    x=p[i,0];z=p[i,2]-cz;l=np.hypot(x,z);a=np.arctan2(x,z);fy=np.clip(np.interp(p[i,1],ys,np.arange(len(ys))),0,len(ys)-1.001);fa=(a+np.pi)/(2*np.pi)*72;fa=np.clip(fa,0,71.999);j,k=fy.astype(int),fa.astype(int);u,v_=fy-j,fa-k
    r=(R[j,k]*(1-v_)+R[j,k+1]*v_)*(1-u)+(R[np.minimum(j+1,len(ys)-1),k]*(1-v_)+R[np.minimum(j+1,len(ys)-1),k+1]*v_)*u;m=np.clip((y1-p[i,1])/(y1-y0),0,1);m=m*m*(3-2*m);nl=l+(np.maximum(r,l)-l)*m;p[i,0]=x/l*nl;p[i,2]=cz+z/l*nl
def ring(m,P,Wt,col,r,n=10): tube(m,P,r,Wt,col,n,uv=W1)
def cuffs(m,H,col,r=(.33,.36,.345,.31),back=.60):
    for s in 'LR': a,b=H[B['fore'+s]],H[B['hand'+s]];d=(b-a)/np.linalg.norm(b-a);tube(m,[b-d*back,b-d*(back-.05),b-d*.10,b-d*.03],r,bone('fore'+s),col,14,uv=W1)
class Fit:
    def __init__(s):
        s.v,s.H=build([]);v,H=s.v,s.H;s.yw=H[0][1];tg=v[15328:18002];s.cr=tg[np.abs(tg[:,0])<.12][:,1].min();s.ny=H[B['neck']][1]+.06;s.nz=H[B['neck']][2];s.hem=max(s.yw-.55,s.cr+.16);s.yhi=H[B['neck']][1]+.6;s.xx=.45*np.ptp(v[:13380,0]);s.y0=v[:13380,1].min()-.10;s.k=1.48/(v[:13380,1].max()-s.y0)
        s.cy=H[B['chest']][1];s.sy=s.cy+.90;s.ang=np.linspace(0,2*np.pi,29)
    def box(s,lo=1.0): return(-s.xx,s.xx,s.hem-lo,s.yhi)
    def row(s,y,lo=1.0): return int((.012+.98*(s.yhi-y)/(s.yhi-s.hem+lo))*TH)
def zipper(im,x=TW//2,w=4,y0=0,y1=TH,neck=0):
    im[y0:y1,x-w:x+w]=N_(.012);im[y0:y1,x-1:x+1]=N_(.30)
def pockets(im,f,dx=70,y=.45,k=.22):
    a=f.row(f.hem+1.15);b=f.row(f.hem+.40);M=np.zeros((TH,2*TW),np.uint8)
    for sx in(-1,1): cv2.line(M,(TW//2+sx*dx,a),(TW//2+int(sx*dx*.62),b),255,3,cv2.LINE_AA)
    im[:]=im*(1-M[...,None]/255*(1-k))
def hood(m,f,col):
    P=[];n1,n2=10,19
    for i in range(n1):
        for j in range(n2):
            s=i/(n1-1);b=(j/(n2-1)-.5)*np.pi*1.25;rr=.56+.38*np.sin(s*np.pi)**.8+.1*s;P.append([rr*np.sin(b)*(1.1-.25*s),f.ny+.30-1.12*s**1.2-.1*np.cos(b*2)*s,f.nz+.05-(rr*np.cos(b)*(.75+.5*np.sin(s*np.pi)))])
    q=np.array([[i*n2+j,i*n2+j+1,(i+1)*n2+j+1,(i+1)*n2+j] for i in range(n1-1) for j in range(n2-1)]);add2(m,P,WU(len(P)),bone('chest'),col,quads(q)[:,::-1])
nw=lambda:bone('chest')*.8+bone('neck')*.2
def neckring(f,r,rise,tilt=.12,dz=.11,rz=.92): return [[r*np.sin(i),f.ny+rise-tilt*np.cos(i),f.nz+dz+r*rz*np.cos(i)] for i in f.ang]
def bib(m,f,col):
    """fills the gap under the chin so no skin or hole shows"""
    P=[[.66*np.sin(i),f.ny-.02,f.nz+.12+.62*np.cos(i)] for i in f.ang]+[[0,f.ny+.10,f.nz+.10]];m.add(P,WU(len(P)),nw(),col,[[j,j+1,29] for j in range(28)])
# ---------- tops
def inner(m,f,col,lo=.95):
    sel=(neck+W[:,B['chest']]>.6)&(f.v[:,1]>f.ny-lo)&(f.v[:,1]<f.ny+.12)&(head<.4);fa=[x for x in F['body'] if all(sel[i] for i,_ in x)];u=np.unique([i for x in fa for i,_ in x]);mp={i:j for j,i in enumerate(u)};q=quads([[mp[i] for i,_ in x] for x in fa]);p=f.v[u];p=p+normals(p,q)*.02;m.add(p,WU(len(u)),W[u],col,q)
def hoodie(f):
    m=Mesh();im,g=blank(2)
    for y,h in((f.sy,.135),(f.sy-.25,.036)): a,b=f.row(y+h),f.row(y-h);im[a:b]=B_(1)
    im[f.row(f.hem-.40):]*=.55;zipper(im);pockets(im,f)
    p,q,w,sf=shell(f.v,f.H,f.hem,lambda p:.115+.06*np.exp(-((p[:,1]-f.yw)/.7)**2),.05,.52);bx=f.box();planar(m,p,q,w,bx);cone_(m,sf,f.hem+.06,f.hem-.52,-.05,bx);cuffs(m,f.H,A_(.72));ring(m,neckring(f,.60,.13),nw(),A_(.90),.115);hood(m,f,A_(.90));inner(m,f,N_(.8))
    for s in(-1,1):
        tube(m,[sf.at(y,s*th,.03) for y,th in((f.ny-.25,.32),(f.ny-.6,.28),(f.ny-1.0,.24))],.022,bone('chest'),N_(.9),5,uv=W1);box(m,sf.at(f.ny-1.02,s*.24,.03),[.055,.12,.055],bone('chest'),N_(.8),uv=W1)
    return m,fin(im,g),sf
def cone_(m,sf,ya,yb,grow,bx,legw=.35,n1=7,n2=48,fold=0,nf=9,wr=0.,out=.012,shade=1.,pw=1.):
    mm=Mesh();cone(mm,sf,ya,yb,grow,(shade,)*3,legw,n1,n2,fold,nf,out=out,wr=wr)
    if pw!=1:
        for i in range(len(mm.p)):
            P=mm.p[i];t=np.repeat(np.linspace(0,1,n1),n2);d=P[:,[0,2]]-[sf.cx,sf.cz];l=np.linalg.norm(d,axis=1);P[:,[0,2]]=[sf.cx,sf.cz]+d/l[:,None]*(l-grow*t+grow*t**pw)[:,None]
    P=mm.p[0];q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);planar(m,P,q,mm.w[0],bx,np.full((len(P),3),shade));m.add(mm.p[1],WU(len(mm.p[1])),mm.w[1],A_(.45),mm.t[1]-mm.p[0].shape[0] if mm.t[1].min()>=len(P) else mm.t[1],mm.nr[1])
def puffer(f):
    m=Mesh();im,g=blank(4,.035,False);bx=f.box();hem=f.hem-.12;st=.52
    qf=lambda y:np.abs(np.sin(np.pi*(y-f.hem)/st))**.55
    ys=f.yhi-(np.arange(TH)/TH-.012)/.98*(f.yhi-f.hem+1.0);im[:f.row(f.cy+.75)]=B_(1);sh=.74+.26*qf(ys);im*=sh[:,None,None];zipper(im,w=5)
    a=f.row(f.cy+.42);cv2.rectangle(im,(TW//2+62,a),(TW//2+104,a+20),(0,0,.75),-1);cv2.rectangle(im,(TW//2+68,a+7),(TW//2+98,a+12),(0,0,.05),-1);pockets(im,f,78)
    off=lambda p:np.where((p[:,1]>f.cy+1.35),.16,.20)+.15*qf(p[:,1]+.0*p[:,0])
    p,q,w,sf=shell(f.v,f.H,hem,off,.02,.40,7)
    # sleeve rings run around the arm, not across the body
    for s in 'LR':
        a_,b_=f.H[B['arm'+s]],f.H[B['hand'+s]];d=(b_-a_);L=np.linalg.norm(d);d/=L;i=(w[:,[B['arm'+s],B['fore'+s],B['hand'+s]]].sum(1)>.55);t=(p[i]-a_)@d;ax=a_+t[:,None]*d;r=p[i]-ax;l=np.linalg.norm(r,axis=1,keepdims=True);p[i]=ax+r/l*(l*.86+.13*np.abs(np.sin(np.pi*t/st))[:,None]**.55)
    n=normals(p,quads(q));ta=w[:,AR].sum(1);sh=np.ones((len(p),3));planar(m,p,q,w,bx,sh);cone_(m,sf,hem+.08,hem-.34,.02,bx,.3,5,out=.0,shade=.9);cuffs(m,f.H,N_(.05),r=(.35,.36,.34,.31),back=.42)
    for r_,y_,c in((.66,.10,A_(1)),(.64,.34,A_(.95)),(.60,.56,A_(1))): ring(m,neckring(f,r_,y_,.14),nw(),c,.165,10)
    inner(m,f,N_(.10));return m,fin(im,g),sf
def knit(f):
    m=Mesh();im,g=blank(6,.03,False);bx=f.box();y,x=np.mgrid[0:TH,0:2*TW];g=g*(.84+.22*np.abs(np.sin((x+np.abs((y%10)-5)*1.1)*np.pi/8)))
    pat=["..#..","..#..","#.#.#",".###.","#####",".###.","#.#.#","..#..","..#.."];cz=8
    def stamp(yc,rows,step,col):
        for X in range(-20,2*TW,step*cz):
            for i,l in enumerate(rows):
                for j,c in enumerate(l):
                    if c=='#': im[max(0,yc+i*cz-len(rows)*cz//2):yc+(i+1)*cz-len(rows)*cz//2,max(0,X+j*cz):max(0,X+(j+1)*cz)]=col
    stamp(f.row(f.cy+.55),pat,8,B_(1));
    for y_ in(1.12,-.02): stamp(f.row(f.cy+y_),["#.#.","####"],4,B_(1))
    im[f.row(f.hem-.38):]*=.78
    p,q,w,sf=shell(f.v,f.H,f.hem,lambda p:.15+.05*np.exp(-((p[:,1]-f.yw)/.8)**2),.045,.50,9);planar(m,p,q,w,bx);cone_(m,sf,f.hem+.06,f.hem-.50,-.02,bx);cuffs(m,f.H,A_(.80),r=(.36,.40,.375,.33),back=.62)
    for r_,y_ in((.60,.10),(.565,.27),(.545,.43)): ring(m,neckring(f,r_,y_,.10),nw(),A_(.86),.10)
    inner(m,f,A_(.4));return m,fin(im,g),sf
def varsity(f):
    m=Mesh();im,g=blank(8,.05);bx=f.box();im[f.row(f.hem-.38):]*=.7
    for y_ in(-.46,-.62): a=f.row(f.hem+y_+.03);im[a:a+7]=B_(1)
    im[:,TW//2-3:TW//2+3]=A_(.4)
    for y_ in np.linspace(f.ny-.55,f.hem+.05,6): cv2.circle(im,(TW//2,f.row(y_)),7,(0,0,.85),-1,cv2.LINE_AA)
    ys=f.yhi-(np.arange(TH)/TH-.012)/.98*(f.yhi-f.hem+1.0);lim=1.56-.34*np.clip((ys-f.cy-.15)/1.3,0,1)**1.3;xs=(np.arange(TW)/TW-.01)/.98*(2*f.xx)-f.xx;sl=np.abs(xs)[None]>lim[:,None];sl=np.hstack([sl,sl]);sl[f.row(f.hem-.3):]=False;im[sl]=B_(.95);ed=np.abs(np.abs(xs)[None]-lim[:,None])<.018;im[np.hstack([ed,ed])]=A_(.35)
    M=np.zeros((TH,2*TW),np.uint8);cv2.putText(M,'D',(TW//2+46,f.row(f.cy+.28)),cv2.FONT_HERSHEY_TRIPLEX,2.4,255,12,cv2.LINE_AA);K=cv2.dilate(M,np.ones((9,9)));im[:]=im*(1-K[...,None]/255)+N_(.02)*(K[...,None]/255);im[:]=im*(1-M[...,None]/255)+B_(1)*(M[...,None]/255);M[:]=0
    cv2.putText(M,'2026',(TW+150,f.row(f.cy+.45)),cv2.FONT_HERSHEY_TRIPLEX,2.6,255,11,cv2.LINE_AA);im[:]=im*(1-M[...,None]/255)+B_(1)*(M[...,None]/255);pockets(im,f)
    p,q,w,sf=shell(f.v,f.H,f.hem,lambda p:.13+.06*np.exp(-((p[:,1]-f.yw)/.7)**2),.05,.52,11);planar(m,p,q,w,bx)
    cone_(m,sf,f.hem+.06,f.hem-.52,-.06,bx);cuffs(m,f.H,A_(.72))
    for s in 'LR': a,b=f.H[B['fore'+s]],f.H[B['hand'+s]];d=(b-a)/np.linalg.norm(b-a);tube(m,[b-d*.42,b-d*.30],(.372,.366),bone('fore'+s),B_(.95),14,uv=W1)
    ring(m,neckring(f,.61,.10),nw(),A_(.75),.13);ring(m,neckring(f,.60,.235),nw(),B_(.95),.045,6);inner(m,f,N_(.75));return m,fin(im,g),sf
def planar_part(m,p,t,w,bx,n):
    x0,x1,y0,y1=bx;f=(n[t][:,:,2].mean(1)>=-.04)
    for s,h in((f,0),(~f,1)):
        u=np.unique(t[s]);mp=np.zeros(len(p),int);mp[u]=np.arange(len(u));a=np.clip((p[u,0]-x0)/(x1-x0),0,1);a=1-a if h else a;m.add(p[u],np.stack([h*.5+.5*(.01+.98*a),np.clip(.012+.98*(y1-p[u,1])/(y1-y0),.012,1)],1),w[u],(1,1,1),mp[t[s]],n[u])
def poly(im,pts,col,f=None):
    M=np.zeros((TH,2*TW),np.uint8);cv2.fillPoly(M,[np.int32(np.array(pts)*16)],255,cv2.LINE_AA,4);im[:]=im*(1-M[...,None]/255)+col*(M[...,None]/255)
def uniform(f,tie=False):
    """school blazer with a round white collar, moon crest and ribbon or necktie"""
    m=Mesh();im,g=blank(21,.03,False);bx=f.box();c=TW//2;R=f.row;px=lambda x:c+x/(2*f.xx)*TW*.98;y_,x_=np.mgrid[0:TH,0:2*TW];g=g*(1+.03*np.sin((x_-y_)*1.4))
    v0,v1=f.ny+.1,f.cy+.02;poly(im,[(px(-.62),R(v0)),(px(.62),R(v0)),(px(0),R(v1))],N_(.86))
    for sx in(-1,1):   # lapels and their shadow line
        L=[(px(sx*.60),R(v0)),(px(sx*1.02),R(f.ny-.42)),(px(sx*.80),R(f.ny-.72)),(px(sx*.98),R(f.ny-.86)),(px(0),R(v1-.06)),(px(sx*.02),R(v1))];poly(im,[(x+sx*3,y+3) for x,y in L],A_(.30));poly(im,L,A_(.80))
        C=[(px(sx*.05),R(f.ny-.10)),(px(sx*.60),R(f.ny+.02)),(px(sx*.80),R(f.ny-.30)),(px(sx*.70),R(f.ny-.56)),(px(sx*.38),R(f.ny-.62)),(px(sx*.10),R(f.ny-.40))];poly(im,[(x+sx*2,y+4) for x,y in C],A_(.35));poly(im,C,N_(.92))
        cv2.line(im,(int(px(sx*1.25)),R(f.hem+.75)),(int(px(sx*.62)),R(f.hem+.68)),tuple(A_(.35)),4,cv2.LINE_AA)
    cv2.line(im,(c+5,R(v1)),(c+5,TH),tuple(A_(.35)),3,cv2.LINE_AA)
    for y in(v1-.22,v1-.80,v1-1.38): cv2.circle(im,(c-7,R(y)),8,tuple(N_(.10)),-1,cv2.LINE_AA);cv2.circle(im,(c-7,R(y)),7,tuple(B_(.9)+N_(.12)),-1,cv2.LINE_AA)
    # crest: crescent moon over a hill on a small shield
    qx,qy=int(px(.98)),R(f.cy+.22);w=22;sh=[(qx-w,qy-24),(qx+w,qy-24),(qx+w,qy+6),(qx,qy+30),(qx-w,qy+6)];poly(im,[(qx+(x-qx)*1.14,qy+(y-qy)*1.12) for x,y in sh],B_(.95));poly(im,sh,A_(.55));cv2.circle(im,(qx,qy-4),13,tuple(N_(.9)),-1,cv2.LINE_AA);cv2.circle(im,(qx+6,qy-7),11,tuple(A_(.55)),-1,cv2.LINE_AA);poly(im,[(qx-w+3,qy+7),(qx-6,qy+2),(qx+6,qy+8),(qx+w-3,qy+3),(qx+w-3,qy+7),(qx,qy+26)],B_(.95))
    cv2.line(im,(TW+c,R(f.yw+.3)),(TW+c,TH),tuple(A_(.4)),3,cv2.LINE_AA)
    p,q,w,sf=shell(f.v,f.H,f.hem-.10,lambda p:.125+.05*np.exp(-((p[:,1]-f.yw)/.8)**2),.022,.50,23);planar(m,p,q,w,bx);cone_(m,sf,f.hem-.02,f.hem-.42,.05,bx)
    for s in 'LR':
        a,b=f.H[B['fore'+s]],f.H[B['hand'+s]];d=(b-a)/np.linalg.norm(b-a);bn=bone('fore'+s);tube(m,[b-d*.62,b-d*.58,b-d*.16,b-d*.12],(.36,.385,.375,.34),bn,A_(.95),16,uv=W1);tube(m,[b-d*.42,b-d*.34],(.392,.390),bn,B_(.95),16,uv=W1);tube(m,[b-d*.14,b-d*.05],(.335,.325),bn,N_(.88),14,uv=W1)
    ring(m,neckring(f,.555,.12,.13),nw(),N_(.90),.075,8);ring(m,neckring(f,.535,.225,.13),nw(),N_(.93),.060,8);inner(m,f,N_(.86))
    kb=bone('chest')*.8+bone('neck')*.2;y=f.ny-.16;z=f.nz+.70;bb=lambda c_,s_,col,b=.8,R=None:box(m,c_,s_,kb,col,R=R,bev=b,uv=W1)
    if tie:
        bb([0,y,z],[.21,.20,.15],B_(.95),.6);P=[sf.at(f.ny-.32,0,.055),sf.at(f.ny-.75,0,.055),sf.at(f.cy+.15,0,.05),sf.at(f.cy-.02,0,.045)];Q=[];hw=(.085,.135,.165,.02)
        for a_,h in zip(P,hw): Q+=[[a_[0]-h,a_[1],a_[2]],[a_[0],a_[1],a_[2]+.035],[a_[0]+h,a_[1],a_[2]]]
        q=np.array([[3*i+k,3*i+3+k,3*i+4+k,3*i+1+k] for i in range(3) for k in range(2)]);m.add(Q,WU(len(Q)),kb,B_(.92),quads(q))
    else:
        for s_ in(-1,1): bb([s_*.27,y+.02,z-.03],[.44,.30,.15],B_(1.),.62,axr(np.array([0,0,1.]),s_*.14));bb([s_*.13,y-.30,z-.02],[.13,.44,.05],B_(.88),.5,axr(np.array([0,0,1.]),s_*.20))
        bb([0,y,z+.03],[.17,.19,.17],B_(.85),.7)
    return m,fin(im,g),sf
# ---------- bottoms
def legs(f,off0,off1,wr,ank,seed=9,sm=4,top=.25): 
    v=f.v;p,q,w=garment(v,(leg+W[:,0]>.5)&(v[:,1]<f.yw+top)&(v[:,1]>ank-.40)&(foot<.5)&(arm<.05),lambda p:off0+off1*np.clip((f.yw-p[:,1])/6,0,1),wr,sm,seed);p[:,1]=np.maximum(p[:,1],ank);return p,q,w
def ankle(f,s,y):
    i=(np.abs(f.v[:,1]-y)<.12)&(np.arange(len(W))<13380)&(W[:,B['shin'+s]]+W[:,B['foot'+s]]>.6);c=f.v[i];return (c[:,0].max()+c[:,0].min())/2,(c[:,2].max()+c[:,2].min())/2,max(np.ptp(c[:,0]),np.ptp(c[:,2]))/2
def lbox(f): return(-1.9,1.9,f.y0,f.yw+.4)
def jeans(f):
    m=Mesh();ank=f.y0+.84;p,q,w=legs(f,.080,.085,.05,ank);im,g=blank(12,.09,False);y,x=np.mgrid[0:TH,0:2*TW];g=g*(1+.05*np.sin((x+y)*1.9))
    fade=np.zeros((TH,2*TW));
    for h in(0,1):
        for sx in(-1,1): cx=TW*h+TW//2+sx*78;fade+=np.exp(-((x-cx)/34)**2-((y-TH*.42)/150)**2)*(.75 if h==0 else .4)
    im=im*(1-.30*fade[...,None])+N_(.62)*(.30*fade[...,None])
    planar(m,p,q,w,lbox(f))
    for s in 'LR':
        i=(w[:,B['shin'+s]]+w[:,B['foot'+s]]>.5)&(np.abs(p[:,1]-ank-.2)<.25);q_=p[i];c=[(q_[:,0].max()+q_[:,0].min())/2,0,(q_[:,2].max()+q_[:,2].min())/2];r=max(np.ptp(q_[:,0]),np.ptp(q_[:,2]))/2;tube(m,[[c[0],ank-.02,c[2]],[c[0],ank+.02,c[2]],[c[0],ank+.30,c[2]],[c[0],ank+.33,c[2]]],(r*.97,r*1.05,r*1.05,r*.98),bone('shin'+s),A_(.80)*.75+N_(.16),16,uv=W1)
    return m,fin(im,g)
def jogger(f):
    m=Mesh();ank=f.y0+.78;p,q,w=legs(f,.085,.075,.055,ank,14);im,g=blank(15,.05);n=normals(p,quads(q));side=(np.abs(n[:,0])>.80)&(w[:,[B['thighL'],B['shinL'],B['thighR'],B['shinR']]].sum(1)>.6)&(n[:,0]*np.sign(p[:,0])>0)
    planar(m,p,q,w,lbox(f))
    for s,sg in(('L',1),('R',-1)):
        i=(np.sign(p[:,0])==sg)&(p[:,1]<f.yw-.2);ys=np.linspace(f.yw-.25,ank+.15,16);pts=[]
        for yy in ys: j=i&(np.abs(p[:,1]-yy)<.16);k=np.argmax(p[j][:,0]*sg);pts.append(p[j][k])
        pts=np.array(pts);
        for z,wd,c in((0,.10,B_(1)),): 
            P=[];Wt=[]
            for u,a in enumerate(pts):
                b=np.clip((f.H[B['shin'+s]][1]-a[1])/.6+.5,0,1);ww=(1-b)*bone('thigh'+s)+b*bone('shin'+s)
                for dz in(-wd,wd): P.append([a[0]+sg*.008,a[1],a[2]+dz]);Wt.append(ww)
            t=np.array([[2*u,2*u+1,2*u+3,2*u+2] for u in range(len(pts)-1)]);t=quads(t);nn=normals(np.array(P),t);t=t if nn[:,0].mean()*sg>0 else t[:,::-1];m.add(P,WU(len(P)),np.array(Wt),c,t)
        j=i&(np.abs(p[:,1]-ank-.15)<.22);q_=p[j];c=[(q_[:,0].max()+q_[:,0].min())/2,0,(q_[:,2].max()+q_[:,2].min())/2];r=max(np.ptp(q_[:,0]),np.ptp(q_[:,2]))/2;tube(m,[[c[0],ank-.10,c[2]],[c[0],ank-.05,c[2]],[c[0],ank+.20,c[2]],[c[0],ank+.26,c[2]]],(r*.80,r*.90,r*1.03,r*.98),bone('shin'+s),A_(.72),16,uv=W1)
    return m,fin(im,g)
def skirt(f):
    m=Mesh();ank=f.y0+.70;v=f.v;p,q,w=legs(f,.035,.0,.012,ank,5,2);q=q[p[q][:,:,1].min(1)<f.yw-2.0];c=np.tile(N_(.028),(len(p),1));m.add(p,WU(len(p)),w,c,quads(q))
    im,g=blank(17,.04);bx=(-2.3,2.3,f.yw-3.2,f.yw+.7);r=lambda y:int((.012+.98*(bx[3]-y)/(bx[3]-bx[2]))*TH)
    x=np.arange(2*TW);im*=(1-.10*(((x//37)%2)[None,:,None]));
    for y_,h in((f.yw-2.02,.085),(f.yw-2.26,.035)): im[r(y_+h):r(y_-h)]=B_(1)
    s0=Surf(p[(p[:,1]>f.yw-.6)],0,f.H[0][2]);cone_(m,s0,f.hem-.10,f.yw-2.75,.60,bx,.62,16,72,.055,20,0,.01,pw=1.3);return m,fin(im,g)
def uskirt(f):
    """knee-length pleated check skirt over winter tights"""
    m=Mesh();ank=f.y0+.70;p,q,w=legs(f,.035,.0,.012,ank,5,2);q=q[p[q][:,:,1].min(1)<f.yw-2.0];m.add(p,WU(len(p)),w,np.tile(N_(.030),(len(p),1)),quads(q))
    im,g=blank(31,.02,False);bx=(-2.4,2.4,f.yw-3.8,f.yw+.7);y,x=np.mgrid[0:TH,0:2*TW]
    def bars(u,per,wd,off): return (np.abs(((u+off)%per)-per/2)<wd/2)
    for u in(x,y):
        im*=np.where(bars(u,64,22,0),.72,1.)[...,None];k=bars(u,64,5,32)[...,None];im=im*(1-.75*k)+B_(.9)*(.75*k);k=bars(u,64,2,18)[...,None];im=im*(1-.45*k)+N_(.6)*(.45*k)
    im*=(1-.16*(((x//30)%2)[...,None]));s0=Surf(p[(p[:,1]>f.yw-.6)],0,f.H[0][2]);cone_(m,s0,f.hem-.10,f.yw-3.35,.58,bx,.70,18,84,.055,24,0,.01,pw=1.2);return m,fin(im,g)
def slacks(f):
    m=Mesh();ank=f.y0+.72;p,q,w=legs(f,.080,.070,.028,ank,33);im,g=blank(34,.03,False);y,x=np.mgrid[0:TH,0:2*TW];g=g*(1+.03*np.sin((x-y)*1.4))
    for h in(0,1):
        for sx in(-1,1): cx=int(TW*h+TW/2+sx*74);im[90:,cx-1:cx+1]*=.62
    planar(m,p,q,w,lbox(f));return m,fin(im,g)
# ---------- shoes
def sneakers(f,tall=0):
    m=Mesh();v=f.v;y0=f.y0
    for s in 'LR':
        i=np.arange(15328,18002);i=i[W[i,B['foot'+s]]>.5];ff=v[i];bn=bone('foot'+s);h=ff[ConvexHull(ff[:,[0,2]]).vertices][:,[0,2]];c=h.mean(0);a=np.arctan2(h[:,1]-c[1],h[:,0]-c[0]);h=h[np.argsort(a)];sg=np.concatenate([h,h[:1]]);l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(sg,axis=0),axis=1))]);t=np.linspace(0,l[-1],37)[:-1];q=np.stack([np.interp(t,l,sg[:,k]) for k in(0,1)],1)
        for _ in range(5): q=(np.roll(q,1,0)+2*q+np.roll(q,-1,0))/4
        d=q-c;d/=np.linalg.norm(d,axis=1,keepdims=True);P=[]
        for y,o in((y0,.05),(y0+.05,.10),(y0+.24,.09),(y0+.30,.02)): P+=[[x,y,z] for x,z in q+d*o]
        n=36;Q=np.array([[k*n+j,(k+1)*n+j,(k+1)*n+(j+1)%n,k*n+(j+1)%n] for k in range(3) for j in range(n)]);t=quads(Q);P=np.array(P);nr=normals(P,t);cc=np.array([P[:,0].mean(),0,P[:,2].mean()])
        if ((P-cc)*nr)[:,[0,2]].sum()<0: t=t[:,::-1]
        cl=np.tile(N_(.92),(len(P),1));cl[2*n:]*=.9;m.add(P,WU(len(P)),bn,cl,t);bt=[[j,(j+1)%n,n] for j in range(n)];m.add(np.vstack([P[:n],[c[0],y0,c[1]]]),WU(n+1),bn,N_(.4),bt)
        p,qd,w=garment(v,W[:,B['foot'+s]]>.30,.075,sm=8,sub=1);p[:,1]=np.clip(p[:,1],y0+.22,y0+(1.05 if tall else .86));zt,zh=p[:,2].max(),p[:,2].min();k=np.tile(A_(1.),(len(p),1));k[p[:,2]>zt-.40]=A_(.90);k[(p[:,2]<zh+.34)&(p[:,1]>y0+.45)]=B_(1);m.add(p,WU(len(p)),w,k,quads(qd))
        for z in(zt-.72,zt-.90,zt-1.08):
            j=(np.abs(p[:,2]-z)<.10)&(p[:,1]<y0+.80)
            if j.any(): yy=p[j][:,1].max();xc=p[j][:,0].mean();tube(m,[[xc-.24,yy-.10,z],[xc-.1,yy+.02,z],[xc+.1,yy+.02,z],[xc+.24,yy-.10,z]],.028,bn,N_(.97),5,uv=W1)
        if tall:
            cx,cz,r=ankle(f,s,y0+1.25);r+=.09;c1=ankle(f,s,y0+.75);tube(m,[[c1[0],y0+.50,c1[1]+.10],[c1[0],y0+.85,c1[1]+.03],[cx,y0+1.30,cz],[cx,y0+1.65,cz]],(r*1.26,r*1.18,r*1.06,r*1.08),bone('shin'+s)*.7+bn*.3,A_(.95),18,uv=W1)
            for y_ in(1.62,1.74,1.50): tube(m,[[cx+(r+.05)*np.sin(a),y0+y_+.03*np.sin(a*7),cz+(r+.05)*np.cos(a)] for a in np.linspace(0,2*np.pi,25)],.12,bone('shin'+s)*.7+bn*.3,B_(1),8,uv=W1)
    return m,None
# ---------- bags
def straps(m,f,sf,col,r=.085):
    cb=bone('chest')*.65+bone('spine')*.35;bz=f.nz-.92
    for s in(-1,1):
        pts=[[s*.62,f.cy+1.5,bz+.1],[s*.64,f.ny+.10,f.nz-.35],[s*.66,f.ny+.15,f.nz+.02],[s*.67,f.ny+.0,f.nz+.42]]+[sf.at(y,s*th,.055) for y,th in((f.ny-.42,.72),(f.ny-.8,.63),(f.ny-1.2,.60),(f.cy+.35,.68),(f.cy+.02,.88),(f.cy-.22,1.18),(f.cy-.36,1.55),(f.cy-.44,2.0),(f.cy-.48,2.45))];tube(m,pts,r,cb,col,8,uv=W1)
    return cb,bz
def basic(f,sf):
    m=Mesh();cb,bz=straps(m,f,sf,A_(.60));cy=f.cy;bx=lambda c,s,col,b=.35:box(m,c,s,cb,col,bev=b,uv=W1)
    bx([0,cy+.36,bz-.33],[1.85,2.35,.88],A_(.92));bx([0,cy-.2,bz-.84],[1.42,1.05,.36],B_(.92));bx([0,cy+1.02,bz-.64],[1.5,.10,.40],N_(.02),.4);tube(m,[[-.3,cy+1.5,bz-.25],[-.18,cy+1.78,bz-.25],[.18,cy+1.78,bz-.25],[.3,cy+1.5,bz-.25]],.05,cb,A_(.6),6,uv=W1)
    tube(m,[[.62,cy+.95,bz-.80],[.66,cy+.62,bz-.88]],.018,cb,N_(.8),5,uv=W1);bx([.67,cy+.48,bz-.90],[.24,.24,.20],B_(1),.9);return m,None
def bunny(f,sf):
    m=Mesh();cb,bz=straps(m,f,sf,B_(.85));cy=f.cy;bx=lambda c,s,col,b=.8,R=None:box(m,c,s,cb,col,R=R,bev=b,uv=W1)
    bx([0,cy+.30,bz-.45],[2.05,2.05,1.05],A_(1.),.78);bx([0,cy-.62,bz-.90],[1.15,.70,.36],B_(1.),.6)
    for s in(-1,1):
        R=axr(np.array([0,0,1.]),-s*.20);bx([s*.46,cy+1.72,bz-.42],[.50,1.30,.30],A_(1.),.9,R);bx([s*.46,cy+1.70,bz-.55],[.26,.92,.14],B_(1.),.9,R)
        bx([s*.42,cy+.42,bz-1.0],[.17,.24,.12],N_(.012),1.);bx([s*.66,cy+.14,bz-.95],[.30,.17,.10],B_(1.),1.)
    bx([0,cy+.20,bz-1.03],[.18,.13,.12],B_(.9),1.);tube(m,[[-.20,cy+.02,bz-1.00],[-.09,cy-.05,bz-1.03],[0,cy+.03,bz-1.05],[.09,cy-.05,bz-1.03],[.20,cy+.02,bz-1.00]],.022,cb,N_(.03),5,uv=W1);bx([.55,cy-1.02,bz-.55],[.42,.42,.42],A_(1.),1.);return m,None
def cross(f,sf):
    m=Mesh();cb=bone('hips')*.6+bone('spine')*.4;pts=[]
    for a in np.linspace(-2.45,2.45,40):
        t=(a+2.45)/4.9;y=f.yw+.15+(f.ny-.05-f.yw-.15)*np.sin(np.pi*np.clip(t*1.0,0,1))**1.0;pts.append(sf.at(y,-.55+a*.98,.12) if y<f.ny-.35 else [(-.55+t*1.1)*1.0*np.sign(1),f.ny+.12,f.nz+.45-.9*t])
    # simple loop: left hip, over the right shoulder, down the back
    fr=[sf.at(y,th,.12) for y,th in((f.yw+.1,1.35),(f.yw+.7,.85),(f.cy-.1,.35),(f.cy+.6,-.15),(f.ny-.5,-.55))];bk=[sf.at(y,th,.12) for y,th in((f.ny-.6,-2.55),(f.cy+.5,-2.95),(f.cy-.2,2.95),(f.yw+.7,2.45),(f.yw+.1,1.85))];sh=[[-.72,f.ny+.02,f.nz+.30],[-.74,f.ny+.10,f.nz-.02],[-.72,f.ny+.0,f.nz-.40]];L=fr+sh+bk;W_=[]
    tube(m,L,.065,bone('chest')*.55+bone('spine')*.45,A_(.55),8,uv=W1);c=np.array(sf.at(f.yw-.05,1.6,.30));box(m,c,[.52,1.15,1.35],cb,A_(.95),bev=.4,uv=W1);box(m,c+[.20,.18,0],[.22,.72,1.42],cb,B_(.95),bev=.4,uv=W1);box(m,c+[.33,-.10,0],[.08,.18,.26],cb,N_(.7),bev=.5,uv=W1);return m,None
def skinparts(f):
    m=Mesh();v=f.v
    far=np.zeros(len(W),bool)
    for s in 'LR': A,C=f.H[B['fore'+s]],f.H[B['hand'+s]];d=C-A;far|=((v-A)@d/(d@d)>.80)&(W[:,B['fore'+s]]+W[:,B['hand'+s]]>.75)
    for sel,k in(((hand+fore>.75)&far,1.),):
        fs_=[fa for fa in F['body'] if all(sel[i] for i,_ in fa)];u=np.unique([i for fa in fs_ for i,_ in fa]);mp={i:j for j,i in enumerate(u)};m.add(v[u],WU(len(u)),W[u],(k,)*3,quads([[mp[i] for i,_ in fa] for fa in fs_]))
    return m
if __name__=='__main__':
    f=Fit();todo=sys.argv[1:];want=lambda n:not todo or n in todo
    def save(name,tag,r,rough=.85):
        m,t=r[0],r[1];x={'rough':rough}
        if t is not None: x['tex']=name+'.webp'
        out(name,[(tag,m)],t,None,f.y0,f.k,x)
    sf0=None
    for n,fn,ro in(('hoodie',hoodie,.88),('puffer',puffer,.46),('knit',knit,.95),('varsity',varsity,.80)):   # uniforms, check skirt, trousers and the rucksack come from tailor.py
        r=fn(f);sf0=sf0 or r[2]
        if want(n): save('c_'+n,'t',r,ro)
    for n,fn in(('jeans',jeans),('jogger',jogger),('skirt',skirt)):
        if want(n): save('c_'+n,'p',fn(f))
    if want('sneakers'): save('c_sneakers','s',sneakers(f),.6)
    if want('boots'): save('c_boots','s',sneakers(f,1),.8)
    for n,fn in(('bunny',bunny),('cross',cross)):
        if want(n): save('b_'+n,'b',fn(f,sf0),.75)
    if want('skin'): out('c_skin',[('skin',skinparts(f))],None,None,f.y0,f.k)
