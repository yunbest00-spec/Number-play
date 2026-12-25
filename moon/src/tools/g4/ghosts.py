# the ghosts, one after the other: python3 ghosts.py mask pool ...
from lib import *
import lib
LO=(.01,.01)
class FaceMap:
    """a place on the face from its place in the unfolded picture, for one shape of the face"""
    def __init__(s,v,ref=None):
        U={}
        for f in F['body']:
            for i,t in f:
                if i not in U: U[i]=(VT[t][0]*1400,(1-VT[t][1])*1400-723)
        s.ids=np.array([i for i,(x,d) in U.items() if 1080<x<1400 and abs(d)<175 and head[i]+neck[i]>.4]);s.q=np.array([U[i] for i in s.ids]);s.p=v[s.ids];s.n=normals(v,Tbody)[s.ids];s.t=cKDTree(s.q)
    def __call__(s,x,d,o=0.):
        dd,ii=s.t.query([x,d],k=6);w=1/(dd+.35)**2;w/=w.sum();n=s.n[ii].T@w;n/=np.linalg.norm(n);return s.p[ii].T@w+n*o,n
def grin(D,T_,v,v2,hw=100,rise=34,pw=1.7,open=(12,38),shut=(2.6,3.4),n=16,L=(9,8),col=(.50,.45,.32),seed=2,o=.030,cx=1273,jag=.35,dark=(.004,.002,.003),gap=.14,tw=1.):
    """a mouth from ear to ear: a dark band on the skin that opens with the jaw, with a row of teeth on either side"""
    a,b=FaceMap(v),FaceMap(v2);r=np.random.default_rng(seed);nu,nv=41,7;C=lambda u:cx-rise*abs(u)**pw;E=lambda u:np.clip(1-abs(u)**2.6,0,1)**.8;P=[];P2=[]
    for i in range(nu):
        u=-1+2*i/(nu-1);d=u*hw
        for j in range(nv):
            t=j/(nv-1);P.append(a(C(u)-shut[0]*E(u)+(shut[0]+shut[1])*E(u)*t,d,o)[0]);P2.append(b(C(u)-open[0]*E(u)+(open[0]+open[1])*E(u)*t,d,o)[0])
    q=np.array([[i*nv+j,i*nv+j+1,(i+1)*nv+j+1,(i+1)*nv+j] for i in range(nu-1) for j in range(nv-1)]);t=quads(q);P=np.array(P);nn=normals(P,t);k=np.array([a(C(-1+2*i/(nu-1)),(-1+2*i/(nu-1))*hw)[1] for i in range(nu)]).repeat(nv,0)
    if (nn*k).sum()<0: t=t[:,::-1]
    D.add(P,LO,bone('head')*.5+bone('jaw')*.5,dark,t,np.array(P2),k)
    # the band goes with the jaw below and with the head above
    W_=np.zeros((len(P),20));tv=np.tile(np.linspace(0,1,nv),nu);W_[:,B['jaw']]=tv;W_[:,B['head']]=1-tv;D.w[-1]=W_
    for up in(1,0):
        for i in range(n):
            u=((i+.5)/n*2-1)*.95;w=.95/n*(1-gap)*tw*r.uniform(.84,1.1);l=L[1-up]*(.35+.65*E(u))*(1+jag*r.uniform(-1,.8))*(1.35 if .22<abs(u)<.34 else 1);S=[]
            for fm,op in((a,shut),(b,open)):
                Q=[];e=E(u);x0=C(u)-op[0]*e if up else C(u)+op[1]*e;sg=1 if up else -1;l_=min(l,(op[0]+op[1])*e*.62+.8)
                for(tt,ww,oo)in((-.12,1.,.012),(.45,.92,.050),(.86,.62,.042),(1.,.22,.030)):
                    for s in(-1,0,1): Q.append(fm(x0+sg*l_*tt,(u+s*w*ww)*hw,o+oo-(.022 if s else 0))[0])
                S.append(np.array(Q))
            q=np.array([[a_*3+k_,a_*3+k_+1,a_*3+k_+4,a_*3+k_+3] for a_ in range(3) for k_ in range(2)]);t=quads(q);nr=a(C(u),u*hw)[1];n_=normals(S[0],t)
            if (n_@nr).sum()<0: t=t[:,::-1]
            sh=np.repeat([.40,.85,1.,.9],3)[:,None];T_.add(S[0],LO,bone('head') if up else bone('jaw'),np.array(col)*sh*r.uniform(.8,1.1),t,S[1])
def evenedge(p,q,it=14,k=.6):
    from collections import Counter
    ec=Counter(tuple(sorted((f[i],f[(i+1)%4]))) for f in q for i in range(4));nb={}
    for(a,b),n in ec.items():
        if n==1: nb.setdefault(a,[]).append(b);nb.setdefault(b,[]).append(a)
    p=p.copy()
    for _ in range(it):
        o=p.copy()
        for a,l in nb.items(): p[a]=o[a]*(1-k)+k*np.mean(o[l],0)
    return p
def shoe(P_,v,col,sole,off=.10,up=.35):
    y=v[:NB,1].min();p,q,w=wear(v,None,foot>up,lambda p:off+.04*(p[:,1]<y+.35),1,6);y0=y-.12;p[:,1]=np.maximum(p[:,1],y0);c=np.where((p[:,1]<y0+.2)[:,None],np.array(sole),np.array(col));P_.add(p,LO,w,c,quads(q));return y0
def basic(sk,cloth): return {'skin':{'map':sk+'_f.webp','nm':sk+'_n.webp','r':.52},'body':{'map':cloth,'r':.93,'nm':'cl_n.webp','ns':.32},'hair':{'map':'hr_wet.webp','r':.42,'cut':1},'eye':{'map':sk+'_e.webp','r':.10},'void':{'flat':1},'straw':{},'mask':{'map':cloth,'r':.85}}
def collar(P_,v,H,col,pic_=None,r0=.74,dr=.17,h=.34,n1=5,gap=.42,seed=0,lean=0.):
    ny,nz=H[B['neck']][1],H[B['neck']][2];P=[];n2=36
    for i in range(n1):
        t=i/(n1-1)
        for j in range(n2): a=gap+(2*np.pi-2*gap)*j/(n2-1);r=r0+dr*2*t+.05*np.sin(a*5+seed)*t;P.append([r*1.10*np.sin(a),ny+.02+h*2*t*(1-.12*np.cos(a*2))+lean*np.cos(a),nz+.12+r*np.cos(a)])
    q=np.array([[i*n2+j,i*n2+j+1,(i+1)*n2+j+1,(i+1)*n2+j] for i in range(n1-1) for j in range(n2-1)]);P_.both(P,LO,bone('chest')*.7+bone('neck')*.3,col,quads(q),k=.4)
def mk_mask():
    """the woman in the long coat. Under the red mask the mouth goes from ear to ear"""
    v,v2,H=figure('female',{'young':1.},GAUNT[:4]+two('cheek/%s-cheek-bones-incr',.5)+[('head/head-oval',.8),('chin/chin-width-decr',.6),('head/head-scale-vert-incr',.5),('nose/nose-scale-horiz-decr',.5)]+two('eyes/%s-eye-scale-incr',.9)+two('eyes/%s-eye-height2-incr',.6)+two('armslegs/%s-hand-fingers-length-incr',1.)+two('armslegs/%s-hand-fingers-diameter-decr',.8),SCREAM+[('mouth/mouth-scale-horiz-incr',1.)],weight='min',neck=.55)
    S,C,E_,M,D=Part('skin'),Part('body'),Part('eye'),Part('mask'),Part('void');D.occ=False;h_=Part('hair');sk=(.74,.70,.655);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    def bump(X,d,s,p): e=np.exp(-(((X-1176)/13)**2+((d-46)/20)**2)**1.2);return -.045*e-.03*np.exp(-((X-1238)/20)**2-((d-66)/18)**2)
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),(.42,.38,.34),bump);skin(S,v,v2,hand+fore>.80,lambda p:np.array([.40,.36,.32])*(1-.55*np.clip((H[B['handL']][1]-p[:,1:2])/1.9,0,1)));skin(C,v,v2,(leg>.6)&(v[:,1]<yw-5.)&(v[:,1]>y0+.3),(.010,.009,.011))
    eyeball(E_,v,v2,CELLS);grin(D,S,v,v2,hw=104,rise=46,n=20,L=(14,13),open=(13,27),col=(.60,.54,.40),jag=.28,gap=.10)
    f=Face(sk,3);f.eyes(.86,(.13,.075,.085),1.05,.9);f.lips((.33,.05,.06),.85,24,.6);f.nostrils();f.veins(.50,14,(.20,.13,.20));f.brows((.03,.025,.025),.82,-7);f.mul(f.g(1262,72,30,22)*.42,(.66,.55,.55));f.folds(.22);f.scalp((.02,.018,.02),1100)
    # the skin is dark along the cut
    u=f.d/104;cx=1273-46*np.clip(u,0,1.1)**1.7;m=np.exp(-((f.X-cx)/6.5)**2)*(u<1.05);f.mix(m,(.16,.05,.06),.85);f.h-=m*1.4
    for k in range(16,104,7):
        a=np.exp(-((f.d-k-.6*(f.X-cx)*.12)/.75)**2)*(np.abs(f.X-cx)<8.5);f.mix(a,(.05,.03,.035),.8);f.h+=a*.9
    P_f,P_n,P_e=f.done(),f.normal(),eyepic(['pin','pin'],seed=5)
    # ---- the coat
    bx=(-3.1,3.1,y0+.35,ny+.35);cl=Cloth(bx,4,col=(.60,.545,.46));cl.damp(.30,(.30,.27,.25));cl.spots(34,(.33,.28,.22),.55,(10,70));cl.drips(50,(.40,.36,.31),.40,(0,.4),(80,360),(2,7))
    for bk in(0,): cl.line((.10,ny),(.14,y0),(.20,.17,.14),3,0,.9);cl.line((.16,ny),(.20,y0),(.75,.69,.58),2,0,.4)
    for i in range(5):
        for s in(-.42,.66): cl.dot((s,yw+3.0-i*.82),9,(.10,.08,.07));cl.dot((s+.02,yw+3.02-i*.82),3,(.30,.26,.22))
    cl.line((0,ny),(0,y0),(.22,.18,.15),3,1,.9)
    cv=(1,1,1);sel=(hand<.30)&(head<.05)&(neck<.5)&((v[:,1]>yw-.1)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.15),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.10,5,keep=np.clip(1-tw*1.3,0,1))
    for s in 'LR': p=rings(p,w,H,s,.10,ord(s))
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+.78,y0+.55,.95,28,120,.05,.26,8,3,-.10,legw=.80);dress(C,rp,rq,rw,cl)
    belt=[sf.at(yw+.95,a,.12+.02*np.sin(a*5)) for a in np.linspace(0,2*np.pi,45)];tube(C,belt,.13,bone('spine')*.5+bone('hips')*.5,(.16,.13,.10),8);tube(C,[sf.at(yw+.95,.05,.16),sf.at(yw+.55,.10,.26),sf.at(yw-.5,.14,.42),sf.at(yw-1.7,.10,.50)],(.12,.13,.12,.10),bone('hips'),(.16,.13,.10),6);tube(C,[sf.at(yw+.95,-.05,.16),sf.at(yw+.5,-.12,.24),sf.at(yw-.9,-.16,.42)],(.12,.12,.10),bone('hips'),(.15,.12,.095),6)
    collar(C,v,H,(.27,.235,.18),r0=.78,dr=.19,h=.46);shoe(C,v,(.012,.010,.011),(.008,.008,.008),.07)
    # scissors as long as her forearm, brown with rust
    hR=H[B['handR']];gx=hR+np.array([-.10,-1.05,.16])
    for s in(-1,1):
        a=.10*s;d=np.array([np.sin(a)*.55,-1.,.16+.05*s]);d/=np.linalg.norm(d);sd=np.array([1.,0,0]);P=[];n1=9
        for i in range(n1):
            t=i/(n1-1);w_=.13*(1-t**2.2)+.008
            for x,z in((-1,0),(0,.030),(1,0),(0,-.030)): P.append(gx+d*(3.3*t-.25)+sd*w_*x*.62+np.array([0,0,z*(1-t)+.022*s]))
        q=[[i*4+k,i*4+(k+1)%4,(i+1)*4+(k+1)%4,(i+1)*4+k] for i in range(n1-1) for k in range(4)];c=np.array([.11,.075,.052])*(1+.6*noise3(np.array(P),9,s+3))[:,None];C.add(P,LO,bone('handR'),np.clip(c,.02,1),quads(q))
        o=gx+np.array([-.16*s,.42,-.04]);tube(C,[o+np.array([.19*np.cos(k),.27*np.sin(k),0]) for k in np.linspace(0,2*np.pi,17)],.045,bone('handR'),(.030,.022,.018),6)
    # ---- the mask, a piece of its own
    U_={}
    for f_ in F['body']:
        for i_,t_ in f_: U_.setdefault(i_,(VT[t_][0]*1400,abs((1-VT[t_][1])*1400-723)))
    ins=lambda i_:i_ in U_ and head[i_]>.5 and 895<U_[i_][0]<1395 and 1201+.20*U_[i_][1]<U_[i_][0]<1348-.30*max(0,U_[i_][1]-40) and U_[i_][1]<112
    fs=[[i_ for i_,_ in f_] for f_ in F['body'] if len(f_)==4 and all(ins(i_) for i_,_ in f_)];ids=np.unique(fs);mp={a:b for b,a in enumerate(ids)};q=np.array([[mp[i_] for i_ in f_] for f_ in fs]);p=v[ids];b=border(q);p=evenedge(p,q,16)
    p=smooth(p,q,46,b,.6);p=p+normals(p,quads(q))*.13;p=smooth(p,q,6,b);wt=np.tile(bone('head'),(len(p),1));p,q,(wt,)=cc(p,q,[wt],1);yy=(p[:,1]-p[:,1].min())/np.ptp(p[:,1]);n=normals(p,quads(q));fo=np.sin(yy*np.pi*8);p=p+n*(.028*ridge(fo*.5))[:,None];c=np.array([.30,.012,.016])*(1-.38*(fo>.35))[:,None]*(1+.25*noise3(p,5,2))[:,None];c*=(1-.5*np.exp(-((yy-.42)/.16)**2-(p[:,0]/.32)**2))[:,None];M.both(p,LO,wt,c,quads(q),k=.4)
    fm=FaceMap(v)
    for s in(-1,1):
        for x in(1222,1312): tube(M,[fm(x,s*100,.10)[0],fm(1206+(x-1206)*.4,s*150,.08)[0],fm(1190,s*172,.05)[0]],.022,bone('head'),(.20,.010,.014),5)
    sol=solid_of(S,C);longhair(h_,v,H,sol,250,(7.0,9.6),7,0.,.20,(.16,.34),(.020,.018,.022),.07,.030,hl=1101)
    return [S,C,E_,M,D,h_],v,H,(P_f,P_n,P_e,cl.done()),1.86

