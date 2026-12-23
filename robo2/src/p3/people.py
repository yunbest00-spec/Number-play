# the people of the story. python3 p3/people.py [names]
import sys;sys.path[:0]=['p3','.']
from man import *
SKULL=[(0,.040,.262,.150,.205,2.0),(.025,.105,.306,.060,.180,2.0),(.08,.182,.345,-.060,.120,2.05),(.15,.258,.368,-.170,.060,2.1),(.24,.318,.376,-.250,.030,2.2),(.34,.365,.384,-.340,.010,2.25),(.45,.390,.392,-.415,0,2.25),(.56,.402,.398,-.455,-.01,2.2),(.68,.398,.382,-.460,-.02,2.15),(.80,.362,.330,-.420,-.03,2.1),(.90,.272,.225,-.320,-.04,2.0),(.965,.160,.105,-.200,-.045,2.0),(1.,.02,-.03,-.07,-.05,2.0)]
SKULLM=[(0,.062,.312,.120,.215,2.1),(.03,.140,.340,.030,.180,2.1),(.08,.215,.358,-.070,.120,2.15),(.15,.272,.370,-.180,.060,2.2),(.24,.318,.378,-.260,.030,2.25),(.34,.350,.386,-.345,.010,2.25),(.45,.372,.394,-.415,0,2.25),(.56,.386,.400,-.450,-.01,2.2),(.68,.384,.384,-.455,-.02,2.15),(.80,.350,.332,-.415,-.03,2.1),(.90,.264,.226,-.318,-.04,2.0),(.965,.155,.105,-.200,-.045,2.0),(1.,.02,-.03,-.07,-.05,2.0)]
SKULLD=[(a,b*k,*r) for (a,b,*r),k in zip(SKULLM,(1.35,1.22,1.13,1.08,1.04,1.02,1,1,1,1,1,1,1))]
def bones(n,H,hd,D): # D: heights and widths of the joints
    a=math.radians(D.get('arm',24));dx,dy=math.sin(a),-math.cos(a);chin=H-hd;J={'pel':(None,(0,D['hip'],0)),'spine':('pel',(0,D['waist'],0)),'chest':('spine',(0,D['chest'],0)),'neck':('chest',(0,D['neck'],-3)),'head':('neck',(0,chin+hd*.10,-2))};G={}
    for q,s in((-1,'R'),(1,'L')):
        sh=(q*D['shw'],D['sh'],-2);u,f,h=D['up'],D['fo'],D['ha'];el=(sh[0]+q*dx*u,sh[1]+dy*u,-3);wr=(el[0]+q*dx*.9*f,el[1]+dy*f*1.01,1);J['sh'+s]=('chest',sh);J['el'+s]=('sh'+s,el);J['ha'+s]=('el'+s,wr);G['sh'+s]=(el,D['ra']);G['el'+s]=(wr,D['ra']*.85);G['ha'+s]=((wr[0]+q*dx*.8*h,wr[1]+dy*h,3),D['ra']*.8)
        hp=(q*D['hpw'],D['hip']-2,0);kn=(q*(D['hpw']+2.5),D['kn'],2);an=(q*(D['hpw']+4),D['an'],-3);J['lg'+s]=('pel',hp);J['kn'+s]=('lg'+s,kn);J['an'+s]=('kn'+s,an);G['lg'+s]=(kn,D['rl']);G['kn'+s]=(an,D['rl']*.75);G['an'+s]=((an[0],3,14),D['rl']*.75)
    G['pel']=((0,D['waist'],0),D['bw']);G['spine']=((0,D['chest'],0),D['bw']);G['chest']=((0,D['neck'],-2),D['bw']);G['neck']=((0,chin+4,-2),9);G['head']=((0,H,0),24);J['tail']=('head',(0,chin+hd*.98,-hd*.36));G['tail']=((0,chin,-hd*.7),10);M=Man(n,H,J,G,hd,chin);M.D=D;return M
j=lambda M,n:np.array(M.J[n][1],np.float32)
def hand(M,s,skin,k=1.,curl=.35,glove=None,phone=0):
    w=j(M,'ha'+s);e=np.array(M.seg['ha'+s][0],np.float32);d=(e-w)/np.linalg.norm(e-w);L=np.linalg.norm(e-w);q=-1 if s=='R' else 1;fw=np.array([0,0,1],np.float32);inn=np.cross(d,fw)*(1 if s=='R' else -1);inn/=np.linalg.norm(inn);inn=inn*(1 if inn[0]*q<0 else -1)
    F=[]
    for i,(o,l) in enumerate(((.30,.46),(.10,.52),(-.10,.48),(-.28,.38))):
        a=w+d*L*.50+fw*L*o*.72;c=curl*(1+.12*i);b=a+(d*math.cos(c*.6)+inn*math.sin(c*.6))*L*l*.52;g=b+(d*math.cos(c*1.9)+inn*math.sin(c*1.9))*L*l*.52;F.append(([a,b,g],[2.25*k,2.05*k,1.6*k]))
    t0=w+d*L*.12+fw*L*.20;t1=t0+(d*.62+fw*.60+inn*.35)*L*.34;t2=t1+(d*.90+fw*.12+inn*.42)*L*.26
    def f(P):
        # palm: flat across the inner direction
        c=w+d*L*.30;Q=P-c;a,b,z=Q@d,Q@inn,Q@fw;o=np.linalg.norm(np.stack([a/(L*.36),b/(2.9*k),z/(L*.30)],-1),axis=-1);o=(o-1)*2.9*k;o=smin(o,tube(P,[w-d*2.5,w+d*L*.2],[3.5*k,3.7*k]),2.)
        for p,r in F:o=smin(o,tube(P,p,r),1.1)
        return smin(o,tube(P,[t0,t1,t2],[2.7*k,2.3*k,1.8*k]),1.8)
    m=np.minimum(w,e)-12*k;x=np.maximum(w,e)+12*k;sk=hexc(skin);gl=None if glove is None else [hexc(g) for g in glove]
    def paint(P,N):
        c=np.tile(sk,(len(P),1));t=(P-w)@d/L;tip=sm(.80,1.05,t)[:,None];c=c*(1-tip*np.array([.02,.10,.10]))
        if gl:g=t<.62+.05*np.abs(((P-w)@fw)/L);c[g]=gl[0];bk=((N@inn)<-.55)&(t<.48)&(t>.08);c[bk]=gl[1];rim=np.abs(t-(.62+.05*np.abs(((P-w)@fw)/L)))<.035;c[rim]=gl[0]*.55
        return c
    M.sdf('hand'+s,f,m,x,700,'ha'+s,paint,h=.62*k,sc=1.5)
def shoe(M,s,cols,k=1.,boot=0,style='sneaker'):
    a=j(M,'an'+s);x0,z0=a[0],a[2];q=-1 if s=='R' else 1;L=17.*k;U,S,T,A=[hexc(c) for c in cols]
    def f(P):
        P=rot(P,(x0,0,z0),'y',q*9);sole=loft(np.stack([P[...,0]-x0,P[...,2]*0+(P[...,2]),P[...,1]],-1)*np.array([1,1,1],np.float32),[(z0-11*k,6.2*k,3.2*k,3.2*k,3.4*k),(z0-4*k,7.2*k,3.2*k,3.2*k,3.4*k),(z0+6*k,7.0*k,2.9*k,3.0*k,3.3*k),(z0+15*k,8.6*k,2.9*k,2.9*k,3.3*k),(z0+22*k,7.2*k,2.8*k,2.6*k,3.6*k),(z0+26*k,3.2*k,2.0*k,1.8*k,4.4*k)],n=3.2,cap=1.2)
        up=smin(ell(P,(x0,7.6*k,z0+14*k),(7.6*k,6.0*k,11.*k)),ell(P,(x0,9.*k,z0-2*k),(6.9*k,8.5*k,9.5*k)),4.*k);up=smin(up,tube(P,[(x0,10*k,z0),(x0,(17+boot)*k,z0+.6*k)],[6.5*k,(6.4+boot*.03)*k]),3.*k);up=np.maximum(up,P[...,1]-(18.+boot)*k);tg=box(rot(P,(x0,14*k,z0+7*k),'x',38),(x0,14.5*k,z0+6.5*k),(3.2*k,6.*k,1.5*k),1.2*k);return np.minimum(np.minimum(sole,up),tg)
    def paint(P,N):
        Q=rot(P,(x0,0,z0),'y',q*9);x,y,z=Q[:,0]-x0,Q[:,1],Q[:,2]-z0;c=np.tile(U,(len(P),1));so=y<5.4*k;c[so]=S;c[(y>3.0*k)&(y<4.1*k)]=A;c[y<1.*k]=S*.45;toe=(z>17.5*k)&(y>=5.4*k)&(y<11.5*k);c[toe]=S;ln=(np.abs(z-17.5*k)<.55*k)&(y>=5.4*k);c[ln]=U*.5
        la=(np.abs(x)<4.2*k)&(z>3.5*k)&(z<17*k)&(N[:,1]>.30);c[la]=T;st=la&(np.mod(z,3.4*k)<1.35*k);c[st]=(1,1,1);sw=(np.abs(x)>4.6*k)&(y>6.4*k)&(y<14*k)&(np.abs((z-2*k)-(y-8*k)*.9)<1.9*k);c[sw]=A;co=y>(16.6+boot)*k;c[co]=T;c[(z<-7.2*k)&(y>6*k)]=A;return c
    M.sdf('shoe'+s,f,(x0-14*k,-1,z0-15*k),(x0+14*k,(24+boot)*k,z0+32*k),850,['an'+s,'kn'+s] if boot else 'an'+s,paint,h=.95*k,sc=1.15)
