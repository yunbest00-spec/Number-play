import sys
from chars import *
B={k:i for i,k in enumerate(BONES)}
SKIN_=(.86,.68,.57)
def fsum(ks): return W[:,[B[k] for k in ks]].sum(1)
arm=fsum(['armL','foreL','armR','foreR']);fore=fsum(['foreL','foreR']);hand=fsum(['handL','handR']);foot=fsum(['footL','footR']);shin=fsum(['shinL','shinR']);head=fsum(['head','jaw']);neck=fsum(['neck']);leg=fsum(['thighL','thighR','shinL','shinR','footL','footR'])
def base(gender,ages,extra=(),curl=.45,**k):
    v=morph(gender,ages,extra=extra,**k);v,H=repose(v,curl);return v,H
def fabric(col,seed=0,kind='knit',n=512):
    r=np.random.default_rng(seed);im=np.ones((n,n,3))*np.array(col);y,x=np.mgrid[0:n,0:n]
    g=cv2.resize(r.normal(size=(64,40)),(n,n),interpolation=cv2.INTER_CUBIC)*.05+r.normal(size=(n,n))*.025
    if kind=='knit': g=g+.03*np.sin(x*2.1)*np.sin(y*1.05)
    return im*(1+g[...,None])
def guv(p,x0,x1,y0,y1):
    u=np.clip((p[:,0]-x0)/(x1-x0),0,1);t=np.clip((y1-p[:,1])/(y1-y0),0,1);return np.stack([.5+.5*(.02+.96*u),.5*(.02+.96*t)],1)
def shoes(m,v,col,sole,off=.1,h=None):
    p,q,w=garment(v,(foot>.35),lambda p:off+.04*(p[:,1]<v[:13380,1].min()+.35),sm=6,sub=1)
    y0=v[:13380,1].min()-.12
    p[:,1]=np.maximum(p[:,1],y0);t=np.clip((p[:,1]-y0)/.22,0,1)
    c=np.where((p[:,1]<y0+.22)[:,None],np.array(sole),np.array(col))
    tw=np.exp(-((p[:,0]%1)*0+0)**2)
    m.add(p,np.tile(WHITE,(len(p),1)),w,c,quads(q));return y0
def finish(name,v,H,m,hm,face,garm,eye,height,extra=None):
    y0=min(x[:,1].min() for x in m.p[:-1] if len(x));y1=v[:13380,1].max();k_=height/(y1-y0)
    if extra and 'pts' in extra: extra['pts']={a:[round(float(c),4) for c in (np.array(p)-[0,y0,0])*k_] for a,p in extra['pts'].items()}
    pack(name,m,hm,H,height/(y1-y0),atlas(face,garm,eye),y0,extra)
pony=dict(k='pony',len=lambda p,c,s,r:2.4*s,grav=0,tail=2.1,layers=2,w=.2,hl=1083)
bangs=dict(k='bob',len=lambda p,c,s,r:(.70*s*r.uniform(.8,1.12) if (p[2]>c[2]-.12*s and abs(p[0])<.52*s) else (1.55*s*r.uniform(.85,1.1) if (p[2]>c[2]-.30*s and abs(p[0])>.52*s) else .05*s)),grav=.42,mess=.07,layers=1,w=.105,seg=7,hl=1083,vol=1.0)
short=dict(k='short',len=lambda p,c,s,r:(.30 if p[2]>c[2]-.05*s else (.42 if p[1]<c[1]+.15*s else .80))*s*r.uniform(.85,1.2),grav=.42,mess=.09,layers=2,w=.17,seg=5,hl=1080,vol=.85)
bob=dict(k='bob',len=lambda p,c,s,r:(.8 if (p[2]>c[2]+.55*s and abs(p[0])<.55*s) else 2.35)*s*r.uniform(.92,1.05),grav=.45,mess=.04,layers=3,w=.2,seg=9,hl=1088,vol=1.3)
EX=[('eyes/%s-eye-scale-incr'%s,.62) for s in 'lr']+[('eyes/%s-eye-height2-incr'%s,.35) for s in 'lr']+[('cheek/%s-cheek-volume-incr'%s,.35) for s in 'lr']+[('mouth/mouth-scale-horiz-decr',.25),('mouth/mouth-angles-up',.12),('nose/nose-scale-horiz-decr',.45),('nose/nose-scale-depth-decr',.2),('chin/chin-width-decr',.35),('chin/chin-height-decr',.25),('head/head-round',.25),
 ('measure/measure-shoulder-dist-decr',.55),('torso/torso-scale-horiz-decr',.25),('measure/measure-upperarm-circ-decr',.35),('armslegs/l-upperarm-shoulder-muscle-decr',.6),('armslegs/r-upperarm-shoulder-muscle-decr',.6),('measure/measure-hips-circ-decr',.35),('measure/measure-thigh-circ-decr',.35),('measure/measure-bust-circ-decr',.5),('measure/measure-neck-circ-decr',.3)]