FING=two('armslegs/%s-hand-fingers-length-incr',1.)+two('armslegs/%s-hand-fingers-diameter-decr',.8)
def socket(k=1.): return lambda X,d,s,p:-.05*k*np.exp(-(((X-1176)/13)**2+((d-46)/20)**2)**1.2)-.035*k*np.exp(-((X-1238)/20)**2-((d-66)/18)**2)
def handcol(c,H,tip=.45): return lambda p:np.array(c)*(1-tip*np.clip((H[B['handL']][1]-p[:,1:2])/1.9,0,1))*(1+.16*noise3(p,5,2))[:,None]
def nails(P_,v,col=(.06,.05,.045),L=.16):
    """long dark nails at the ends of the fingers"""
    J=joints(v)
def mk_pool():
    """the drowned girl: wet from head to foot, and her hair hides all but one eye"""
    v,v2,H=figure('female',{'child':.72,'young':.28},GAUNT+FING+two('eyes/%s-eye-scale-incr',.8)+two('armslegs/%s-lowerarm-fat-decr',1.)+two('armslegs/%s-lowerleg-fat-decr',1.),SCREAM,weight='min')
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.50,.575,.58);lin=(.20,.28,.285);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket());hc=handcol(lin,H,.5);skin(S,v,v2,(arm+hand>.55),hc);skin(S,v,v2,(leg>.6)&(v[:,1]<yw-2.4),lambda p:np.array(lin)*np.clip(.45+.55*(p[:,1:2]-y0)/3,0,1)*(1+.25*noise3(p,3.5,6))[:,None])
    eyeball(E_,v,v2,CELLS,1.02);teeth(S,v,v2,col=(.30,.30,.24));tongue(S,v,v2,(.03,.02,.03))
    f=Face(sk,8);f.eyes(.92,(.07,.09,.12),1.1,1.2);f.lips((.16,.17,.24),.9,24,.8);f.nostrils();f.veins(.62,20,(.13,.17,.30));f.tears(.55,4,(.10,.13,.16),(60,150),(2,6));f.folds(.25);f.scalp((.015,.02,.022),1098);f.mix(np.clip(f.lo*.5-.1,0,1),(.36,.45,.44),.5)
    bx=(-2.5,2.5,yw-3.1,ny+.35);cl=Cloth(bx,6,col=(.52,.60,.585));cl.drips(120,(.30,.38,.38),.55,(0,.5),(80,600),(2,9));cl.spots(26,(.30,.36,.30),.45,(12,80));M=np.zeros((cl.n,cl.n),np.uint8);x,y=cl.at(0,yw+2.75);cv2.putText(M,'3',(x-44,y+44),cv2.FONT_HERSHEY_DUPLEX,4.2,255,16,cv2.LINE_AA);cl.mix(M/255.*(.75+.2*cl.n2),(.07,.15,.16),.85);cl.mul(np.clip((.40-cl.y)/.03,0,1),(.20,.36,.36))
    sel=(hand<.05)&(fore<.60)&(head<.05)&(neck<.6)&((v[:,1]>yw-.55)|(arm>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.085),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.075,9,(1.2,.35,1.2),keep=np.clip(1.1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,.06,ord(s),('arm',))
    p=clamp_arm(p,w,H,.30,True);dress(C,p,q,w,cl);p,q,w=wear(v,None,(leg+W[:,0]>.5)&(v[:,1]<yw+.2)&(v[:,1]>yw-3.0)&(arm<.05),.06,1,3);p=folds(p,q,.05,4);dress(C,p,q,w,None,lambda p:np.array([.010,.035,.036])*(1+.3*noise3(p,3,4))[:,None])
    longhair(h_,v,H,solid_of(S,C),330,(4.2,6.6),11,0.,.74,(.11,.26),(.012,.016,.018),.045,.055,hl=1100,tips=.16,gap=(.12,.74))
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['milk','milk'],seed=2),cl.done()),1.42,dict(skin=dict(r=.30),hair=dict(r=.24),body=dict(r=.55))
def mk_lib():
    """the librarian who hangs from the ceiling: a neck that has grown, hair that falls to the floor"""
    v,v2,H=figure('female',{'old':.6,'young':.4},GAUNT+FING+[('nose/nose-hump-incr',.5)]+two('eyes/%s-eye-scale-incr',.7),SCREAM,weight='min',neck=2.1)
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.60,.575,.50);lin=(.30,.275,.21);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.2));skin(S,v,v2,hand+fore>.80,handcol(lin,H,.6));skin(S,v,v2,(leg>.6)&(v[:,1]<yw-6.2),lambda p:np.array(lin)*(.55+.2*noise3(p,4,1))[:,None])
    eyeball(E_,v,v2,CELLS,1.03);grin(D,S,v,v2,hw=74,rise=20,n=16,L=(13,12),open=(12,34),shut=(1.4,1.8),col=(.42,.36,.22),jag=.4)
    f=Face(sk,21);f.eyes(.95,(.10,.07,.06),1.1,1.1);f.lips((.30,.20,.18),.35,24,1.);f.nostrils();f.folds(.95);f.veins(.45,18,(.22,.16,.20));f.brows((.10,.09,.08),.5,4);f.scalp((.05,.045,.04),1084);f.mix(np.clip(f.lo*.6-.15,0,1),(.42,.36,.24),.5)
    f.mix(np.exp(-((f.X-(1273-20*np.clip(f.d/74,0,1.1)**1.7))/4.5)**2)*(f.d<76),(.12,.06,.06),.7)
    bx=(-3.0,3.0,yw-5.6,ny+.35);cl=Cloth(bx,9,col=(.25,.115,.115));cl.spots(30,(.12,.07,.06),.6,(10,80));cl.line((.0,ny),(.0,yw-.9),(.07,.04,.04),4,0,.9)
    for i in range(6): cl.dot((.10,yw+3.4-i*.72),9,(.40,.35,.24));cl.dot((.10,yw+3.4-i*.72),4,(.16,.13,.09))
    kn=np.sin(np.mgrid[0:cl.n,0:cl.n][1]*.52)*.5+.5;cl.mul(kn*.35,(.45,.45,.45));cl.im[int((1-(yw-.75-bx[2])/(bx[3]-bx[2]))*cl.n):]=np.array([.085,.085,.10])*(1+.10*cl.n2[int((1-(yw-.75-bx[2])/(bx[3]-bx[2]))*cl.n):])[...,None];cl.damp(.10,(.4,.4,.4))
    sel=(hand<.3)&(head<.05)&(neck<.4)&((v[:,1]>yw-.7)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.11),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.08,4,keep=np.clip(1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,.09,ord(s))
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw-.1,yw-5.4,-.16,20,72,-.06,.05,5,2,0,legw=.92,e=1.);dress(C,rp,rq,rw,cl)
    for s in 'lr':
        ix=G(f'helper-{s}-eye');c=v[ix].mean(0);c2=v2[ix].mean(0);a=np.linspace(0,2*np.pi,23);tube(C,[[c[0]+.27*np.cos(i),c[1]+.25*np.sin(i),c[2]+.34-.05*abs(np.cos(i))] for i in a],.020,bone('head'),(.20,.15,.05),5)
    longhair(h_,v,H,solid_of(S,C),230,(5.5,9.0),5,0.,.30,(.14,.30),(.10,.095,.085),.06,.045,hl=1088,g=(0,1.,0),hb=1.,free=True,tips=.2)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['white','pin'],seed=4),cl.done()),1.86,dict(skin=dict(r=.6))
def mk_cook():
    """the woman from the kitchen: the cap has slipped over her eyes, the gloves reach to the elbow"""
    v,v2,H=figure('female',{'old':.45,'young':.55},GAUNT[:5]+FING+[('head/head-rectangular',.6),('chin/chin-height-incr',.5)],SCREAM+[('mouth/mouth-scale-horiz-incr',.6)],weight='min',neck=.5)
    S,C,E_,D,M,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('mask'),Part('hair');D.occ=False;sk=(.62,.61,.545);lin=(.32,.31,.25);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    hz_=v[(head>.6)&(np.arange(len(v))<NB)];cz_=(hz_[:,2].max()+hz_[:,2].min())/2;ye_=FaceMap(v)(1183,0)[0][1];skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9)&(v[:,1]<ye_+.16+.42*np.clip((cz_+.5-v[:,2])/1.0,0,1)),lin,socket(1.1));skin(S,v,v2,(arm>.55)&(fore+hand<.6),lambda p:np.array(lin)*(.8+.3*noise3(p,4,4))[:,None])
    grin(D,S,v,v2,hw=88,rise=30,n=18,L=(12,12),open=(14,34),shut=(2.6,3.0),col=(.50,.44,.27),jag=.34)
    f=Face(sk,31);f.eyes(.98,(.04,.03,.03),1.35,1.2);f.lips((.22,.15,.14),.8,24,1.);f.nostrils();f.folds(.8);f.veins(.5,18,(.20,.20,.16));f.tears(.95,6,(.02,.016,.014),(90,170),(2.5,6.5),1176,20,46);f.mix(np.exp(-((f.X-(1273-30*np.clip(f.d/88,0,1.1)**1.7))/6)**2)*(f.d<90),(.10,.055,.05),.8);f.scalp((.03,.03,.03),1090)
    # rubber gloves, too long for any hand
    gl=wear(v,None,(hand+fore>.52),lambda p:np.full(len(p),.075),0,2,('body',));p,q,w=gl;p=folds(p,q,.05,8,(1.4,1.8,1.4),(3,8));C.both(p,LO,w,np.array([.30,.060,.050])*(1+.35*noise3(p,3,7))[:,None]*(1-.55*np.clip((H[B['handL']][1]-.6-p[:,1:2])/1.6,0,1)),quads(q),k=.35)
    for s in 'LR':
        a,b=H[B['fore'+s]],H[B['hand'+s]];d=(b-a)/np.linalg.norm(b-a);o=a+d*.20;u=np.cross(d,[0,0,1]);u/=np.linalg.norm(u);t=np.cross(d,u);tube(C,[o+(u*np.cos(k)+t*np.sin(k))*.46+d*.05*np.sin(3*k) for k in np.linspace(0,2*np.pi,21)],.045,bone('fore'+s),(.26,.05,.04),6)
    bx=(-3.2,3.2,y0+.6,ny+.35);cl=Cloth(bx,12,col=(.70,.70,.655));cl.spots(46,(.40,.34,.22),.5,(10,80));cl.drips(60,(.36,.29,.17),.5,(.15,.55),(60,420),(2,8));cl.damp(.24,(.40,.37,.28))
    sel=(hand<.05)&(fore<.55)&(head<.05)&(neck<.5)&((v[:,1]>yw-.1)|(arm>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.16),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.10,3,keep=np.clip(1.1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,.10,ord(s),('arm',))
    p=clamp_arm(p,w,H,.10,True);dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+.8,y0+1.3,.70,24,112,.05,.20,8,5,0,legw=.70);dress(C,rp,rq,rw,cl,(.80,.80,.76))
    # the apron: stiff, wet, never washed
    ap=Part('body');ax=Cloth(bx,15,col=(.60,.60,.54));BP=[];n1,n2=30,25
    for i in range(n1):
        t=i/(n1-1);y=ny-.95-(ny-.95-(y0+1.9))*t;wd=(.80+.62*min(1,t*4.2)**.8)
        for j in range(n2):
            a=(j/(n2-1)-.5)*2*wd*(1 if t<.25 else 1.02);yy=max(y,yw+.9) if y>yw+.9 else yw+.9;rr=(sf(yy,a) if y>yw+.9 else np.interp(1,[0,1],[0,sf(yw+.8,a)]))+.16+(.70*max(0,(yw+.8-y)/(yw+.8-(y0+1.3)))**1.25 if y<yw+.8 else 0)+.10+.05*np.sin(a*6+t*4)*min(1,t*2);BP.append([sf.cx+rr*np.sin(a),y,sf.cz+rr*np.cos(a)])
    BP=np.array(BP);q=np.array([[a*n2+b,(a+1)*n2+b,(a+1)*n2+b+1,a*n2+b+1] for a in range(n1-1) for b in range(n2-1)]);nm=normals(BP,quads(q));q=q if nm[:,2].mean()>0 else q[:,::-1];k_=np.clip((yw+.8-BP[:,1])/6,0,1)[:,None];tt=np.clip(.5+BP[:,0:1]*.5,0,1);wa=np.where(BP[:,1:2]>yw+.8,bone('spine')*.5+bone('chest')*.5,bone('hips'))*(1-k_*.7)+k_*.7*(tt*bone('thighL')+(1-tt)*bone('thighR'))
    stn=np.clip(noise3(BP*[1,.6,1],1.6,9)*2.4+.25+.55*np.clip((yw+1.5-BP[:,1])/5,0,1)*(.6+.8*noise3(BP,2.6,4)),0,1)[:,None]*.90;col=np.array([.30,.30,.235])*(1-stn)+np.array([.060,.036,.016])*stn;C.both(BP,LO,wa,col*(1+.16*noise3(BP,7,3))[:,None],quads(q),k=.4)
    tube(C,[sf.at(yw+.92,a,.17) for a in np.linspace(0,2*np.pi,41)],.075,bone('spine')*.5+bone('hips')*.5,(.30,.30,.25),6)
    for s in(-1,1): tube(C,[[s*.62,ny-1.0,sf.at(ny-1.2,s*.5,.18)[2]],[s*.60,ny-.2,H[3][2]+.75],[s*.45,ny+.12,H[3][2]+.05],[0,ny+.05,H[3][2]-.62]],.055,bone('chest'),(.32,.32,.27),6)
    skin(C,v,v2,(leg>.6)&(v[:,1]<yw-4.)&(v[:,1]>y0+.3),(.04,.04,.038));shoe(C,v,(.36,.36,.32),(.10,.10,.09),.13,.10)
    # the cap: it covers the eyes
    h=v[(head>.6)&(np.arange(len(v))<NB)];c=(h.max(0)+h.min(0))/2;R=(h.max(0)-h.min(0))/2;fm=FaceMap(v);ye=fm(1183,0)[0][1];yb=ye+.42;P=[];n1,n2=22,60;rg=np.random.default_rng(3);bp=rg.normal(size=(5,n2));bp=np.array([np.convolve(np.concatenate([b[-3:],b,b[:3]]),np.ones(7)/7,'valid') for b in bp])
    for i in range(n1):
        t=i/(n1-1);ph=.02+t*1.56
        for j in range(n2):
            a=2*np.pi*j/n2;fr=.5+.5*np.cos(a);yl=ye*fr+yb*(1-fr)-.10*(1-fr);top=h[:,1].max()+.13;y=top-(top-yl)*(1-np.cos(ph))/(1-np.cos(1.58));puff=1.055+(.075+.07*np.cos(a-2.6))*np.sin(ph*1.9)+.05*bp[i%5,j]*np.sin(ph*2)+.034*np.sin(a*19+1.7*np.sin(a*3))*np.clip((ph-.75)/.5,0,1)-(.075 if i>=n1-2 else 0);ang=np.array([np.sin(a),np.cos(a)]);k=np.sin(min(ph,1.57))**.85;P.append([c[0]+R[0]*k*puff*ang[0],y,c[2]-.06+R[2]*k*(puff-.045)*ang[1]])
    P=np.array(P);q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+(j+1)%n2,i*n2+(j+1)%n2] for i in range(n1-1) for j in range(n2)]);nn=normals(P,quads(q));q=q if ((P-c)*nn).sum()>0 else q[:,::-1];cc_=np.array([.300,.295,.255])*(1+.22*noise3(P,4,6)-.30*np.clip(np.sin(np.arctan2(P[:,0]-c[0],P[:,2]-c[2])*19),0,1)*np.clip((ye+1.5-P[:,1])/1.2,0,1))[:,None];stn=np.clip(noise3(P,1.7,8)*2.4+.25,0,1)[:,None]*.75;C.both(P,LO,bone('head'),cc_*(1-stn)+np.array([.085,.060,.030])*stn,quads(q),k=.25)
    tube(C,[P[(n1-1)*n2+j%n2] for j in range(n2+1)],.045,bone('head'),(.17,.165,.14),6)
    longhair(h_,v,H,solid_of(S,C),130,(1.8,4.4),5,0.,.0,(.07,.16),(.05,.048,.045),.05,.10,hl=1080,pick_=lambda p,c,s:p[1]<c[1]+.10*s,tips=.15)
    return [S,C,D,h_],v,H,(f.done(),f.normal(),eyepic('black'),cl.done()),1.92,dict(body=dict(r=.62))