def limb(M,name,a,b,rs,col,w,target=500,h=1.1,paint=None,mid=None,sc=.8,**kw):
    pts=[a]+(mid or [])+[b];f=lambda P:tube(P,pts,rs,n=9);p=np.array(pts);lo,hi=p.min(0)-max(rs)-3,p.max(0)+max(rs)+3;c=hexc(col);M.sdf(name,f,lo,hi,target,w,paint or (lambda P,N:c),h=h,sc=sc,**kw)
# wrinkles near a joint: ridges across a direction
def fold(P,c,d,fr,amp,rad,ph=0):
    d=np.array(d,np.float32);d=d/np.linalg.norm(d);q=P-np.array(c,np.float32);return amp*np.exp(-(q*q).sum(-1)/(rad*rad))*np.sin((q@d)*fr+ph)
def star(x,y,cx,cy,r):a=np.arctan2(x-cx,y-cy);q=np.abs(np.mod(a+math.pi/5,2*math.pi/5)-math.pi/5);d=np.hypot(x-cx,y-cy);return d*np.cos(q-0)+d*np.sin(q)*.726-r*.42*1.0<0 if False else d<r*(.40/np.maximum(np.cos(math.pi/5-q)*.40+0,1e-3))*.0+_star(d,q,r)
def _star(d,q,r): # q: angle from the nearest tip, 0..pi/5
    i=r*.42;ax,ay=0.,r;bx,by=i*math.sin(math.pi/5),i*math.cos(math.pi/5);px,py=d*np.sin(q),d*np.cos(q);return 1e9*((bx-ax)*(py-ay)-(by-ay)*(px-ax)<0)
def starm(x,y,cx,cy,r):
    a=np.arctan2(x-cx,y-cy);q=np.abs(np.mod(a+math.pi/5,2*math.pi/5)-math.pi/5);d=np.hypot(x-cx,y-cy);i=r*.42;bx,by=i*math.sin(math.pi/5),i*math.cos(math.pi/5);px,py=d*np.sin(q),d*np.cos(q);return (bx*(py-r)-(by-r)*px)<=0
KID=dict(hip=143,waist=166,chest=198,neck=233,sh=224.5,shw=24,up=43,fo=38,ha=21,hpw=12.5,kn=81,an=16,ra=9,rl=12,bw=24)
def trunk(M,k=1.,g=0): # rows of the upper body
    D=M.D;w,c,n=D['waist'],D['chest'],D['neck'];return [(w-26,23.5*k,17*k,17*k,0),(w-12,23*k,17*k,17*k,0),(w+3,(21.-1.6*g)*k,16*k,16*k,0),(w+17,(22.6-1.*g)*k,17.5*k,16.5*k,-1),(c+6,25.6*k,19*k,17.5*k,-2),(c+18,26*k,17.5*k,17*k,-2.5),(n-5,20*k,14*k,15*k,-3),(n+3,12*k,11*k,12*k,-3)]
class Top: # upper garment: one skin over the chest and both arms
    def __init__(s,M,name,rows,hem,paint,sl=(12.2,11.6,10.6,10.2,9.6),op=None,band=4.2,cuff=.20,ln=1.,thick=2.4,tris=3600,w=None,fd=1.,sc=1.05,zb=30,h=1.25,bandw=1.3):
        D=M.D;s.M=M;s.y0=y0=hem;n=D['neck'];s.arms=[]
        for q,k in((-1,'R'),(1,'L')):
            sh,el,wr=j(M,'sh'+k),j(M,'el'+k),j(M,'ha'+k);e=wr-(wr-el)*.03 if ln>=1 else sh+(el-sh)*ln*2 if ln<=.5 else el+(wr-el)*(ln*2-1);s.arms.append((q,sh,el,wr,e))
        s.gap=(lambda y:PC(*map(np.array,zip(*sorted(op))))(np.clip(y,min(o[0] for o in op),max(o[0] for o in op))).astype(np.float32)) if op else None
        def f(P):
            o=loft(P,rows,cap=5.);o=np.maximum(o,y0-P[...,1])
            for q,sh,el,wr,e in s.arms:
                if ln<=0:o=smin(o,ell(P,sh+[-q*3,0,0],(9,8,10)),4.);continue
                if ln>.5:pts=[(q*13,sh[1]-1,-3),sh,(sh+el)/2,el,(el+wr)/2,e];r=[sl[0]*.95,*sl]
                else:pts=[(q*13,sh[1]-1,-3),sh,(sh+e)/2,e];r=[sl[0]*.95,sl[0],sl[1],sl[2]]
                t=tube(P,pts,r,n=14);t=t+fd*(fold(P,el,(q*.4,-1,.1),1.05,.75,13)+fold(P,(sh+el)/2+[0,-3,0],(q*.5,-.9,.3),.75,.45,13)+fold(P,(el+wr)/2+[0,-4,0],(-q*.3,-1,.2),.95,.55,12))
                b=np.array(pts[-2]);d=(e-b)/np.linalg.norm(e-b)
                if cuff:cl=cuff*np.linalg.norm(wr-el);cf=np.maximum(tube(P,[e-d*cl,e],[r[-1]+1.2,r[-1]+.9]),-((P-(e-d*cl*.95))@d));t=np.minimum(t,cf)
                t=np.maximum(t,(P-e)@d);o=smin(o,t,7.)
            o=o+fd*fold(P,(0,D['waist']+2,0),(0,1,.12),.72,.55,26,1.)
            if band:o=smin(o,np.maximum(loft(P,[(a,b+bandw,c+bandw,d+bandw,e) for a,b,c,d,e in rows],cap=2.),np.abs(P[...,1]-(y0+band))-band),1.)
            if op:o=smax(np.maximum(o,-(o+thick)),-np.maximum(np.abs(P[...,0])-s.gap(P[...,1]),3-P[...,2]),.8)
            return o
        lo=min(y0-3,min(a[4][1] for a in s.arms)-9);M.sdf(name,f,(-D['shw']-46-(D['up']-43),lo,-zb),(D['shw']+46+(D['up']-43),n+8,zb),tris,w or ['pel','spine','chest','shR','elR','shL','elL'],lambda P,N:paint(s,P,N),h=h,sc=sc)
        if not w:
            p=M.parts[-1];V=p['V'];dt=loft(V,rows,cap=5.);W=np.zeros((len(V),len(M.ix)),np.float32);y=V[:,1];cs=sm(D['waist']+6,D['chest']+4,y);sp=sm(D['waist']-22,D['waist']+4,y);W[:,M.ix['chest']]=cs;W[:,M.ix['spine']]=(1-cs)*sp;W[:,M.ix['pel']]=(1-cs)*(1-sp)
            for q,k in((-1,'R'),(1,'L')):
                sh,el,wr=j(M,'sh'+k),j(M,'el'+k),j(M,'ha'+k);da=tube(V,[sh,el,wr],[sl[0],sl[2],sl[4] if ln>.5 else sl[2]]);d=(el-sh)/np.linalg.norm(el-sh);wa=sm(-5.,5.,dt-da)*sm(-9.,7.,(V-sh)@d)*(V[:,0]*q>4);we=sm(-8.,8.,(V-el)@((wr-sh)/np.linalg.norm(wr-sh)));W*=(1-wa)[:,None];W[:,M.ix['sh'+k]]+=wa*(1-we);W[:,M.ix['el'+k]]+=wa*we
            o=np.argsort(-W,1);r=np.arange(len(V));a,b=W[r,o[:,0]],W[r,o[:,1]];p['w']=np.c_[o[:,0],o[:,1],np.round(255*b/(a+b))].astype(np.uint8)
    # which points belong to an arm, how far along the upper arm and the forearm
    def arm(s,P):
        on=np.zeros(len(P),bool);t1=np.zeros(len(P),np.float32);t2=t1.copy()
        for q,sh,el,wr,e in s.arms:
            m=(q*P[:,0]>s.M.D['shw']-1);d=el-sh;a=((P-sh)@d)/(d@d);d2=wr-el;b=((P-el)@d2)/(d2@d2);m&=a>-.15;on|=m;t1=np.where(m,a,t1);t2=np.where(m,b,t2)
        return on,t1,t2
def team(M,cols,hem=-22,op=None,g=0,k=1.10):
    D=M.D;W,B,A,K=[hexc(c) for c in cols];n,w,ch=D['neck'],D['waist'],D['chest']
    def paint(s,P,N):
        x,y,z=P.T;c=np.tile(W,(len(P),1));y0=s.y0;ye=ch+17-3.2*np.abs(x)/26;c[y>ye]=B;c[np.abs(y-ye)<1.0]=A;on,t1,t2=s.arm(P);c[on]=B;c[on&(np.abs(t1-.50)<.085)]=W;c[on&(np.abs(np.abs(t1-.50)-.10)<.018)]=A;c[on&(t2>.76)&(t1>.9)]=K;c[on&(np.abs(t2-.77)<.014)&(t1>.9)]=K*.45
        low=(y<y0+8.6)&(np.abs(x)<34)&~(on&(t1>.5));c[low]=K;c[low&(np.mod(np.arctan2(x,z)*34,2.6)<.8)]=K*.72
        gp=s.gap(y);f=z>0;c[(np.abs(np.abs(x)-gp)<2.1)&f]=K;c[(np.abs(np.abs(x)-gp)<.75)&f&(np.mod(y,2.)<1.1)]=(.86,.88,.92);c[(np.abs(np.abs(x)-16)<5.2)&f&(np.abs(y-(y0+17)-(np.abs(x)-16)*.55)<1.0)]=K
        c[f&(np.hypot(x-16,y-ch-6)<7.4)]=B*.8;c[f&starm(x,y,16,ch+6,6.4)]=(1.,.82,.22);m=z<-4;r=np.hypot(x,y-(ch-6));c[m&(r<12.5)]=B;c[m&(np.abs(r-12.5)<.9)]=A;c[m&starm(-x,y,0,ch-6.5,9.6)]=(1,1,1);return c
    return Top(M,'jacket',trunk(M,k,g),w+hem,paint,op=op or [(w+hem-6,9.),(w,7.6),(ch,7.),(n+4,8.6),(n+20,14.)])
