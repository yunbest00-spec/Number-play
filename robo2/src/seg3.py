import cv2,numpy as np
from seg import mask
from pathlib import Path
def finish(n,im,a):
    core=(a>.95).astype(np.uint8)
    f=cv2.inpaint(im,((a<=.95)&(cv2.dilate(core,np.ones((9,9)))>0)).astype(np.uint8),3,cv2.INPAINT_TELEA)
    out=np.dstack([f,(a*255).astype(np.uint8)]);ys,xs=np.where(a>.1)
    out=out[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite(f'cut/{n}.png',out);return out
def light(n):
    im=cv2.imread(f'ref/{n}.png')[:,:,:3]
    pad=[(im.astype(int)-0)]
    x0,x1,y0,y1={'e_boss':(75,525,0,600),'p_idle':(0,600,0,600),'p_run1':(0,600,12,600),'p_run2':(0,588,12,600),'p_punch':(12,600,0,588),'p_kick':(0,600,0,588),'p_leap':(0,588,0,588),'e_beetle':(7,600,24,578),'e_mantis':(0,600,24,578),'e_drone':(0,577,24,600),'e_gorilla':(24,600,0,576),'e_scorp':(0,600,0,576),'e_rhino':(0,576,0,576)}[n]
    im=im[y0:y1,x0:x1];m=mask(im);h,w=m.shape
    L=im.astype(np.float32);bgc=np.median(np.concatenate([L[4:14].reshape(-1,3),L[:,4:10].reshape(-1,3)]),0)
    d=np.abs(L-cv2.GaussianBlur(L,(0,0),1)*0-bgc).max(2)
    g=(d<(26 if n=='e_boss' else 8 if n in('p_kick','p_run2') else 13)).astype(np.uint8)
    gb=np.pad(g,1,constant_values=1);k,l,s,_=cv2.connectedComponentsWithStats(gb,connectivity=4);l=l[1:-1,1:-1];root=0
    lab=np.unique(np.concatenate([np.pad(l,1)[0:0].ravel(),l[0],l[-1],l[:,0],l[:,-1]]))
    bgm=np.zeros((h,w),bool);tot=[(j,(l==j).sum()) for j in lab]
    for j in lab:
        if j and s[j,4]>800: bgm|=(l==j)
    fl=cv2.GaussianBlur(L,(0,0),1.2)
    for j in range(1,k):
        r=(l==j);A=r.sum()
        if n[0]=='e' and A>12 and not bgm[r].any() and np.abs(np.median(L[r],0)-bgc).max()<16: bgm|=r;continue
        if A>150 and not bgm[r].any():
            er=cv2.erode(r.astype(np.uint8),np.ones((3,3)))>0
            if er.sum()<60: continue
            sd=L[er].std(0).max();md=np.abs(np.median(L[er],0)-bgc).max();mm=m[er].mean()
            if sd<2.6 and md<6 and mm<.75: bgm|=r
    fg=(~bgm).astype(np.uint8)
    # drop remote junk using isnet
    k,l,s,_=cv2.connectedComponentsWithStats(fg);b=1+np.argmax([ (m[l==j].sum()) for j in range(1,k)]);fg=(l==b).astype(np.uint8)
    if n!='e_mantis': fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3)))
    # shadows: near feet, isnet low & low saturation
    sat=L.max(2)-L.min(2);sh=(m<.12)&(sat<14)&(L.mean(2)>95)&(L.mean(2)<bgc.mean()+4);sh=cv2.morphologyEx(sh.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)))>0
    if n in('e_boss',): fg[sh]=0;fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3)))
    er=cv2.erode(fg,np.ones((3,3)))
    a=cv2.GaussianBlur(er.astype(np.float32),(0,0),.8);a=np.clip(a*1.25-.05,0,1)
    return finish(n,im,a)
def poly(sh,pts):
    z=np.zeros(sh,np.uint8);cv2.fillPoly(z,[np.array(pts,np.int32)],1,cv2.LINE_8);return z>0
def dark(n,im,polys):
    m=mask(im);a=np.clip((m-.35)/.5,0,1)
    b=(a>.3).astype(np.uint8);k,l,s,_=cv2.connectedComponentsWithStats(b);b=(l==1+np.argmax(s[1:,4]))
    a=a*(cv2.dilate(b.astype(np.uint8),np.ones((3,3)))>0)
    P=np.zeros(m.shape,np.float32)
    for p in polys:P[poly(m.shape,p)]=1
    P=cv2.GaussianBlur(P,(0,0),1);a=np.maximum(a,P)
    return finish(n,im,a)
def show(names,cell=400,cols=5,bg=(70,190,70),out='/tmp/sheet.jpg'):
    T=[]
    for n in names:
        o=cv2.imread(f'cut/{n}.png',-1);s=cell/max(o.shape[:2]);o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        c=np.full((cell,cell,3),bg,np.uint8);h,w=o.shape[:2];h=min(h,cell);w=min(w,cell);A=o[:h,:w,3:]/255.;c[:h,:w]=o[:h,:w,:3]*A+c[:h,:w]*(1-A);T.append(c)
    while len(T)%cols:T.append(np.zeros((cell,cell,3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]))
if __name__=='__main__':
    L='p_idle p_run1 p_run2 p_punch p_kick p_leap e_beetle e_mantis e_drone e_gorilla e_scorp e_rhino e_boss'.split()
    for n in L: print(n,light(n).shape)
    im=cv2.imread('ref/fork.png')[:,75:525,:3]
    # replace brand-like marking
    cv2.rectangle(im,(163,242),(228,259),(48,46,45),-1);im[240:262,160:232]=cv2.GaussianBlur(im[240:262,160:232],(5,5),0)
    cv2.putText(im,'GIGA 03',(169,256),cv2.FONT_HERSHEY_DUPLEX,.42,(205,205,205),1,cv2.LINE_AA)
    dark('fork',im,[[(250,390),(345,372),(372,440),(392,500),(405,540),(404,582),(312,586),(268,575),(262,520),(280,470)],[(65,90),(150,110),(140,180),(65,165)],[(285,100),(365,95),(372,160),(300,170)],[(155,110),(270,110),(280,215),(155,215)],[(95,370),(160,370),(195,450),(195,578),(30,580),(28,545)]])
    show(L[:6]+['fork','e_boss']+L[6:12])