def mk_curtain():
    """the leading lady: a doll's face that has been dropped and glued"""
    v,v2,H=figure('female',{'young':1.},GAUNT[:2]+FING+[('head/head-oval',.8),('chin/chin-width-decr',.7),('nose/nose-scale-horiz-decr',.7),('nose/nose-scale-vert-decr',.3),('mouth/mouth-scale-horiz-decr',.6)]+two('eyes/%s-eye-scale-incr',1.4)+two('eyes/%s-eye-height2-incr',.9),SCREAM,weight='min',neck=.45)
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.86,.845,.80);lin=(.60,.58,.50);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(.5));gc=lambda p:np.array(lin)*(1+.10*noise3(p,5,1))[:,None]
    skin(S,v,v2,hand+fore>.62,gc)
    for s in 'LR':   # joints of a puppet
        for k,rr in(('fore',.40),('hand',.26)):
            a=H[B[k+s]];b=H[B['hand'+s]] if k=='fore' else a+(H[B['hand'+s]]-H[B['fore'+s]])*.3;d=(b-a)/np.linalg.norm(b-a);u=np.cross(d,[0,0,1]);u/=np.linalg.norm(u);t=np.cross(d,u)
            for z in(-.07,.07): tube(C,[a+d*z+(u*np.cos(k_)+t*np.sin(k_))*rr for k_ in np.linspace(0,2*np.pi,19)],.022,bone(k+s),(.035,.03,.03),5)
    eyeball(E_,v,v2,CELLS,1.05);grin(D,S,v,v2,hw=70,rise=36,n=18,L=(10,9),open=(12,32),shut=(1.0,1.3),col=(.66,.63,.55),jag=.05,gap=.06)
    f=Face(sk,41);f.im[...]=np.array(sk)*(1+.02*f.lo+.012*f.mid)[...,None];f.h*=.25;f.eyes(.72,(.05,.03,.04),.82,.75);f.tears(.96,6,(.02,.015,.018),(50,150),(2.2,6.5),1180,14,46);f.lips((.42,.02,.035),1.,13,.2);f.nostrils(.5)
    ck=np.exp(-(((f.X-1212)/17)**2+((f.d-64)/17)**2)**2);f.mix(ck,(.62,.10,.12),.62);f.mix(np.exp(-((f.X-(1273-36*np.clip(f.d/70,0,1.1)**1.7))/2.2)**2)*(f.d<71),(.40,.02,.035),.95);f.brows((.03,.02,.02),.9,-3,60,1.3,1136,(3,6),(22,52))
    f.cracks(0);f.cracks(5,1.,(.03,.022,.022),4.2,seeds=[(1105,30),(1105,30),(1105,30),(1300,-40),(1110,28)]);f.scalp((.02,.014,.014),1090)
    bx=(-4.2,4.2,y0+.05,ny+.35);cl=Cloth(bx,18,col=(.40,.045,.065));cl.spots(40,(.20,.03,.04),.6,(10,90));cl.damp(.20,(.35,.30,.32));cl.spots(20,(.52,.16,.14),.35,(6,50))
    for y in np.linspace(ny-.9,yw+1.2,8): cl.line((-.55,y),(.55,y),(.62,.47,.20),3,0,.8)
    sel=(hand<.05)&(fore<.35)&(head<.05)&(neck<.4)&((v[:,1]>yw-.1)|(arm>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.11),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.05,6,keep=np.clip(1-tw,0,1))
    for s in 'LR':   # puffed sleeves with deep pleats
        a,b=H[B['arm'+s]],H[B['fore'+s]];d=(b-a)/np.linalg.norm(b-a);t=(p-a)@d/np.linalg.norm(b-a);r_=p-a-np.outer((p-a)@d,d);l=np.linalg.norm(r_,axis=1).clip(.05);an=np.arctan2(r_[:,0],r_[:,2]);m=w[:,[B['arm'+s]]].sum(1)*np.exp(-((t-.38)/.30)**2);p=p+(r_/l[:,None])*(m*(.34+.09*np.sin(an*11)))[:,None]
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+.85,y0+.06,2.15,30,160,.06,.52,11,9,-.06,legw=.55,e=1.05);dress(C,rp,rq,rw,cl);rp,rq,rw,rs=robe(sf,yw+.88,yw-2.6,1.55,16,140,.10,.40,13,4,-.16,legw=.40,e=.9);dress(C,rp,rq,rw,cl,(.62,.60,.60))
    tube(C,[sf.at(yw+1.0,a,.12) for a in np.linspace(0,2*np.pi,41)],.10,bone('spine')*.5+bone('hips')*.5,(.24,.16,.05),7)
    nz=H[B['neck']][2];P=[];n2=192;n1=6
    for i in range(n1):
        for j in range(n2): a=2*np.pi*j/n2;t=i/(n1-1);r_=.56+.86*t;wv=.13*np.sin(a*26)*(t+.10);P.append([r_*np.sin(a),ny+.05+.05*t+wv-.20*np.cos(a)*t+.05*np.sin(a*3),nz+.12+r_*np.cos(a)*.98])
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+(j+1)%n2,i*n2+(j+1)%n2] for i in range(n1-1) for j in range(n2)]);P=np.array(P);C.both(P,LO,bone('chest')*.6+bone('neck')*.4,np.array([.52,.49,.40])*(1+.12*noise3(P,4,3))[:,None],quads(q),k=.6)
    longhair(h_,v,H,solid_of(S),260,(2.7,3.0),5,0.,1.,(.12,.24),(.012,.009,.010),.09,.010,hl=1100,fringe=(1.0,1.18),tips=.85)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['black','black'],seed=2),cl.done()),1.80,dict(skin=dict(r=.26),body=dict(r=.80))

def mk_plaster():
    """the art room's best piece: a woman of plaster. Half of the head has broken away, and it is empty"""
    v,v2,H=figure('female',{'young':1.},FING+[('head/head-oval',.7),('nose/nose-greek-incr',.8),('chin/chin-width-decr',.3),('head/head-fat-decr',.5)]+two('eyes/%s-eye-scale-incr',.5),SCREAM,weight='min',neck=.35)
    S,C,E_,D=Part('skin'),Part('body'),Part('eye'),Part('void');D.occ=False;sk=(.80,.785,.735);lin=(.60,.57,.49);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1];rg=np.random.default_rng(5)
    # the hole: from the left eye up to the crown. Points inside it are pressed in and turn black
    hx,hy=1122,60;hv=[]
    def hole(X,Y,nz): a=np.arctan2(Y-hy,X-hx);r=np.hypot((X-hx)/80,(Y-hy)/62);return r-(.86+.13*np.sin(a*3+1)+.10*np.sin(a*7+2)+.05*nz)
    def dent(X,d,s,p): hv.append(hole(X,d*s,1.5*noise3(p,5,3)));return X*0
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,dent,inner=(.30,.28,.24),to=np.array([0,v[(head>.6)&(np.arange(len(v))<NB)][:,1].mean(),.35]))
    hc_=v[(head>.6)&(np.arange(len(v))<NB)];hc_=(hc_.max(0)+hc_.min(0))/2;el=v[G('helper-l-eye')].mean(0);inn=(np.abs(S.uv[-1][:,0]-.01)<1e-6)&(np.linalg.norm((S.p[-1]-el)*[1,1,.6],axis=1)<.42);breakout(S,hv[0],near=inn,mid=hc_,deep=.13)
    # nothing in there but the dark, and far back in it something that looks out
    th,ph_=np.meshgrid(np.linspace(.02,np.pi-.02,17),np.linspace(0,2*np.pi,25),indexing='ij');sh=np.stack([np.sin(th)*np.sin(ph_)*.60,np.cos(th)*.98,np.sin(th)*np.cos(ph_)*.78],2).reshape(-1,3)+hc_+[0,.10,-.06];qs=np.array([[i*25+j,(i+1)*25+j,(i+1)*25+j+1,i*25+j+1] for i in range(16) for j in range(24)]);D.add(sh,LO,bone('head'),(0,0,0),quads(qs))
    pc=lambda p:np.array(lin)*(.92+.16*noise3(p,4,1)+.10*noise3(p,13,2))[:,None]*(1-.55*(np.abs(noise3(p,2.3,8))<.012))[:,None]
    skin(S,v,v2,hand+fore>.45,pc);skin(S,v,v2,(leg>.6)&(v[:,1]<yw-4.4),pc)
    teeth(S,v,v2,col=(.50,.48,.42),jag=.05,gap=.04)
    f=Face(sk,51);f.im[...]=np.array(sk)*(1+.05*f.lo+.05*f.mid+.05*f.hi)[...,None];e_=np.clip((1345-f.X)/40,.1,1)*np.clip((130-f.d)/40,.1,1)*np.clip((f.X-1096)/20,.1,1);f.h=f.h*0+(.07*f.hi+.10*f.mid)*e_;f.mul(np.exp(-((f.X-1174)/14)**2-((f.d-47)/24)**2)*.42,(.50,.48,.46));f.lips((.62,.60,.56),.4,24,.3);f.nostrils(.75);f.mul(np.exp(-((f.X-1273)/2)**2)*(f.d<25),(.2,.2,.2))
    e=((f.X-1174)/4.5)**2+((f.d-46.5)/13)**2;f.mix(np.clip((1.1-e)*4,0,1),np.array(sk)*.98)
    H_=hole(f.X,f.Y,0);rim=np.clip(1-(H_-.10)/.10,0,1)*np.clip(f.mid*.6+.5,0,1);f.mix(rim,(.94,.92,.87),.8)
    sd=[(hx+84*np.sin(a),hy+66*np.cos(a)) for a in(-1.4,-2.2,-2.9,2.9,2.2)];f.cracks(5,1.,(.03,.028,.026),4.6,seeds=sd,dep=4);f.cracks(6,.8,(.10,.09,.085),2.2);f.spots=None;f.mix(np.clip(f.lo*.7-.45,0,1),(.45,.40,.30),.45)
    bx=(-3.2,3.2,yw-5.0,ny+.35);cl=Cloth(bx,22,col=(.235,.235,.215));cl.spots(60,(.60,.58,.52),.75,(5,46),.2)
    for c in((.50,.08,.06),(.07,.14,.40),(.55,.40,.06),(.07,.27,.14)): cl.spots(9,c,.9,(6,40),.12)
    for c in((.40,.06,.05),(.06,.11,.33),(.58,.56,.50)): cl.drips(8,c,.9,(.1,.6),(60,340),(4,9))
    cl.damp(.12,(.4,.4,.38));sel=(hand<.05)&(fore<.45)&(head<.05)&(neck<.5)&((v[:,1]>yw-.1)|(arm>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.13),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.11,7,keep=np.clip(1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,.10,ord(s),('arm',))
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+.8,yw-4.7,.95,26,120,.05,.30,8,6,-.18,legw=.70);dress(C,rp,rq,rw,cl);tube(C,[sf.at(yw+.95,a,.12) for a in np.linspace(0,2*np.pi,41)],.06,bone('spine')*.5+bone('hips')*.5,(.045,.045,.04),6)
    eyeball(E_,v,v2,((0,0,1,1),(0,0,1,1)),1.05);ep=np.ones((128,128,3))*np.array([.70,.685,.64])
    # the left eye is gone with the rest
    le=E_.p[0].mean(0);E_.n-=len(E_.p[1])
    for a_ in(E_.p,E_.p2,E_.uv,E_.w,E_.c,E_.nr,E_.out,E_.t): a_.pop()
    return [S,C,E_,D],v,H,(f.done(),f.normal(1.2),ep,cl.done()),1.78,dict(skin=dict(r=.88),eye=dict(r=.8))