def collar(M,cols,h=11,flare=3.2,r=13.5,gapw=7.5,z=-3,tilt=0,front=1,y=None,t=1.25):
    y0=(M.D['neck'] if y is None else y)-4;A,B=[hexc(c) for c in cols]
    def f(P):
        y=np.clip(P[...,1],y0,y0+h);t_=(y-y0)/h;R=r+flare*t_;q=np.hypot(P[...,0]/1.06,P[...,2]-z)-R;tp=y0+h-tilt*(P[...,2]-z)/r;d=np.maximum(np.abs(q)-t,np.maximum(y0-P[...,1],P[...,1]-tp))
        if front:d=smax(d,-np.maximum(np.abs(P[...,0])-gapw-3.*t_,z-P[...,2]),.8)
        return d
    M.sdf('collar',f,(-r-8,y0-2,-r-10),(r+8,y0+h+5,r+8),900,'chest',lambda P,N:np.where((((np.hypot(P[:,0]/1.06,P[:,2]-z)-r-flare*(P[:,1]-y0)/h)>0)&(P[:,1]<y0+h-2.4))[:,None],A,B),h=.8,sc=.9,solid=0)
def shirt(M,col,col2=None,g=0,k=.97,neck=1.,pt=None):
    D=M.D;R=[(a,b*k,c*k,d*k,e) for a,b,c,d,e in trunk(M,1.,g)];c0=hexc(col);c1=hexc(col2) if col2 else c0
    f=lambda P:np.maximum(loft(P,R,cap=3.),D['waist']-9-P[...,1])
    def paint(P,N):
        c=np.tile(c0,(len(P),1));y=P[:,1]
        if col2:c[np.mod(y-D['chest'],13)<5.2]=c1
        c[y>D['neck']-.5]=c0*.72;return pt(P,N,c) if pt else c
    M.sdf('shirt',f,(-30,D['waist']-28,-26),(30,D['neck']+6,26),900,['pel','spine','chest'],paint,h=1.4,sc=.7)
def pants(M,cols,len_=.62,wide=1.,cuff=1,belt='#3a2f2a',g=0,pocket=1,folds=1.):
    D=M.D;C,A=[hexc(c) for c in cols];wst=D['waist']-2;L=[]
    for q,s in((-1,'R'),(1,'L')):
        a,b,e=j(M,'lg'+s),j(M,'kn'+s),j(M,'an'+s);end=a+(b-a)*len_/.5*.5 if len_<=1 else b+(e-b)*(len_-1);L.append((q,a,b,end,end if len_<=1 else None))
    rl=D['rl']
    def f(P):
        o=loft(P,[(D['hip']-14,18*wide,13*wide,14*wide,-1),(D['hip']-4,23.5,16.5,18,-1),(D['hip']+8,23.0,17.0,16.9,-.5),(wst+1,21.7-g,16.8,15.9,0)],cap=3.)
        for q,a,b,e,sh in L:
            if sh is not None:p=[a+[0,3,0],(a+e)/2+[q*1.5,0,0],e+[q*2.2,0,0]];r=[rl*1.10*wide,rl*1.10*wide,rl*1.10*wide]
            else:p=[a+[0,3,0],(a+b)/2,b,(b+e)/2+[0,0,-1],e];r=[rl*1.10*wide,rl*1.02*wide,rl*.86*wide,rl*.84*wide,rl*.80*wide]
            t=tube(P,p,r,n=12);n=(p[-1]-p[-2])/np.linalg.norm(p[-1]-p[-2]);t=np.maximum(t,(P-p[-1])@n)
            if cuff:t=np.minimum(t,np.maximum(np.maximum(tube(P,[p[-1]-n*7,p[-1]],[r[-1]+1.3,r[-1]+1.3]),(P-p[-1])@n),-((P-(p[-1]-n*6))@n)))
            t=t+folds*(fold(P,a+[q*2,-10,8],(q*.8,-.6,0),.8,.6,14)+(fold(P,b,(0,-1,.25),.95,.8,13) if sh is None else 0)+(fold(P,e,(q*.3,-1,.2),.8,.55,15) if sh is None else 0));o=smin(o,t,3.)
        return smax(o,np.where(P[...,1]<D['hip']-15,1.-np.abs(P[...,0]),-9.),1.2)
    def paint(P,N):
        x,y,z=P.T;c=np.tile(C,(len(P),1))
        for q,a,b,e,sh in L:
            on=(q*x>0);n=(e-b)/np.linalg.norm(e-b) if sh is None else (e-a)/np.linalg.norm(e-a);t=(P-e)@n
            if cuff:c[on&(t>-6.3)]=A;c[on&(np.abs(t+6.3)<.5)]=C*.5
            sd=on&(np.abs(z-a[2]+.5)<1.5)&(N[:,0]*q>.4)&(y<D['hip']+4)
            if pocket:c[sd]=A
        c[(np.abs(x)<.45)&(z>0)&(y>D['hip']-10)]=C*.55;c[(np.abs(x)<.45)&(z<0)]=C*.6
        pk=(z>0)&(np.abs(np.abs(x)-16-(D['hip']+9-y)*.35)<.6)&(y<D['hip']+12)&(y>D['hip']-4);c[pk]=C*.5
        bk=(z<-4)&(np.abs(np.abs(x)-11)<7)&(np.abs(y-D['hip']-1)<7);bi=(z<-4)&(np.abs(np.abs(x)-11)<6.2)&(np.abs(y-D['hip']-1)<6.2);c[bk&~bi]=C*.55
        if belt:
            m=y>wst-5.5;c[m]=hexc(belt);bu=m&(np.abs(x)<4)&(z>0);c[bu]=(.95,.80,.30);c[m&(np.abs(x)<2.3)&(z>0)&(np.abs(y-wst+2.4)<1.2)]=hexc(belt)
        return c
    M.sdf('pants',f,(-38,min(p[3][1] for p in L)-4,-28),(38,wst+4,28),2200,['pel','lgR','knR','lgL','knL'],paint,h=1.3)
def legs(M,skin,sock,sockh=30,tight=None,top=.45):
    D=M.D;sk=hexc(skin);so=hexc(sock) if sock else None;r=D['rl']
    for s in'RL':
        a,b,e=j(M,'lg'+s),j(M,'kn'+s),j(M,'an'+s);q=-1 if s=='R' else 1;p=[a+(b-a)*top,a+(b-a)*(top+.12),b+[0,0,-.5],b+(e-b)*.32+[q*.6,0,-2.2],b+(e-b)*.7+[0,0,-1.],e+[0,-4,0]];R=[r*.86,r*.76,r*.585,r*.63,r*.44,r*.42]
        f=lambda P,p=p,R=R,b=b:smin(tube(P,p,R,n=16),ell(P,b+[0,-.5,2.4],(4.6,5.6,4.4)),2.5)
        fs=(lambda P,p=p,R=R,b=b,e=e:np.maximum(tube(P,p,[v+1.1 for v in R],n=16)-.55*np.maximum(0,1-np.abs(P[...,1]-(e[1]+sockh))/3.4),P[...,1]-(e[1]+sockh))) if so is not None else None
        def paint(P,N,b=b):
            c=np.tile(sk,(len(P),1));k=np.exp(-((P[:,0]-b[0])**2+(P[:,1]-b[1])**2)/34)*(P[:,2]>b[2]);c=c*(1-.10*k[:,None]*np.array([.1,1,1]));return c if tight is None else np.tile(hexc(tight),(len(P),1))
        M.sdf('leg'+s,f,(b[0]-16,e[1]-8,-16),(b[0]+16,a[1]-6,18),760,['lg'+s,'kn'+s],paint,h=1.2,sc=.8)
        if fs:M.sdf('sock'+s,fs,(b[0]-14,e[1]-8,-16),(b[0]+14,e[1]+sockh+2,16),500,['kn'+s,'an'+s],lambda P,N,e=e:np.where((np.abs(P[:,1]-e[1]-sockh+7)<1.4)[:,None],hexc('#2f6be0'),so),h=1.1,sc=.8)
FACES={}
def headset(M,cols):
    A,B,L=[hexc(c) for c in cols];hd,cy=M.hd,M.chin
    for q in(-1,1):
        c=(q*hd*.462,cy+hd*.40,-hd*.03);ax=np.array([1,0,0]);f=lambda P,c=c,q=q:np.minimum(smax(np.hypot((P[...,1]-c[1]),(P[...,2]-c[2]))-8.2,np.abs(P[...,0]-c[0])-3.0,1.4),smax(np.hypot((P[...,1]-c[1]),(P[...,2]-c[2]))-5.4,np.abs(P[...,0]-c[0]-q*1.6)-3.2,1.))
        def paint(P,N,c=c,q=q):
            r=np.hypot(P[:,1]-c[1],P[:,2]-c[2]);o=np.tile(A,(len(P),1));o[q*(P[:,0]-c[0])<-.6]=(.20,.22,.28);o[(r<5.6)&(q*(P[:,0]-c[0])>1)]=B;o[(r<3.1)&(q*(P[:,0]-c[0])>1)]=L if q<0 else hexc('#3aa0ff');return o
        M.sdf(f'hs{q}',f,(c[0]-9,c[1]-11,c[2]-11),(c[0]+9,c[1]+11,c[2]+11),500,'head',paint,h=.8,sc=1.4,solid=0)
