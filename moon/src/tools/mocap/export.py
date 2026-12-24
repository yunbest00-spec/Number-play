# picks clean stretches of real motion, joins them into loops and writes them for the game (bk/mo.bin)
import numpy as np,json,struct,sys
from rt import*
from legs import curves
UP=[0,1,2,3,4,18,6,7,8,19,9,10,11];LG=[12,13,14,15,16,17]
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def slerp(a,b,t):
    d=(a*b).sum(-1,keepdims=True);b=np.where(d<0,-b,b);d=np.abs(d);th=np.arccos(np.clip(d,-1,1));s=np.sin(th);t=np.broadcast_to(np.asarray(t,float).reshape(-1,*([1]*(a.ndim-1))),d.shape)
    w0=np.where(s>1e-4,np.sin((1-t)*th)/np.maximum(s,1e-9),1-t);w1=np.where(s>1e-4,np.sin(t*th)/np.maximum(s,1e-9),t);r=w0*a+w1*b;return r/np.linalg.norm(r,axis=-1,keepdims=True)
def pose(o,yaw=None,win=31):
    """local rotations against the heading, and the way of the pelvis around its smooth path"""
    W=o['W'];n=o['n'];y=o['yaw'] if yaw is None else yaw;Hd=ry(-y);G=np.einsum('nab,njbc->njac',Hd,W);L=np.empty((n,20,4))
    for j in range(20):
        p=PAR[j];L[:,j]=quat(G[:,j]) if p<0 else quat(np.einsum('nba,nbc->nac',G[:,p],G[:,j]))
    P=o['src'];N=o['N'];mid=(P[:,N.index('LeftUpLeg')]+P[:,N.index('RightUpLeg')])/2-[0,o['fl'],0];mid=mid*o['k'];r=(H[12]+H[15])/2-H[0];hip=mid-np.einsum('nab,b->na',W[:,0],r)
    c=contacts(o);an=np.concatenate([o['ank%d'%i][c[i],1] for i in(0,1)]) if c[0].any() or c[1].any() else o['ank0'][:,1];hip[:,1]+=H[14][1]-np.median(an)
    w=min(win,n if n%2 else n-1);path=np.stack([smooth(hip[:,0],w),smooth(hip[:,2],w)],-1);d=hip[:,[0,2]]-path;cy,sy=np.cos(y),np.sin(y);off=np.stack([d[:,0]*cy-d[:,1]*sy,hip[:,1]-H[0][1],d[:,0]*sy+d[:,1]*cy],-1)
    return L,off
def cont(q):
    for i in range(1,len(q)):
        f=(q[i]*q[i-1]).sum(-1)<0;q[i][f]*=-1
    return q
def cyc(names,maxc=10,turn=.20,foot='R',tol=.16,skip=()):
    """steady cycles, start to start of the same foot"""
    S=[]
    for nm in names:
        o=retarget(nm);C=contacts(o);s=strikes(C[0 if foot=='L' else 1]);z=strikes(C[1 if foot=='L' else 0]);
        if len(s)<2:continue
        md=int(np.median(np.diff(s)));L,off=pose(o,win=md|1);v=np.hypot(*np.diff(o['hip'][:,[0,2]],axis=0).T)
        for a,b in zip(s[:-1],s[1:]):
            m=z[(z>a)&(z<b)]
            if len(m)!=1 or a<3 or b>o['n']-4 or (nm,a) in skip:continue
            S.append(dict(nm=nm,a=a,b=b,m=m[0],L=L,off=off,t=abs(o['yaw'][b]-o['yaw'][a]),d=b-a,v=v[a:b].mean()*30))
    if not S:raise SystemExit('no cycles '+str(names))
    D=np.median([s['d'] for s in S]);V=np.median([s['v'] for s in S]);G=[s for s in S if s['t']<turn and abs(s['d']/D-1)<tol and abs(s['v']/V-1)<.3];print(names[0],'cycles',len(S),'good',len(G),'cycle %.2fs speed %.2f'%(D/30,V))
    # neighbours in time stay together, then the most similar next one
    G=G[:maxc*3];used=[G[0]];rest=G[1:]
    def key(s,e):f=s['b' if e else 'a'];return np.concatenate([s['L'][f][UP].ravel(),s['off'][f]*4])
    def dist(a,b):
        x=a.copy();y=b.copy();q=x[:52].reshape(13,4);r=y[:52].reshape(13,4);r=np.where((q*r).sum(-1,keepdims=True)<0,-r,r);return np.abs(q-r).sum()+np.abs(x[52:]-y[52:]).sum()
    while rest and len(used)<maxc:
        l=used[-1];n=[r for r in rest if r['nm']==l['nm'] and r['a']==l['b']] or [min(rest,key=lambda r:dist(key(l,1),key(r,0)))];used.append(n[0]);rest.remove(n[0])
    # best closing: cut the tail so that the end looks like the start
    return used