def have(l): return [(p,w) for p,w in l if os.path.exists(D+'targets/'+p+'.target')]
def stalker():
    v,H=base('male',{'young':.55,'old':.45},curl=1.0,muscle='max',weight={'average':.4,'max':.6});m=Mesh();yw=H[0][1]
    body_part(m,v,hand+fore>.8,(.42,.36,.31));coat=(.20,.17,.13);y0=v[:13380,1].min()
    body_part(m,v,(head+neck>.6),(.30,.25,.22))
    sel=(hand<.4)&(head<.05)&((v[:,1]>yw-.2)|(arm+fore>.5))
    p,q,w=garment(v,sel,lambda p:np.full(len(p),.28),.16,4,3);n=noise3(p,2.2,8);c=np.array(coat)*(1+.35*n)[:,None];c[noise3(p,5,2)>.33]*=.6
    xx=.5*np.ptp(v[:13380,0]);m.add(p,guv(p,-xx,xx,yw-1,H[3][1]+1),w,c,quads(q))
    # long coat tail built as a cone around the hips
    tw=w[:,[6,7,8,9,10,11]].sum(1);cc=lambda P:np.array(coat)*(1+.35*noise3(P,2.2,8))[:,None]*(1-.35*np.clip((yw-3-P[:,1])/3,0,1))[:,None]
    lampsf=Surf(p[tw<.4],0,H[1][2]);cone(m,lampsf,yw+.45,yw-5.2,1.25,cc,.75,16,56,.12,9,.16,.2,.08,wr=.1)
    tube(m,[Surf(p[tw<.4],0,H[1][2]).at(yw+.62,a,.12) for a in np.linspace(0,2*np.pi,28)],.13,bone('hips'),(.10,.07,.05),8)
    p,q,w=garment(v,(leg+W[:,0]>.5)&(v[:,1]<yw)&(v[:,1]>y0+.5)&(arm<.05),.18,.1,4,9);m.add(p,np.tile(WHITE,(len(p),1)),w,(.09,.085,.08),quads(q));shoes(m,v,(.07,.055,.045),(.04,.04,.04),.17)
    # collar
    ny=H[3][1];nz=H[3][2]
    P=[];n2=21
    for i in range(3):
        for j in range(n2): a=.5+(2*np.pi-1)*j/(n2-1);r=.95+.28*i;P.append([r*1.1*np.sin(a),ny+.1+.42*i,nz+.15+r*np.cos(a)])
    q=np.array([[i*n2+j,i*n2+j+1,(i+1)*n2+j+1,(i+1)*n2+j] for i in range(2) for j in range(n2-1)]);t=quads(q);add2(m,P,np.tile(WHITE,(len(P),1)),bone('chest'),np.array(coat)*.8,t)
    # carved jangseung totem mask: height field on a half-cylinder log
    h=v[(head>.9)&(np.arange(len(v))<13380)];cx=0;cy=(h[:,1].min()+h[:,1].max())/2+.25;cz=h[:,2].mean()+.1;RX=1.22;HY=2.35;n1,n2=90,64;P=[];C=[]
    r=np.random.default_rng(4)
    for i in range(n1):
        t=1-2*i/(n1-1)
        for j in range(n2):
            a=(j/(n2-1)-.5)*np.pi*1.12;x=a/ (np.pi*.56);X=abs(x)
            e=lambda ax,ay,sx,sy:np.exp(-(((X-ax)/sx)**2+((t-ay)/sy)**2)**1.6)
            d=0;gr=np.sin(x*17+2.2*np.sin(t*3.1+x*2))*.5+np.sin(x*31+3*np.sin(t*2.3))*.3;co=np.array([.27,.185,.125])*(1+.28*gr);d+=.025*gr
            ball=np.sqrt(max(0,1-((X-.33)/.19)**2-((t-.24)/.125)**2));d+=.34*ball
            rim=np.exp(-((np.hypot((X-.33)/.235,(t-.24)/.165)-1)/.14)**2);d+=.13*rim
            br=np.exp(-((t-(.47+.16*X-.25*max(0,.3-X)))/.055)**2)*(X<.66);d+=.2*br
            ns=max(0,1-X/(.10+.13*max(0,(.24-t)*1.8)))*(t<.36)*(t>-.12);d+=.52*ns*np.clip((.36-t)*3.2,0,1)
            mw=.62;my=-.42-.10*(X/mw)**2*-1;mh=.17*(1-(X/mw)**2*.35);inside=(X<mw)&(abs(t-my)<mh);d-=.16*inside
            lipr=np.exp(-((abs(t-my)-mh-.02)/.04)**2)*(X<mw+.04);d+=.1*lipr
            if inside:
                tt=(X*9.5)%1;up=(t>my);gap=abs(tt-.5)>.42 or abs(t-my)<.018
                fang=(.36<X<.47)
                if not gap: d+=.2+(.09 if fang else 0);co=np.array([.47,.40,.27])*(.8+.2*np.sin(x*50))
                else: co=np.array([.03,.015,.01])
            if ball>.05:
                co=np.array([.58,.53,.42]); 
                pr=np.hypot((X-.30)/.07,(t-.22)/.05)
                if (x>0 and pr<1): co=np.array([.02,.015,.01])
                if x<0: co=np.array([.50,.48,.42])*(1-.3*(pr<1.4))   # blind eye
            if br>.4: co=np.array([.05,.04,.035])
            if lipr>.5: co=np.array([.20,.055,.04])
            if abs(x-.07-.05*np.sin(t*9))<.012 and t>.28 or abs(x+.48+.06*np.sin(t*6))<.013 and t<.1: d-=.13;co=co*.2
            co=co*(.72+.28*np.clip(1-abs(t)**6,0,1));rr=(RX-.10*np.clip(t-.4,0,1)-.35*np.clip((t-.86)/.14,0,1)**2+.05*np.clip(-t,0,1))+d*.9
            P.append([cx+rr*np.sin(a)*.98,cy+t*HY*(1),cz+rr*np.cos(a)*1.02]);C.append(co)
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);t=quads(q);nb=len(q)
    m.add(P,np.tile(WHITE,(len(P),1)),bone('head'),np.array(C),np.concatenate([t]))
    P=np.array(P);Pb=(P-[cx,cy,cz])*[.88,.97,.86]+[cx,cy,cz];m.add(Pb,np.tile(WHITE,(len(P),1)),bone('head'),(.06,.04,.03),t[:,::-1])
    # log cap + straps
    top=[[1.0*np.cos(a)*(1 if k else 0),cy+HY+ (0 if k else .12),cz+1.0*np.sin(a)*(1 if k else 0)] for k in(0,1) for a in np.linspace(0,2*np.pi,20,endpoint=False)]
    m.add(top,np.tile(WHITE,(40,1)),bone('head'),(.27,.18,.1),[[0,20+(k+1)%20,20+k] for k in range(20)])
    a=np.linspace(np.pi*.5,np.pi*1.5,13)
    for y in(.55,-.7): tube(m,[[1.2*np.sin(i),cy+y,cz+1.15*np.cos(i)] for i in a],.09,bone('head'),(.12,.09,.06),6)
    lp=lampsf.at(H[2][1]+1.30,.36,.10)
    G=fabric((1,1,1),5)
    for _ in range(14): 
        x,y=r.integers(20,490,2);cv2.ellipse(G,(int(x),int(y)),(int(r.integers(8,40)),int(r.integers(6,24))),float(r.uniform(0,180)),0,360,(.55,.5,.46),-1,cv2.LINE_AA)
    G=cv2.GaussianBlur(G,(0,0),1.5);f,_,_=face_tex((.3,.25,.22),(.05,.05,.05),(.3,.2,.2),style='bald');finish('stalker',v,H,m,None,f,G,eye_tex((.2,.2,.2)),1.98,{'h':1.98,'pts':{'lamp':lp}})