def neck(M,r0=8.6,r1=7.2):neckmesh(M,M.D['neck']-5,M.chin+12,r0,r1)
def skirt(M,col,y1,y0,r0=(23,18),r1=(36,30),pl=14,amp=1.1,trim=None,name='skirt',top=None):
    c0=hexc(col);y=lambda P:np.clip((y1-P[...,1])/(y1-y0),0,1)
    def f(P):
        t=y(P);k=t**.85;a=r0[0]+(r1[0]-r0[0])*k;b=r0[1]+(r1[1]-r0[1])*k;q=np.hypot(P[...,0]/a,P[...,2]/b);an=np.arctan2(P[...,0]/a,P[...,2]/b);d=(q-1)*np.minimum(a,b)-amp*(t**.6)*(np.abs(np.sin(an*pl/2))*2-1);return smax(d,np.maximum(P[...,1]-y1,y0-P[...,1]),1.)
    def paint(P,N):
        t=y(P);a=r0[0]+(r1[0]-r0[0])*t**.85;b=r0[1]+(r1[1]-r0[1])*t**.85;an=np.arctan2(P[:,0]/a,P[:,2]/b);v=np.abs(np.sin(an*pl/2));c=c0*(1-.26*(1-v)**2.2*sm(.05,.4,t))[:,None]
        if trim:m=np.abs(P[:,1]-(y0+(y1-y0)*.13))<(y1-y0)*.035;c[m]=hexc(trim)
        if top is not None:c[P[:,1]>y1-5]=hexc(top)
        return c
    M.sdf(name,f,(-r1[0]-4,y0-2,-r1[1]-4),(r1[0]+4,y1+2,r1[1]+4),2200,'pel',paint,h=1.3)
def glasses(M,col,r=.115,ex=.172,ey=.405,sq=1.):
    hd=M.hd;Y=M.chin;g=hexc(col);zf=lambda x:hd*(.425-.42*x*x)
    def ring(P,q):
        cx,cy=q*ex*hd,Y+ey*hd;a=np.linspace(0,2*np.pi,21);p=np.stack([cx+np.sign(np.cos(a))*np.abs(np.cos(a))**(1/sq)*r*1.08*hd,cy+np.sign(np.sin(a))*np.abs(np.sin(a))**(1/sq)*r*hd,zf((cx+np.cos(a)*r*hd)/hd)],1);return tube(P,p,[.62]*21)
    def f(P):
        o=np.minimum(ring(P,-1),ring(P,1));o=np.minimum(o,tube(P,[(-(ex-r)*hd,Y+(ey+.03)*hd,zf(ex-r)),(0,Y+(ey+.05)*hd,hd*.44),((ex-r)*hd,Y+(ey+.03)*hd,zf(ex-r))],[.6,.6,.6]))
        for q in(-1,1):o=np.minimum(o,tube(P,[(q*(ex+r*1.06)*hd,Y+(ey+.02)*hd,zf(ex+r)),(q*.40*hd,Y+(ey+.03)*hd,hd*.16),(q*.43*hd,Y+(ey)*hd,-hd*.06)],[.65,.6,.6]))
        return o
    M.sdf('glasses',f,(-hd*.5,Y+hd*.24,-hd*.12),(hd*.5,Y+hd*.56,hd*.50),2000,'head',lambda P,N:g,h=.52,sc=.5,solid=0)
def ball(M,name,c,r,col,b='head',sc=1.):
    q=hexc(col);M.sdf(name,lambda P:ell(P,c,r),tuple(np.array(c)-np.array(r)-1),tuple(np.array(c)+np.array(r)+1),320,b,lambda P,N:q,h=max(.6,min(r)*.28),sc=sc,solid=0)
CAPL=lambda f,s0,b0:lambda a:f if abs(a)<38 else f+(s0-f)*sm(38,66,abs(a)) if abs(a)<100 else s0+(b0-s0)*sm(100,150,abs(a))
def fringe(h,L,o=0,th=.06):
    for a,b,l,w in L:h.lock([(a*.35+8+o,80,.06),(a*.8+4+o*.6,54,.125),(a+1,29,.13),(b,8,.095),(b-6 if b>-60 else b+4,l,.085)],w,th)
def hero():
    M=bones('h_hero',300,60,KID);c=dict(skull=SKULL,skin='#ffdcc4',iris='#a8581e',browc='#3a231c',lash='#2a1a1c',brow=.034);headmesh(M,c);neck(M)
    h=Hair(M,c,4);h.cap(CAPL(38,-20,-32))
    for i,a in enumerate(np.linspace(104,256,8)):h.lock([(a,40,.03),(a+2,6,.05),(a,-26,.03),(a-4+8*(i%2),-46-7*(i%3),.045)],.27,.07,dk=1)
    for i,a in enumerate(np.linspace(92,268,8)):h.lock([(a-6,66,.03),(a-2,36,.085),(a+2,6,.11),(a+8,-16-7*(i%2),.17)],.29,.085,dk=i%2)
    for i,(a,l) in enumerate(((150,20),(205,12),(262,18),(98,16),(310,30),(52,32))):h.lock([(a+30,85,.06),(a+14,72,.145),(a+4,50,.175),(a-6,l,.235)],.32,.10)
    h.lock([(200,80,.05),(120,82,.16),(40,72,.21),(18,58,.25)],.26,.09);h.lock([(160,80,.05),(230,80,.16),(300,70,.20),(322,54,.23)],.24,.09)
    for q in(-1,1):
        h.lock([(q*64,58,.03),(q*78,28,.065),(q*82,0,.07),(q*78,-22,.05),(q*70,-40,.045)],.23,.06,dk=1);h.lock([(q*86,62,.05),(q*98,32,.09),(q*102,10,.10),(q*96,-8,.12)],.26,.08);h.lock([(q*48,64,.05),(q*61,36,.09),(q*66,10,.085),(q*60,-14,.095)],.17,.06)
    fringe(h,((-50,-56,-12,.17),(-30,-40,-3,.21),(-10,-20,-10,.21),(9,-4,1,.20),(25,18,-9,.21),(41,41,1,.19),(53,60,-12,.16)));h.done()
    shirt(M,'#ee4a3c');team(M,('#f4f6fb','#2459d6','#ffc62e','#1c2a52'));collar(M,('#2459d6','#f4f6fb'))
    pants(M,('#2b3558','#1c2a52'),len_=.80,wide=1.02);legs(M,c['skin'],'#f7f8fb',26)
    for s in'RL':hand(M,s,c['skin'],glove=('#1c2a52','#e8413a'));shoe(M,s,('#e23a34','#f6f7fa','#23315c','#2459d6'))
    headset(M,('#f4f6fb','#2459d6','#ff4438'));phone(M);fin(M,c,h,'#5f3622')
def hera():
    K=dict(KID,shw=22.5,ra=8.4,bw=22);M=bones('h_hera',300,60,K);c=dict(skull=SKULL,skin='#ffdfca',iris='#4a5fd0',browc='#2c2a4a',lash='#1c1830',brow=.024,fem=1,eh=.104,ew=.092,lip='#c2474c',blush=.26,nose=.042);headmesh(M,c);neck(M,7.8,6.4)
    h=Hair(M,c,9);h.cap(CAPL(38,-16,-20))
    # hair pulled up to a high tail
    for i,a in enumerate(np.linspace(80,280,11)):h.lock([(a,-24-6*abs(math.sin(i)),.005),(a,0,.035),(a+(180-a)*.10,30,.05),(a+(180-a)*.45,56,.045),(180,70,.03)],.24,.06,root=.35,tip=.35,peak=.5,dk=i%2)
    tail=lambda t,P:M_tail(M,t)
    for dx,l,w,o in((0,0,.30,0),(.10,.06,.26,-.05),(-.10,.04,.26,-.05),(.17,.22,.20,-.09),(-.17,.20,.20,-.09),(0,-.10,.24,.09)):h.lock([('p',dx*.2,1.00,-.30),('p',dx*.9,1.14+o,-.52+o),('p',dx*1.6,.86,-.78+o),('p',dx*1.9,.42,-.76+o),('p',dx*1.2,-.10+l,-.62+o)],w,.10,n=12,root=.45,peak=.45,wt=tail,dk=1 if o<-.06 else 0)
    for q in(-1,1):
        h.lock([(q*52,64,.05),(q*66,34,.085),(q*74,2,.075),(q*72,-30,.06),(q*62,-58,.10)],.17,.055);h.lock([(q*60,60,.03),(q*78,30,.06),(q*86,0,.05),(q*82,-34,.05),(q*74,-50,.07)],.15,.05,dk=1)
    fringe(h,((-52,-58,-10,.16),(-34,-42,-4,.19),(-16,-22,-8,.20),(4,-6,-2,.20),(20,14,-10,.19),(36,36,-1,.19),(52,58,-10,.16)),th=.055);h.done()
    ball(M,'tie',(0,M.chin+60*1.02,-60*.33),(6.2,6.2,5.2),'#ffc62e')
    for q in(-1,1):M.sdf(f'bow{q}',lambda P,q=q:ell(rot(P,(0,M.chin+60*1.04,-60*.34),'z',q*22),(q*9,M.chin+60*1.04,-60*.34),(8.5,4.6,3.)),(-22,M.chin+48,-34),(22,M.chin+78,-10),300,'head',lambda P,N:np.where((np.abs(P[:,0])>12)[:,None],hexc('#ff9f1e'),hexc('#ffc62e')),h=.9,sc=1.,solid=0)
    shirt(M,'#ffc62e',g=1.6);team(M,('#f4f6fb','#2459d6','#ff5a4a','#1c2a52'),hem=-13,g=1.2,k=1.08);collar(M,('#2459d6','#f4f6fb'),r=12.6)
    pants(M,('#2b3558','#1c2a52'),len_=.52,wide=.98,belt='#e8413a',g=1.2);legs(M,c['skin'],None,tight='#23263c')
    for s in'RL':hand(M,s,c['skin'],k=.92,glove=('#1c2a52','#ffc62e'));boot(M,s,('#f4f6fb','#2459d6','#1c2a52','#ffc62e'))
    headset(M,('#f4f6fb','#2459d6','#ff4438'));phone(M);fin(M,c,h,'#343a68',hi=.50)