def mk_face():
    """she carries her head in her arms. Where it used to be there is only skin"""
    v,v2,H=figure('female',{'young':1.},GAUNT[:4]+FING+[('head/head-oval',.7)]+two('eyes/%s-eye-scale-incr',.9),SCREAM,weight='min',neck=.3)
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');K=Part('skin');D.occ=False;sk=(.70,.685,.64);lin=(.42,.40,.35);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    hs=(head>.6)&(np.arange(len(v))<NB);h=v[hs];c=(h.max(0)+h.min(0))/2
    # what is on her shoulders: an egg
    vb=v.copy();fr=(v[:,2]>c[2]-.1)&(head>.35)&(np.arange(len(v))<NB);d=v[fr]-c;ax=np.array([.80,1.18,1.0]);l=np.linalg.norm(d/ax,axis=1)[:,None];kk=np.clip((v[fr][:,2]-c[2]+.1)/.4,0,1)[:,None];vb[fr]=v[fr]*(1-kk)+(c+d/l)*kk
    dk=lambda p:np.where((np.clip((p[:,1]-(c[1]+.52*np.ptp(h[:,1])/2))/.10,0,1)+np.clip((c[2]+.10-p[:,2])/.12,0,1)*np.clip((p[:,1]-ny-.35)/.2,0,1)).clip(0,1)[:,None]>.5,np.array([.012,.010,.012]),np.array(lin)*(1+.10*noise3(p,3,2))[:,None]);skin(S,vb,vb,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),dk,None);hc=handcol(lin,H,.55);skin(S,v,v,hand+fore>.7,hc)
    bx=(-3.4,3.4,y0+.05,ny+.35);cl=Cloth(bx,31,col=(.66,.645,.59));cl.damp(.34,(.30,.27,.22));cl.spots(40,(.46,.42,.32),.5,(10,100));cl.drips(70,(.44,.40,.32),.45,(.1,.7),(80,420),(2,8));cl.line((-.5,ny+.1),(.55,yw+1.9),(.36,.33,.28),4,0,.9);cl.line((.5,ny+.1),(-.1,ny-1.4),(.36,.33,.28),4,0,.9)
    sel=(hand<.2)&(head<.05)&(neck<.6)&((v[:,1]>yw-.1)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.15),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.10,2,keep=np.clip(1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,.10,ord(s))
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+1.6,y0+.10,1.35,32,150,.05,.38,9,11,.42,legw=.50,wb='hips');dress(C,rp,rq,rw,cl)
    for s in 'LR':   # wide sleeves that hang from the arms
        a,b=H[B['fore'+s]],H[B['hand'+s]];dd=(b-a)/np.linalg.norm(b-a);u=np.cross(dd,[0,0,1]);u/=np.linalg.norm(u);t=np.cross(dd,u);P=[];n1,n2=10,30
        for i in range(n1):
            q_=i/(n1-1);rr=.36+.42*q_**1.2
            for j in range(n2): an=2*np.pi*j/n2;P.append(a+dd*(-.35+2.3*q_)+(u*np.cos(an)+t*np.sin(an))*rr*(1+.10*np.sin(an*6+s.__hash__()%5)*q_)+np.array([0,-.10*q_,-.12*q_]))
        q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+(j+1)%n2,i*n2+(j+1)%n2] for i in range(n1-1) for j in range(n2)]);P=np.array(P);nn=normals(P,quads(q));cx=np.repeat(a+dd*.8,1).reshape(1,3);q=q if ((P-cx)*nn).sum()>0 else q[:,::-1];C.both(P,LO,bone('fore'+s),np.array([.30,.285,.235])*(1+.16*noise3(P,3,3))[:,None],quads(q),k=.35)
    tube(C,[sf.at(yw+2.0,a,.13) for a in np.linspace(0,2*np.pi,37)],.09,bone('spine')*.6+bone('hips')*.4,(.30,.28,.23),6)
    sol=solid_of(S,C);longhair(h_,v,H,sol,230,(6.0,8.6),13,0.,.62,(.15,.32),(.016,.014,.017),.06,.035,hl=1096)
    # the head in her arms
    Ek=Part('eye');Dk=Part('void');cut=(head+neck>.75)&(v[:,1]>c[1]-1.55)&(np.arange(len(v))<NB);skin(K,v,v2,cut,lin,socket());eyeball(Ek,v,v2,CELLS,1.02);grin(Dk,K,v,v2,hw=78,rise=22,n=16,L=(12,11),open=(12,30),shut=(1.0,1.4),col=(.50,.46,.34),jag=.2)
    hk=Part('hair');longhair(hk,v,H,(v[cut],normals(v,Tbody)[cut]),150,(3.4,6.0),17,0.,.30,(.13,.28),(.016,.014,.017),.05,.05,hl=1096,hb=1.)
    T_=np.array([.0,H[2][1]+1.55,sf.at(H[2][1]+.35,0,.05)[2]+.62]);R=axr(np.array([1.,0,0]),-.10)@axr(np.array([0,0,1.]),.12)
    for src,dst in((K,S),(Ek,E_),(Dk,D),(hk,h_)):
        for i in range(len(src.p)):
            f_=lambda P:(P-[0,c[1],c[2]+.30])*1.02@R.T+T_
            dst.add(f_(src.p[i]),src.uv[i],np.tile(bone('chest'),(len(src.p[i]),1)),src.c[i],src.t[i]-sum(len(x) for x in src.p[:i]),f_(src.p2[i]),src.nr[i]@R.T)
    f=Face(sk,61);f.eyes(.86,(.10,.06,.07),1.05,1.);f.lips((.24,.10,.12),.7,24,.8);f.nostrils();f.veins(.5,16,(.18,.14,.22));f.tears(.8,4,(.03,.02,.025),(50,130),(2,5));f.folds(.25);f.brows((.03,.026,.026),.8,-5);f.scalp((.02,.017,.02),1096)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['pin','pin'],seed=9),cl.done()),1.74,{},{'pts':{'face':T_}}
def mk_lock():
    """a head in a locker, and far too much hair"""
    v,v2,H=figure('female',{'young':1.},GAUNT+[('head/head-oval',.6)]+two('eyes/%s-eye-scale-incr',1.5)+two('eyes/%s-eye-height2-incr',1.)+side(EXP('eye-%s-opened-up'),.6),SCREAM+[('mouth/mouth-scale-horiz-incr',1.)],weight='min')
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.585,.60,.575);lin=(.28,.30,.275);ny=H[B['neck']][1]
    skin(S,v,v2,(head+neck>.85)&(v[:,1]>ny+.25),lin,socket());eyeball(E_,v,v2,CELLS,1.03);grin(D,S,v,v2,hw=114,rise=64,n=26,L=(11,10),open=(10,34),shut=(3.4,4.0),col=(.56,.52,.39),jag=.10,gap=.05)
    box(C,np.array([0,ny+.30,H[3][2]+.05]),[.80,.5,.84],bone('head'),(.004,.004,.005),bev=.8)
    f=Face(sk,71);f.eyes(.95,(.05,.05,.07),1.15,1.1);f.lips((.16,.09,.11),.6,24,.8);f.nostrils();f.veins(.6,20,(.12,.14,.22));f.folds(.5);u=np.clip(f.d/114,0,1.1);f.mix(np.exp(-((f.X-(1273-64*u**1.7))/7)**2)*(f.d<116),(.10,.06,.07),.85);f.brows((.02,.02,.022),.6,-9);f.scalp((.012,.012,.014),1100)
    longhair(h_,v,H,(v[(head+neck>.5)&(np.arange(len(v))<NB)],normals(v,Tbody)[(head+neck>.5)&(np.arange(len(v))<NB)]),300,(8.0,12.5),19,0.,.24,(.16,.34),(.013,.013,.016),.06,.055,hl=1100,hb=1.,tips=.22,curl=.05)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['pin','pin'],seed=12),np.ones((64,64,3))),1.60
def mk_leg():
    """the man who wants his leg back"""
    v,v2,H=figure('male',{'old':.75,'young':.25},GAUNT+FING+[('nose/nose-hump-incr',.8),('chin/chin-prominent-incr',.5)]+two('eyes/%s-eye-scale-incr',.5)+two('armslegs/%s-hand-scale-incr',.5),SCREAM+[('chin/chin-jaw-drop-incr',.5)],weight='min',muscle='min',neck=.5)
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.50,.50,.42);lin=(.21,.21,.145);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1];lost=fsum(['thighR','shinR','footR'])
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-1.6),lin,socket(1.4));hc=handcol(lin,H,.7);skin(S,v,v2,hand+fore>.42,hc);skin(S,v,v2,(fsum(['footL','shinL'])>.6)&(v[:,1]<yw-4.6),lambda p:np.array(lin)*np.clip(.35+.65*(p[:,1:2]-y0)/3,0,1)*(1+.3*noise3(p,4,6))[:,None])
    eyeball(E_,v,v2,CELLS,1.0);teeth(S,v,v2,n=(9,8),ln=(.19,.17),col=(.26,.20,.09),gap=.36,jag=.8);tongue(S,v,v2,(.05,.02,.02))
    f=Face(sk,81);f.eyes(1.,(.05,.04,.03),1.25,1.25);f.lips((.17,.10,.08),.8,24,1.);f.nostrils();f.folds(1.);f.veins(.55,20,(.15,.13,.10));f.brows((.06,.055,.05),.9,3,140,4.5,1150,(6,13));f.scalp((.045,.04,.036),1076);f.mix(np.clip(f.lo*.8-.2,0,1),(.24,.19,.12),.6)
    st=np.clip((f.X-1284)/14,0,1)*np.clip((150-f.d)/20,0,1)*np.clip((1380-f.X)/20,0,1)+np.exp(-((f.X-1254)/5)**2)*(f.d<34);f.mul(st*np.clip(f.hi*.8+.35,0,1)*.75,(.25,.24,.24))
    bx=(-3.4,3.4,y0+1.0,ny+.4);cl=Cloth(bx,41,col=(.47,.44,.36));cl.damp(.42,(.26,.22,.17));cl.spots(60,(.22,.18,.12),.6,(8,90));cl.drips(60,(.25,.21,.15),.5,(0,.7),(60,360),(3,10));wv=np.sin(np.mgrid[0:cl.n,0:cl.n][0]*.9)*.5+.5;cl.mul(wv*.22,(.5,.48,.44))
    sel=(hand<.05)&(fore<.70)&(head<.05)&(neck<.4)&((v[:,1]>yw-.4)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.20),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.16,3,keep=np.clip(1.1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,.14,ord(s))
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+.8,yw-1.7,.42,14,110,.05,.20,9,2,-.75,legw=.45);dress(C,rp,rq,rw,cl)
    p,q,w=wear(v,None,(leg+W[:,0]>.5)&(v[:,1]<yw+.3)&(v[:,1]>y0+2.0)&(arm<.05)&~((lost>.5)&(v[:,1]<yw-2.8)),lambda p:np.full(len(p),.26),1,5);p=folds(p,q,.15,9);r_=w[:,[15,16,17]].sum(1)>.5;c=np.array([H[15][0],yw-2.95,H[15][2]]);k=np.clip((yw-1.5-p[:,1])/1.35,0,1)*r_;tw_=k*2.2;x,z=p[:,0]-c[0],p[:,2]-c[2];X=np.cos(tw_)*x-np.sin(tw_)*z;Z=np.sin(tw_)*x+np.cos(tw_)*z;kk=1-.90*k**1.8;p=np.where(r_[:,None],np.stack([c[0]+X*kk,p[:,1],c[2]+Z*kk],1),p);dress(C,p,q,w,cl)
    # the empty leg is tied off with straw rope, and the ends hang down
    for i in range(3): tube(C,[[c[0]+.17*np.cos(a),c[1]+.16+i*.085+.02*np.sin(a*3),c[2]+.17*np.sin(a)] for a in np.linspace(0,2*np.pi,15)],.048,bone('thighR'),(.20,.15,.07),6)
    for dx,dz,L_ in((.10,.12,.9),(-.08,.05,.65),(.02,-.10,1.1)): tube(C,[c+[dx*.3,.05,dz*.3],c+[dx,-.3,dz],c+[dx*1.6,-L_,dz*1.5]],(.05,.045,.02),bone('thighR'),(.18,.135,.065),5)
    hd=Skull(v);tube(C,[(lambda z:hd.c+z[2]*(z[0]+.07))(hd.rad(hd.c+np.array([np.sin(a),.50,np.cos(a)]))) for a in np.linspace(0,2*np.pi,37)],.075,bone('head'),(.22,.20,.14),6)
    longhair(h_,v,H,solid_of(S,C),230,(2.8,5.6),23,0.,.55,(.08,.22),(.050,.045,.040),.07,.13,hl=1080,tips=.12)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(1.2),eyepic(['yellow','milk'],seed=15),cl.done()),1.80,dict(skin=dict(r=.7),hair=dict(r=.75))

