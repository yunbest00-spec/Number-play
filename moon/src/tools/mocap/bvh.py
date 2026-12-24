import numpy as np,glob,os,re
U=2.54/0.45/100   # CMU length unit -> metres
def load(name):
    p=glob.glob(f'/home/claude/mocap/repo/data/*/{name}.bvh')[0];c=f'/home/claude/mocap/cache/{name}.npz'
    if os.path.exists(c):
        z=np.load(c,allow_pickle=True);return dict(names=list(z['names']),par=z['par'],off=z['off'],R=z['R'],P=z['P'],fps=30.0)
    L=open(p).read().split('\n');names=[];par=[];off=[];ch=[];st=[];i=0;cur=-1
    while 'MOTION' not in L[i]:
        s=L[i].split()
        if s and s[0] in('ROOT','JOINT'):names.append(s[1]);par.append(st[-1] if st else -1);off.append([0,0,0]);ch.append([]);cur=len(names)-1
        elif s and s[0]=='End':names.append(names[-1]+'End');par.append(st[-1]);off.append([0,0,0]);ch.append([]);cur=len(names)-1
        elif s and s[0]=='{':st.append(cur)
        elif s and s[0]=='}':st.pop()
        elif s and s[0]=='OFFSET':off[cur]=[float(x) for x in s[1:4]]
        elif s and s[0]=='CHANNELS':ch[cur]=s[2:]
        i+=1
    n=int(L[i+1].split()[1]);D=np.array([l.split() for l in L[i+3:i+3+n]],dtype=np.float64)
    # 120 -> 30 pictures a second; the first one is the T pose
    D=np.concatenate([D[:1],D[1::4]]);N=len(D);J=len(names);k=0;R=np.zeros((N,J,3,3));P=np.zeros((N,J,3))
    def ax(a,t):
        t=np.radians(t);c,s=np.cos(t),np.sin(t);o=np.zeros_like(c);l=np.ones_like(c)
        return np.stack([np.stack(r,-1) for r in({'X':[[l,o,o],[o,c,-s],[o,s,c]],'Y':[[c,o,s],[o,l,o],[-s,o,c]],'Z':[[c,-s,o],[s,c,o],[o,o,l]]}[a])],-2)
    for j in range(J):
        r=np.tile(np.eye(3),(N,1,1));t=np.tile(np.array(off[j]),(N,1))
        for c in ch[j]:
            v=D[:,k];k+=1
            if 'position' in c:t[:,'XYZ'.index(c[0])]=v if par[j]<0 else t[:,'XYZ'.index(c[0])]+v
            else:r=r@ax(c[0],v)
        if par[j]<0:R[:,j]=r;P[:,j]=t
        else:R[:,j]=R[:,par[j]]@r;P[:,j]=P[:,par[j]]+np.einsum('nij,nj->ni',R[:,par[j]],t)
    P*=U;os.makedirs('/home/claude/mocap/cache',exist_ok=True);np.savez_compressed(c,names=np.array(names),par=np.array(par),off=np.array(off)*U,R=R.astype(np.float32),P=P.astype(np.float32))
    return dict(names=names,par=np.array(par),off=np.array(off)*U,R=R,P=P,fps=30.0)