def M_tail(M,t):i=M.ix['tail'];k=M.ix['head'];w=sm(.18,.75,t);return np.c_[np.full(len(t),k),np.full(len(t),i),np.round(w*255)].astype(np.uint8)
def boot(M,s,cols,h=30):
    a=j(M,'an'+s);k=1.;shoe(M,s,(cols[0],cols[2],cols[1],cols[1]),boot=2);b=j(M,'kn'+s);d=(b-a)/np.linalg.norm(b-a);C,B,K_,A=[hexc(c) for c in cols];e=a+d*h
    f=lambda P:np.maximum(tube(P,[a+[0,-2,0],a+d*h*.5+[0,0,-1],e],[7.4,8.8,9.8]),(P-e)@d)
    def paint(P,N):t=(P-a)@d;c=np.tile(C,(len(P),1));c[t>h-6]=B;c[np.abs(t-h+6)<.7]=A;m=(np.abs(P[:,0]-a[0]-(t/h)*(e[0]-a[0]))<1.7)&(P[:,2]>0);c[m]=B;c[t<3]=K_;return c
    M.sdf('boot'+s,f,(a[0]-13,a[1]-6,-16),(a[0]+15,a[1]+h+4,16),700,['kn'+s,'an'+s],paint,h=1.1)
def cloth(cols): # plain garment painter: body, cuffs and hem, opening edge
    B,C,E=[hexc(c) if c else None for c in cols]
    def paint(s,P,N):
        x,y,z=P.T;c=np.tile(B,(len(P),1));on,t1,t2=s.arm(P)
        if C is not None:c[on&(t2>.80)&(t1>.9)]=C;c[(y<s.y0+8.4)&~(on&(t1>.5))]=C
        if s.gap is not None and E is not None:c[(np.abs(np.abs(x)-s.gap(y))<1.7)&(z>0)]=E
        return c
    return paint
def haru():
    K=dict(KID,shw=22,ra=8.2,bw=22);M=bones('h_haru',296,60,dict(K));c=dict(skull=SKULL,skin='#ffe0cc',iris='#4f8a3c',browc='#6a3520',lash='#3a1c18',brow=.022,fem=1,eh=.106,ew=.094,lip='#cf5350',blush=.34,nose=.040,by=.006);headmesh(M,c);neck(M,7.6,6.2)
    h=Hair(M,c,6);h.cap(CAPL(38,-24,-36))
    for i,a in enumerate(np.linspace(92,268,10)):h.lock([(a,46,.03),(a,8,.08),(a,-26,.10),(a+2,-48,.10),(a-6 if a<180 else a+6,-60-3*(i%2),.03)],.27,.08,tip=.12,dk=1)
    for i,a in enumerate(np.linspace(84,276,9)):h.lock([(a,84,.035),(a,52,.075),(a,14,.115),(a,-22,.135),(a+4*(-1)**i,-46,.10)],.31,.085,tip=.08,dk=0)
    for q in(-1,1):h.lock([(q*56,70,.05),(q*66,38,.095),(q*72,4,.10),(q*72,-28,.095),(q*62,-54,.07)],.22,.07,tip=.05);h.lock([(q*48,64,.05),(q*58,34,.09),(q*62,6,.075),(q*58,-18,.075)],.13,.05)
    for a,b,l,w in((-40,-42,-6,.21),(-24,-25,-7,.21),(-8,-9,-6,.21),(8,7,-7,.21),(24,23,-6,.21),(40,41,-7,.20)):h.lock([(a*.4,82,.05),(a*.8,54,.10),(a,28,.115),(b,8,.09),(b,l,.075)],w,.055,tip=.16)
    h.done()
    hb=hexc('#ffcf3a');M.sdf('band',lambda P:(lambda Q:np.maximum(np.abs(np.linalg.norm((Q-np.array([0,M.chin+60*.55,-2.]))/np.array([31.8,36.2,35.5]),axis=-1)-1)*31-1.6,np.maximum(np.abs(Q[...,2]+0-3.5)-2.6,M.chin+60*.52-Q[...,1])))(rot(P,(0,M.chin+34,0),'x',10)),(-36,M.chin+26,-14),(36,M.chin+76,24),900,'head',lambda P,N:hb,h=.9,sc=.6,solid=0)
    for q in(-1,1):M.sdf(f'rb{q}',lambda P,q=q:ell(rot(P,(20,M.chin+65,9),'z',-32+q*24),(20+q*6.4,M.chin+65,9),(6.6,4.,2.6)),(2,M.chin+50,2),(38,M.chin+82,16),260,'head',lambda P,N:hexc('#ff7a6a'),h=.8,sc=.8,solid=0)
    ball(M,'rbc',(20,M.chin+65,10.5),(2.8,2.8,2.4),'#ffcf3a')
    D=M.D
    def bl(s,P,N):
        c=np.tile(hexc('#fdfdff'),(len(P),1));on,t1,t2=s.arm(P);c[on&(t2>.80)&(t1>.9)]=hexc('#ff8f7a');return c
    Top(M,'blouse',trunk(M,1.0,1.6),D['waist']-4,bl,sl=(10.6,10.6,9.6,9.4,7.4),band=0,cuff=.18,tris=3000,fd=.8)
    cor=hexc('#ff7f6e')
    def pf(P):
        d=loft(P,[(a,b*1.045+.6,cc*1.05+.6,d_*1.05+.6,e) for a,b,cc,d_,e in trunk(M,1.,1.6)],cap=2.);d=np.maximum(d,D['waist']-6-P[...,1]);nk=np.hypot(P[...,0]/12.5,(P[...,1]-D['neck']-2)/20.)-1;d=smax(d,-nk*10,1.5);return smax(d,np.abs(P[...,0])-20.5,1.5)
    def pp(P,N):
        c=np.tile(cor,(len(P),1));e=np.hypot(P[:,0]/12.5,(P[:,1]-D['neck']-2)/20.);c[e<1.12]=hexc('#fff3ea');c[(np.hypot(P[:,0],P[:,1]-D['chest']+8)<1.7)&(P[:,2]>0)]=(1,.86,.35);c[(np.hypot(P[:,0],P[:,1]-D['chest']+18)<1.7)&(P[:,2]>0)]=(1,.86,.35);return c
    M.sdf('pina',pf,(-28,D['waist']-8,-26),(28,D['neck']+4,26),1300,['spine','chest'],pp,h=1.1);skirt(M,'#ff7f6e',D['waist']+3,96,r0=(21.8,17.8),r1=(38,33),pl=16,trim='#fff3ea',top='#d9574c')
    rcollar(M,'#fdfdff');ribbon(M,'#3f7fe0');legs(M,c['skin'],'#ffffff',20)
    for s in'RL':hand(M,s,c['skin'],k=.9);shoe(M,s,('#c2433e','#7a2a2a','#c2433e','#a23330'),k=.94)
    fin(M,c,h,'#a0562c',hi=.42)
def rcollar(M,col,w=11.5): # flat round collar
    n=M.D['neck'];c0=hexc(col)
    def f(P):
        d=loft(P,[(a,b*1.10+1.2,c*1.12+1.2,d*1.10+1.2,e) for a,b,c,d,e in trunk(M,1.,1.)],cap=2.);o=None
        for q in(-1,1):e=ell(P,(q*8.2,n-5.5,4),(9.4,9.,26));o=e if o is None else np.minimum(o,e)
        return smax(np.maximum(d,-(d+1.9)),np.minimum(o,np.maximum(n-9-P[...,1],P[...,2]-2)),.8)
    M.sdf('rcol',f,(-26,n-20,-24),(26,n+6,26),900,'chest',lambda P,N:c0,h=.9,sc=.8,solid=0)
def ribbon(M,col,y=-9,z=None,k=1.):
    n=M.D['neck'];c0=hexc(col);Y=n+y;z=z if z is not None else 15.5
    def f(P):
        o=ell(P,(0,Y,z),(2.6*k,2.8*k,2.2))
        for q in(-1,1):o=np.minimum(o,ell(rot(P,(0,Y,z),'z',q*14),(q*6.4*k,Y,z-.5),(6.2*k,3.9*k,1.9)));o=np.minimum(o,ell(rot(P,(0,Y,z),'z',q*24),(0,Y-8*k,z-.4),(2.3*k,7.5*k,1.3)))
        return o
    M.sdf('ribbon',f,(-16*k,Y-18*k,z-5),(16*k,Y+10*k,z+5),520,'chest',lambda P,N:c0*(1-.2*np.exp(-(P[:,0]/2.4)**2))[:,None],h=.75,sc=.9,solid=0)
def shorthair(h,seed,lay,fr,side,cr=((150,20),(205,14),(262,18),(98,18),(310,34),(52,34)),up=1.):
    for i,a in enumerate(np.linspace(104,256,8)):h.lock([(a,40,.02),(a+2,6,.04*up),(a,-24,.02),(a-3+6*(i%2),lay[0]-6*(i%3),.02)],.27,.06,dk=1)
    for i,a in enumerate(np.linspace(90,270,8)):h.lock([(a-6,66,.03),(a-2,36,.07*up),(a+2,6,.085*up),(a+6,lay[1]-7*(i%2),.12*up)],.29,.075,dk=i%2)
    for a,l in cr:h.lock([(a+30,85,.04),(a+14,72,.11*up),(a+4,50,.135*up),(a-6,l,.17*up)],.32,.085)
    for q in(-1,1):h.lock([(q*62,58,.03),(q*76,28,.05),(q*80,0,.05),(q*76,side,.03)],.22,.05,dk=1);h.lock([(q*86,62,.04),(q*98,32,.075*up),(q*100,6,.08),(q*94,-12,.08)],.26,.07);h.lock([(q*46,64,.05),(q*58,36,.08),(q*64,10,.07),(q*62,-14,.05)],.18,.055)
    if fr:fringe(h,fr)
