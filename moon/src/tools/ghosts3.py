# two ghosts of floors 2 and 3: the cook with the long arms, the performer who never leaves the stage
import sys;_a=sys.argv[1:];sys.argv=sys.argv[:1]
import ghosts2 as g2
from ghosts2 import *
todo=_a or['cook','curtain']
def ghost_cook():
    v,H=base('female',{'old':.55,'young':.45},have([('head/head-square',.4),('cheek/l-cheek-volume-decr',.5),('cheek/r-cheek-volume-decr',.5)]),weight='average');m=Mesh();yw=H[0][1];y0=v[:13380,1].min();sk=(.60,.62,.56);m.skin=sk
    body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(1,1,1),True);body_part(m,v,hand+fore>.6,lambda p:np.array(sk)*(.80+.20*noise3(p,5,2))[:,None]);eyes(m,v)
    wh=np.array([.74,.75,.72]);col=lambda P:wh*(1+.10*noise3(P,3,3))[:,None]*(1-.45*np.clip((y0+3.0-P[:,1])/3.,0,1))[:,None]
    p,q,w=garment(v,(hand<.05)&(fore<.75)&(head<.05)&(neck<.5)&((v[:,1]>yw-.1)|(arm+fore>.5)),.18,.10,4,2,sub=1);m.add(p,guv(p,-3,3,yw-1.2,H[3][1]+.5),w,col(p),quads(q));tw=w[:,[6,7,8,9,10,11]].sum(1);sf=Surf(p[tw<.4],0,H[1][2])
    # apron with old gravy, ladle pocket and ties
    def ap(P):
        c=col(P)*np.array([1.0,.98,.90]);a=np.arctan2(P[:,0],P[:,2]);f=(np.abs(a)<1.25)[:,None];n=noise3(P,1.7,9);k=(np.clip((n-.05)*2.6,0,1)*np.clip((1.25-np.abs(a))*3,0,1)*np.clip((yw+.5-P[:,1])*1.2,0,1)*.72)[:,None];return np.where(f,c,c*.80)*(1-k)+np.array([.42,.27,.13])*k
    cone(m,sf,yw+.8,y0+1.35,.85,ap,.55,40,96,.12,9,0,.05,.06,wr=.02);tube(m,[sf.at(yw+.95,a,.11) for a in np.linspace(0,2*np.pi,27)],.09,bone('spine')*.5+bone('hips')*.5,wh*.7,6)
    BP=[[sf.at(yw+.9+k*.40,(u-.5)*1.5*(1-.05*k),.075) for u in np.linspace(0,1,13)] for k in range(8)];BP=np.array(BP).reshape(-1,3);q=np.array([[a*13+b,a*13+b+1,(a+1)*13+b+1,(a+1)*13+b] for a in range(7) for b in range(12)]);n=noise3(BP,1.7,5);k=np.clip((n-.1)*2.2,0,1)[:,None]*.6;add2(m,BP,np.tile(WHITE,(len(BP),1)),bone('chest')*.6+bone('spine')*.4,np.array([.82,.80,.72])*(1-k)+np.array([.42,.27,.13])*k,quads(q))
    body_part(m,v,(leg>.6)&(v[:,1]<yw-3.4)&(v[:,1]>y0+.3),(.20,.21,.20));shoes(m,v,(.62,.62,.58),(.30,.30,.28),.12)
    # white cap that swallows the hair, elastic band
    h=v[(head>.6)&(np.arange(len(v))<13380)];c=(h.max(0)+h.min(0))/2;R=(h.max(0)-h.min(0))/2;P=[];n1,n2=15,40;r=np.random.default_rng(3);bump=1+.045*r.normal(size=n2)
    for i in range(n1):
        t=i/(n1-1);ph=.02+t*1.62
        for j in range(n2):
            a=2*np.pi*j/n2;tl=.30*np.cos(a);k=1.10+.10*np.sin(ph*1.7)-(.16 if i==n1-1 else 0);P.append([c[0]+R[0]*k*bump[j]*np.sin(ph)*np.sin(a),c[1]+.32+R[1]*1.00*np.cos(ph)*1.02+tl*R[1]*t*.75,c[2]-.12+R[2]*(k-.05)*bump[j]*np.sin(ph)*np.cos(a)])
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+(j+1)%n2,i*n2+(j+1)%n2] for i in range(n1-1) for j in range(n2)]);P=np.array(P);add2(m,P,np.tile(WHITE,(len(P),1)),bone('head'),wh*1.02,quads(q))
    tube(m,[P[(n1-1)*n2+j%n2] for j in range(n2+1)],.055,bone('head'),wh*.85,6)
    # flat white mouth cover
    n1,n2=9,17;Q=[]
    for i in range(n1):
        for j in range(n2): a=(j/(n2-1)-.5)*2.0;t=i/(n1-1);Q.append([c[0]+R[0]*(1.03-.20*t)*np.sin(a),c[1]-.22-t*.98,c[2]+R[2]*(1.05+.12*np.sin(t*np.pi)-.10*t)*np.cos(a)+.05])
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1] for i in range(n1-1) for j in range(n2-1)]);Q=np.array(Q);fold=1-.14*(np.sin(np.repeat(np.linspace(0,1,n1),n2)*np.pi*6)>.5);add2(m,Q,np.tile(WHITE,(len(Q),1)),bone('head'),(np.array([.70,.74,.72])*fold[:,None]),quads(q))
    f,X,dy=face_tex(sk,(.10,.09,.08),(.20,.20,.18),1.3,0,.95);done('g_cook',v,H,[('body',m)],f,fabric((1,1,1),12),eye_tex((.85,.85,.75),(.62,.62,.50),.12),1.76)