def num(G):
    M=np.zeros(G.shape[:2],np.uint8);cv2.putText(M,'3',(215,250),cv2.FONT_HERSHEY_DUPLEX,3.2,255,12,cv2.LINE_AA);M=M[...,None]/255.
    return (G*(1-M)+np.array([.18,.3,.3])*M).copy()
def ghost_pool():   # soaked child in an old gym uniform
    v,H=base('female',{'child':.9,'young':.1},have([('head/head-fat-decr',.5)]));m=Mesh();hm=Mesh();yw=H[0][1];y0=v[:13380,1].min();sk=(.50,.60,.62);m.skin=sk
    body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(1,1,1),True);body_part(m,v,hand+fore>.55,np.array(sk)*.9);body_part(m,v,(leg>.6)&(v[:,1]<yw-3.0),lambda p:np.array(sk)*np.clip(.55+.4*(p[:,1:2]-y0)/3,0,1));eyes(m,v)
    tg=v[15328:18002];cr=tg[np.abs(tg[:,0])<.12][:,1].min();p,q,w=garment(v,(hand<.05)&(fore<.97)&(head<.05)&(neck<.6)&((v[:,1]>cr-.2)|(arm>.5)),.12,.08,4,2);_t=w[:,[6,7,8,9,10,11]].sum(1)<.4;p[_t,1]=np.maximum(p[_t,1],cr+.15);p=clamp_arm(p,w,H,.35,True);c=np.tile([.46,.56,.55],(len(p),1));t=w[:,[6,7,9,10]].sum(1);c[t>.5]=[.10,.25,.24];c*=(.85+.4*noise3(p,3,3))[:,None];xx=.42*np.ptp(v[:13380,0]);U=lambda p:guv(p,-xx,xx,yw-1.6,H[3][1]+.5);m.add(p,U(p),w,c,quads(q));cone(m,Surf(p[t<.4],0,H[1][2]),cr+.3,cr-.35,.03,(.40,.5,.49),.4,6,uvf=U,out=.07,rag=.05,wr=0)
    p,q,w=garment(v,(leg+W[:,0]>.5)&(v[:,1]<yw+.1)&(v[:,1]>yw-3.6)&(arm<.05),.05,.05,4,4);m.add(p,np.tile(WHITE,(len(p),1)),w,np.array([.07,.19,.19])*(1+.3*noise3(p,3,4))[:,None],quads(q))
    st=dict(bob);st['len']=lambda p,c,s,r:(.74 if p[2]>c[2]-.12*s and abs(p[0])<.5*s else 1.5)*s*r.uniform(.75,1.15);st['mess']=.08;st['vol']=.7;hair(hm,v,st,(.13,.17,.17),230)
    f,X,dy=face_tex(sk,(.02,.03,.03),(.22,.27,.33),.4,0,.75);G=fabric((1,1,1),7);G=num(G)
    for k in range(50): x=int(rng.integers(0,512));cv2.line(G,(x,int(rng.integers(0,300))),(x,512),(.7,.74,.74),int(rng.integers(1,5)),cv2.LINE_AA)
    finish('g_pool',v,H,m,hm,f,G,eye_tex((.75,.8,.8),(.62,.70,.70),.18),1.42,{'h':1.42})
