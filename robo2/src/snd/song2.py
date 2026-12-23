# three more battle tunes, each with its own beat and mood. python3 song2.py [2 3 4]
import song;from song import *
CH.update({'Em':(40,[52,55,59]),'Bm':(47,[54,59,62]),'B':(47,[54,59,63]),'Gm':(43,[55,58,62]),'Bb':(46,[53,58,62]),'Dm':(38,[53,57,62])})
E8=np.arange(0,4,.5);E16=np.arange(0,4,.25)
def low(c):r,t=CH[c];r=r if r>=40 else r+12;lo=r-12;return r,lo,t,([lo,lo+7,lo+12]if lo>=31 else[r,r+7,r+12])
def punk(prog,st,ride=0):# straight and fast: palm-muted eighths with accents, snare on two and four
    o=dict(g=[],b=[],d=[],s=[],t=[],a=[])
    for i,c in enumerate(prog):
        b=st+i*4;r,lo,t,pc=low(c)
        for k in E8:acc=k in(0,1.5,3);o['g'].append((b+k,.46 if acc else .22,pc if acc else pc[:2],120 if acc else 98));o['b'].append((b+k,.44,lo if lo>=28 else r,114 if acc else 102))
        o['d']+=[(b+k,.2,36,120)for k in(0,.5,1.5,2,2.5,3.5)]+[(b+k,.2,38,120)for k in(1,3)]+[(b+k,.2,(51 if ride else 42)if k%2!=1.5 else 46,90 if k%1==0 else 74)for k in E8]
        o['s'].append((b,4,[q+12 for q in t],84));o['t']+=[(b,.4,[r,r+7,r+12],100),(b+1.5,.4,[r,r+7,r+12],96),(b+3,.4,[r,r+7,r+12],96)]
    o['d'].append((st,.5,49,112));return o
def funk(prog,st,full=1):# off-beat bass in octaves, sixteenth hats, short brass answers
    o=dict(g=[],b=[],d=[],s=[],t=[],a=[],o=[])
    for i,c in enumerate(prog):
        b=st+i*4;r,lo,t,pc=low(c);lo=lo if lo>=28 else r
        for k,l,n,v in((0,.40,0,118),(.75,.2,0,104),(1.5,.4,12,112),(2,.3,0,114),(2.75,.2,7,104),(3,.2,10 if c[-1]=='m'else 9,102),(3.5,.4,12,112)):o['b'].append((b+k,l,lo+n,v))
        o['d']+=[(b+k,.2,36,v)for k,v in((0,122),(.75,104),(1.5,108),(2.5,116))]+[(b+k,.2,38,v)for k,v in((1,122),(1.75,54),(2.25,50),(3,122),(3.75,60))]+[(b+k,.1,46 if k==3.5 else 42,88 if k%1==0 else 70 if k%.5==0 else 54)for k in E16]
        o['g']+=[(b+k,l,pc,118)for k,l in((0,.7),(1.5,.4),(2.5,.9))]if full else[(b,.4,pc,112),(b+2.5,.4,pc,108)]
        o['t']+=[(b+k,.22,[q+0 for q in t],110)for k in(.5,.75,2.5,3.5)];o['s'].append((b,4,[q+12 for q in t],74));o['o'].append((b,3.9,t,84))
    o['d'].append((st,.5,49,112));return o
def epic(prog,st,dr=1):# big drums under running strings
    o=dict(g=[],b=[],d=[],s=[],t=[],a=[],r=[],k=[])
    for i,c in enumerate(prog):
        b=st+i*4;r,lo,t,pc=low(c);lo=lo if lo>=28 else r;p=[t[0],t[2],t[1]+12,t[2],t[0]+12,t[2],t[1]+12,t[2]]
        o['r']+=[(b+k,.24,p[int(k*4)%8],104 if k%1==0 else 84)for k in E16];o['b']+=[(b+k,l,lo,110)for k,l in((0,1.4),(1.5,.9),(2.5,1.4))];o['k']+=[(b+k,.5,n,v)for k,n,v in((0,36,122),(.75,43,96),(1.5,36,112),(2,40,100),(2.5,36,116),(3,43,104),(3.25,43,90),(3.5,43,108))]
        o['g']+=[(b,1.45,pc,116),(b+1.5,.95,pc,112),(b+2.5,1.45,pc,116)];o['t']+=[(b,1.4,[r,r+7,r+12],98),(b+2.5,1.2,[r,r+7,r+12],94)];o['s'].append((b,4,[q+12 for q in t],88))
        o['d']+=([(b+k,.2,36,116)for k in(0,1.5,2.5)]+[(b+k,.2,38,118)for k in(1,3)]+[(b+k,.2,51 if k%1==0 else 42,80)for k in E8])if dr else[(b+k,.2,36,112)for k in(0,2)]+[(b+3,.2,38,96),(b+3.5,.2,38,108)]
    o['d'].append((st,.5,49,112));return o
