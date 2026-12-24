"""both heroes' heads after the approved pictures (face/b4.png, face/g4.png: front views made for this game, enlarged with face/sr.py).
The form is lofted as in head2.py; its outline follows the picture, and the face itself is laid on from the front.
python3 head3.py girl|boy [head hair bangs]"""
import sys;_c=sys.argv[1:];sys.argv=sys.argv[:1]
import os
SEX='boy' if 'boy' in _c else 'girl'
import head2 as H,avatar as AV,numpy as np,cv2
from head2 import *
from avatar import BOY,GIRL
if SEX=='boy': import headb as HB
G_=H.G_;HERE=os.path.dirname(os.path.abspath(__file__))
st=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
H.X0,H.X1,H.Y0,H.Y1=-.78,.78,3.02,4.90
# all measures below are pixels of the enlarged picture: py down, half widths from the middle line cx
C=dict(
 girl=dict(img='g4.png',cx=912,ey=1433,s=.0009,kl=.955,kc=.95,EY=3.993,nb=1858,big=1.03,
  out=[(1100,652),(1200,663),(1300,665),(1400,662),(1500,656),(1600,642),(1700,622),(1800,589),(1900,551),(2000,489),(2100,404),(2200,275),(2300,116),(2350,0)],
  hl=[(0,722),(60,712),(130,705),(200,712),(300,748),(390,802),(470,870),(540,960),(585,1060),(618,1160),(632,1260),(634,1360)],
  ex=333,eyex=(1024,1470),eyey=(1165,1560),side=1,iris=(.300,.190,.185),glow=(.46,.31,.30),white=(.905,.885,.880),R=79,skin=(.955,.800,.745),neck=.86),
 boy=dict(img='b4.png',cx=903,ey=1408,s=.00086,kl=.95,kc=.925,EY=3.981,nb=1850,big=1.05,
  out=[(1100,665),(1200,682),(1300,685),(1400,686),(1500,675),(1600,656),(1700,635),(1800,604),(1900,563),(2000,504),(2100,419),(2200,298),(2300,148),(2378,0)],
  hl=[(0,730),(60,716),(130,712),(200,712),(300,722),(400,738),(500,770),(570,830),(610,920),(630,1010),(645,1110),(658,1220),(660,1360)],
  ex=356,eyex=(1010,1500),eyey=(1120,1530),side=1,iris=(.235,.175,.205),glow=(.42,.30,.34),white=(.915,.890,.880),R=82,skin=(.930,.745,.625),neck=.84))[SEX]
def yy(py): py=np.asarray(py,float);e,s=C['ey'],C['s'];return C['EY']-s*(np.minimum(py-e,0)+C['kl']*np.clip(py-e,0,C['nb']-e)+C['kc']*np.maximum(py-C['nb'],0))
def pyy(y):
    d=(C['EY']-np.asarray(y,float))/C['s'];a=C['nb']-C['ey'];return C['ey']+np.where(d<0,d,np.where(d<a*C['kl'],d/C['kl'],a+(d-a*C['kl'])/C['kc']))
