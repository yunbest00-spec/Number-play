import sys;from avatar import *
SK={'girl':(.985,.835,.765),'boy':(.885,.705,.60)}
FACE={'girl':dict(skin=SK['girl'],lip=(.90,.43,.44),brow=(.42,.29,.23),hair=(.24,.16,.12),blush=.30,liner=1.25,lid=.10,fold=.62,bag=.30,nostril=.10,lipw=23.5,lipu=15.5,lipl=15.5,lipk=.52,lipa=.60,tint=.75,arch=2.2,bw=2.0,ba=.62,by=1150,tilt=.6,b0=28,b1=63,bn=120),
 'boy':dict(skin=SK['boy'],lip=(.76,.49,.44),brow=(.17,.12,.10),hair=(.13,.095,.08),blush=.15,liner=.62,lid=.20,fold=.0,bag=.08,lipw=24.5,lipu=17.,lipl=21.,lipa=.42,tint=.35,arch=2.0,bw=3.7,ba=.92,by=1153,tilt=-.6,b0=25.5,b1=65,bn=230)}
IRIS={'girl':(.44,.31,.235),'boy':(.24,.145,.09)};H_=1.48
_c=None
def ready(sex):
    global _c
    if _c is None: b,_=build([]);y0=b[:13380,1].min()-.10;_c=(y0,1.48/(b[:13380,1].max()-y0))
    v,H=build(GIRL if sex=="girl" else BOY);return (v,H)+_c
if __name__=='__main__':
    todo=sys.argv[1:]
    for sex in('girl','boy'):
        v,H,y0,k=ready(sex);import avatar as AV;AV.ELL=False;vh=ready(sex)[0] if sex=='girl' else v;AV.ELL=True   # hair keeps the unrounded head so that it does not flare
        if sex=='boy' and (not todo or sex in todo or 'head' in todo):   # the girl's head comes from head2.py
            so=soft(v,H,*((22,36) if sex=='girl' else (5,14)));v=so[0];hm=headpart(v,H,SK[sex],so=so[1]);em=Mesh();eyeballs(em,v,(0,0,.5,1));ps=[('head',hm),('eyes',em)]+([('lash',lashes(v,.60))] if sex=='girl' else [('lash',lashes(v,.38))])
            out('h_'+sex,ps,paint(FACE[sex]),H,y0,k,{'h':H_})
            E=np.zeros((512,1024,4),np.float32);E[:,:512,:3]=eyetex(IRIS[sex],512)[...,::-1];E[:,:512,3]=1;L=cv2.imread(PX+'eyelashes/eyelashes02/textures/eyelashes02.png',-1).astype(np.float32)/255;E[:,512:,:3]=[.035,.03,.035];E[:,512:,3]=L[...,3];E[480:,512:,3]=0
            cv2.imwrite(f'../img/e_{sex}.webp',(np.clip(E,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
        if not todo or 'hair' in todo:
            for a,n in {'long':'long01','pony':'ponytail01','bob':'bob02','wave':'bob01','braid':'Braid01','mini':'short03','s1':'short01','s2':'short02','s4':'short04'}.items():
                hp_=hairpart(n,vh,H);a=='long' and earcover(hp_,vh);out(f'hr_{sex}_{a}',[('hair',hp_)],None,None,y0,k)
                if sex=='girl': hairimg(n,'hr_'+a)
        if not todo or 'bang' in todo:
            for b in('see','full','side'): out(f'bg_{sex}_{b}',[('bangs',bangpart(b,v))],None,None,y0,k)