def ghost_curtain():
    v,H=base('female',{'young':1.},have([('head/head-oval',.7)]+[('eyes/%s-eye-scale-incr'%s,.4) for s in 'lr']),weight='min');m=Mesh();hm=Mesh();yw=H[0][1];y0=v[:13380,1].min();sk=(.86,.85,.80);m.skin=sk
    body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(1,1,1),True);body_part(m,v,hand+fore>.62,lambda p:np.tile([.80,.79,.74],(len(p),1))*(1+.08*noise3(p,5,1))[:,None]);eyes(m,v)   # long white gloves
    rd=np.array([.34,.035,.055]);col=lambda P:rd*(1+.35*noise3(P,2.6,4))[:,None]*(1-.35*np.clip((y0+3.0-P[:,1])/3.,0,1))[:,None]
    p,q,w=garment(v,(hand<.05)&(fore<.55)&(head<.05)&(neck<.5)&((v[:,1]>yw-.1)|(arm+fore>.5)),.15,.09,4,2,sub=1);m.add(p,guv(p,-3,3,yw-1.2,H[3][1]+.5),w,col(p),quads(q));tw=w[:,[6,7,8,9,10,11]].sum(1);sf=Surf(p[tw<.4],0,H[1][2])
    cone(m,sf,yw+.8,y0+.10,2.35,col,.62,18,64,.30,13,0,.10,.06,wr=.02);cone(m,sf,yw+.85,yw-2.2,1.55,lambda P:col(P)*.72,.55,10,64,.26,13,0,.06,.10,wr=.02)
    tube(m,[sf.at(yw+.98,a,.10) for a in np.linspace(0,2*np.pi,27)],.10,bone('spine')*.5+bone('hips')*.5,(.55,.42,.16),6)
    for s in 'LR':   # puffed shoulders
        a=H[B['arm'+s]];e=H[B['fore'+s]];d=(e-a)/np.linalg.norm(e-a);tube(m,[a-d*.15,a+d*.45,a+d*.95,a+d*1.3],(.34,.62,.60,.30),bone('arm'+s)*.7+bone('chest')*.3,rd*1.05,14)
    # pleated white ruff
    ny,nz=H[3][1],H[3][2];P=[];n2=96
    for i in range(3):
        for j in range(n2): a=2*np.pi*j/n2;r=.60+.40*i;wv=.10*np.sin(a*24)*(i/2+.15);P.append([r*np.sin(a),ny-.02+.02*i+wv-.16*np.cos(a)*(i/2),nz+.12+r*np.cos(a)*.98])
    q=np.array([[i*n2+j,(i+1)*n2+j,(i+1)*n2+(j+1)%n2,i*n2+(j+1)%n2] for i in range(2) for j in range(n2)]);P=np.array(P);t=quads(q);add2(m,P,np.tile(WHITE,(len(P),1)),bone('chest')*.6+bone('neck')*.4,(.80,.78,.70),t)
    st=dict(short);st.update(vol=.55,layers=3,mess=.02,grav=.75,w=.20);st['len']=lambda p,c,s,r:(.40 if p[2]>c[2]+.1*s else .95)*s*r.uniform(.9,1.1);hair(hm,v,st,(.10,.07,.06),230)
    hz=v[(head>.6)&(np.arange(len(v))<13380)];bc=np.array([0,hz[:,1].max()-.35,hz[:,2].min()-.10]);n1,n2=9,18;Pb=np.array([[bc[0]+.52*np.sin(a)*np.sin(b),bc[1]+.46*np.cos(a),bc[2]+.44*np.sin(a)*np.cos(b)] for a in np.linspace(.02,np.pi-.02,n1) for b in np.linspace(0,2*np.pi,n2,endpoint=False)]);q=np.array([[a*n2+b,(a+1)*n2+b,(a+1)*n2+(b+1)%n2,a*n2+(b+1)%n2] for a in range(n1-1) for b in range(n2)]);add2(m,Pb,np.tile(WHITE,(len(Pb),1)),bone('head'),np.array([.045,.03,.028])*(1+.5*np.sin(np.arctan2(Pb[:,0],Pb[:,2]-bc[2])*9))[:,None],quads(q))
    hd=Head(v);tube(hm,[(lambda z:hd.c+z[2]*(z[0]+.10))(hd.rad(hd.c+np.array([np.sin(a)*1.,.95,np.cos(a)*.6-.30]))) for a in np.linspace(-1.5,1.5,19)],.07,bone('head'),(.60,.46,.16),6)
    # painted face: white, round cheeks, a drawn smile that goes too far
    f,X,dy=face_tex(sk,(.05,.03,.03),(.60,.06,.08),.5,.0,.15)
    u=np.clip(dy/92,0,1);cx=1276-30*u**1.6;l=np.clip((3.4*(1-u**3)+.6-np.abs(X-cx))/1.4,0,1)*(dy<92);f=f*(1-l[...,None])+np.array([.55,.05,.07])*l[...,None]
    ck=np.exp(-(((X-1205)/21)**2+((dy-62)/19)**2)**2);f=f*(1-.60*ck[...,None])+np.array([.70,.14,.16])*.60*ck[...,None]
    done('g_curtain',v,H,[('body',m),('hair',hm)],f,fabric((1,1,1),14),eye_tex((.04,.04,.04),(.90,.89,.86),.30),1.72)
for t in todo: globals()['ghost_'+t]()