def ghost_plaster():   # art-room figure whose plaster face has no features
    v,H=base('female',{'young':1.},have([('head/head-oval',.6)]));hs=(head>.6)&(np.arange(len(v))<13380);h=v[hs];c=(h.max(0)+h.min(0))/2;fr=(v[:,2]>c[2]+.1)&(head>.5)
    from scipy.spatial import cKDTree
    # flatten features toward a smooth egg
    d=v[fr]-c;ax=np.array([.80,1.18,1.02])*1.0;l=np.linalg.norm(d/ax,axis=1)[:,None];egg=c+d/l*1.0;k=np.clip((v[fr][:,2]-c[2]-.1)/.35,0,1)[:,None];v[fr]=v[fr]*(1-k)+egg*k
    m=Mesh();yw=H[0][1];y0=v[:13380,1].min();pl=(.80,.78,.73);m.skin=pl;body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(1,1,1),True)
    body_part(m,v,hand+fore>.5,lambda p:np.array(pl)*(.85+.25*noise3(p,9,1))[:,None]);body_part(m,v,(leg>.6)&(v[:,1]<yw-3.4),np.array(pl)*.85)
    p,q,w=garment(v,(hand<.05)&(fore<.97)&(head<.05)&(neck<.6)&((v[:,1]>yw-.1)|(arm>.5)),.13,.1,4,2);_t=w[:,[6,7,8,9,10,11]].sum(1)<.4;p[_t,1]=np.maximum(p[_t,1],yw+.35);p=clamp_arm(p,w,H,.05,True);n=noise3(p,4,3);c0=np.tile([.30,.30,.27],(len(p),1))*(1+.2*n)[:,None]
    cols=np.array([[.55,.10,.07],[.08,.16,.42],[.60,.44,.06],[.08,.3,.16]])
    def splat(p,c):
        for i in range(26): z=p[rng.integers(len(p))];r=rng.uniform(.08,.35);c[np.linalg.norm(p-z,axis=1)<r]=cols[i%4]
        return c
    m.add(p,guv(p,-3,3,yw-1,H[3][1]+.5),w,splat(p,c0),quads(q))
    tw=w[:,[6,7,8,9,10,11]].sum(1);cone(m,Surf(p[tw<.4],0,H[1][2]),yw+.62,yw-4.4,.95,lambda P:splat(P,np.tile([.30,.30,.27],(len(P),1))*(1+.2*noise3(P,4,3))[:,None]),.7,22,52,.13,8,0,.05,.10,wr=0)
    f,X,dy=face_tex(pl,(.8,.78,.73),pl,0,0,-.2,style='bald');f=np.ones_like(f)*np.array(pl)*(1+.05*cv2.resize(rng.normal(size=(120,64)),(f.shape[1],f.shape[0]),interpolation=cv2.INTER_CUBIC)[...,None])
    def crack(x,y,a,l,w):
        for _ in range(int(l)):
            a+=rng.normal()*.45;x2,y2=x+np.cos(a)*9,y+np.sin(a)*9;cv2.line(f,(int(x),int(y)),(int(x2),int(y2)),(.10,.09,.08),max(1,int(w)),cv2.LINE_AA);x,y=x2,y2
            if rng.random()<.13 and w>1: crack(x,y,a+rng.choice([-1,1])*.9,l*.5,w-1)
    for _ in range(9): crack(rng.uniform(300,800),rng.uniform(700,1190),rng.uniform(0,6.3),24,4)
    # one hollow chipped spot where an eye should be
    cv2.ellipse(f,(int((1172-895)*2),int((723-52-250)*2)),(26,34),0,0,360,(.04,.03,.03),-1,cv2.LINE_AA)
    finish('g_plaster',v,H,m,None,f,fabric((1,1,1),3),eye_tex((0,0,0)),1.72,{'h':1.72})
