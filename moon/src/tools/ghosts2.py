# four more ghosts: the woman who carries her face, the red mask, the one-legged man, the head in the locker
import sys;_a=sys.argv[1:];sys.argv=sys.argv[:1]
from make_chars import *
import chars,json as _j
from avatar import proxy,inorm,tris
todo=_a or['face','mask','leg','lock']
ZW=np.zeros(20)
def tagmesh(*parts):
    """pack several tagged meshes instead of just body+hair"""
    chars.EXTRA=parts
_p=chars.pack
def pack2(name,parts,H,scale,tex,ya,extra=None,q=86):
    out={'name':name,'bones':np.round((H-[0,ya,0])*scale,4).tolist(),'meshes':[]};blob=b''
    for tag,mm in parts:
        p=(np.concatenate(mm.p)-[0,ya,0])*scale;n=np.concatenate(mm.nr);uv=np.concatenate(mm.uv);w=np.concatenate(mm.w);c=np.concatenate(mm.c);t=np.concatenate(mm.t)
        o=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,o,1);ww/=ww.sum(1,keepdims=True);wi=np.round(ww*255).astype(int);wi[:,0]+=255-wi.sum(1)
        a=np.abs(p).max();rec=dict(tag=tag,nv=len(p),ni=int(t.size),sc=float(a),off=len(blob));pad=lambda b:b+b'\0'*(-len(b)%4)
        b=pad((p/a*32767).astype('<i2').tobytes())+pad((n*127).astype('i1').tobytes())+(np.clip(uv,0,1)*65535).astype('<u2').tobytes()+o.astype('u1').tobytes()+wi.astype('u1').tobytes()
        b+=pad((np.clip(c,0,1)*255).astype('u1').tobytes())+pad(t.astype('<u2').tobytes());assert len(p)<65536;blob+=b;out['meshes'].append(rec)
    if extra: out.update(extra)
    open(f'../js/ch/{name}.js','w').write('export const meta='+_j.dumps(out)+';\nexport const data="'+base64.b64encode(blob).decode()+'";\n')
    cv2.imwrite(f'../img/c_{name}.jpg',(np.clip(tex,0,1)[...,::-1]*255).astype(np.uint8),[1,q]);print(name,[(x['tag'],x['nv'],x['ni']//3) for x in out['meshes']],len(blob)//1024,'KB')
def done(name,v,H,parts,face,garm,eye,height,extra=None,y0=None):
    y0=min(x[:,1].min() for t,m in parts for x in m.p) if y0 is None else y0;y1=v[:13380,1].max();s=height/(y1-y0);pack2(name,parts,H,s,atlas(face,garm,eye),y0,{'h':height,**(extra or {})})
def paint_slit(f,X,dy,skin):
    """a dry, dark split from ear to ear; no blood"""
    u=np.clip(dy/112,0,1.05);cx=1274-34*u**1.7;w=(5.2+7*np.sin(np.pi*np.clip(u*.9+.1,0,1)))*(1-np.clip((u-.86)/.16,0,1));m=np.clip((w-np.abs(X-cx))/1.6,0,1)
    f=f*(1-m[...,None])+np.array([.07,.03,.035])*m[...,None]
    tt=(np.abs(X-cx)<w*.62)&(np.abs((dy/7.2)%1-.5)<.36)&(u<.80);tm=(tt&(np.abs(X-cx)>.7)).astype(float);tm=cv2.GaussianBlur(tm,(0,0),.8);f=f*(1-tm[...,None]*.85)+np.array([.72,.68,.58])*tm[...,None]*.85
    e=np.exp(-((np.abs(X-cx)-w-1.4)/2.2)**2)*(u<1.0);f=f*(1-.45*e[...,None])+np.array(skin)*[.62,.40,.40]*.45*e[...,None]
    for k in range(5,100,9): # old stitch marks
        a=np.exp(-((dy-k)/.9)**2)*(np.abs(X-np.interp(k,[0,112],[1274,1240]))<w+4.5)*(k>58);f=f*(1-.5*a[...,None])+.08*a[...,None]
    return f
def strands(v,H,col,name='long01',drop=0.,keep=None,wave=.0):
    """library hair at its full length, darkened by vertex colour"""
    P,U,Q,I=proxy(f'hair/{name}/{name}.json',v);t=tris(Q);m=Mesh();ny=H[3][1]
    if drop: y1=ny+.2;lo=P[:,1]<y1;P[lo,1]=y1-(y1-P[lo,1])*(1+drop)
    if wave: P[:,0]+=wave*np.sin(P[:,1]*1.7+P[:,2]*2)*np.clip((ny+1-P[:,1])/3,0,1)
    nr=inorm(P,t,I);c=np.array([0,np.percentile(P[:,1],70),np.median(P[:,2])]);o=P-c;o/=np.linalg.norm(o,axis=1,keepdims=True);nr=np.where(((nr*o).sum(1)<0)[:,None],-nr,nr);nr=nr*.62+o*.5;nr/=np.linalg.norm(nr,axis=1,keepdims=True)
    k=np.clip((P[:,1]-(ny-.35))/1.6,0,1)[:,None];k=np.ones_like(k) if keep else k;m.add(P,U,k*bone('head')+(1-k)*bone('chest'),col,t,nr);return m
longhair=dict(k='bob',grav=.5,mess=.035,layers=3,w=.23,seg=11,hl=1090,vol=1.15,back=-.55)
def ghost_face():
    v,H=base('female',{'young':1.},have([('head/head-oval',.5)]),weight='min');m=Mesh();hm=Mesh();yw=H[0][1];y0=v[:13380,1].min();sk=(.66,.68,.66);m.skin=sk
    body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(.045,.042,.045));body_part(m,v,hand+fore>.7,np.array(sk)*.95)
    # white burial dress with a wide hem
    p,q,w=garment(v,(hand<.2)&(head<.05)&(neck<.6)&((v[:,1]>yw-.1)|(arm+fore>.5)),lambda p:np.full(len(p),.16),.10,4,2,sub=1);col=lambda P:np.array([.70,.69,.64])*(1+.12*noise3(P,3,3))[:,None]*(1-.55*np.clip((y0+2.4-P[:,1])/2.6,0,1))[:,None]
    m.add(p,guv(p,-3,3,yw-1.2,H[3][1]+.5),w,col(p),quads(q));tw=w[:,[6,7,8,9,10,11]].sum(1);sf=Surf(p[tw<.4],0,H[1][2]);cone(m,sf,yw+.7,y0+.15,1.25,col,.55,16,48,.16,9,0,.28,.06,wr=.03)
    for s in 'LR':   # drooping sleeves
        a,b=H[B['fore'+s]],H[B['hand'+s]];d=(b-a)/np.linalg.norm(b-a);tube(m,[a+d*.2,a+d*1.1,b-d*.55,b-d*.12],(.32,.42,.52,.55),bone('fore'+s),(.62,.61,.57),12)
    tube(m,[sf.at(yw+1.9,a,.10) for a in np.linspace(0,2*np.pi,25)],.10,bone('spine')*.6+bone('hips')*.4,(.52,.51,.47),6)
    st=dict(longhair);st['len']=lambda p,c,s,r:3.5*s*r.uniform(.8,1.06);st['hl']=1108;st['back']=-.2;st['layers']=2;hair(hm,v,st,(.20,.19,.20),190);hl=strands(v,H,(.34,.32,.34),drop=.25)
    # the face she carries
    k=Mesh();k.skin=sk;h=v[(head>.6)&(np.arange(len(v))<13380)];c=(h.max(0)+h.min(0))/2;body_part(k,v,(head>.75)&(v[:,2]>c[2]+.02)&(v[:,1]>c[1]-1.5),(1,1,1),True);eyes(k,v)
    T_=np.array([0,H[2][1]+1.75,sf.at(H[2][1]+.35,0,.05)[2]+.50]);R=axr(np.array([1.,0,0]),-.12)
    for i in range(len(k.p)):
        P=(k.p[i]-[0,c[1],c[2]+.35])*1.10@R.T+T_;k.p[i]=P;k.nr[i]=k.nr[i]@R.T;k.w[i]=np.tile(bone('chest'),(len(P),1))
    f,X,dy=face_tex((.80,.78,.73),(.05,.05,.05),(.36,.24,.25),.5,0,.55);done('g_face',v,H,[('body',m),('hair',hm),('hairL',hl),('face',k)],f,fabric((1,1,1),4),eye_tex((.05,.05,.05),(.86,.85,.80),.9),1.68)
def ghost_mask():
    v,H=base('female',{'young':1.},have([('head/head-oval',.7),('chin/chin-width-decr',.4)]+[('eyes/%s-eye-scale-incr'%s,.5) for s in 'lr']));m=Mesh();hm=Mesh();yw=H[0][1];y0=v[:13380,1].min();sk=(.80,.74,.69);m.skin=sk
    body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(1,1,1),True);body_part(m,v,hand+fore>.8,np.array(sk)*.95);body_part(m,v,(leg>.6)&(v[:,1]<yw-3.0)&(v[:,1]>y0+.3),(.035,.032,.036));eyes(m,v)
    ct=np.array([.66,.58,.46]);col=lambda P:ct*(1+.10*noise3(P,3,3))[:,None]*(1-.30*np.clip((yw-3-P[:,1])/3,0,1))[:,None]
    p,q,w=garment(v,(hand<.25)&(head<.05)&(neck<.5)&((v[:,1]>yw-.1)|(arm+fore>.5)),.17,.08,4,2,sub=1);m.add(p,guv(p,-3,3,yw-1.2,H[3][1]+.5),w,col(p),quads(q));tw=w[:,[6,7,8,9,10,11]].sum(1);sf=Surf(p[tw<.4],0,H[1][2]);cone(m,sf,yw+.75,yw-3.7,.62,col,.72,15,48,.09,8,0,.02,.05,wr=.02)
    tube(m,[sf.at(yw+.95,a,.09) for a in np.linspace(0,2*np.pi,27)],.12,bone('spine')*.5+bone('hips')*.5,ct*.72,6);bx=sf.at(yw+.95,.0,.16);box(m,bx,[.42,.34,.12],bone('spine')*.5+bone('hips')*.5,(.16,.11,.07))
    for s in(-1,1):   # wide lapels and buttons
        for k in range(4): box(m,sf.at(yw+1.5+k*.62,s*.34,.05),[.13,.13,.07],bone('chest')*.6+bone('spine')*.4,(.10,.07,.05))
    ny,nz=H[3][1],H[3][2];P=[];n2=19
    for i in range(3):
        for j in range(n2): a=.42+(2*np.pi-.84)*j/(n2-1);r=.74+.17*i;P.append([r*1.12*np.sin(a),ny+.02+.34*i,nz+.12+r*np.cos(a)])
    q=np.array([[i*n2+j,i*n2+j+1,(i+1)*n2+j+1,(i+1)*n2+j] for i in range(2) for j in range(n2-1)]);add2(m,P,np.tile(WHITE,(len(P),1)),bone('chest'),ct*.9,quads(q))
    shoes(m,v,(.05,.035,.035),(.02,.02,.02),.07)
    hl=strands(v,H,(.30,.27,.27))
    # the mask is its own piece so that it can be taken off
    k=Mesh();U_={}
    for f_ in F['body']:
        for i_,t_ in f_: U_.setdefault(i_,(VT[t_][0]*1400,abs((1-VT[t_][1])*1400-723)))
    ins=lambda i_:i_ in U_ and head[i_]>.5 and 895<U_[i_][0]<1395 and 1203+.20*U_[i_][1]<U_[i_][0]<1346-.30*max(0,U_[i_][1]-40) and U_[i_][1]<104
    fs=[[i_ for i_,_ in f_] for f_ in F['body'] if len(f_)==4 and all(ins(i_) for i_,_ in f_)];ids=np.unique(fs);mp={a:b for b,a in enumerate(ids)};q=np.array([[mp[i_] for i_ in f_] for f_ in fs]);p=v[ids];b=border(q)
    from collections import Counter
    ec=Counter(tuple(sorted((f_[i_],f_[(i_+1)%4]))) for f_ in q for i_ in range(4));nb={}
    for (a_,b_),n_ in ec.items():
        if n_==1: nb.setdefault(a_,[]).append(b_);nb.setdefault(b_,[]).append(a_)
    for _ in range(14):
        o_=p.copy()
        for a_,l_ in nb.items(): p[a_]=o_[a_]*.4+.6*np.mean(o_[l_],0)
    p=smooth(p,q,30,b,.6);p=p+normals(p,quads(q))*.10;p=smooth(p,q,10,b);dx=np.array([U_[a][1] for a in ids]);yy=(p[:,1]-p[:,1].min())/np.ptp(p[:,1]);fold=1-.16*(np.sin(yy*np.pi*7)>.55)
    p,q,(c_,)=subdiv(p,q,[np.array([.68,.05,.055])*fold[:,None]]);add2(k,p,np.tile(WHITE,(len(p),1)),bone('head'),c_,quads(q))
    for s_ in(-1,1):
        e_=[a for a in ids if v[a][0]*s_>0];o_=max(e_,key=lambda a:U_[a][1]-abs(U_[a][0]-1245)*.8);u_=max(e_,key=lambda a:U_[a][1]*.5+(U_[a][0]-1250)*.9);ear=np.array([v[o_][0]*1.03+s_*.10,v[o_][1]+.10,v[o_][2]-.62])
        for a in(o_,u_): tube(k,[v[a]+[s_*.06,0,.05],(v[a]+ear)/2+[s_*.10,0,.02],ear],.020,bone('head'),(.5,.05,.05),5)
    f,X,dy=face_tex(sk,(.04,.035,.035),(.42,.10,.12),.9,.03,.42);f=paint_slit(f,X,dy,sk);done('g_mask',v,H,[('body',m),('hairL',hl),('mask',k)],f,fabric((1,1,1),6),eye_tex((.10,.05,.04),(.86,.84,.82),.34),1.74)
def ghost_leg():
    v,H=base('male',{'young':.45,'old':.55},have([('cheek/l-cheek-volume-decr',.6),('cheek/r-cheek-volume-decr',.6)]),weight='min');m=Mesh();hm=Mesh();yw=H[0][1];y0=v[:13380,1].min();sk=(.56,.60,.55);m.skin=sk
    lost=fsum(['thighR','shinR','footR']);body_part(m,v,(head+neck+W[:,2]>.6)&(v[:,1]>H[3][1]-.9),(1,1,1),True);body_part(m,v,hand+fore>.75,np.array(sk)*.9);body_part(m,v,(fsum(['footL','shinL'])>.6)&(v[:,1]<yw-5.2),np.array(sk)*.75);eyes(m,v)
    cl_=lambda P:np.array([.63,.60,.52])*(1+.22*noise3(P,3,5))[:,None]*(1-.5*np.clip((y0+3.2-P[:,1])/3.2,0,1))[:,None]
    p,q,w=garment(v,(hand<.2)&(head<.05)&(neck<.6)&((v[:,1]>yw-.4)|(arm+fore>.5)),.20,.12,4,2,sub=1);m.add(p,guv(p,-3,3,yw-1.2,H[3][1]+.5),w,cl_(p),quads(q));tw=w[:,[6,7,8,9,10,11]].sum(1);sf=Surf(p[tw<.4],0,H[1][2]);cone(m,sf,yw+.7,yw-1.0,.30,cl_,.5,6,44,.07,9,0,.22,.05,wr=.03)
    p,q,w=garment(v,(leg+W[:,0]>.5)&(v[:,1]<yw+.3)&(v[:,1]>y0+1.7)&(arm<.05)&~((lost>.5)&(v[:,1]<yw-2.3)),.24,.10,5,4,sub=1);r_=(w[:,[15,16,17]].sum(1)>.5);k=np.clip((yw-1.3-p[:,1])/1.2,0,1)*r_;c=np.array([H[15][0],yw-2.75,H[15][2]]);p=p*(1-k[:,None]**2*.94)+c*(k[:,None]**2*.94);m.add(p,np.tile(WHITE,(len(p),1)),w,cl_(p),quads(q))
    box(m,c+[0,.05,0],[.52,.40,.52],bone('thighR'),(.42,.39,.33),bev=.7);tube(m,[c+[.05,0,.1],c+[.35,-.35,.3],c+[.42,-.85,.25]],(.09,.08,.05),bone('thighR'),(.46,.43,.36),6)
    # headband
    hd=Head(v);tube(m,[(lambda z:hd.c+z[2]*(z[0]+.05))(hd.rad(hd.c+np.array([np.sin(a),.42,np.cos(a)]))) for a in np.linspace(0,2*np.pi,27)],.10,bone('head'),(.66,.63,.55),6)
    st=dict(bob);st.update(mess=.13,vol=1.0,w=.15,seg=8);st['len']=lambda p,c,s,r:(.55 if p[2]>c[2]+.35*s else 2.0)*s*r.uniform(.55,1.2);hair(hm,v,st,(.36,.34,.32),170)
    f,X,dy=face_tex(sk,(.10,.09,.08),(.24,.16,.16),1.1,0,1.0);done('g_leg',v,H,[('body',m),('hair',hm)],f,fabric((1,1,1),9),eye_tex((.55,.55,.50),(.70,.68,.60),.16),1.70)
def ghost_lock():
    v,H=base('female',{'young':.8,'child':.2},have([('head/head-oval',.4)]+[('eyes/%s-eye-scale-incr'%s,1.) for s in 'lr']+[('eyes/%s-eye-height2-incr'%s,.9) for s in 'lr']+[('mouth/mouth-scale-horiz-incr',.6),('mouth/mouth-angles-up',.8)]));m=Mesh();hm=Mesh();sk=(.60,.66,.66);m.skin=sk
    body_part(m,v,(head+neck>.85)&(v[:,1]>H[3][1]+.25),(1,1,1),True);eyes(m,v);c=np.array([0,H[3][1]+.32,H[3][2]+.05]);box(m,c,[.86,.5,.9],bone('head'),(.03,.03,.035),bev=.8)
    hl=strands(v,H,(.26,.27,.29),drop=.55,keep=1,wave=.10)
    f,X,dy=face_tex(sk,(.03,.03,.035),(.28,.12,.15),.3,0,.95);done('g_lock',v,H,[('body',m),('hairL',hl)],f,None,eye_tex((.05,.05,.05),(.90,.89,.86),.22),1.60,y0=v[:13380,1].min())
if __name__=="__main__":
  for t in todo: globals()['ghost_'+t]()
