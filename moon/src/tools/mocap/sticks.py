import sys,numpy as np,cv2
from bvh import*
SEG=[('Hips','LeftUpLeg'),('LeftUpLeg','LeftLeg'),('LeftLeg','LeftFoot'),('LeftFoot','LeftToeBase'),('LeftToeBase','LeftToeBaseEnd'),('Hips','RightUpLeg'),('RightUpLeg','RightLeg'),('RightLeg','RightFoot'),('RightFoot','RightToeBase'),('RightToeBase','RightToeBaseEnd'),('Hips','Spine'),('Spine','Spine1'),('Spine1','Neck'),('Neck','Head'),('Head','HeadEnd'),('Spine1','LeftArm'),('LeftArm','LeftForeArm'),('LeftForeArm','LeftHand'),('LeftHand','LeftHandIndex1'),('Spine1','RightArm'),('RightArm','RightForeArm'),('RightForeArm','RightHand'),('RightHand','RightHandIndex1')]
def strip(n,k=14,t0=None,t1=None,cw=88,ch=150,views=('side','front')):
    d=load(n);N=d['names'];P=d['P'][1:];T=len(P);a=int((t0 or 0)*30);b=int(t1*30) if t1 else T;fr=np.linspace(a,min(b,T)-1,k).astype(int);fl=min(P[:,N.index('LeftToeBase'),1].min(),P[:,N.index('RightToeBase'),1].min());im=np.full((ch*len(views)+14,cw*k,3),236,np.uint8);S=ch/1.95
    v=P[:,N.index('LeftUpLeg')]-P[:,N.index('RightUpLeg')];yaw=np.unwrap(np.arctan2(-v[:,2],v[:,0]));yaw=np.convolve(np.pad(yaw,8,'edge'),np.ones(17)/17,'valid')
    for i,f in enumerate(fr):
        c,s=np.cos(-yaw[f]),np.sin(-yaw[f]);q=P[f]-P[f,0]*[1,0,1]-[0,fl,0];x=q[:,0]*c+q[:,2]*s;z=-q[:,0]*s+q[:,2]*c;y=q[:,1]
        for w,vw in enumerate(views):
            u=z if vw=='side' else -x if vw=='back' else x
            for m,nn in SEG:
                g,h=N.index(m),N.index(nn);col=(200,90,20) if 'Left' in nn else (30,60,210) if 'Right' in nn else (40,40,40)
                cv2.line(im,(int((i+.5)*cw+u[g]*S),int(ch*(w+1)-6-y[g]*S+14)),(int((i+.5)*cw+u[h]*S),int(ch*(w+1)-6-y[h]*S+14)),col,3 if 'Spine' in nn or nn=='Neck' else 2,cv2.LINE_AA)
            cv2.circle(im,(int((i+.5)*cw+u[N.index('Head')]*S),int(ch*(w+1)-6-(y[N.index('Head')]+.06)*S+14)),7,(40,40,40),1,cv2.LINE_AA)
    cv2.putText(im,f'{n} {fr[0]/30:.1f}-{fr[-1]/30:.1f}s',(4,12),cv2.FONT_HERSHEY_SIMPLEX,.42,(0,0,0),1,cv2.LINE_AA);return im
if __name__=='__main__':
    R=[]
    for a in sys.argv[2:]:
        q=a.split(':');R.append(strip(q[0],16,float(q[1]) if len(q)>1 else None,float(q[2]) if len(q)>2 else None))
    w=max(r.shape[1] for r in R);R=[np.pad(r,((0,4),(0,w-r.shape[1]),(0,0)),constant_values=255) for r in R];cv2.imwrite(sys.argv[1],np.concatenate(R))
