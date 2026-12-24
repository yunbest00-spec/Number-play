import numpy as np,json,cv2,base64,os,sys
Z=sys.argv[1] if len(sys.argv)>1 else '1';D='/home/claude/work/bake'+('' if Z=='1' else Z)+'/';RANGE=3.2;LMN='../img/lm'+('' if Z=='1' else Z)+'.jpg'
os.makedirs('../bk',exist_ok=True)
enc=lambda a:(np.sqrt(np.clip(a/RANGE,0,1))*255+.5).astype(np.uint8).tobytes()
v=np.fromfile(D+'vtx.out','<f4').reshape(-1,6);p=np.fromfile(D+'prb.out','<f4').reshape(-1,6)
open(f'../bk/b{Z}.bin','wb').write(enc(v[:,:3]+v[:,3:])+enc(p[:,:3]+p[:,3:]))   # light of the furniture vertices, then the probe grid, sqrt encoded
W,H=2048,2048;im=np.zeros((H,W,3),np.float32)
if os.path.exists(D+'lux.out') and 'flat' not in sys.argv:
    o=np.fromfile(D+'lux.out','<f4').reshape(-1,6);ix=np.fromfile(D+'luxi.bin','<i4').reshape(-1,3);dr=np.zeros((H,W,3),np.float32);di=dr.copy();mk=np.zeros((H,W),np.uint8)
    dr[ix[:,2],ix[:,1]]=o[:,:3];di[ix[:,2],ix[:,1]]=o[:,3:];mk[ix[:,2],ix[:,1]]=1
    for r in json.load(open(D+'rects.json')):
        s=np.s_[r['y']:r['y']+r['h'],r['x']:r['x']+r['w']]
        a=di[s];a=np.minimum(a,cv2.medianBlur(a.copy(),5)*2.2+.004) if min(a.shape[:2])>=5 else a
        di[s]=cv2.GaussianBlur(a,(0,0),2.6,borderType=cv2.BORDER_REPLICATE);dr[s]=cv2.GaussianBlur(dr[s],(0,0),.7,borderType=cv2.BORDER_REPLICATE)
    im=dr+di;print('mean',im[mk>0].mean(0),'max',im.max(),'p99',np.percentile(im[mk>0],99))
    k=cv2.dilate(im,np.ones((3,3)));im[mk==0]=k[mk==0]
else: im[:]=(.10,.12,.16)
x=np.clip(im/RANGE,0,1);s=np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055);s=s*255+np.random.default_rng(0).uniform(-.5,.5,s.shape)*.9
cv2.imwrite(LMN,np.clip(s+.5,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,91,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]);print(os.path.getsize(LMN)//1024,'KB',os.path.getsize(f'../bk/b{Z}.bin')//1024,'KB')