def ghost_lib():   # librarian who hangs from the ceiling
    v,H=base('female',{'old':.75,'young':.25},have([('mouth/mouth-scale-horiz-incr',1.),('mouth/mouth-angles-up',.0)]),weight='min');m=Mesh();hm=Mesh();yw=H[0][1];y0=v[:13380,1].min();sk=(.55,.52,.45);m.skin=sk
    body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(1,1,1),True);body_part(m,v,hand+fore>.75,np.array(sk)*.85);body_part(m,v,(leg>.6)&(v[:,1]<yw-3.4)&(v[:,1]>y0+.4),(.20,.17,.16));eyes(m,v)
    p,q,w=garment(v,(hand<.3)&(head<.05)&(neck<.5)&((v[:,1]>yw-.1)|(arm+fore>.5)),.13,.09,4,2);c=np.array([.30,.07,.10])*(1+.3*noise3(p,4,3))[:,None];m.add(p,guv(p,-3,3,yw-1.2,H[3][1]+.5),w,c,quads(q))
    tw=w[:,[6,7,8,9,10,11]].sum(1);sf=Surf(p[tw<.4],0,H[1][2]);cone(m,sf,yw+.2,yw-.75,.12,(.30,.07,.10),.3,7,48,.0,9,.0,0,.10,wr=0);cone(m,sf,yw+.3,yw-4.1,.45,(.10,.10,.12),.85,18,44,.07,10,0,0,-.05,wr=0)
    shoes(m,v,(.05,.04,.04),(.03,.03,.03),.08)
    ny=H[3][1];nz=H[3][2];
    G=fabric((1,1,1),8)
    for y in range(120,480,70): cv2.circle(G,(256,y),9,(3.0,2.8,2.2),-1,cv2.LINE_AA)
    cv2.line(G,(262,60),(262,500),(.4,.4,.4),2,cv2.LINE_AA)
    # round glasses
    for s in('l','r'):
        idx=np.unique([i for f in F[f'helper-{s}-eye'] for i,_ in f]);c=v[idx].mean(0);a=np.linspace(0,2*np.pi,17);tube(m,[[c[0]+.27*np.cos(i),c[1]+.25*np.sin(i),c[2]+.33-.05*abs(np.cos(i))] for i in a],.022,bone('head'),(.55,.45,.2),5)
    st=dict(bob);st.update(k='up',g=1.,vol=.6);st['len']=lambda p,c,s,r:3.0*s*r.uniform(.7,1.1);st['mess']=.09;hair(hm,v,st,(.37,.35,.32),220)
    f,X,dy=face_tex(sk,(.12,.11,.1),(.16,.03,.03),.7,.0,.9);finish('g_lib',v,H,m,hm,f,G,eye_tex((.9,.88,.8),(.72,.66,.52),.10),1.68,{'h':1.68})
