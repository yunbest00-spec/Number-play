from export import*
def C(n,names,maxc=8,foot='R',lg=None,**k):u=cyc(names,maxc,foot=foot,**k);q,o,ph,c=join(u,foot);put(n,q,o,ph,c,v=round(float(np.mean([s['v'] for s in u])),2),**(dict(leg=leg(lg or names)) if lg!=0 else {}))
def F(n,nm,a,b,legs=0,**k):q,o=free(nm,a,b,**k);put(n,q,o,legs=legs)
if __name__=='__main__':
    # the children
    C('walk',['35_%02d'%i for i in range(1,11)])
    C('run',['16_45','16_46','16_55','16_56'],6)
    C('sneak',['139_31'],8)
    C('crouch',['136_09','136_10'],6)
    F('idle','142_17',9,14)        # looks left and right
    F('calm','111_28',6.2,9.6)
    F('ready','139_03',.3,7.8)     # bent knees, listening
    F('fear','79_73',1.6,5.6)
    F('huddle','139_09',5.42,6.38,fade=8)   # ducked right down, the arms before the face
    # the stalker
    C('hulk',['17_08','17_09'],8,turn=.35)
    C('stern',['104_30'],6,turn=.9)
    # the ghosts: whole bodies
    def G(n,nm,a,b,**k):q,o,v=loop(nm,a,b,**k);put(n,q,o,legs=1,v=v)
    G('crawl','133_02',4.5,9.5,lo=1.4,hi=3.2,by='spine')
    G('flail','104_16',.1,2.6,lo=1.2,hi=2.3)
    G('lurch','120_22',2.5,9.5,lo=2.4,hi=5)
    G('drag','91_25',5,17,lo=2.4,hi=5.4)
    G('reach','104_41',3,10,lo=2.4,hi=5)
    G('wrong','113_01',1.2,5.6,lo=1.3,hi=4,rev=True)
    def E(n,nm,a,b,by='hips',ky=True):
        o=retarget(nm,31,by=by);y=o['yaw'];y=np.full_like(y,y[int(a*30)]) if ky else y;L,off=pose(o,y,91 if o['n']>91 else o['n']|1);i,j=int(a*30),min(int(b*30),o['n']);put(n,cont(L[i:j].copy()),off[i:j].copy(),legs=1,once=1)
    E('rise','140_01',.4,5.5,by='spine')
    write('/home/claude/game/bk/mo.bin')
