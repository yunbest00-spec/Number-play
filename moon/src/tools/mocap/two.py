import sys,subprocess,cv2,numpy as np
from sticks import strip
R=[]
for a in sys.argv[1:]:
    q=a.split(':');R.append(strip(q[0],16,float(q[1]) if len(q)>1 else None,float(q[2]) if len(q)>2 else None))
w=max(r.shape[1] for r in R);R=[np.pad(r,((0,4),(0,w-r.shape[1]),(0,0)),constant_values=255) for r in R]
if len(R)%2:R.append(np.full_like(R[0],255))
k=len(R)//2;i=np.concatenate([np.concatenate(R[:k]),np.concatenate(R[k:])],1);cv2.imwrite('/home/claude/work/chk.jpg',cv2.resize(i,None,fx=.78,fy=.78,interpolation=cv2.INTER_AREA))
