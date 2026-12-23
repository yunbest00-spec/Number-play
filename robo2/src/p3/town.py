# the machines around the people of the story: sleep tower, light pillar. people themselves: people.py
import sys;sys.path[:0]=['p3','.']
_t=sys.argv[1:];sys.argv=sys.argv[:1]+['none']
exec(open('p3/cars.py').read())
def soft_tile(w,h,c,seed=1,top=1.12,bot=.72):
    y=np.linspace(top,bot,h)[:,None,None];t=np.clip(np.full((h,w,3),c,np.float32)*y,0,250).astype(np.uint8);return t
if 1:
    K=Kit('v_town',300,W=1024)
    # the machine that keeps people asleep: black spire, violet rings, a lamp full of stolen warmth
    def tower():
        P=[];D=(64,48,56);V=(230,90,190);b=plate(200,120,D,7,1,1,30)
        def l(n,*a,off=0,**k):K.lathe('tw'+n,*a,**k);turn(K,'tw'+n,'y',0,off=(0,off,0));P.append('tw'+n)
        l('b',b,46,[(0,150),(.7,138),(1,104)],rep=3,seg=12,off=0);ring=np.full((30,200,3),V,np.uint8);ring[:6]=(255,190,240);l('r0',ring,14,[(0,108),(1,104)],rep=2,seg=20,off=46);sp=rings(200,260,[D,(90,68,80),D,V,D,(90,68,80),D]);l('s',sp,330,[(0,92),(.15,66),(.55,48),(.85,40),(1,46)],rep=2,seg=8,off=56)
        l('r1',ring,16,[(0,70),(1,70)],rep=2,seg=20,off=196);l('r2',ring,16,[(0,60),(1,60)],rep=2,seg=20,off=290);lamp=soft_tile(80,80,(120,190,255),1,1.4,1.0);l('lm',lamp,96,[(0,30),(.25,54),(.6,56),(1,8)],rep=2,seg=16,off=388)
        for i in range(4):
            a=i*90;K.box(f'twc{i}',(26,190,34),soft_tile(40,80,D,3,1.3,.7),bv=.2,taper=(.3,.3));turn(K,f'twc{i}','z',-16,off=(66,428,0));turn(K,f'twc{i}','y',a);P.append(f'twc{i}');K.box(f'twf{i}',(110,40,40),b,bv=.2,off=(150,20,0));turn(K,f'twf{i}','y',a);P.append(f'twf{i}')
        merge(K,'tower',P)
    tower()
    # the shield post the pupils hide behind, and the pillar of light
    def post():
        P=[];b=plate(120,90,(160,110,60),7,1,1,30);K.lathe('psb',b,40,[(0,90),(.6,84),(1,56)],rep=2,seg=12,caps=(None,dome()));turn(K,'psb','y',0);P.append('psb');K.lathe('pss',rings(100,120,[WHT,(210,130,60),WHT,(210,130,60)]),150,[(0,40),(.5,28),(1,34)],rep=2,seg=12);turn(K,'pss','y',0,off=(0,36,0));P.append('pss');K.lathe('psl',soft_tile(80,80,(255,220,130),1,1.3,1.0),84,[(0,26),(.3,48),(.7,48),(1,14)],rep=2,seg=16);turn(K,'psl','y',0,off=(0,184,0));P.append('psl');merge(K,'post',P)
    post()
    E=[[n,'body',0,0,0] for n in('tower','post')]
    for q in E:K.put(q[0],q[0],q[0])
    finish(K,520,620,E)