def join(used,foot='R',fade=4):
    q=[];o=[];ph=[];p0=.5 if foot=='R' else 0.
    for i,s in enumerate(used):
        n=used[(i+1)%len(used)];p=used[i-1];a,b,m=s['a'],s['b'],s['m'];f=np.arange(a,b);Q=s['L'][f].copy();O=s['off'][f].copy()
        # half of the difference to the neighbour is taken over on each side of the seam
        def mixin(oth,base,sel,w):
            Q[sel]=slerp(Q[sel],oth['L'][base],w);O[sel]=O[sel]*(1-w[:,None])+oth['off'][base]*w[:,None]
        if not(p['nm']==s['nm'] and p['b']==a):
            k=np.arange(fade);bi=np.clip(p['b']+k,0,len(p['L'])-1);mixin(p,bi,k,.5*(1-sm((k+.0)/fade)))
        if not(n['nm']==s['nm'] and n['a']==b):
            k=np.arange(1,fade);se=b-a-k;bi=np.clip(n['a']-k,0,None);mixin(n,bi,se,.5*(1-sm(k/fade)))
        q.append(Q);o.append(O);ph.append(p0+i+np.where(f<m,(f-a)/(m-a)*.5,.5+(f-m)/(b-m)*.5))
    return cont(np.concatenate(q)),np.concatenate(o),np.concatenate(ph),len(used)
def free(nm,t0,t1,fade=10,rev=False,yawk=31,keepyaw=False):
    """a stretch in real time, closed to a loop"""
    o=retarget(nm,yawk);y=o['yaw'];y=np.full_like(y,np.median(y[int(t0*30):int(t1*30)])) if keepyaw else y;L,off=pose(o,y,61);a,b=int(t0*30),min(int(t1*30),o['n']-1);Q=L[a:b].copy();O=off[a:b].copy()
    if rev:Q=Q[::-1].copy();O=O[::-1].copy()
    for j in range(20):cont(Q[:,j:j+1])
    n=len(Q);k=np.arange(fade);w=sm((k+.5)/fade)
    # the last frames run into the ones before the start
    H_=Q[:fade].copy();Ho=O[:fade].copy();Q2=Q[:n-fade].copy();O2=O[:n-fade].copy();Q2[:fade]=slerp(Q[n-fade:],H_,w);O2[:fade]=O[n-fade:]*(1-w[:,None])+Ho*w[:,None]
    return cont(Q2),O2
def loop(nm,t0,t1,lo=1.2,hi=3.0,fade=6,by='hips',keepyaw=False,rev=False,win=61):
    """finds the stretch between t0 and t1 whose end looks most like its start"""
    o=retarget(nm,31,by=by);y=o['yaw'];a=int(t0*30);b=min(int(t1*30),o['n']-1);y=np.full_like(y,np.median(y[a:b])) if keepyaw else y;L,off=pose(o,y,win);J=UP+LG
    F_=np.concatenate([L[:,J].reshape(len(L),-1),off*3],1);best=(9e9,a,b)
    for i in range(a+fade,b-int(lo*30)):
        for j in range(i+int(lo*30),min(b,i+int(hi*30))):
            q=0
            for k in(0,2):
                x,z=L[i+k][J],L[j+k][J] if j+k<len(L) else L[j][J];s=np.sign((x*z).sum(-1,keepdims=True));q+=np.abs(x-z*s).sum()+np.abs(off[i+k]-off[min(j+k,len(L)-1)]).sum()*3
            if q<best[0]:best=(q,i,j)
    q,i,j=best;Q=L[i:j].copy();O=off[i:j].copy();n=j-i;k=np.arange(fade);w=sm((k+1)/(fade+1))
    # run into the frames before the start
    se=n-fade+k;Q[se]=slerp(Q[se],L[i-fade+k],w);O[se]=O[se]*(1-w[:,None])+off[i-fade+k]*w[:,None]
    if rev:Q=Q[::-1].copy();O=O[::-1].copy()
    v=np.hypot(*np.diff(o['hip'][i:j][:,[0,2]],axis=0).T).sum()/n*30;p=o['hip'][:,[0,2]];net=np.hypot(*(p[j]-p[i]))/n*30;print(nm,'loop %.1f-%.1fs'%(i/30,j/30),'misfit %.1f'%q,'path %.2f m/s'%v,'net %.2f'%net);return cont(Q),O,round(float(net),2)
OUT=[];DATA=[]
def put(name,q,o,ph=None,cy=0,legs=0,**kw):
    J=UP+(LG if legs else []);a=np.concatenate([np.concatenate([q[:,j,:3]*np.where(q[:,j,3:]<0,-1,1) for j in J],1),o],1);
    # the fourth number of a rotation follows from the other three (they are kept with a positive one)
    d=np.round(np.concatenate([a[:,:-3]*32767,a[:,-3:]*20000],1)).astype(np.int16);m=dict(n=name,f=len(d),j=J,c=cy,**kw);
    if ph is not None:m['ph']=[round(float(x),3) for x in ph]
    OUT.append(m);DATA.append(d);print('  ->',name,len(d),'frames',round(d.nbytes/1024),'KB')
def write(path):
    h=json.dumps(OUT,separators=(',',':')).encode();h+=b' '*((4-len(h)%4)%4);b=struct.pack('<I',len(h))+h+b''.join(d.astype('<i2').tobytes() for d in DATA);open(path,'wb').write(b);print(path,round(len(b)/1024),'KB')
def leg(names):
    m,s=curves(names,verbose=0);return dict(k=[round(float(x),3) for x in m[0]],h=[round(float(x),3) for x in m[1]-m[1][-1]],p=[round(float(x),2) for x in m[2]],s=[round(float(x),2) for x in s])