OUT=np.array(C['out'],float);OY=yy(OUT[:,0])[::-1];OW=(OUT[:,1]*C['s'])[::-1];CHIN=OY[0]
wid=PI(OY,OW)
# ---- the face picture on the plane of the head
def portrait(pale=False):
    n=H.TS2*2;yv,xv=np.mgrid[0:n,0:n].astype(np.float32);x=H.X0+(xv+.5)/n*(H.X1-H.X0);y=H.Y1-(yv+.5)/n*(H.Y1-H.Y0)
    fp=f'{HERE}/face/{C["img"]}';src=cv2.imread(fp if os.path.exists(fp) else fp.replace('.png','.webp'))[...,::-1].astype(np.float32)/255
    ex=C['ex']*C['s'];r=np.hypot(np.abs(x)-ex,(y-C['EY'])*1.15);z=1+(C['big']-1)*(1-st(.14,.27,r));xs=np.sign(x)*(ex+(np.abs(x)-ex)/z);ys=C['EY']+(y-C['EY'])/z
    px=(C['cx']+xs/C['s']).astype(np.float32);py=pyy(ys).astype(np.float32);im=cv2.remap(src,px,py,cv2.INTER_AREA if False else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # which part of the picture is face: inside the outline, below the hair
    X=np.abs(x);w=wid(np.clip(y,CHIN,OY[-1]));edge=(w*.955-.012-X);hl=np.array(C['hl'],float);hy=np.interp(X/C['s'],hl[:,0],yy(hl[:,1])-.030);m=np.clip(edge/.05,0,1)*np.clip((hy-y)/.05,0,1)*np.clip((y-CHIN-.022)/.05,0,1);m=np.where(X/C['s']>hl[-1,0]+60,0,m).astype(np.float32);m=m*m*(3-2*m)
    # light from one side is evened out: low tones are made the same left and right
    def low(a,ma,sg): k=cv2.GaussianBlur(ma,(0,0),sg)+1e-4;return cv2.GaussianBlur(a*ma[...,None],(0,0),sg)/k[...,None]
    L=low(im,m,n*.020)+1e-3;Lm=(L+L[:,::-1])/2;im=im*np.clip(Lm/L,.75,1.3)
    L=low(im,m,n*.030).mean(2)+1e-3;ref=np.percentile(L[m>.9],72);rim=st(.30,.95,1-np.clip(edge/.42,0,1))*np.clip((4.5-y)/.3,0,1);rim=np.maximum(rim,st(MY-.02,MY-.16,y)*.8);g=np.clip(ref/L,1,1.75)**.80;im=im*(1+(g-1)*rim)[...,None]
    # one eye is the model for both
    e0=st(.03,.075,X)*(1-st(.50,.56,X))*st(yy(C['eyey'][1])-.02,yy(C['eyey'][1])+.05,y)*(1-st(yy(C['eyey'][0])-.02,yy(C['eyey'][0])+.05,y));other=(np.sign(x)!=C['side'])*e0;im=im*(1-other[...,None])+im[:,::-1]*other[...,None]
    # skin colour runs on beyond the picture
    a=im*m[...,None];k=m.copy();S=[(a,k)];
    while S[-1][0].shape[0]>4: q,v=S[-1];S.append((cv2.resize(q,(q.shape[1]//2,q.shape[0]//2),interpolation=cv2.INTER_AREA),cv2.resize(v,(v.shape[1]//2,v.shape[0]//2),interpolation=cv2.INTER_AREA)))
    f=S[-1][0]/np.maximum(S[-1][1],1e-5)[...,None]
    for q,v in S[-2::-1]: f=cv2.resize(f,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_LINEAR);vv=np.clip(v*1.0,0,1)[...,None];f=f*(1-vv)+q
    q=(m>.9)&(y<3.95)&(y>3.45)&(X>.36);sk=np.median(im[q],0).astype(np.float32);C['skin']=tuple(float(v) for v in sk);far=np.clip((X-w*.93)/.10,0,1)*np.clip((OY[-1]+.25-y)/.2,0,1);far=np.maximum(far,np.clip((CHIN+.05-y)/.06,0,1));f=f*(1-far[...,None])+sk*far[...,None];f=cv2.GaussianBlur(f,(0,0),6);im=f*(1-m[...,None])+im*m[...,None]
    al=eyemask(x,y);im=im*al[...,None]+np.array(C['white'],np.float32)*(1-al[...,None])
    if pale: im=ghost(im,x,y,X)
    r_=cv2.resize(np.clip(im,0,1),(H.TS2,H.TS2),interpolation=cv2.INTER_AREA);return np.dstack([r_,cv2.resize(al.astype(np.float32),(H.TS2,H.TS2),interpolation=cv2.INTER_AREA)])
# opening of the eye, traced on the picture (image right eye, from the inner to the outer corner)
EYE=dict(girl=dict(up=[(1123,1470),(1130,1448),(1146,1424),(1166,1404),(1190,1389),(1218,1379),(1250,1375),(1280,1377),(1308,1384),(1335,1396),(1358,1412),(1378,1428),(1392,1440)],lo=[(1392,1440),(1378,1460),(1358,1477),(1330,1492),(1300,1501),(1262,1506),(1225,1504),(1196,1497),(1165,1488),(1140,1481),(1123,1470)]),
 boy=dict(up=[(1127,1428),(1130,1406),(1143,1384),(1163,1366),(1190,1353),(1220,1346),(1255,1344),(1290,1347),(1322,1353),(1352,1363),(1380,1378),(1404,1396),(1416,1408)],lo=[(1416,1408),(1400,1430),(1376,1448),(1345,1462),(1310,1472),(1262,1477),(1222,1475),(1192,1468),(1160,1456),(1138,1443),(1127,1428)]))[SEX]
def zoom(p):   # picture point -> head units, with the slight enlargement of the eyes
    p=np.asarray(p,float);X=np.abs(p[:,0]-C['cx'])*C['s'];Y=yy(p[:,1]);ex=C['ex']*C['s'];r=np.hypot(X-ex,(Y-C['EY'])*1.15);z=1+(C['big']-1)*(1-st(.14,.27,r));return np.stack([ex+(X-ex)*z,C['EY']+(Y-C['EY'])*z],1)
def eyemask(x,y):
    n=x.shape[0];q=np.r_[zoom(EYE['up']),zoom(EYE['lo'])[1:-1]];m=np.zeros((n,n),np.uint8)
    # a smooth closed curve through the points
    from scipy.interpolate import splprep,splev
    for s in(-1,1):
        t,_=splprep([np.r_[q[:,0],q[0,0]]*s,np.r_[q[:,1],q[0,1]]],s=.00002,per=1);a,b=splev(np.linspace(0,1,400),t);cv2.fillPoly(m,[np.int32(np.stack([(a-H.X0)/(H.X1-H.X0)*n,(H.Y1-b)/(H.Y1-H.Y0)*n],1)*16)],255,cv2.LINE_AA,4)
    return 1-cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)/255
def ghost(im,x,y,X):
    g=im@np.array([.35,.5,.15],np.float32);ex=C['ex']*C['s'];im=(im*.30+g[...,None]*.70)*np.array([.70,.78,.80],np.float32);h=G_((X-ex)/.20)*G_((y-C['EY']-.01)/.16)*.62;im=im*(1-h[...,None])+np.array([.12,.09,.11],np.float32)*h[...,None];h=G_(x/.20)*G_((y-MY)/.10)*.35;im=im*(1-h[...,None])+np.array([.27,.25,.29],np.float32)*h[...,None];return im
# ---- form
MY=float(yy({'girl':2013,'boy':2030}[SEX]));NT,NB=float(yy({'girl':1755,'boy':1730}[SEX])),float(yy(C['nb']))
if SEX=='girl': R0=H.R_.copy();CH0=3.268
else: R0=H.R_.copy();CH0=3.220
def ring():
    """chin and mouth rings are moved to the heights of the picture, the neck closes up below"""
    R=R0.copy();k=(C['EY']-CHIN)/(C['EY']-CH0);nb=2.60
    for c in(0,1,2):
        y=R[:,c];R[:,c]=np.where(y>=C['EY'],y,np.where(y>=CH0,C['EY']-(C['EY']-y)*k,nb+(y-nb)*(CHIN-nb)/(CH0-nb)))
    return R
def relief(P,th):
    x,y=P[...,0],P[...,1];X=np.abs(x);fr=np.clip(np.cos(th)*3,0,1)[None,:]*np.clip((P[...,2]-.62)/.25,0,1);ex=C['ex']*C['s'];E=C['EY'];b=SEX=='boy'
    d=-(.046 if b else .040)*G_((X-ex+.004)/.150)*G_((y-E-.045)/.100)+.021*G_((X-ex)/.120)*G_((y-E)/.076)
    top=E+.13;h=np.where(y>NT,1-st(NT,top,y),st(NB-.018,NT,y))**np.where(y>NT,1.75,.9);sg=.052+.026*(1-st(NT,E,y));d+=(.112 if b else .098)*h*G_(x/sg)+.014*G_(x/.075)*st(NT+.05,E,y)*(1-st(E+.10,E+.32,y))
    d+=(.034 if b else .029)*G_((X-.083)/.034)*G_((y-NB-.034)/.036)
    d+=.013*G_(x/.25)*G_((y-MY)/.115)+.019*G_(x/.125)*G_((y-MY-.026)/.022)+.025*G_(x/.112)*G_((y-MY+.034)/.029)-.016*np.exp(-(x/.17)**4)*G_((y-MY)/.010)-.010*G_(x/.13)*G_((y-MY+.093)/.030)+(.024 if b else .016)*G_(x/.15)*G_((y-CHIN-.095)/.058)
    d+=.013*G_((X-.39)/.16)*G_((y-3.74)/.15);P=P.copy();P[...,2]+=d*fr;return P
_R=ring();H.R_=_R;H.relief=relief
if SEX=='boy': H.GIRL=BOY
_shape=H.shape
JAW=None
def jawrow(P,th):
    """last row that still belongs to the face: below it the surface turns under the chin"""
    c=P[:,len(th)//2];i=int(np.argmin(np.abs(c[:,1]-CHIN)+(c[:,2]<.95)*9));return i
def outline(P,row):
    """largest half width of the face seen from the front at every height"""
    Q=P[:row+1].astype(np.float32);a=cv2.resize(Q,(Q.shape[1]*6,Q.shape[0]*10),interpolation=cv2.INTER_LINEAR);f=a[...,2]>.30;ys=np.linspace(CHIN+.01,4.35,90);h=ys[1]-ys[0];w=np.array([np.abs(a[...,0][f&(np.abs(a[...,1]-y)<h*.6)]).max(initial=0) for y in ys]);return ys,w
SH=None
def shape():
    global SH
    if SH is not None: return SH
    P,th=_shape();row=jawrow(P,th);rw=np.clip(1-(np.arange(P.shape[0])-row)/5.,0,1)[:,None]
    for it in range(6):
        ys,w=outline(P,row);t=wid(np.clip(ys,CHIN,OY[-1]));k=np.clip(t/np.maximum(w,.02),.72,1.35);lo=ys<CHIN+.05;k[lo]=np.interp(CHIN+.05,ys,k);k=np.convolve(np.pad(k,3,'edge'),np.ones(7)/7,'valid');y=P[...,1];q=np.interp(y,ys,k);q=1+(q-1)*(1-st(4.16,4.46,y))*rw;wz=st(-.05,.46,P[...,2]);P=P.copy();P[...,0]*=1+(q-1)*wz
    ys,w=outline(P,row);print(SEX,'outline off by at most',round(float(np.abs(w-wid(np.clip(ys,CHIN,OY[-1])))[(ys>CHIN+.03)&(ys<4.15)].max()),4),'chin',round(CHIN,3),'row',row);SH=(P,th);return SH
H.shape=shape
# hair starts where it does in the picture
hl=np.array(C['hl'],float);n_=len(H.LINE)
def line():
    L=H.LINE.copy();hx,hy=hl[:,0]*C['s'],yy(hl[:,1])
    for i in range(n_):
        if L[i,0]<.52 and L[i,2]>.9: L[i,1]=np.interp(L[i,0],hx,hy)+.018
    return L
H.LINE=line()
def params():
    """numbers the game needs to move eyes, lids, brows and mouth"""
    u,l=zoom(EYE['up']),zoom(EYE['lo']);ex=C['ex']*C['s'];pu=np.polyfit(u[:,0]-ex,u[:,1]-C['EY'],4);pl=np.polyfit(l[:,0]-ex,l[:,1]-C['EY'],4)
    return dict(box=[H.X0,H.X1,H.Y0,H.Y1],ex=round(ex,4),ey=C['EY'],R=round(C['R']*C['s']*C['big'],4),up=[round(float(v),4) for v in pu],lo=[round(float(v),4) for v in pl],iris=C['iris'],glow=C['glow'],white=C['white'],my=round(MY,4),mw={'girl':.184,'boy':.188}[SEX],by=round(float(yy({'girl':1240,'boy':1195}[SEX])),4))
if __name__=='__main__':
    what=[w for w in _c if w in('head','hair','bangs')] or ['head','hair','bangs'];b,_=build([]);y0=b[:13380,1].min()-.10;k=1.48/(b[:13380,1].max()-y0);base=BOY if SEX=='boy' else GIRL
    if 'head' in what:
        t=portrait();H.LOOK=dict(skin=C['skin']);m,J,cp,em=H.make()
        if SEX=='boy': HB.burns(cp,NH(shape()[0],build(BOY)[0]),np.random.default_rng(8))
        out(f'h_{SEX}',[('head',m),('ear',em),('cap',cp)],None,J,y0,k,{'h':1.48,'face':params(),'u':round(float(k),6),'y0':round(float(y0),5)})
        wr=lambda f,a:cv2.imwrite(f,(np.dstack([a[...,2::-1],a[...,3]])*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
        wr(f'../img/h_{SEX}.webp',t);cv2.imwrite(f'/home/claude/work/portrait_{SEX}.png',(t[...,2::-1]*255).astype(np.uint8))
        if SEX=='girl': wr('../img/h_girl_g.webp',portrait(True))
    if 'hair' in what:
        if SEX=='girl':
            AV.ELL=False;vh,J=build(GIRL);AV.ELL=True;h=NH(shape()[0],build(GIRL)[0])
            for a,n in {'long':'long01','pony':'ponytail01','bob':'bob02','wave':'bob01','braid':'Braid01','mini':'short03'}.items():
                hp_,fr=part_fringe(fit(hairpart(n,vh,J),style(a)),h,a);out(f'hr_girl_{a}',[('hair',hp_)]+([('fringe',fr)] if fr.n else []),None,None,y0,k)
        else:
            vh,J=build(BOY);h=NH(shape()[0],vh)
            for a,n in {'s1':'short01','s2':'short02','s4':'short04','mini':'short03','bob':'bob02'}.items():
                hp_,fr=part_fringe(fit(hairpart(n,vh,J),HB.style(a)),h,a,False,a!='bob');out(f'hr_boy_{a}',[('hair',hp_)]+([('fringe',fr)] if fr.n else []),None,None,y0,k)
    if 'bangs' in what:
        h=NH(shape()[0],build(base)[0])
        for q in('see','full','side'): out(f'bg_{SEX}_{q}',[('bangs',(HB.bangs if SEX=='boy' else H.bangs)(q,h))],None,None,y0,k)