def extra(P,k):return[e for p in P for e in p.get(k,[])]
def pads(s,prog,st,n,v=100,g=.55):s.add(52,wrap([(st+i*4,4,[z+12 for z in CH[h][1]],v)for i,h in enumerate(prog)],n),g,0,.6)
def two(s,m,st,n):# leading trumpets, trombones and horns an octave below
    lead(s,(st,m),n,1.);lead(s,(st,m),n,.6,-.35,-12,108,((57,.8),(60,.7)))
# 2: 'full speed', E minor, 170
def t2(s,n):
    A=['Em','Em','C','D','Em','Em','C','B'];B=['G','D','Em','Bm','C','D','B','B'];C=['Am','Bm','C','D','Am','Bm','C','B']
    a=[(64,.5),(64,.5),(67,.5),(69,.5),(71,1.5),(69,.5),(67,.5),(69,.5),(67,.5),(64,.5),(62,1),(64,1),(67,1),(72,1),(71,.5),(69,.5),(67,1),(66,1),(69,1),(74,2),(76,1.5),(74,.5),(71,1),(67,1),(69,.5),(71,.5),(69,.5),(67,.5),(64,2),(72,1),(71,.5),(72,.5),(76,1),(79,1),(78,1.5),(75,.5),(71,2)]
    b=[(74,1.5),(71,.5),(79,2),(78,1),(76,.5),(74,.5),(69,2),(71,1),(76,1),(78,.5),(79,1.5),(78,2),(74,1),(71,1),(76,1.5),(74,.5),(72,1),(76,1),(78,1.5),(76,.5),(74,1),(78,1),(83,2),(78,1),(75,1),(78,2),(75,1),(71,1)]
    c=[(72,2),(76,2),(74,2),(78,2),(76,2),(79,2),(78,2),(81,2),(81,1.5),(79,.5),(76,2),(78,1.5),(76,.5),(74,2),(76,1),(79,1),(84,2),(83,2),(78,1),(75,1)]
    P=[punk(A,0),punk(A,32),punk(B,64,1),punk(C,96,1)];P[0]['d']+=fill(30)+fill(62)+fill(94)+fill(126);play(s,P,n,None,0,.56);lead(s,(0,a),n,1.);two(s,a,32,n);two(s,b,64,n);lead(s,(96,c),n,.95,0,0,110,((60,1.),(61,.6)));pads(s,C,96,n);pads(s,B,64,n,88,.35)
# 3: 'move out', D minor, 138, brass band with a funky bass
def t3(s,n):
    A=['Dm','Dm','Gm','A','Dm','Dm','Bb','A'];B=['Bb','C','Dm','Dm','Bb','C','F','A'];C=['Gm','C','F','Bb','Gm','C','A','A']
    a=[(0,.5),(69,.5),(72,.5),(74,1),(72,.5),(74,1),(0,.5),(77,.5),(76,.5),(74,1),(72,.5),(69,1),(0,.5),(70,.5),(72,.5),(74,1),(79,.5),(77,1),(76,1.5),(73,.5),(69,2),(0,.5),(69,.5),(72,.5),(74,1),(77,.5),(81,1),(79,1),(77,.5),(76,.5),(74,2),(77,1),(74,1),(70,1),(74,1),(76,1),(79,.5),(77,.5),(76,1),(73,1)]
    b=[(74,1.5),(77,.5),(82,2),(79,1.5),(76,.5),(84,2),(81,3),(77,.5),(79,.5),(81,1),(79,1),(77,1),(74,1),(82,1.5),(81,.5),(77,2),(79,1.5),(77,.5),(76,2),(77,1),(81,1),(84,2),(81,1),(79,1),(76,1),(73,1)]
    c=[(70,.5),(74,.5),(79,1),(77,.5),(74,1.5),(72,.5),(76,.5),(79,1),(81,.5),(79,1.5),(77,1.5),(81,.5),(84,2),(82,1),(81,1),(77,1),(74,1),(79,2),(82,2),(84,2),(79,2),(81,1),(76,1),(73,1),(76,1),(81,3),(0,1)]
    P=[funk(A,0,0),funk(B,32),funk(C,64)];P[0]['d']+=fill(30)+fill(62)+fill(94);play(s,P,n,None,0,.40);s.add(18,wrap(extra(P,'o'),n),.34,.35,.25);s.add(27,wrap([(b+k,.12,[q+12 for q in CH[h][1]],96)for i,h in enumerate(A+B+C)for b in(i*4,)for k in(.5,1.25,1.5,2.75,3.25)],n),.42,-.45,.2)
    lead(s,(0,a),n,1.,0,0,116);two(s,b,32,n);two(s,c,64,n);pads(s,B,32,n,86,.3)