def mina(): # classmate with glasses and a hooded sweatshirt
    M=bones('h_min',298,60,KID);c=dict(skull=SKULL,skin='#fbd8bd',iris='#4a4a58',browc='#22202a',lash='#1c1820',brow=.030,eh=.092,ew=.086,ny=.262,nose=.046);headmesh(M,c);neck(M)
    h=Hair(M,c,12);h.cap(CAPL(38,-18,-34));shorthair(h,1,(-42,-20),((-46,-46,-8,.20),(-28,-28,-8,.21),(-10,-10,-7,.21),(8,8,-8,.21),(26,26,-7,.21),(44,44,-9,.20)),-26,up=.75);h.done();glasses(M,'#2b3348',r=.118,sq=1.25);D=M.D
    def hp(s,P,N):
        x,y,z=P.T;c=np.tile(hexc('#3fae6a'),(len(P),1));on,t1,t2=s.arm(P);dk=hexc('#2a7f4c');c[on&(t2>.80)&(t1>.9)]=dk;low=(y<s.y0+8.4)&~(on&(t1>.5));c[low]=dk;c[low&(np.mod(np.arctan2(x,z)*34,2.6)<.8)]=dk*.8;pk=(z>0)&(np.abs(x)<15-np.clip((y-D['waist']+2)*.45,0,8))&(y>s.y0+9)&(y<D['waist']+13);pi=(z>0)&(np.abs(x)<13.6-np.clip((y-D['waist']+2)*.45,0,8))&(y>s.y0+10.3)&(y<D['waist']+11.7);c[pk&~pi]=dk;c[(z>0)&(np.abs(y-D['chest']-4)<4.4)&(np.abs(x)<15)]=(1,1,1);c[(z>0)&(np.abs(y-D['chest']-4)<2.4)&(np.abs(x)<13)&(np.mod(x+1.6,6.4)<3.6)]=hexc('#ffb52e');return c
    Top(M,'hoodie',trunk(M,1.13),D['waist']-22,hp,sl=(12.6,12.2,11.2,10.8,10.));hood(M,'#3fae6a','#2a7f4c')
    pants(M,('#3b5f96','#7fa3d6'),len_=1.93,wide=.92,belt=None)
    for s in'RL':hand(M,s,c['skin']);shoe(M,s,('#3a3f4c','#f2f3f6','#d8dbe2','#ffb52e'))
    fin(M,c,h,'#2e2c38',hi=.42)
def hood(M,col,col2):
    n=M.D['neck'];a,b=hexc(col),hexc(col2)
    def f(P):
        o=ell(P,(0,n-1,-15),(19,13,11));o=smin(o,tube(P,[(-13,n+1,-10),(-13.5,n-2,3),(-6,n-8,14)],[5.6,5.0,3.6],n=8),4.);o=smin(o,tube(P,[(13,n+1,-10),(13.5,n-2,3),(6,n-8,14)],[5.6,5.0,3.6],n=8),4.);return smax(o,-ell(P,(0,n+7,-6),(12.5,11,12)),2.)
    M.sdf('hood',f,(-24,n-20,-30),(24,n+16,20),1100,'chest',lambda P,N:np.where((ell(P,(0,n+7,-6),(12.5,11,12))<1.1)[:,None],b,a),h=1.0,sc=.9)
    for q in(-1,1):limb(M,f'str{q}',(q*5,n-8,17.6),(q*5.6,n-24,20.5),[.95,.95],'#ffffff','chest',160,h=.55,sc=.8,solid=0)
def tae():
    K=dict(KID,bw=25);M=bones('h_tae',294,60,K);c=dict(skull=SKULL,skin='#f6cba6',iris='#3f7f9a',browc='#7a4a24',lash='#3a2418',brow=.036,eh=.094,ew=.090,mw=.075,mo=1.15,nose=.05,extra=freckle);headmesh(M,c);neck(M)
    h=Hair(M,c,21);h.cap(CAPL(40,-14,-30));shorthair(h,2,(-38,-10),None,-12,cr=((150,24),(205,18),(262,22),(98,22)),up=1.3)
    for i,(a,e,o) in enumerate(((-52,30,.13),(-36,40,.20),(-18,46,.26),(2,47,.29),(22,44,.27),(40,36,.20),(56,28,.13))):h.lock([(a*.55+4,78,.05),(a*.85,60,.12),(a,48,.17),(a+7,e,o)],.23,.075);h.lock([(a*.6,66,.03),(a*.95,48,.07),(a+2,36,.06),(a+4,26,.03)],.22,.05,dk=1)
    for a,o in((-30,.25),(10,.28),(46,.23),(120,.22),(250,.22)):h.lock([(a+20,84,.05),(a+8,72,.16),(a,60,.22),(a-8,52,o+.06)],.24,.085)
    h.done();D=M.D
    def tp(s,P,N):
        x,y,z=P.T;A,B=hexc('#ffc23a'),hexc('#ff7a35');c=np.tile(A,(len(P),1));on,t1,t2=s.arm(P);v=np.where(on,(t1*43+np.clip(t2,0,2)*0),0);c[~on&(np.mod(y-D['waist'],12)<5.4)]=B;c[on]=hexc('#fff6e4');c[on&(t2>.84)&(t1>.9)]=B;c[on&(np.abs(t1-.08)<.05)]=B;return c
    Top(M,'tee',trunk(M,1.09),D['waist']-20,tp,sl=(11.4,11,9.8,9.4,8.6),band=0,cuff=.14,tris=3400);collar(M,('#ff7a35','#ff7a35'),h=5,flare=-1.2,r=11.6,front=0,t=1.5)
    pants(M,('#8a7a52','#6f6040'),len_=.86,wide=1.04,belt=None);legs(M,c['skin'],'#ffffff',16)
    for s in'RL':hand(M,s,c['skin'],curl=.12);shoe(M,s,('#3f7fe0','#ffffff','#ffffff','#ffc23a'))
    fin(M,c,h,'#a8743c',hi=.45)
def freckle(A,ex):
    for q in(-1,1):
        for x,y in((.19,.285),(.225,.268),(.255,.29)):A.oval(q*x,y,.0065,.006,(.80,.50,.36),.55)
LADY=dict(hip=184,waist=212,chest=252,neck=297,sh=287,shw=26.5,up=55,fo=48,ha=25,hpw=13.5,kn=102,an=20,ra=8.4,rl=13,bw=24)
MANN=dict(hip=196,waist=224,chest=264,neck=316,sh=305,shw=33,up=60,fo=53,ha=28,hpw=15,kn=108,an=20,ra=10.5,rl=13.6,bw=30)
def teach():
    M=bones('h_teach',366,58,LADY);c=dict(skull=SKULLM,skin='#ffdfcb',iris='#8a4a5a',browc='#4a2430',lash='#2c1420',brow=.019,fem=1,eh=.080,ew=.086,ey=.425,ny=.268,my=.152,mw=.062,lip='#c9414c',blush=.18,nose=.050);headmesh(M,c);neck(M,7.6,6.4)
    h=Hair(M,c,31);h.cap(CAPL(30,-26,-40));tl=lambda t,P:M_tail(M,t*.8)
    for i,a in enumerate(np.linspace(96,264,9)):x=math.sin(math.radians(a));z=math.cos(math.radians(a));h.lock([(a,58,.03),(a,14,.08),(a,-24,.09),('p',x*.42,-.02,z*.40-.06),('p',x*.50,-.42,z*.38-.10),('p',x*.36,-.78-.06*(i%2),z*.34-.08)],.29,.08,n=13,peak=.5,wt=tl,dk=1)
    for i,a in enumerate(np.linspace(86,274,9)):x=math.sin(math.radians(a));z=math.cos(math.radians(a));h.lock([(a,84,.035),(a,50,.08),(a,8,.115),(a,-30,.12),('p',x*.48,-.12,z*.46-.08),('p',x*.54,-.50,z*.44-.10),('p',x*.40,-.70+.05*(i%2),z*.42-.08)],.30,.085,n=14,peak=.5,wt=tl)
    for q in(-1,1):h.lock([(q*46,74,.05),(q*62,42,.10),(q*72,6,.10),(q*70,-32,.09),('p',q*.36,-.10,.20),('p',q*.42,-.50,.20),('p',q*.30,-.76,.22)],.21,.07,n=14,peak=.55,wt=tl);h.lock([(q*34,78,.05),(q*50,52,.10),(q*58,24,.10),(q*62,-4,.085),(q*58,-24,.08)],.20,.06)
    for a,b,l,w in((-34,-50,-14,.20),(-16,-34,-4,.21),(4,-14,4,.20),(20,30,2,.20),(36,52,-14,.20)):h.lock([(a*.4+14,82,.06),(a*.8+8,56,.12),(a,30,.13),(b,8,.10),(b+(-8 if b<0 else 6),l,.09)],w,.06)
    h.done();D=M.D
    shirt(M,'#ffffff',g=2.,k=.95)
    def cp(s,P,N):
        x,y,z=P.T;B=hexc('#b9a3e6');c=np.tile(B,(len(P),1));on,t1,t2=s.arm(P);E=hexc('#8f77c6');c[on&(t2>.88)&(t1>.9)]=E;low=(y<s.y0+6)&~(on&(t1>.5));c[low]=E;gp=s.gap(y);e=(np.abs(np.abs(x)-gp)<2.2)&(z>0);c[e]=E;c[e&(x>0)&(np.mod(y,14)<2.6)&(np.abs(x-gp-.6)<1.4)]=(1,.95,.8);return c
    R=[(a,b*(1.20 if i<2 else 1.13 if i==2 else 1.06),c_*(1.22 if i<2 else 1.13 if i==2 else 1.06),d*(1.22 if i<2 else 1.13 if i==2 else 1.06),e) for i,(a,b,c_,d,e) in enumerate(trunk(M,1.,2.))];Top(M,'cardi',R,D['waist']-24,cp,sl=(10.4,10.,8.8,8.6,8.),op=[(D['waist']-30,11.),(D['waist'],6.5),(D['chest']+4,8.),(D['neck'],10.),(D['neck']+16,15.)],band=3,cuff=.12,fd=.8)
    rcollar(M,'#ffffff');ribbon(M,'#e0566a',y=-10,k=.8,z=16);skirt(M,'#3a4574',D['waist']-1,72,r0=(20.5,17),r1=(37,33),pl=10,amp=1.3,top='#2c3558');legs(M,'#f3d2bf',None)
    for s in'RL':hand(M,s,c['skin'],k=.95);shoe(M,s,('#7a4436','#4a2820','#7a4436','#5e3226'),k=1.02)
    fin(M,c,h,'#6a3440',hi=.46)
