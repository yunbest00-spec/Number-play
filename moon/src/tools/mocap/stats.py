from bvh import*
from multiprocessing import Pool
w=open('/home/claude/mocap/want.txt').read().split()
def f(n):
    d=load(n);N=d['names'];P=d['P'][1:];h=P[:,0];v=np.diff(h[:,[0,2]],axis=0)*30;s=np.convolve(np.hypot(*v.T),np.ones(15)/15,'same') if len(v)>16 else np.hypot(*v.T)
    leg=np.linalg.norm(d['off'][N.index('LeftLeg')])+np.linalg.norm(d['off'][N.index('LeftFoot')]);fl=min(P[:,N.index('LeftToeBase'),1].min(),P[:,N.index('RightToeBase'),1].min())
    # heading from the hips
    a=P[:,N.index('LeftUpLeg')]-P[:,N.index('RightUpLeg')];yaw=np.unwrap(np.arctan2(-a[:,2],a[:,0]));return f"{n} {len(P)/30:5.1f}s speed med {np.median(s):4.2f} p90 {np.percentile(s,90):4.2f} path {np.hypot(*v.T).sum()/30:5.1f}m turn {np.degrees(np.abs(np.diff(yaw)).sum()):5.0f} leg {leg:.2f} hip {np.median(h[:,1])-fl:.2f} floor {fl:.2f}"
if __name__=='__main__':
    with Pool(2) as p:
        for l in p.imap(f,w):print(l)