# 4: 'save the earth', A minor to C major, 142, choir, great drums, running strings
def t4(s,n):
    A=['Am','F','C','G','Am','F','Dm','E'];B=['F','G','C','Am','F','G','E','E'];C=['C','G','Am','F','Dm','G','A','A']
    a=[(69,3),(71,1),(72,2),(69,2),(67,3),(72,1),(74,2),(71,2),(76,3),(74,1),(72,2),(77,2),(74,2),(77,1),(76,1),(80,2),(76,2)]
    b=[(81,1.5),(79,.5),(77,1),(72,1),(79,1.5),(77,.5),(74,1),(71,1),(76,1),(79,1),(84,2),(83,1),(81,1),(76,2),(77,1.5),(79,.5),(81,1),(84,1),(83,1.5),(81,.5),(79,2),(80,1),(76,1),(83,2),(76,1),(80,1),(83,2)]
    c=[(79,1.5),(76,.5),(72,1),(79,1),(83,1),(79,1),(74,2),(81,1.5),(79,.5),(76,1),(81,1),(84,2),(81,1),(77,1),(77,1),(81,1),(79,1),(77,1),(79,1),(83,1),(81,1),(83,1),(85,4),(81,2),(76,1),(73,1)]
    P=[epic(A,0,0),epic(B,32),epic(C,64)];P[0]['d']+=fill(30)+fill(62)+fill(94);play(s,P,n,None,0,.42);s.add(48,wrap(extra(P,'r'),n),.62,-.35,.3);s.add(42,wrap([(b,l,q-12,v)for b,l,q,v in extra(P,'r')],n),.5,.35,.25);s.add(116,wrap(extra(P,'k'),n),.95,0,.35);s.add(47,wrap([(b,.6,45 if b%16 else 33,114)for b in range(0,n,4)],n),.6,0,.35)
    lead(s,(0,a),n,1.05,0,0,112,((60,1.1),(57,.5)));two(s,b,32,n);two(s,c,64,n);pads(s,A,0,n,104,.6);pads(s,B,32,n,108,.6);pads(s,C,64,n,112,.7)
# 5: the story, A minor to C major, slow: the melody of 'save the earth' on a piano, then flute and cello over strings
def t5(s,n):
    A=['Am','F','C','G','Am','F','Dm','E'];B=['F','G','C','Am','Dm','G','C','G']
    a=[(69,3),(71,1),(72,2),(69,2),(67,3),(72,1),(74,2),(71,2),(76,3),(74,1),(72,2),(77,2),(74,2),(77,1),(76,1),(71,4)]
    b=[(81,1.5),(79,.5),(77,1),(72,1),(79,1.5),(77,.5),(74,1),(71,1),(76,1),(79,1),(84,2),(83,1),(81,1),(76,2),(77,1.5),(76,.5),(74,1),(77,1),(79,2),(74,2),(76,3),(74,1),(74,2),(71,2)]
    L=[];S=[];C1=[]
    for i,c in enumerate(A+B):
        r,t=CH[c];r=r if r<48 else r-12;o=i*4;p=[r,t[0],t[1],t[2],t[1]+12,t[2],t[1],t[0]]
        for k in range(8):L.append((o+k*.5,1.6,p[k],(74 if k==0 else 56)+(8 if i>7 else 0)+int(6*np.sin(i+k))))
        S.append((o,4.2,[q+12 for q in t],62 if i<8 else 84));C1.append((o,4.1,r+(12 if r<43 else 0),70 if i<8 else 88))
    s.add(0,wrap(L,n),.95,-.1,.45);s.add(48,wrap(S,n),.62,.1,.6);s.add(42,wrap(C1,n),.55,.25,.5)
    def mel(m,st,v,sh=0):
        q=[];t0=st
        for z,l in m:
            if z:q.append((t0,l*1.02,z+sh,v))
            t0+=l
        return q
    s.add(0,wrap(mel(a,0,92,12),n),.9,.05,.5);s.add(0,wrap(mel(a,0,66),n),.7,-.05,.5);s.add(73,wrap(mel(b,32,88),n),.85,-.2,.6);s.add(42,wrap(mel(b,32,86,-12),n),.6,.25,.5);s.add(46,wrap([(i*4+k*.25,1.2,CH[c][1][k%3]+12+12*(k//3),58)for i,c in enumerate(B,8)for k in range(6)],n),.5,.4,.5)
T={'5':('m_story',76,16,t5,.13,2.2,.5),'2':('m_battle2',170,32,t2,.20),'3':('m_battle3',138,24,t3,.19,1.0,.32),'4':('m_battle4',142,24,t4,.20,1.8,.5)}
if __name__=='__main__':
    J=json.load(open('../src/loops.json'))
    for k in sys.argv[1:]or T:J[T[k][0]]=bg(*T[k])
    json.dump(J,open('../src/loops.json','w'));print(J)
