import sys,json,cv2,numpy as np;sys.path[:0]=['p3','.']
from mesh import build
import pack
from PIL import Image
D=json.load(open('src/p3.json'))
HEAD={'gorilla':'head','rhino':'head','mantis':'head','boss':'head'}
for k in('gorilla','rhino','scorp','mantis','beetle','drone'):
    src,sc,foot,parts=pack.R[k];I=cv2.imread(f'cut/{src}.png',-1);h,w=I.shape[:2];A=I[...,3]
    # back picture: same armour without the glowing eyes, calmer and a little darker, with a spine of plates
    f=I[:,:,:3].copy();hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);gl=((hsv[...,2]>150)&(hsv[...,1]>110)).astype(np.uint8);gl=cv2.dilate(gl,np.ones((9,9)))
    b=cv2.inpaint(f,gl,5,cv2.INPAINT_TELEA);b=cv2.addWeighted(b,.55,cv2.GaussianBlur(b,(0,0),9),.45,0)
    hp=[p for p in parts if p[0]==HEAD.get(k)]
    if hp:
        m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array(hp[0][4],np.int32)],1);bl=cv2.GaussianBlur(b,(0,0),26);b=np.where(m[...,None]>0,(b*.25+bl*.75).astype(np.uint8),b)
    if k=='drone':
        yy,xx=np.mgrid[0:h,0:w];b=cv2.GaussianBlur(b,(0,0),16);c=(w//2,int(h*.5))
        for r,cc in((int(w*.26),(70,62,66)),(int(w*.2),(36,32,36)),(int(w*.13),(92,82,88)),(int(w*.075),(30,120,255)),(int(w*.045),(150,225,255))):cv2.circle(b,c,r,cc,-1,cv2.LINE_AA)
    x0,x1=int(w*.40),int(w*.60)
    ys=np.where(A[:,w//2]>90)[0]
    if k in('gorilla','rhino') and len(ys):
        for i in range(5):
            y=int(ys[0]+(ys[-1]-ys[0])*(.16+.12*i));cv2.fillPoly(b,[np.array([[x0+i*4,y],[x1-i*4,y],[x1-14-i*4,y+20],[x0+14+i*4,y+20]],np.int32)],(74,66,72),cv2.LINE_AA);cv2.line(b,(x0+i*4,y),(x1-i*4,y),(150,140,150),2,cv2.LINE_AA)
    cv2.imwrite('/tmp/fb.png',np.dstack([(b*.86).astype(np.uint8),A]))
    # part list: pivot-relative meshes; depth follows the thickness of each piece
    bw=min(w,h);bd={'gorilla':.24,'rhino':.26,'scorp':.17,'mantis':.10,'beetle':.24,'drone':.34}[k]*bw
    out=[('body','body',foot,None,[(-5,-5),(w+5,-5),(w+5,h+5),(-5,h+5)],dict(d=bd,b=bd*.9,r=.8,pri=-9,step=12,ov={'gorilla':34,'rhino':40,'scorp':10,'mantis':8,'beetle':14,'drone':0}[k]))]
    # body polygon = everything the limbs do not claim
    for n,par,pv,z,pl in parts:
        d=cv2.distanceTransform((np.pad((pack.poly((h,w),pl)&(A>90)).astype(np.uint8),1)),cv2.DIST_L2,5);R=np.percentile(d[d>0],98)
        q=float(np.clip(z*.13,-.34,.5))*bd
        if k=='scorp' and n=='tail':q=0
        out.append((n,n,pv,None,pl,dict(d=R*1.05,b=R*1.0,r=.8,pri=z,z=q,step=10)))
    f=I[:,:,:3].astype(np.float32)/255;I[:,:,:3]=(255*np.clip(f**.78*1.06,0,1)).astype(np.uint8);cv2.imwrite('/tmp/ff.png',I)
    J=build('p3_'+k,'/tmp/ff.png','/tmp/fb.png',out,{'gorilla':.62,'rhino':.62,'scorp':.6,'mantis':.62,'beetle':.6,'drone':.62}[k],11)
    piv={q[0]:q[2] for q in out};B=[['body',None,0,0,0]]+[[n,par,pv[0]-piv[par][0],-(pv[1]-piv[par][1]),0] for n,par,pv,z,pl in parts]
    # parents first
    B2=[];
    while len(B2)<len(B):
        for q in B:
            if q not in B2 and(q[1] is None or any(z[0]==q[1] for z in B2)):B2.append(q)
    D[k]=dict(tex='p3_'+k,H=foot[1],bones=B2,parts=J,flat=round(sc,3),box=[round(w*.62),round(foot[1]*1.12+(360 if k=='drone' else 0)),round(foot[1]*.16)])
    at=cv2.cvtColor(np.array(Image.open(f'dist/a/p3_{k}.webp').convert('RGB')),cv2.COLOR_RGB2BGR)
    for i,(hh,s,v) in((2,((2,18),1.45,1.12)),(3,((96,150),1.15,1.2))):
        o=pack.shift(np.dstack([at,np.full(at.shape[:2],255,np.uint8)]),hh,s,v)[:,:,:3];Image.fromarray(o[:,:,::-1]).save(f'dist/a/p3_{k}{i}.webp',quality=84,method=6);D[f'{k}{i}']=dict(D[k],tex=f'p3_{k}{i}',bin='p3_'+k)
json.dump(D,open('src/p3.json','w'),separators=(',',':'))