def dad():
    M=bones('h_dad',390,62,MANN);c=dict(skull=SKULLD,skin='#f7d0b2',iris='#5a4438',browc='#2c2428',lash='#241a1c',brow=.036,eh=.060,ew=.076,ey=.452,ex=.166,ny=.272,my=.140,mw=.072,lip='#9a4a3e',blush=.06,nose=.068,lw=.017,extra=stubble);headmesh(M,c);neck(M,10.4,9.2)
    h=Hair(M,c,41);h.cap(CAPL(42,-12,-36));shorthair(h,3,(-44,-22),None,-20,up=.72)
    for k in range(6):h.lock([(34,76,.05),(10-9*k,64+k,.13),(-16-10*k,47-k,.15),(-44-7*k,29-3*k,.12),(-62-5*k,12-5*k,.07)],.21,.065)
    for k in range(3):h.lock([(32,76,.05),(46+6*k,60,.11),(60+7*k,40-3*k,.11),(72+6*k,16-6*k,.08),(78+5*k,-6-5*k,.045)],.20,.06)
    h.done();glasses(M,'#30333c',r=.108,ex=.166,ey=.445,sq=1.5);D=M.D
    def tie(P,N,c):
        x,y,z=P.T;f=z>0;w=np.interp(y,[D['waist']-4,D['waist']+4,D['neck']-8,D['neck']-4,D['neck']],[0,4.6,2.6,3.4,3.]);m=f&(np.abs(x)<w);R=hexc('#c8413c');c[m]=R;c[m&(np.mod(y+x*.8,9)<2.6)]=hexc('#ffd36a');return c
    shirt(M,'#8fc0ee',k=1.0,pt=tie)
    def lp(s,P,N):
        x,y,z=P.T;c=np.tile(hexc('#f7f8fc'),(len(P),1));on,t1,t2=s.arm(P);G=hexc('#c3cad8');gp=s.gap(y);f=z>0;c[(np.abs(np.abs(x)-gp)<.9)&f]=G;lap=f&(y>D['chest']-12)&(np.abs(x)<gp+10-np.abs(y-D['chest']-14)*.30)&(np.abs(x)>gp+8.8-np.abs(y-D['chest']-14)*.30);c[lap]=G
        for q in(-1,1):b=f&(np.abs(x-q*20)<8.5)&(np.abs(y-D['hip']+2)<9);i=f&(np.abs(x-q*20)<7.6)&(np.abs(y-D['hip']+2)<8.1);c[b&~i]=G
        b=f&(np.abs(x-19)<7)&(np.abs(y-D['chest']-4)<7.5);i=f&(np.abs(x-19)<6.1)&(np.abs(y-D['chest']-4)<6.6);c[b&~i]=G;c[f&(np.abs(x-17)<1.)&(np.abs(y-D['chest']-10)<5)]=hexc('#2459d6');c[f&(np.abs(x-20)<1.)&(np.abs(y-D['chest']-10)<4)]=hexc('#e8413a');c[on&(np.abs(t2-.88)<.012)&(t1>.9)]=G;c[(np.abs(x)<.6)&(z<0)&(y<D['waist'])]=G;return c
    k=1.12;w=D['waist'];R=[(w-86,38,29,29,0),(w-50,35.5,26.5,26.5,0),*[(a,b*k*(1.22 if i<2 else 1.12),c_*k*(1.22 if i<2 else 1.10),d*k*(1.22 if i<2 else 1.10),e) for i,(a,b,c_,d,e) in enumerate(trunk(M,1.))]]
    Top(M,'coat',R,w-84,lp,sl=(14.4,13.8,12.4,12.,11.4),op=[(w-90,15.),(w-30,11.),(w,9.),(D['chest'],9.),(D['neck']-4,12.),(D['neck']+16,17.)],band=0,cuff=0,tris=4200,w=['pel','spine','chest','shR','elR','shL','elL','lgR','lgL'],zb=36,h=1.6,sc=.95)
    collar(M,('#f7f8fc','#e4e8f2'),h=9,flare=4.5,r=15.5,gapw=11,y=D['neck']+1);collar(M,('#a9d0f4','#a9d0f4'),h=9,flare=1.,r=12.2,gapw=2.6,y=D['neck']+3)
    pants(M,('#4a5064','#4a5064'),len_=1.95,wide=.94,cuff=0,belt='#3a2a22')
    for s in'RL':hand(M,s,c['skin'],k=1.16);shoe(M,s,('#5a3626','#2e1c16','#5a3626','#4a2c20'),k=1.24)
    fin(M,c,h,'#3c3236',hi=.36)
def stubble(A,ex):A.soft(0,.035,.17,.085,(.45,.36,.36),.20);A.brush([(-.215,.30),(-.245,.265)],[.001,.004],(.5,.3,.28),.35);A.brush([(.215,.30),(.245,.265)],[.001,.004],(.5,.3,.28),.35)
def phone(M):
    w=j(M,'haR');e=np.array(M.seg['haR'][0],np.float32);d=(e-w)/np.linalg.norm(e-w);inn=np.array([1,0,0],np.float32);inn=inn-d*(inn@d);inn/=np.linalg.norm(inn);fw=np.cross(inn,d);L=np.linalg.norm(e-w);M.J['phone']=('haR',tuple(w));M.ix['phone']=len(M.ix);c=w+d*L*.98+inn*4.6
    def fr(P):Q=P-c;return Q@d,Q@inn,Q@fw
    def f(P):a,b,z=fr(P);o=box(np.stack([a,b,z],-1),(0,0,0),(12.5,1.5,6.8),1.4);return np.minimum(o,box(np.stack([a,b,z],-1),(13.2,0,0),(1.7,1.7,4.6),1.1))
    def paint(P,N):
        a,b,z=fr(P);o=np.tile(hexc('#2459d6'),(len(P),1));n=N@inn;sc=(n>.6)&(np.abs(a+.4)<9.8)&(np.abs(z)<5.5);o[sc]=hexc('#8fe4ff');o[sc&starm(z,a,0,0,4.4)]=hexc('#ffd23c');bk=n<-.6;o[bk&(np.abs(a)<4.4)]=(1,1,1);o[bk&starm(z,a,0,0,3.6)]=hexc('#ffd23c');m=a>12;o[m&(z<0)]=hexc('#ff3b30');o[m&(z>=0)]=hexc('#2f8bff');return o
    M.sdf('phone',f,c-18,c+18,420,'phone',paint,h=.8,sc=2.2,ao=0,solid=0)
def fin(M,c,h,hair,**k):
    m=h.mask(1024,0) if h else None
    if h:m[:170,:180]=0
    M.save([face(c,i,m) for i in range(4)],hairtile(hair,256,512,**k))
SMALL=dict(hip=92,waist=106,chest=126,neck=146,sh=138,shw=20,up=30,fo=27,ha=16,hpw=10,kn=52,an=13,ra=6.5,rl=8.5,bw=18,arm=28)
def visor(A,ex): # a dark glass with two gentle lights
    C=A.c;C.save();C.identity_matrix();C.set_source_rgb(.80,.82,.92);C.paint();C.restore();C.rectangle(-.5,.70,.16,.24);A.fill(hexc('#4a4766'))
    V=[(-.36,.34),(-.345,.52),(-.20,.63),(0,.655),(.20,.63),(.345,.52),(.36,.34),(.30,.19),(.14,.125),(0,.115),(-.14,.125),(-.30,.19)];O=[(x*1.075,(y-.385)*1.09+.385) for x,y in V];A.poly(O);A.fill(hexc('#5d5a86'));A.poly(V);A.fill(hexc('#141430'));C.save();A.poly(V);C.clip();A.soft(0,.62,.42,.20,hexc('#4a58b0'),.75);A.poly([(-.42,.70),(-.10,.70),(-.27,.10),(-.42,.10)]);A.fill((1,1,1),.055);C.restore();g=hexc('#7af0ff');w=(1,1,1)
    for q in(-1,1):
        x,y=q*.165,.40;A.soft(x,y,.135,.16,g,.45)
        if ex==1:A.line([(x-.062,y+.012),(x,y-.030),(x+.062,y+.012)],.022,g)
        elif ex==2:A.line([(x-.066,y-.020),(x,y+.052),(x+.066,y-.020)],.028,g)
        else:
            C.save()
            if ex==3:A.poly([(x-.13,y+(.055 if q>0 else .025)-.0*q),(x+.13,y+(.025 if q>0 else .055)),(x+.13,y-.2),(x-.13,y-.2)] if False else [(x-.13,y+.075+.045*-q*-1*(-1)),(x+.13,y+.075-.045*-q*-1*(-1)),(x+.13,y-.2),(x-.13,y-.2)]);C.clip()
            A.oval(x,y,.058,.088,g);A.oval(x,y-.012,.036,.056,np.clip(g*1.1+.15,0,1));A.oval(x-.018,y+.040,.018,.024,w);C.restore()
    if ex in(0,):A.line([(-.032,.232),(0,.218),(.032,.232)],.013,g,.9)
    if ex==2:A.poly([(-.045,.245),(0,.240),(.045,.245),(.028,.200),(0,.190),(-.028,.200)]);A.fill(g,.95)
    if ex==3:A.line([(-.030,.212),(0,.228),(.030,.212)],.013,g,.9)