def mk_stalker():
    """a guardian post that walks: an old carved face on the shoulders of a drowned man, a cape of straw, hands like shovels"""
    v,v2,H=figure('male',{'young':.5,'old':.5},two('armslegs/%s-hand-scale-incr',1.)+two('armslegs/%s-hand-fingers-length-incr',.8)+two('armslegs/%s-lowerarm-scale-vert-incr',.6),[],muscle='max',weight='average',curl=1.0)
    S,C,E_,D,h_,Z=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair'),Part('straw');D.occ=False;yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1];nz=H[B['neck']][2]
    fl=np.array([.155,.150,.125]);hc=lambda p:fl*(1-.70*np.clip((H[B['handL']][1]-.3-p[:,1:2])/1.9,0,1))*(1+.30*noise3(p,5,2))[:,None];skin(C,v,v,hand+fore>.62,hc);skin(C,v,v,(head+neck>.6)&(v[:,1]<ny+1.2),fl*.4)
    bx=(-4.4,4.4,y0+.5,ny+.6);cl=Cloth(bx,51,col=(.205,.185,.150));cl.damp(.55,(.30,.28,.26));cl.spots(70,(.13,.115,.09),.28,(20,130));cl.drips(120,(.09,.082,.068),.45,(0,.7),(120,620),(3,12));cl.spots(60,(.115,.090,.060),.5,(3,22),.62)
    sel=(hand<.4)&(head<.05)&((v[:,1]>yw-.2)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.26),1,5);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.16,3,keep=np.clip(1.1-tw,0,1))
    for s in 'LR': p=rings(p,w,H,s,.19,ord(s))
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+.6,y0+1.0,1.55,20,110,.10,.42,8,7,-1.1,gap=.10,legw=.72,e=1.15);dress(C,rp,rq,rw,cl)
    for i in range(3): tube(C,[sf.at(yw+.62+i*.13,a,.20+.03*np.sin(a*4+i)) for a in np.linspace(0,2*np.pi,49)],.075,bone('hips')*.6+bone('spine')*.4,np.array([.115,.085,.040])*(1-.12*i),6)
    p,q,w=wear(v,None,(leg+W[:,0]>.5)&(v[:,1]<yw)&(v[:,1]>y0+.5)&(arm<.05),lambda p:np.full(len(p),.18),0,4);C.add(p,LO,w,(.018,.017,.015),quads(q));shoe(C,v,(.022,.018,.014),(.010,.010,.010),.18)
    # ---- the face: big shapes for the net (G_), the fine ones only for the light on it (D_)
    N=1024;x=np.linspace(-1,1,N,dtype=np.float32)[None].repeat(N,0);t=np.linspace(1,-1,N,dtype=np.float32)[:,None].repeat(N,1);r=np.random.default_rng(6);ns=lambda a,b:cv2.resize(r.normal(size=(a,b)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)
    wob=ns(4,6)*.022;xx=x+wob;tt_=t+ns(6,5)*.012;X=np.abs(xx);gr=.55*ns(6,120)+.35*ns(9,300)+.25*ns(4,46);col=np.ones((N,N,3),np.float32)*np.array([.33,.30,.25],np.float32);col*=(1+.10*gr+.12*ns(9,9)+.06*ns(30,60))[...,None];G_=np.zeros((N,N),np.float32);D_=.021*gr
    S_=lambda a,b,v_:np.clip((v_-a)/(b-a),0,1)**2*(3-2*np.clip((v_-a)/(b-a),0,1));e=lambda cx,cy,sx,sy,k=1.:np.exp(-(((xx-cx)/sx)**2+((tt_-cy)/sy)**2)**k)
    def mix(m,c,k=1.):
        nonlocal col
        m=np.clip(m*k,0,1)[...,None];col=col*(1-m)+np.array(c,np.float32)*m
    # the forehead, the cheeks, the chin
    G_+=.16*e(0,.60,.45,.16,2)+.26*e(.40,-.10,.17,.16)+.24*e(-.42,-.08,.17,.16)+.20*e(0,-.88,.26,.12)-.10*e(0,-.70,.40,.05)
    # brows like two beams that press down on the eyes, one lower than the other
    bw=np.zeros((N,N),np.float32)
    for sg,dy,ln in((-1,.015,.62),(1,-.035,.56)):
        u=(xx*sg-.035)/ln;c=.365+dy+.21*u-.10*u*u;b=np.exp(-((tt_-c)/(.078-.030*np.clip(u,0,1)))**4)*S_(0,.05,u)*S_(1.02,.90,u);G_+=.46*b*(1-.40*np.clip(u,0,1));bw=np.maximum(bw,b)
    mix(bw,(.050,.044,.038),.80);D_+=bw*.026*ns(14,160)
    # one eye is a carved ball that has split, the other only a hole
    hole=np.zeros((N,N),np.float32);cxL,cyL,cxR,cyR=.300,.150,-.300,.165
    R=np.hypot((xx-cxL)/.165,(tt_-cyL)/.128)+.03*ns(6,8);G_+=-.24*np.exp(-((R-1.42)/.22)**2)+.15*np.exp(-((R-1.10)/.13)**2)+.34*np.sqrt(np.clip(1-(R/.92)**2,0,1));mix(S_(1.0,.90,R),(.46,.43,.36),.75);mix(np.exp(-((R-.97)/.055)**2),(.030,.024,.020),.92);mix(np.exp(-((R-1.12)/.10)**2),(.17,.070,.052),.55);pu=S_(.33,.25,np.hypot((xx-cxL+.018)/.165,(tt_-cyL+.012)/.128));G_-=.55*pu;hole=np.maximum(hole,pu);mix(np.exp(-((np.hypot((xx-cxL+.018)/.165,(tt_-cyL+.012)/.128)-.40)/.07)**2),(.09,.07,.055),.8)
    R=np.hypot((xx-cxR)/.185,(tt_-cyR)/.138)+.07*ns(7,9);h_o=S_(.92,.78,R);G_+=-.20*np.exp(-((R-1.50)/.24)**2)+.20*np.exp(-((R-1.16)/.14)**2)-1.05*h_o;hole=np.maximum(hole,h_o);mix(np.exp(-((R-1.05)/.16)**2),(.040,.032,.026),.85)
    # the nose: a wedge with a broken tip
    nw=.055+.135*np.clip((.26-tt_)*2.3,0,1)**1.3;nn=np.clip(1-(X/nw)**1.7,0,1)*S_(-.150,-.105,tt_)*S_(.40,.24,tt_);G_+=.80*nn*np.clip((.42-tt_)*2.0,.25,1)-.40*e(.055,-.06,.05,.07,2)*(nn>.1);mix(e(.082,-.115,.030,.020)+e(-.082,-.118,.030,.020),(.012,.010,.009))
    # the mouth: as wide as the log, turned up at the ends
    mw=.66;q_=np.clip(X/mw,0,1.2);my=-.400+.215*q_**2.3+.012*np.sin(xx*9);mh=.150*np.clip(1-q_**2.8,0,1)**.6+.006*ns(5,24);ins=S_(-.010,.010,mh-np.abs(tt_-my))*(X<mw);lip=np.exp(-((np.abs(tt_-my)-mh-.034)/.036)**2)*S_(mw+.07,mw,X);G_+=.24*lip-.80*ins;mix(lip,(.150,.058,.045),.62);mix(ins,(.006,.005,.005));mix(np.exp(-((np.abs(tt_-my)-mh-.082)/.020)**2)*S_(mw+.06,mw,X),(.05,.042,.035),.6)
    for i in range(6): D_-=.05*np.exp(-((X-(.70+i*.045+.05*np.sin(tt_*9)))/.007)**2)*S_(-.42,-.2,tt_)*S_(.25,.0,tt_)
    # the wood has split: a few long gaps, one of them through the hole
    ck=np.zeros((N,N),np.float32)
    for x0,t0,l,wd in [(.045,1.,.64,.017),(-.40,1.,1.75,.014),(.52,.9,1.6,.011),(-.62,.5,1.3,.010),(.20,-.60,.38,.010),(-.13,-.62,.36,.009),(.31,.17,.30,.008),(.74,.4,1.2,.009)]+[(r.uniform(-.95,.95),r.uniform(-.4,1.),r.uniform(.15,.5),r.uniform(.0016,.0038)) for _ in range(30)]:
        yy=(t0-t)/l;cx=x0+.026*np.sin(yy*5+x0*9)+.010*np.sin(yy*17+x0*3);w_=wd*np.clip(yy*8,0,1)*(1-np.clip(yy,0,1))**.6*(1+.35*ns(40,3));ck=np.maximum(ck,S_(-.0035,.0035,w_-np.abs(x-cx))*(yy>0)*(yy<1))
    D_-=ck*.22;mix(ck,(.010,.008,.008),.96)
    # burnt at the top, moss and wet earth below, rot in patches, pale where the bark is gone
    ft=np.clip(ns(24,40)-.6,0,1)*1.4;mix(ft*(np.abs(t)<.8)*(1-ins)*(1-hole)*(1-bw*.8),(.50,.475,.40),.38);mix(S_(.58,.98,t+.14*x+.10*ns(7,9)),(.040,.035,.031),.90);mix(S_(.58,1.02,-t+.10*ns(8,10)),(.075,.080,.048),.80);pt=np.clip(ns(9,11)*.9-.40,0,1);mix(pt,(.115,.100,.080),.62)
    st=np.zeros((N,N),np.float32)
    for cx0,cy in((cxR,.06),(cxL,.045)):
        for i in range(8):
            cx=cx0+r.uniform(-.10,.10);l=r.uniform(.22,.80);w_=r.uniform(.004,.013);yy=(cy-t)/l;st=np.maximum(st,S_(0,.008,w_*(1-.6*yy)-np.abs(x-cx-.010*np.sin(yy*9+i)))*(yy>0)*(yy<1)*np.clip(1-yy,0,1)**.4)
    mix(st*(1-ins),(.014,.011,.010),.88);mix(hole,(.004,.004,.004))
    Gb=cv2.GaussianBlur(G_,(0,0),4.5);ao=np.clip(1+(G_-cv2.GaussianBlur(G_,(0,0),44))*1.05,.30,1.22)*np.clip(1+(G_-cv2.GaussianBlur(G_,(0,0),12))*1.1,.45,1.15);col=col*ao[...,None];col[:26,:26]=1
    fine=(G_-Gb)*.8+D_;g=cv2.GaussianBlur(fine,(0,0),.9);n=np.dstack([-cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3)*10,-cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3)*10,np.ones((N,N),np.float32)]);n/=np.linalg.norm(n,axis=2,keepdims=True);n[:26,:26]=(0,0,1)
    hd=v[(head>.9)&(np.arange(len(v))<NB)];cy=(hd[:,1].min()+hd[:,1].max())/2+.25;cz=hd[:,2].mean()+.10;RX,HY=1.24,2.50;n1,n2=112,88;P=[];U=[];rt=np.random.default_rng(12);jag=np.interp(np.linspace(0,1,n2),np.linspace(0,1,15),rt.uniform(-.34,.12,15))+rt.uniform(-.09,.05,n2)
    rad=lambda tt:RX*(1-.12*np.clip(tt-.35,0,1)-.16*np.clip(-tt-.30,0,1))
    def on(xj,tt,o=0.):
        a=xj*np.pi*.60;rr=rad(tt)+o;return np.array([rr*np.sin(a)*.97,cy+tt*HY,cz+rr*np.cos(a)*1.05]),a
    for i in range(n1):
        tt=1-2*i/(n1-1)
        for j in range(n2):
            xj=j/(n2-1)*2-1;p_,a=on(xj,tt,float(Gb[min(N-1,int((1-tt)/2*(N-1))),int((xj+1)/2*(N-1))]));p_[1]+=np.clip((tt-.80)/.20,0,1)*(jag[j]*1.5+.55*xj*.6);P.append(p_);U.append([(xj*.996+1)/2,min(.997,max(.03,(1-tt)/2))])
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);P=np.array(P);S.add(P,U,bone('head'),(1,1,1),quads(q))
    ii=np.unique(np.r_[np.arange(0,n1,10),n1-1]);jj=np.unique(np.r_[np.arange(0,n2,8),n2-1]);pi_=lambda Q:(Q-[0,cy,cz])*[.62,.995,.40]+[0,cy,cz-.12]
    Pi=pi_(P.reshape(n1,n2,3)[np.ix_(ii,jj)].reshape(-1,3));qi=np.array([[a*len(jj)+b,(a+1)*len(jj)+b,(a+1)*len(jj)+b+1,a*len(jj)+b+1] for a in range(len(ii)-1) for b in range(len(jj)-1)]);S.add(Pi,LO,bone('head'),(.010,.008,.008),quads(qi)[:,::-1])
    top_=P[:n2];in_=(top_-[0,cy,cz])*[.80,.995,.78]+[0,cy-.04,cz];tq=[[j,j+1,n2+j] for j in range(n2-1)]+[[j+1,n2+j+1,n2+j] for j in range(n2-1)];S.add(np.concatenate([top_,in_]),LO,bone('head'),np.r_[np.tile([.12,.10,.075],(n2,1)),np.tile([.012,.010,.009],(n2,1))],np.array(tq));bk=[]
    lo_=in_-[0,1.1,0];S.add(np.concatenate([in_,lo_]),LO,bone('head'),np.r_[np.tile([.030,.025,.020],(n2,1)),np.tile([.002,.002,.002],(n2,1))],np.array(tq))
    for i in range(9):
        for j in range(18): a=np.pi*.60+(np.pi*.80)*j/17;tt=1-2*i/8;bk.append([rad(tt)*.99*np.sin(a),cy+HY*(.86-1.80*i/8),cz+rad(tt)*1.04*np.cos(a)])
    q=np.array([[i*18+j,(i+1)*18+j,(i+1)*18+j+1,i*18+j+1] for i in range(8) for j in range(17)]);bk=np.array(bk);C.both(bk,LO,bone('head'),np.array([.040,.033,.026])*(1+.4*noise3(bk*[3,.3,3],4,2))[:,None],quads(q),k=.3)
    # the teeth: split pickets, driven in from above and below
    for up in(1,0):
        k=12 if up else 11;xs=[]
        for i in range(k):
            xc=((i+.5)/k*2-1)*mw*.92+rt.normal()*.008;q0=abs(xc)/mw;my_=-.400+.215*q0**2.3+.012*np.sin(xc*9);mh_=.150*max(0,1-q0**2.8)**.6;wd=mw*.92/k*2*np.pi*.60*RX*rt.uniform(.62,.86);L_=(.62-.30*q0)*rt.uniform(.62,1.22)*(.30 if rt.random()<.14 else 1);b0,a=on(xc,(my_+mh_+.030) if up else (my_-mh_-.030),-.01);ox=np.array([np.cos(a),0,-np.sin(a)]);oz=np.array([np.sin(a),0,np.cos(a)]);dn=np.array([0,-1. if up else 1.,0])+ox*rt.normal()*.13+oz*rt.uniform(-.10,.16);ro=rt.normal()*.25;ox=ox*np.cos(ro)+oz*np.sin(ro);oz=np.cross(ox,[0,1,0]);oz*=np.sign(oz@np.array([np.sin(a),0,np.cos(a)]));Q=[];cl_=[]
            tp=rt.uniform(.12,.55);sk_=rt.normal()*.25
            for u in(0,.25,.5,.75,.92,1.):
                w_=wd*.5*(1-.16*u-(1-tp)*max(0,u-.62)/.38*.8);th_=.085*(1-.55*u)
                for m in range(8): an_=m/8*2*np.pi+.39;Q.append(b0+dn*(u*L_)+ox*(np.sign(np.cos(an_))*abs(np.cos(an_))**.45*w_+sk_*wd*max(0,u-.5))+oz*np.sign(np.sin(an_))*abs(np.sin(an_))**.45*th_);cl_.append(np.array([.300,.232,.128])*(.18+.82*min(1,u*1.7))*(1-.45*abs(np.cos(an_)))*(1-.5*max(0,u-.8)*2))
            Q=np.array(Q);qq=quads(np.array([[c_*8+m,c_*8+(m+1)%8,(c_+1)*8+(m+1)%8,(c_+1)*8+m] for c_ in range(5) for m in range(8)]));qq=np.concatenate([qq,[[40,40+m+1,40+m] for m in range(1,7)]]);nn=normals(Q,qq)
            if ((Q-Q.mean(0))*nn).sum()<0: qq=qq[:,::-1]
            S.add(Q,LO,bone('head') if up else bone('head'),np.array(cl_)*rt.uniform(.55,1.05),qq)
    # an eye is still there, far back in the hole
    c,a=on(cxR,cyR,-.62);R_=.215;Q_=[];Uu=[];ax=np.array([np.sin(a)*.45,-.05,1.]);ax/=np.linalg.norm(ax);rx_=np.cross([0,1,0],ax)
    for aa in np.linspace(0,1.5,9):
        for bb in np.linspace(0,2*np.pi,21): Q_.append(c+R_*(rx_*np.sin(aa)*np.cos(bb)+np.array([0,1,0])*np.sin(aa)*np.sin(bb)+ax*np.cos(aa)));ee=np.sin(aa)*.485;Uu.append([.25+.5*ee*np.cos(bb),.5-ee*np.sin(bb)])
    E_.add(Q_,Uu,bone('head'),(.50,.47,.40),quads(np.array([[i*21+j,(i+1)*21+j,(i+1)*21+j+1,i*21+j+1] for i in range(8) for j in range(20)])))
    # a rope of twisted straw round the brow, with a few strips of old paper at the sides
    rp_=lambda a,o,y:np.array([(rad(.70)+o)*np.sin(a),cy+y*HY+.05*np.cos(a*2),cz+(rad(.70)+o)*1.05*np.cos(a)])
    for k in range(2): tube(C,[rp_(a,.20+.060*np.cos(a*24+k*np.pi),.685+.024*np.sin(a*24+k*np.pi)) for a in np.linspace(-np.pi,np.pi,157)],.085,bone('head'),(.27,.205,.10),6)
    for a in np.linspace(-2.6,2.6,22): tube(C,[rp_(a,.27,.685),rp_(a+rt.normal()*.05,.33,.685-.04),rp_(a+rt.normal()*.09,.30,.685-rt.uniform(.07,.16))],(.028,.022,.008),bone('head'),(.24,.18,.085),4)
    for a in(-1.42,-1.02,1.06,1.38):
        P=[];w0=.075;L_=rt.uniform(1.5,2.4);bs=rp_(a,.30,.67);sd=np.array([np.cos(a),0,-np.sin(a)]);ou=np.array([np.sin(a),0,np.cos(a)])
        for i in range(11):
            tt=i/10;zz=(((i//2)%2)*2-1)*(tt>.12)
            for u in(-1,1): P.append(bs+sd*(w0*u+.075*zz)+ou*(.04*(i%2)+.10*tt)+np.array([0,-L_*tt,0]))
        q=np.array([[i*2,(i+1)*2,(i+1)*2+1,i*2+1] for i in range(10)]);C.both(np.array(P),LO,bone('head'),np.repeat(np.array([[.36,.345,.285]])*np.linspace(1,.32,11)[:,None],2,0),quads(q),k=.7)
    # hair that still grows out of the crown, and a beard of straw
    sol=solid_of(S,C);tree=cKDTree(sol[0])
    def strands_(P_,roots,dirs,L,wd,col,seed,seg=11,st=.55,ms=.07,wt=None,clear=.05):
        rr=np.random.default_rng(seed)
        for p,d in zip(roots,dirs):
            p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d);l=rr.uniform(*L);s_=l/seg;Q=[];Nn=[]
            for i in range(seg+1):
                Q.append(p.copy());o=p-np.array([0,p[1],nz-.2]);o/=max(1e-6,np.linalg.norm(o));Nn.append(o);d=d*st+np.array([0,-1.,0])*(1-st)+rr.normal(size=3)*ms;d/=np.linalg.norm(d);p=p+d*s_;dd,ii=tree.query(p,k=3);ww=1/(dd+.02);ww/=ww.sum();sd=((p-sol[0][ii])*sol[1][ii]).sum(1)@ww
                if dd[0]<1.2 and sd<clear: a=(sol[1][ii]*ww[:,None]).sum(0);a/=max(1e-6,np.linalg.norm(a));p=p+a*(clear-sd);d=d-a*min(0,d@a)*.8
            Q=np.array(Q);w=rr.uniform(*wd);u0=int(rr.integers(0,4))/4;P=[];U=[];NN=[];Wt=[]
            for i in range(seg+1):
                tt=i/seg;dr=Q[min(i+1,seg)]-Q[max(i-1,0)];s=np.cross(dr,Nn[i]);s/=max(1e-6,np.linalg.norm(s));ww=w*(1-.55*tt)
                for u in(-.5,0,.5): P.append(Q[i]+s*ww*u+Nn[i]*(ww*.12 if u==0 else 0));U.append([u0+.25*(u*.94+.5),tt]);NN.append(Nn[i]+s*u*1.1);Wt.append(wt(Q[i]) if callable(wt) else wt)
            q=np.array([[i*3+k,i*3+k+1,i*3+k+4,i*3+k+3] for i in range(seg) for k in range(2)]);NN=np.array(NN);NN/=np.linalg.norm(NN,axis=1)[:,None];P_.add(P,U,np.array(Wt),np.array(col)*rr.uniform(.55,1.5)*np.repeat(np.linspace(1.,.55,seg+1),3)[:,None],quads(q),None,NN)
    rr=np.random.default_rng(8);an=np.r_[rr.uniform(1.36,2*np.pi-1.36,330),np.array([-1.16,-1.05,1.0,1.2])];an=np.where(an>np.pi,an-2*np.pi,an);strands_(h_,[[(rad(.78)-.02)*np.sin(a),cy+HY*rr.uniform(.60,.84),cz+(rad(.78)-.02)*1.04*np.cos(a)] for a in an],[[np.sin(a)*1.1,.35,np.cos(a)*1.1] for a in an],(2.6,8.2),(.07,.16),(.013,.012,.0115),9,9,.50,.09,lambda p:(lambda k:k*bone('head')+(1-k)*bone('chest'))(np.clip((p[1]-(ny-.4))/1.8,0,1)),.06)
    an=rr.uniform(-1.25,1.25,90);strands_(Z,[[(RX-.10)*np.sin(a),cy-HY*.93+rr.uniform(-.05,.12),cz+(RX-.02)*1.05*np.cos(a)] for a in an],[[np.sin(a)*.5,-1,np.cos(a)*.6] for a in an],(1.0,2.6),(.07,.16),(.115,.085,.038),10,8,.5,.12,bone('head'),.05)
    # the cape: four rows of straw from the collar down over the shoulders
    for i,(rw_,y_,n_,L_) in enumerate(((.0,0,150,(3.0,4.6)),(.55,-.35,150,(3.4,5.0)),(1.1,-.72,170,(3.6,5.6)),(1.6,-1.25,150,(3.6,5.4)))):
        an=np.linspace(-np.pi,np.pi,n_,endpoint=False)+rr.uniform(-.03,.03,n_);an=an[np.abs(an)>(.42 if i<2 else .55)];rt_=[];dr_=[]
        for a in an: g_=np.array([(.80+rw_*1.35)*np.sin(a)*1.15,ny+.30+y_+rr.uniform(-.1,.1),nz+.05+(.80+rw_*.72)*np.cos(a)]);rt_.append(g_);dr_.append([np.sin(a)*1.6,-.35,np.cos(a)*1.2])
        strands_(Z,rt_,dr_,L_,(.12,.26),np.array([.150,.110,.048])*(1-.10*i),20+i,7,.60,.085,lambda p:(lambda k,s,g:(1-k)*bone('chest')+k*(g*bone('armL' if p[0]>0 else 'armR')+(1-g)*bone('chest')))(np.clip((abs(p[0])-1.35)/.7,0,1),0,.72),.10)
    tube(C,[[.98*np.sin(a)*1.12,ny+.32+.05*np.sin(a*3),nz+.06+.98*np.cos(a)] for a in np.linspace(.35,2*np.pi-.35,41)],.11,bone('chest'),(.125,.092,.042),7)
    lp=sf.at(H[2][1]+1.10,.30,.16)
    return [S,C,E_,h_,Z],v,H,(col,n*.5+.5,eyepic(['pin','pin'],seed=22),cl.done()),2.12,dict(skin=dict(r=.86),hair=dict(r=.7),straw=dict(map='hr_wet.webp',r=.95,cut=1)),{'pts':{'lamp':lp}},cy+HY*.9

def mk_blink():
    """the schoolgirl who is nearer each time one looks. She has no mouth, until the last step"""
    v,v2,H=figure('female',{'child':.40,'young':.60},GAUNT[:5]+FING+[('head/head-oval',.7),('chin/chin-width-decr',.6),('mouth/mouth-scale-horiz-decr',1.),('mouth/mouth-scale-vert-decr',1.)]+two('eyes/%s-eye-scale-incr',1.35)+two('eyes/%s-eye-height2-incr',.8),SCREAM+[('mouth/mouth-scale-horiz-incr',1.),('chin/chin-jaw-drop-incr',.6)],weight='min',neck=.30)
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.70,.70,.665);lin=(.40,.40,.355);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.1));skin(S,v,v2,hand+fore>.82,handcol(lin,H,.75));skin(C,v,v2,(leg>.6)&(v[:,1]<yw-2.4)&(v[:,1]>y0+.25),lambda p:np.array([.012,.011,.013])*(1+.3*noise3(p,5,3))[:,None]);eyeball(E_,v,v2,CELLS,1.03)
    grin(D,S,v,v2,hw=66,rise=2,n=13,L=(9,8),open=(26,50),shut=(.15,.15),col=(.34,.31,.24),jag=.5,gap=.30,pw=2.2)
    f=Face(sk,91);f.eyes(.98,(.05,.045,.06),1.25,1.2);f.nostrils(.7);f.veins(.60,22,(.16,.16,.26));f.tears(.95,7,(.012,.010,.013),(70,170),(2.5,7),1178,16,46);f.brows((.03,.028,.028),.5,-6);f.scalp((.012,.011,.013),1100);f.mix(np.exp(-((f.X-1273)/12)**2-(f.d/40)**2),np.array(sk)*.93,.92);f.mix(np.exp(-((f.X-1273)/1.4)**2)*np.clip((60-f.d)/14,0,1),(.20,.17,.17),.62)
    bx=(-2.8,2.8,yw-1.0,ny+.40);cl=Cloth(bx,61,col=(.060,.066,.085));t=(bx[3]-(yw+1.0))/(bx[3]-bx[2]);y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2
    vv=np.clip((.075*(1-y/(t*.86))-np.abs(x-.5)*1.0+.012)/.006,0,1)*(x<1);cl.mix(vv,(.58,.58,.54));lp=np.clip((.022-np.abs(np.abs(x-.5)-.095*(1-y/(t*.90))-.022))/.004,0,1)*(x<1)*(y<t*.92);cl.mix(lp,(.036,.040,.054),.9);cl.mix(np.clip((.0022-np.abs(np.abs(x-.5)-.095*(1-y/(t*.90))-.045))/.0012,0,1)*(x<1)*(y<t*.92),(.012,.012,.016),.9)
    cl.line((0,yw+1.1),(0,bx[2]),(.012,.012,.016),4,0,.9)
    for i in range(3): cl.dot((.10,yw+.75-i*.62),9,(.30,.25,.12));cl.dot((.10,yw+.76-i*.62),4,(.10,.08,.04))
    for i in range(3): cl.line((-.95-i*.03,yw+2.4+i*.05),(-.62-i*.03,yw+2.45+i*.05),(.42,.40,.34),6-2*i,0,.75)
    cl.damp(.10,(.45,.45,.45));cl.spots(34,(.13,.12,.105),.45,(8,60));cl.drips(40,(.028,.030,.038),.6,(.1,.6),(60,300),(2,8))
    sel=(hand<.20)&(head<.05)&(neck<.5)&((v[:,1]>yw-.75)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.13),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.07,5,keep=np.clip(1-tw*1.2,0,1))
    for sd in 'LR': p=rings(p,w,H,sd,.10,ord(sd))
    dress(C,p,q,w,cl);sf=Surf(p[tw<.4],0,H[1][2]);rp,rq,rw,rs=robe(sf,yw+.25,yw-3.05,.62,13,144,-.02,.19,34,4,.10,legw=.72,e=1.);dress(C,rp,rq,rw,None,lambda p:np.array([.062,.066,.078])*(1+.35*noise3(p*[1,.5,1],3,3)-.5*((np.sin(p[:,1]*6.3)>.80)|(np.sin(np.arctan2(p[:,0],p[:,2])*20)>.88)))[:,None])
    # a ribbon that has come undone, white indoor shoes
    c=np.array([0,ny-.62,sf.at(ny-.62,0,.24)[2]])
    for sg in(-1,1): tube(C,[c,c+[sg*.26,.13,.05],c+[sg*.44,.02,.03],c+[sg*.25,-.10,.05],c],.055,bone('chest'),(.17,.022,.028),6);tube(C,[c,c+[sg*.10,-.45,.06],c+[sg*(.20+.06*sg),-1.0-.35*(sg>0),.02]],(.07,.075,.045),bone('chest'),(.15,.020,.026),6)
    collar(C,v,H,(.52,.52,.48),r0=.60,dr=.13,h=.20,gap=.30);shoe(C,v,(.42,.42,.385),(.16,.15,.13),.10,.42)
    longhair(h_,v,H,solid_of(S,C),300,(5.4,7.6),27,.10,.46,(.12,.27),(.012,.011,.013),.06,.030,hl=1101,tips=.34)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic('black'),cl.done()),1.55,dict(hair=dict(r=.36))
