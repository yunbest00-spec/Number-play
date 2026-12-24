import numpy as np,sys
from rt import*
H0=.0676;TL=.105
def curves(names,ns=16,verbose=1):
    """how the feet move: averaged over all good steps of the clips"""
    SW=[];ST=[];ln=[];du=[];sp_=[];cad=[];wid=[]
    for nm in names:
        o=retarget(nm);C=contacts(o)
        for i in(0,1):
            c=C[i];s,l=strikes(c),lifts(c);a,t=o['ank%d'%i],o['toe%d'%i];W=o['W'][:,14+3*i];f=np.einsum('nij,j->ni',W,np.array([0,-.32,.947])) # heel to toe
            # pitch of the foot against standing flat
            pit=np.arctan2(-f[:,1],np.hypot(f[:,0],f[:,2]));flat=np.median(pit[c]) if c.any() else 0;pit=pit-flat;ga=np.percentile(a[:,1],4)
            for x in l:
                n=s[s>x]
                if not len(n):continue
                y=n[0];nl=l[l>y]
                if y-x<4 or y-x>40 or y>=len(a):continue
                turn=abs(o['yaw'][y]-o['yaw'][x]);
                if turn>.35:continue
                u=np.linspace(x,y,ns);I=np.arange(len(a));d=a[y,[0,2]]-a[x,[0,2]];L=np.hypot(*d)
                if L<.12:continue
                pr=((a[:,[0,2]]-a[x,[0,2]])@d)/L/L;SW.append([np.interp(u,I,pr),np.interp(u,I,a[:,1]-ga),np.interp(u,I,pit)])
                pl=l[l<x]
                if len(nl) and nl[0]-y<45:
                    z=nl[0];ST.append(np.interp(np.linspace(y,z,ns),I,pit));du.append((z-y)/(z-x));cad.append(z-x);ln.append(L/2*1.0);sp_.append(L/(z-x)*30)
    SW=np.array(SW);ST=np.array(ST);m=np.median(SW,0);st=np.median(ST,0) if len(ST) else np.zeros(ns)
    if verbose:
        print(names[0],'steps',len(SW),'step len %.2f speed %.2f duty %.2f cycle %.2fs'%(np.median(ln) if ln else 0,np.median(sp_) if sp_ else 0,np.median(du) if du else 0,np.median(cad)/30 if cad else 0))
        print(' k ',m[0].round(2));print(' h ',m[1].round(3));print(' pt',m[2].round(2));print(' st',st.round(2))
    return m,st
if __name__=='__main__':
    curves(['136_20','136_21','136_22','136_23','136_24']);curves(['35_01','35_02','35_03','35_04','35_05','35_06']);curves(['77_28']);curves(['16_45','16_46','16_55','16_56']);curves(['09_%02d'%i for i in range(1,12)]);curves(['139_31']);curves(['136_09','136_10']);curves(['17_08']);curves(['104_41','104_42']);curves(['91_25']);curves(['08_01','08_02','08_03','08_06','08_09','08_10'])