def hairtex():
    n=512;A=np.zeros((n,n));r=np.random.default_rng(1);L=np.zeros((n,n))
    for c in range(4):
        for k in range(75):
            x0=c*128+r.uniform(10,118);amp=r.uniform(-7,7);end=int(n*(r.uniform(.72,1) if k>25 else 1));br=r.uniform(.45,1);pts=[]
            for y in range(0,end+1,8):
                t=y/n;xc=c*128+64;pts.append([xc+(x0-xc)*(1-.35*t**2)+amp*np.sin(t*4+k),y])
            p=np.int32(np.array(pts)*16);w=int(r.choice([1,2,2,3]));cv2.polylines(A,[p],False,1.,w+1,cv2.LINE_AA,4);cv2.polylines(L,[p],False,br,w,cv2.LINE_AA,4)
    A[:,:]=np.clip(A,0,1);L=np.where(L>.1,L,.4);im=np.dstack([L*255]*3+[A*255]).astype(np.uint8);cv2.imwrite('../img/hair.png',im)
todo=(sys.argv[1:] or ['girl','boy','stalker','pool','plaster','lib','hair','guard']) if __name__=='__main__' else []
if todo:
    import hero2
if 'girl' in todo: hero2.hero('girl','female',(.40,.10,.14),(.13,.17,.27),(.74,.72,.70),pony,(.33,.225,.17),(.91,.735,.635),(.78,.42,.40),(.22,.12,.07),have(EX),1.48,(.86,.83,.78),(.80,.80,.78))
if 'boy' in todo: hero2.hero('boy','male',(.12,.24,.36),(.16,.155,.15),(.20,.22,.27),short,(.26,.19,.15),(.87,.69,.58),(.68,.41,.37),(.18,.10,.06),have(EX),1.50,(.86,.62,.18),(.30,.31,.33))
if 'guard' in todo: hero2.guard()
if 'stalker' in todo: stalker()
if 'pool' in todo: ghost_pool()
if 'plaster' in todo: ghost_plaster()
if 'lib' in todo: ghost_lib()
if 'hair' in todo: hairtex()