def mk_runner():
    """the last runner: the mouth has never closed since the race"""
    v,v2,H=figure('female',{'child':.46,'young':.54},GAUNT+FING[:0]+two('eyes/%s-eye-scale-incr',1.1)+two('eyes/%s-eye-height2-incr',1.)+two('armslegs/%s-lowerleg-fat-decr',1.)+two('armslegs/%s-lowerarm-fat-decr',1.),SCREAM+[('chin/chin-jaw-drop-incr',1.)],weight='min',neck=.25)
    v=v+.62*(v2-v);S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.60,.595,.54);lin=(.29,.285,.235);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    mud=lambda p:np.array(lin)*(1+.22*noise3(p,3.2,4))[:,None]*(1-.62*np.clip(noise3(p,1.5,8)*1.4+.55*np.clip((y0+4.2-p[:,1])/4,0,1),0,1))[:,None]
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.2));skin(S,v,v2,(arm+hand>.5),lambda p:mud(p)*(1-.55*np.clip((H[B['handL']][1]-p[:,1:2])/1.9,0,1)));skin(S,v,v2,(leg>.6)&(v[:,1]<yw-1.5),mud)
    eyeball(E_,v,v2,CELLS,1.04);teeth(S,v,v2,col=(.42,.38,.27),jag=.3);tongue(S,v,v2,(.05,.018,.022))
    f=Face(sk,101);f.eyes(.95,(.07,.05,.055),1.15,1.2);f.lips((.12,.07,.08),.85,24,1.);f.nostrils();f.veins(.72,24,(.20,.13,.18));f.folds(.45);f.tears(.45,5,(.10,.08,.06),(60,150),(2,6));f.brows((.03,.026,.024),.75,-9);f.scalp((.016,.014,.014),1092);f.spots=None;f.mix(np.clip(f.lo*.8-.35,0,1),(.24,.19,.12),.7)
    bx=(-2.5,2.5,yw-1.4,ny+.35);cl=Cloth(bx,71,col=(.60,.585,.53));y=cl.y
    cl.spots(40,(.30,.23,.14),.6,(8,90));cl.drips(60,(.36,.29,.20),.5,(.0,.5),(80,420),(2,8));cl.damp(.34,(.52,.42,.30))
    for bk in(0,1):
        a,b=cl.at(-.72,yw+3.15,bk),cl.at(.72,yw+1.75,bk);x0,x1=sorted((a[0],b[0]));cv2.rectangle(cl.im,(x0,a[1]),(x1,b[1]),(.70,.68,.60),-1);cv2.rectangle(cl.im,(x0,a[1]),(x1,b[1]),(.20,.05,.045),5);M=np.zeros((cl.n,cl.n),np.uint8);cv2.putText(M,'4',((x0+x1)//2-46,b[1]-22),cv2.FONT_HERSHEY_DUPLEX,4.6,255,20,cv2.LINE_AA);cl.mix(M/255.*(.8+.2*cl.n2),(.045,.035,.035),.92)
        for q_ in((x0+9,a[1]+9),(x1-9,a[1]+9),(x0+9,b[1]-9),(x1-9,b[1]-9)): cv2.circle(cl.im,q_,4,(.12,.11,.10),-1,cv2.LINE_AA)
    cl.spots(20,(.20,.14,.08),.55,(5,40),.3)
    sel=(hand<.05)&(fore<.30)&(head<.05)&(neck<.6)&((v[:,1]>yw-.6)|(arm>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.10),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.085,9,(1.2,.4,1.2),keep=np.clip(1.1-tw,0,1))
    for sd in 'LR': p=rings(p,w,H,sd,.06,ord(sd),('arm',))
    p=clamp_arm(p,w,H,.42,True);dress(C,p,q,w,cl);n0=C.n
    for sd in 'LR':   # red ends of the sleeves
        a,b=H[B['arm'+sd]],H[B['fore'+sd]];d=(b-a)/np.linalg.norm(b-a);m=(w[:,B['arm'+sd]]>.5);tt=(p-a)@d;e=tt[m].max();rr=np.array([p[m][np.abs(tt[m]-e)<.35].mean(0)]);c=rr[0];u=np.cross(d,[0,0,1]);u/=np.linalg.norm(u);g=np.cross(d,u);R_=np.linalg.norm((p[m][np.abs(tt[m]-e)<.2]-c)-np.outer((p[m][np.abs(tt[m]-e)<.2]-c)@d,d),axis=1).mean();tube(C,[c+(u*np.cos(k)+g*np.sin(k))*(R_+.02)+d*(e-(c-a)@d-.05) for k in np.linspace(0,2*np.pi,25)],.06,bone('arm'+sd),(.24,.026,.026),6)
    p,q,w=wear(v,None,(leg+W[:,0]>.5)&(v[:,1]<yw+.3)&(v[:,1]>yw-2.1)&(arm<.05),.13,1,3);p=folds(p,q,.10,4);dress(C,p,q,w,None,lambda p:np.array([.15,.020,.022])*(1+.3*noise3(p,3,4)-.4*np.clip(noise3(p,1.6,6),0,1))[:,None])
    # one shoe is lost
    y=v[:NB,1].min();p,q,w=wear(v,None,(foot>.42)&(v[:,0]>0),lambda p:.09+.04*(p[:,1]<y+.35),1,6);p[:,1]=np.maximum(p[:,1],y-.10);C.add(p,LO,w,np.where((p[:,1]<y+.1)[:,None],np.array([.12,.11,.09]),np.array([.40,.385,.34])*(1-.5*np.clip(noise3(p,3,3)+.2,0,1))[:,None]),quads(q))
    # the headband of the red team, its ends hang down her back
    hd=Skull(v)
    for j in range(4): tube(C,[(lambda z:hd.c+z[2]*(z[0]+.085))(hd.rad(hd.c+np.array([np.sin(a),.46+.075*j+.05*np.cos(a),np.cos(a)]))) for a in np.linspace(0,2*np.pi,41)],.052,bone('head'),np.array([.26,.020,.022])*(1-.12*(j%2)),5)
    c=(lambda z:hd.c+z[2]*(z[0]+.14))(hd.rad(hd.c+np.array([0,.48,-1.])))
    for sg in(-1,1): tube(C,[c,c+[sg*.22,-.5,-.18],c+[sg*.30,-1.5,-.16],c+[sg*.52,-2.7-.4*sg,-.10]],(.10,.13,.13,.09),bone('head')*.55+bone('chest')*.45,(.23,.018,.020),5)
    longhair(h_,v,H,solid_of(S,C),240,(1.3,3.4),33,.2,.34,(.08,.19),(.016,.014,.014),.05,.13,hl=1092,tips=.10)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(1.1),eyepic(['pin','pin'],seed=31),cl.done()),1.50,dict(skin=dict(r=.46),hair=dict(r=.4))
def mk_tag():
    """he counts with his hands before his face, but there is no face. Only an open collar, and hair that hangs out of it"""
    v,v2,H=figure('male',{'child':.55,'young':.45},FING,[],weight='min')
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;lin=(.30,.315,.28);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1];nz=H[B['neck']][2]
    skin(S,v,v2,hand+fore>.80,handcol(lin,H,.80))
    bx=(-2.7,2.7,yw-1.0,ny+.45);cl=Cloth(bx,81,col=(.125,.265,.205));x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2;x=x%1;cl.line((0,ny+.4),(0,bx[2]),(.50,.50,.45),7,0,.85);cl.line((0,ny+.4),(0,bx[2]),(.09,.09,.08),2,0,.9)
    a,b=cl.at(.38,yw+2.55),cl.at(1.02,yw+2.18);cv2.rectangle(cl.im,a,b,(.52,.51,.45),-1)
    for i,(p0,p1) in enumerate((((.50,2.46),(.50,2.27)),((.50,2.36),(.60,2.36)),((.68,2.46),(.68,2.27)),((.76,2.45),(.90,2.45)),((.83,2.45),(.77,2.27)),((.83,2.45),(.90,2.27)))): cl.line((p0[0],yw+p0[1]),(p1[0],yw+p1[1]),(.05,.05,.05),3,0,.9)
    cl.spots(46,(.070,.12,.095),.6,(10,90));cl.drips(80,(.070,.13,.105),.55,(0,.5),(80,500),(3,10));cl.spots(30,(.20,.17,.11),.45,(4,40));cl.damp(.22,(.45,.45,.42))
    sel=(hand<.20)&(head<.30)&(neck<.97)&((v[:,1]>yw-.7)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.15),1,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.10,5,keep=np.clip(1.1-tw,0,1))
    for sd in 'LR': p=rings(p,w,H,sd,.13,ord(sd))
    dress(C,p,q,w,cl)
    for sd in 'LR':   # two white stripes down each sleeve and each leg
        a,b,c=H[B['arm'+sd]],H[B['fore'+sd]],H[B['hand'+sd]];sg=1 if sd=='L' else -1
    p2_,q2,w2=wear(v,None,(leg+W[:,0]>.5)&(v[:,1]<yw+.3)&(v[:,1]>y0+.75)&(arm<.05),.16,1,4);p2_=folds(p2_,q2,.13,9);cx=lambda p:np.where(p[:,0]>0,H[13][0],H[16][0]);side_=lambda p:np.abs(np.arctan2(p[:,2]-H[13][2],np.sign(p[:,0])*(p[:,0]-cx(p))));dress(C,p2_,q2,w2,None,lambda p:np.where(((np.abs(side_(p)-.16)<.085)|(np.abs(side_(p)+.0)<.0))[:,None],np.array([.46,.46,.41]),np.array([.018,.056,.036]))*(1+.25*noise3(p,3,4)-.55*np.clip(noise3(p,1.4,6)+.6*np.clip((y0+2.2-p[:,1])/2,0,1),0,1))[:,None]);shoe(C,v,(.40,.40,.365),(.14,.13,.11),.10,.42)
    # the collar stands open, and it is quite dark inside
    collar(C,v,H,(.018,.056,.036),r0=.66,dr=.10,h=.42,gap=.16)
    for hh,rr in((.06,.70),(.90,.80)): tube(C,[[rr*1.10*np.sin(a),ny+hh*(1-.12*np.cos(a*2)),nz+.12+rr*np.cos(a)] for a in np.linspace(.16,2*np.pi-.16,41)],.045,bone('chest')*.7+bone('neck')*.3,(.46,.46,.41),5)
    P=[[0,ny+.20,nz+.10]]+[[.80*1.10*np.sin(a),ny+.50,nz+.12+.80*np.cos(a)] for a in np.linspace(0,2*np.pi,33)[:-1]];D.add(P,LO,bone('chest')*.7+bone('neck')*.3,(0,0,0),[[0,1+i,1+(i+1)%32] for i in range(32)]);D.add(P,LO,bone('chest')*.7+bone('neck')*.3,(0,0,0),[[0,1+(i+1)%32,1+i] for i in range(32)])
    sol=solid_of(S,C);tree=cKDTree(sol[0]);r=np.random.default_rng(14)
    for i in range(190):
        a=r.uniform(0,2*np.pi) if i%3 else r.uniform(-.8,.8);rr_=r.uniform(.12,.62);p=np.array([rr_*np.sin(a),ny+.40,nz+.12+rr_*np.cos(a)]);d=np.array([np.sin(a)*.55,1.,np.cos(a)*.55]);L_=r.uniform(2.4,4.4);seg=13;q=[];Nn=[]
        for j in range(seg+1):
            q.append(p.copy());o=np.array([np.sin(a),.02,np.cos(a)]);Nn.append(o/np.linalg.norm(o));d=d*.62+np.array([np.sin(a)*.10,-1,np.cos(a)*.10])*.34*(j>0)+r.normal(size=3)*.05;d/=np.linalg.norm(d);p=p+d*(.20 if j<4 else (L_-.8)/(seg-3));dd,ii=tree.query(p,k=3);ww=1/(dd+.02);ww/=ww.sum();s_=((p-sol[0][ii])*sol[1][ii]).sum(1)@ww
            if j>3 and dd[0]<1.1 and s_<.05: n_=(sol[1][ii]*ww[:,None]).sum(0);n_/=max(1e-6,np.linalg.norm(n_));p=p+n_*(.05-s_);d=d-n_*min(0,d@n_)*.9
        q=np.array(q);wd=r.uniform(.06,.15);u0=int(r.integers(0,4))/4;P=[];U=[];N_=[]
        for j in range(seg+1):
            t=j/seg;dr=q[min(j+1,seg)]-q[max(j-1,0)];sx=np.cross(dr,Nn[j]);sx/=max(1e-6,np.linalg.norm(sx))
            for u in(-.5,0,.5): P.append(q[j]+sx*wd*(1-.6*t)*u);U.append([u0+.25*(u*.94+.5),.10+.90*t]);n_=Nn[j]+sx*u;N_.append(n_/np.linalg.norm(n_))
        h_.add(P,U,bone('chest'),np.array([.0085,.008,.009])*r.uniform(.6,1.4),quads(np.array([[j*3+k,j*3+k+1,j*3+k+4,j*3+k+3] for j in range(seg) for k in range(2)])),None,np.array(N_))
    f=np.ones((64,64,3));return [S,C,D,h_],v,H,(f*.8,np.dstack([f[...,0]*.5,f[...,0]*.5,f[...,0]]),f[:32,:32]*.1,cl.done()),1.24,dict(skin=dict(r=.5)),None,ny+.95