def lumi():
    M=bones('h_lumi',232,78,SMALL);D=M.D;RS_=[(0,.13,.24,.10,.10,2.2),(.05,.24,.33,-.06,.06,2.3),(.14,.345,.395,-.22,.02,2.4),(.28,.415,.425,-.34,0,2.4),(.42,.44,.435,-.40,0,2.4),(.56,.435,.43,-.41,0,2.35),(.70,.395,.39,-.385,-.01,2.3),(.84,.30,.30,-.31,-.01,2.2),(.93,.20,.19,-.215,-.01,2.1),(1.,.02,.02,-.04,-.01,2.)]
    c=dict(skull=RS_,skin='#cdd2ea',ears=0,nose=0,art=visor);headmesh(M,c);hd,Y=M.hd,M.chin;W,L_,D_,CY,RO=[hexc(q) for q in('#d9dcf0','#8d84cc','#4a4766','#7af0ff','#e07a92')]
    # helmet: a smooth hood of metal with a soft crest and round ears
    sk=lambda P,o:ell(P,(0,Y+hd*.46,-hd*.005),(hd*(.455+o),hd*(.54+o),hd*(.445+o)))
    def hf(P):
        d=sk(P,.03);cut=np.maximum(np.hypot(P[...,0]/(hd*.40),(P[...,1]-(Y+hd*.36))/(hd*.36))-1,0)-0;o=smax(d,-(np.where(P[...,2]>0,(np.hypot(P[...,0]/(hd*.405),(P[...,1]-(Y+hd*.36))/(hd*.335))-1)*-1,-1)*24*-1)*-1,1.) if False else d
        hole=(1-np.hypot(P[...,0]/(hd*.40),(P[...,1]-(Y+hd*.37))/(hd*.325)))*22;hole=np.where(P[...,2]>4,hole,-9.);o=smax(o,hole,1.2);o=np.maximum(o,Y+hd*.10-P[...,1]);cr=tube(P,[(0,Y+hd*.86,hd*.40),(0,Y+hd*1.06,hd*.12),(0,Y+hd*1.02,-hd*.26),(0,Y+hd*.72,-hd*.47)],[3.0,5.6,5.6,3.4],n=12,sq=(1.25,1,1));return smin(o,cr,3.)
    def hp(P,N):
        c=np.tile(L_,(len(P),1));e=np.hypot(P[:,0]/(hd*.40),(P[:,1]-(Y+hd*.37))/(hd*.325));c[(e<1.13)&(P[:,2]>4)]=W;c[(np.abs(P[:,0])<3.2)&(P[:,1]>Y+hd*.80)]=W;s_=(np.abs(P[:,1]-(Y+hd*.62)-np.abs(P[:,0])*.18)<.8)&(P[:,2]<hd*.2);c[s_]=L_*.55;c[(np.abs(P[:,0])<.7)&(P[:,2]<0)&(P[:,1]<Y+hd*.7)]=L_*.55;return c
    M.sdf('helm',hf,(-46,Y+4,-46),(46,Y+96,46),2600,'head',hp,h=1.5,sc=.9)
    for q in(-1,1):
        cc=(q*hd*.475,Y+hd*.40,-hd*.02);f=lambda P,cc=cc,q=q:np.minimum(smax(np.hypot(P[...,1]-cc[1],P[...,2]-cc[2])-11.,np.abs(P[...,0]-cc[0])-3.6,2.),smax(np.hypot(P[...,1]-cc[1],P[...,2]-cc[2])-6.4,np.abs(P[...,0]-cc[0]-q*2)-4.,1.5))
        M.sdf(f'er{q}',f,(cc[0]-9,cc[1]-13,cc[2]-13),(cc[0]+9,cc[1]+13,cc[2]+13),460,'head',lambda P,N,cc=cc,q=q:np.where(((np.hypot(P[:,1]-cc[1],P[:,2]-cc[2])<4.6)&(q*(P[:,0]-cc[0])>3))[:,None],CY,np.where((np.hypot(P[:,1]-cc[1],P[:,2]-cc[2])<7)[:,None],D_,W)),h=1.0,sc=1.2,solid=0)
    neckmesh(M,D['neck']-6,Y+8,6.5,6.5)
    # body: a rounded chest with an empty place for a heart
    def bf(P):
        o=loft(P,[(84,14,12,12,0),(94,17,14,14,0),(106,15.5,13,13,0),(118,19.5,16.5,15,0),(132,21,17,15.5,0),(142,17,13.5,13,0),(148,9,8,8,0)],cap=4.);w=(np.hypot(P[...,0],P[...,1]-126)-6.6);return smax(o,-np.maximum(w,12.4-P[...,2]),1.)
    def bp(P,N):
        x,y,z=P.T;c=np.tile(W,(len(P),1));c[y<112]=D_;c[(y<101)]=L_;c[np.abs(y-112)<.7]=D_*.6;r=np.hypot(x,y-126);f=z>0;c[f&(r<10.4)]=L_;c[f&(r<7.2)]=D_;h_=f&(r<5.4)&(z<13.4);c[h_]=hexc('#5a4a8a');c[f&(r<2.4)&(z<13.6)]=hexc('#b9a8ff');c[f&(np.abs(np.abs(x)-13)<.55)&(y>112)&(y<139)]=W*.68;return c
    M.sdf('body',bf,(-26,80,-22),(26,152,22),1800,['pel','spine','chest'],bp,h=1.1,sc=1.1)
    for q,s in((-1,'R'),(1,'L')):
        sh,el,wr=j(M,'sh'+s),j(M,'el'+s),j(M,'ha'+s);a,b,e=j(M,'lg'+s),j(M,'kn'+s),j(M,'an'+s)
        def seg(P,N,p0,p1,A=W,B=L_,k0=.12,k1=.86):
            d=p1-p0;t=(P-p0)@d/(d@d);c=np.tile(A,(len(P),1));c[(t<k0)|(t>k1)]=D_;c[np.abs(t-.62)<.06]=B;return c
        M.sdf('ua'+s,lambda P,sh=sh,el=el:np.minimum(tube(P,[sh,(sh+el)/2,el],[4.2,4.6,4.0],n=6),ell(P,sh+[q*1.5,1,0],(8.4,8.4,8.4))),np.minimum(sh,el)-11,np.maximum(sh,el)+11,420,['chest','sh'+s,'el'+s],lambda P,N,sh=sh,el=el:np.where((np.linalg.norm(P-sh,axis=1)<9.6)[:,None],L_,D_),h=1.,sc=.9)
        M.sdf('fa'+s,lambda P,el=el,wr=wr:tube(P,[el,el+(wr-el)*.3,wr],[4.6,6.6,7.6],n=7),np.minimum(el,wr)-9,np.maximum(el,wr)+9,420,'el'+s,lambda P,N,el=el,wr=wr:seg(P,N,el,wr,k0=.1,k1=1.02),h=1.,sc=.9);hand(M,s,'#4a4766',k=1.05,curl=.45)
        M.sdf('th'+s,lambda P,a=a,b=b:tube(P,[a,(a+b)/2,b],[7.2,6.6,5.2],n=6),np.minimum(a,b)-9,np.maximum(a,b)+9,420,['pel','lg'+s,'kn'+s],lambda P,N:D_,h=1.1,sc=.6);M.sdf('sh_'+s,lambda P,b=b,e=e:tube(P,[b+[0,2,1],b+(e-b)*.35,e],[6.4,8.2,8.8],n=7),np.minimum(b,e)-10,np.maximum(b,e)+10,520,'kn'+s,lambda P,N,b=b,e=e:seg(P,N,b,e,k0=-.3,k1=1.1),h=1.1,sc=.9)
        M.sdf('ft'+s,lambda P,e=e:np.maximum(smin(ell(P,(e[0],7,6),(10,8.6,16)),tube(P,[(e[0],8,-2),(e[0],15,-2)],[9,8]),3.),-P[...,1]),(e[0]-13,-1,-14),(e[0]+13,26,25),520,'an'+s,lambda P,N:np.where((P[:,1]<3.4)[:,None],D_,np.where((P[:,2]>12)[:,None],L_,W)),h=1.1,sc=.9)
    # an old scarf, torn at the end
    def sf(P):
        o=np.abs(np.hypot(np.hypot(P[...,0]/1.1,P[...,2])-13.5,(P[...,1]-147)*1.05))-0;o=np.hypot(np.hypot(P[...,0]/1.12,P[...,2]*1.06)-12.5,(P[...,1]-148+P[...,2]*.10)*.95)-6.2;t=np.clip((146-P[...,1])/62,0,1);cx,cz=-7-9*t,-14-13*t;w=8.5+7*t;tl=np.maximum(np.abs(P[...,2]-cz-1.6*np.sin(P[...,0]*.45+t*3))-1.7,np.abs(P[...,0]-cx)-w);tl=np.maximum(tl,np.maximum(P[...,1]-147,86+5*np.sin(P[...,0]*.9)-P[...,1]));return smin(o,tl,1.5)
    M.sdf('scarf',sf,(-40,78,-34),(26,162,24),2200,['chest','spine'],lambda P,N:np.where((((P[:,1]<97)&(P[:,1]>93))&(P[:,2]<-10))[:,None],hexc('#ffd9a8'),RO)*(1-.12*(np.sin(P[:,1]*1.6)>.6))[:,None],h=1.2,sc=.8)
    fin(M,c,None,'#8d84cc')
if __name__=='__main__':
    import time
    for n in sys.argv[1:] or ['hero']:t=time.time();globals()[n]();print(n,'%.0fs'%(time.time()-t))