def lift_(k):
    """people who stand too close in the lift. Low nets: four of them stand there at once"""
    w_=k==0;v,v2,H=figure('female' if w_ else 'male',{'young':.8,'old':.2} if w_ else {'old':.9,'young':.1},GAUNT+FING+two('eyes/%s-eye-scale-incr',1.2 if w_ else .4)+two('eyes/%s-eye-height2-incr',.9 if w_ else 0),SCREAM+[('mouth/mouth-scale-horiz-incr',1.),('chin/chin-jaw-drop-incr',1.)],weight='min',neck=.55)
    S,C,E_,D,h_=Part('skin'),Part('body'),Part('eye'),Part('void'),Part('hair');D.occ=False;sk=(.62,.615,.57) if w_ else (.53,.52,.45);lin=(.32,.315,.27) if w_ else (.235,.225,.165);yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1]
    skin(S,v,v2,(head+neck+W[:,2]>.6)&(v[:,1]>ny-.9),lin,socket(1.3));skin(S,v,v2,hand+fore>.82,handcol(lin,H,.7));eyeball(E_,v,v2,CELLS,1.04)
    if w_: grin(D,S,v,v2,hw=106,rise=56,n=22,L=(12,11),open=(13,32),shut=(4.6,5.2),col=(.58,.53,.39),jag=.16,gap=.07)
    else: grin(D,S,v,v2,hw=84,rise=-20,n=15,L=(10,10),open=(12,48),shut=(1.4,2.2),col=(.34,.28,.15),jag=.6,gap=.25)
    f=Face(sk,111+k);f.eyes(.95 if w_ else 1.,(.10,.06,.07) if w_ else (.02,.018,.018),1.1 if w_ else 1.5,1. if w_ else 1.5);f.lips((.20,.10,.11),.7,24,.9);f.nostrils();f.folds(.3 if w_ else 1.);f.veins(.55,18,(.17,.13,.20));f.brows((.03,.026,.026),.7,-8 if w_ else 4);f.scalp((.014,.013,.014) if w_ else (.10,.095,.08),1098 if w_ else 1060,1. if w_ else .35)
    if not w_: f.tears(.95,6,(.012,.011,.010),(80,170),(2.5,6.5),1176,18,46)
    u=np.clip(f.d/(106 if w_ else 84),0,1.1);f.mix(np.exp(-((f.X-(1273-(56 if w_ else -20)*u**1.7))/7)**2)*(f.d<(108 if w_ else 86)),(.12,.055,.06),.8)
    bx=(-3.1,3.1,y0+.6,ny+.4);cl=Cloth(bx,91+k,col=(.23,.225,.215) if w_ else (.115,.110,.098));cl.damp(.30,(.4,.38,.36));cl.spots(36,(.10,.10,.09),.45,(10,80));cl.drips(60,(.08,.08,.075),.45,(0,.5),(80,420),(2,8))
    if not w_:
        y=np.mgrid[0:cl.n,0:cl.n][0]/cl.n;x=(np.mgrid[0:cl.n,0:cl.n][1]+.5)/cl.n*2;t=(bx[3]-(yw+1.3))/(bx[3]-bx[2]);cl.mix(np.clip((.062*(1-y/t)-np.abs(x-.5)+.008)/.005,0,1)*(x<1)*(y<t),(.50,.49,.43));cl.mix(np.clip((.013+.010*y/t-np.abs(x-.5))/.004,0,1)*(x<1)*(y<t*1.02),(.045,.030,.030));cl.line((0,yw+1.4),(0,bx[2]),(.03,.03,.028),4,0,.9)
        for i in range(2): cl.dot((.12,yw+1.0-i*.9),8,(.03,.028,.024))
    else:
        for i in range(6): cl.dot((0,yw+3.2-i*.85),7,(.09,.085,.08))
        cl.line((0,ny),(0,y0),(.12,.115,.11),3,0,.8)
    sel=(hand<.2)&(head<.05)&(neck<.5)&((v[:,1]>yw-.7)|(arm+fore>.5));p,q,w=wear(v,None,sel,lambda p:np.full(len(p),.17),0,4);tw=w[:,[6,7,8,9,10,11]].sum(1);p,q,(w,)=cc(p,q,[w],1);tw=w[:,[6,7,8,9,10,11]].sum(1);p=folds(p,q,.10,5,keep=np.clip(1.1-tw,0,1))
    for sd in 'LR': p=rings(p,w,H,sd,.11,ord(sd))
    dress(C,p,q,w,cl,both=False);sf=Surf(p[tw<.4],0,H[1][2])
    if w_: rp,rq,rw,rs=robe(sf,yw+.4,y0+1.5,.75,16,84,.04,.24,9,5,-.2,legw=.8);dress(C,rp,rq,rw,cl);collar(C,v,H,(.22,.215,.205),r0=.60,dr=.10,h=.22,gap=.25);skin(C,v,v2,(leg>.6)&(v[:,1]<yw-5.)&(v[:,1]>y0+.3),(.02,.019,.02))
    else: p,q,w=wear(v,None,(leg+W[:,0]>.5)&(v[:,1]<yw+.3)&(v[:,1]>y0+.45)&(arm<.05),.15,1,4);p=folds(p,q,.10,9,(1.,.2,1.));dress(C,p,q,w,None,lambda p:np.array([.0135,.0128,.0112])*(1+.3*noise3(p,3,4))[:,None],both=False);collar(C,v,H,(.44,.43,.38),r0=.60,dr=.08,h=.20,gap=.22)
    shoe(C,v,(.012,.011,.010),(.008,.008,.008),.08)
    if w_: longhair(h_,v,H,solid_of(S,C),190,(4.6,7.2),41,0.,.12,(.16,.32),(.013,.012,.013),.06,.035,hl=1098,seg=11)
    else: longhair(h_,v,H,solid_of(S,C),46,(1.0,2.6),43,.4,.4,(.05,.12),(.11,.105,.09),.03,.10,hl=1062,seg=9,tips=.1)
    return [S,C,E_,D,h_],v,H,(f.done(),f.normal(),eyepic(['pin','pin'] if w_ else 'black',seed=51),cl.done()),1.72 if w_ else 1.80
def mk_lifta(): return lift_(0)
def mk_liftb(): return lift_(1)
def mk_quilt():
    """the sheet from the sick room. Nobody is under it, and yet a face presses through whenever it breathes in"""
    v,v2,H=figure('female',{'young':1.},GAUNT[:5]+[('head/head-oval',.5),('chin/chin-width-decr',.3)]+two('eyes/%s-eye-scale-incr',1.),SCREAM+[('chin/chin-jaw-drop-incr',1.),('mouth/mouth-scale-vert-incr',1.)],weight='min',neck=.35)
    C=Part('body');yw=H[0][1];y0=v[:NB,1].min();ny=H[B['neck']][1];top=v[:NB,1].max();hs=(head>.6)&(np.arange(len(v))<NB);cx,cz=0.,(v[hs][:,2].max()+v[hs][:,2].min())/2;bq=np.array([[i for i,_ in f] for f in F['body'] if len(f)==4]);ok=(head+neck+W[:,1:3].sum(1)+W[:,18:20].sum(1)+W[:,0]+leg>.5)
    def cloud(x,m): q=bq[m[bq].all(1)];p=x[q];g=np.linspace(0,1,5);a,b=np.meshgrid(g,g);a=a.ravel();b=b.ravel();return np.einsum('qkd,sk->qsd',p,np.stack([(1-a)*(1-b),a*(1-b),a*b,(1-a)*b],1)).reshape(-1,3)
    inner=np.zeros(len(v),bool);uvx={}
    for f in F['body']:
        for i,t in f: uvx[i]=VT[t][0]*1400
    for i,x in uvx.items(): inner[i]=x<890 and x>215 and False
    # rows from the crown to the floor, columns all round, close together in front
    n2=121;u=np.linspace(-1,1,n2);A=np.pi*(.50*u+.50*np.sign(u)*np.abs(u)**2.2);Y=np.r_[top+.105,top+.095,top+.06,top-.01,np.linspace(top-.11,ny+.15,54),np.linspace(ny+.05,y0+.12,48)];n1=len(Y)
    def outline(p,da=.055,dy=.045):
        """how far the body reaches at every height and in every direction"""
        a=np.arctan2(p[:,0]-cx,p[:,2]-cz);rr=np.hypot(p[:,0]-cx,p[:,2]-cz);ga=np.linspace(-np.pi,np.pi,181);gy=np.arange(y0,top+.2,.05);Z=np.zeros((len(gy),181));np.maximum.at(Z,(np.clip(((p[:,1]-y0)/.05+.5).astype(int),0,len(gy)-1),np.round((a+np.pi)/(2*np.pi)*180).astype(int)),rr);Z[:,0]=Z[:,-1]=np.maximum(Z[:,0],Z[:,-1])
        for _ in range(3): M=Z==0;K=cv2.dilate(Z.astype(np.float32),np.ones((3,3)));Z=np.where(M,K,Z)
        from scipy.ndimage import map_coordinates as mc
        return lambda y,a:mc(Z,[(y-y0)/.05,(a+np.pi)/(2*np.pi)*180],order=1,mode='nearest')
    bodyR=outline(cloud(v,ok));YY,AA=np.meshgrid(Y,A,indexing='ij');R0=bodyR(YY,AA);R0[Y>top-.02]=0
    bl=lambda Z,a,b:cv2.GaussianBlur(np.concatenate([Z[:,-21:-1],Z,Z[:,1:21]],1).astype(np.float32),(0,0),sigmaX=a,sigmaY=b,borderType=cv2.BORDER_REPLICATE)[:,20:-20]
    R0=bl(np.maximum(R0,.05),2.2,1.6)+.10;R=R0.copy()
    for i in range(1,n1): R[i]=np.maximum(R0[i],R[i-1]-(Y[i-1]-Y[i])*(.62 if Y[i]>ny+.3 else .16))   # it hangs from whatever stands out above
    R=bl(R,1.6,1.4);s_=np.clip((ny-.9-YY)/(ny-.9-y0),0,1);wv=lambda x:2*np.abs(np.sin(x/2))**1.5-1;f1=.52*wv(AA*6+.6+.5*np.sin(AA*2))+.30*wv(AA*10+1.9)+.20*np.sin(AA*15+.4);R=R+1.05*s_**1.25+.46*f1*np.minimum(1,s_*1.5)**.9+.035*noise3(np.stack([np.sin(AA)*2,YY*.8,np.cos(AA)*2],2).reshape(-1,3),2.2,4).reshape(R.shape)*np.clip((top-YY)/.6,0,1)
    pos=lambda R_:np.stack([cx+R_*np.sin(AA),YY-.10*(np.sin(AA*7+1)*.5+.5)*np.clip((s_-.8)/.2,0,1)*3.2,cz+R_*np.cos(AA)],2).reshape(-1,3)
    dm=np.sqrt(np.clip(1-((Y-(top-1.10))/1.206)**2,0,1))*np.where(Y>top-1.10,1.,0);R=np.where((Y>top-.55)[:,None],dm[:,None]*(.93+.08*np.cos(2*AA)),np.maximum(R,dm[:,None]*.90));R[0]=0
    P=pos(R);q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);t=quads(q)
    if (normals(P,t)*(P-[cx,0,cz])).sum()<0: t=t[:,::-1]
    # the face that presses through: the scream of the figure below, with cloth sucked into the eyes and the mouth
    hs2=(head+neck>.6)&(np.arange(len(v))<NB);Rf=outline(cloud(v2,hs2))(YY,AA);fm=FaceMap(v2);up_=fm(1262,0)[0];lo_=fm(1284,0)[0];my=(up_[1]+lo_[1])/2;mh=(up_[1]-lo_[1])/2;eyL,eyR=(fm(1175,sg*47)[0] for sg in(1,-1));Rf=bl(np.maximum(Rf,.3),.9,.9)+.045
    g=lambda c,w,h,k=2.:np.exp(-((((cx+R*np.sin(AA))-c[0])/w)**2+((YY-c[1])/h)**2)**(k/2))*(np.cos(AA)>.15)
    mo=g((0,my+.03),.37,mh*.98,4.);ey=g(eyL,.29,.23,3.)+g(eyR,.29,.23,3.);Rf=Rf-.62*bl(mo,.8,.8)-.30*bl(ey,.8,.8);rays=np.sin(np.arctan2(YY-my,(R*np.sin(AA)))*17)*np.exp(-((np.hypot((YY-my)/1.15,R*np.sin(AA)/.75)-1)/.30)**2)*(np.cos(AA)>.2);Rf=Rf+.020*rays
    yb,yt=fm(1330,0)[0][1]-.18,fm(1105,0)[0][1]+.05;sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1));m=sm(1.50,1.02,np.abs(AA))*sm(yb-.30,yb+.10,YY)*sm(yt+.35,yt-.05,YY);R2=R*(1-m)+Rf*m;P2=pos(R2)
    # lying: a sheet over somebody in bed. x across, y along the bed, z up
    d=cloud(v,(np.arange(len(v))<NB)&(hand+fore+arm<9));zb=d[:,2].min();gx=np.arange(-4.6,4.6,.10);gy=np.arange(y0-.6,top+.7,.10);Z=np.full((len(gy),len(gx)),zb-.02);np.maximum.at(Z,(np.clip(((d[:,1]-gy[0])/.10).round().astype(int),0,len(gy)-1),np.clip(((d[:,0]-gx[0])/.10).round().astype(int),0,len(gx)-1)),d[:,2]);Z=cv2.dilate(Z.astype(np.float32),np.ones((3,3)))
    for _ in range(26): Z=np.maximum(Z,cv2.GaussianBlur(Z,(0,0),2.2))*.6+.4*cv2.GaussianBlur(Z,(0,0),1.2)
    from scipy.ndimage import map_coordinates as mc
    X_=np.where(np.abs(AA)<1.1,np.sin(AA)*.95,np.sign(AA)*(.847+(np.abs(AA)-1.1)/(np.pi-1.1)*3.5));Yl=np.interp(YY,[Y[-1],ny,top+.1],[y0-.35,ny,top+.45]);wr=noise3(np.stack([X_*1.5,Yl*.55,X_*0],2).reshape(-1,3),1.6,8).reshape(R.shape);Zl=mc(Z,[(Yl-gy[0])/.10,(X_-gx[0])/.10],order=1,mode='nearest')+.10+.13*ridge(wr)*np.clip(np.abs(X_)/1.2,.12,1)-.55*np.clip((np.abs(X_)-3.7)/.6,0,1)**2;P3=np.stack([X_,Yl,Zl],2).reshape(-1,3)
    # colours: every shape has its own shadows
    def tone(P_,k=1.):
        pt=Part('body');pt.add(P_,LO,bone('head'),(1,1,1),t);shade([pt],rays=140,dist=2.6);return pt.ao*k
    a1=tone(P);a2=tone(P2,(1-.97*np.clip(bl(mo,1.0,1.0)*1.25,0,1)-.88*np.clip(bl(ey,1.0,1.0)*1.1,0,1)).clip(.012,1).ravel());a3=tone(P3)
    y_=(YY-y0).ravel();st=np.clip(noise3(P*[.8,.5,.8],1.0,5)*1.6-.55,0,1)*.40+np.clip((2.6-y_)/2.6,0,1)*.62*np.clip(noise3(P,1.6,7)+.8,0,1);base=np.array([.86,.855,.80])*(1-st[:,None])+np.array([.23,.20,.135])*st[:,None]
    Wb=[]
    for y,a in zip(YY.ravel(),AA.ravel()):
        kh=np.clip((y-(ny-.1))/.8,0,1);kc=np.clip((y-yw)/2.0,0,1);b=np.clip((yw+.3-y)/(yw-y0),0,1)*.72;tt=np.clip(.5+np.sin(a)*1.2,0,1);lowr=bone('hips')*(1-b)+b*(tt*bone('thighL')+(1-tt)*bone('thighR'));Wb.append(kh*bone('head')+(1-kh)*(kc*bone('chest')+(1-kc)*lowr))
    Wb=np.array(Wb);am=np.where((arm+fore+hand>.75)&(np.arange(len(v))<NB))[0];tr=cKDTree(v[am]);Q=P.copy();hy=v[am][:,1].min();Q[:,1]=np.where(Q[:,1]<hy+.8,hy+.8-(hy+.8-Q[:,1])*.22,Q[:,1]);dd,ii=tr.query(Q);k=np.exp(-(np.maximum(0,dd-.55)/.62)**2)*np.clip((ny-.2-P[:,1])/1.2,0,1);Wa=W[am][ii].copy();Wa/=Wa.sum(1,keepdims=True)
    G_=lambda K:bl(K.reshape(n1,n2),2.5,2.5).ravel();k=G_(k);Wa=np.stack([G_(Wa[:,j]) for j in range(20)],1);Wa/=Wa.sum(1,keepdims=True).clip(1e-6);Wt=Wb*(1-k[:,None])+Wa*k[:,None]
    uv=np.stack([.03+.94*(AA.ravel()+np.pi)/(2*np.pi),.03+.94*((top-YY)/(top-y0)).ravel()],1);nr=[normals(x,t) for x in(P,P2,P3)]
    for n_ in nr[:2]: n_[np.arange(n1)*n2]=n_[np.arange(n1)*n2+n2-1]=(n_[np.arange(n1)*n2]+n_[np.arange(n1)*n2+n2-1])/2
    C.add(P,uv,Wt,base,t,None,nr[0]);C.ao=a1;C.alts=[(P2,nr[1],base*a2[:,None]),(P3,nr[2],base*a3[:,None])];C.keep=1
    cl=Cloth((-1,1,0,1),121,col=(.86,.86,.83));cl.spots(30,(.62,.56,.44),.40,(20,110));cl.drips(60,(.64,.60,.50),.30,(.34,.7),(80,400),(2,8));cl.damp(.12,(.45,.42,.36))
    f=np.ones((32,32,3));return [C],v,H,(f*.5,f*.5,f*.1,cl.done()),1.72,dict(body=dict(r=.80,ns=.22)),None,top+.10
def make(k):
    ret=globals()['mk_'+k]();parts,v,H,pics,height=ret[:5];parts=[P_ for P_ in parts if P_.n];n=k if k=='stalker' else 'g_'+k;mt=basic(n,'c_'+n+'.webp')
    for t,o in(ret[5] if len(ret)>5 else {}).items(): mt.setdefault(t,{}).update(o)
    mt={t:mt[t] for t in {P_.tag for P_ in parts if P_.n}};shade([P_ for P_ in parts if not getattr(P_,'keep',0)]) if not all(getattr(P_,'keep',0) for P_ in parts) else None;save(n,parts,H,height,mt,ret[7] if len(ret)>7 else v[:NB,1].max(),ret[6] if len(ret)>6 else None,y0=min(x[:,1].min() for P_ in parts if P_.tag not in('hair','void') for x in P_.p) if k!='lock' else v[:NB,1].min())
    
    if any(P_.tag=='skin' for P_ in parts): pic(n+'_f.webp',pics[0]);pic(n+'_n.webp',pics[1],74);pic(n+'_e.webp',pics[2])
    elif any(P_.tag=='eye' for P_ in parts): pic(n+'_e.webp',pics[2])
    pic('c_'+n+'.webp',pics[3])
if __name__=='__main__':
    for k in lib._a: make(k)
