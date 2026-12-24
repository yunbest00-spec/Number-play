"""The children's lines of the opening. Speech: Supertonic 3 (synthetic voices), then raised to a child's size, half or fully whispered, put into a room."""
import numpy as np,sys,json,subprocess,os
from scipy.signal import resample_poly,lfilter,butter,sosfilt,fftconvolve
from fractions import Fraction
from say import say
SR=24000
def rs(x,a,b): f=Fraction(int(a*1000),int(b*1000)).limit_denominator(400);return resample_poly(x,f.numerator,f.denominator)
def trim(x,sr,th=.012):
    e=np.sqrt(np.convolve(x**2,np.ones(int(sr*.01))/int(sr*.01),'same'));i=np.where(e>th*max(1e-6,e.max()/.12))[0];return x[max(0,i[0]-int(.02*sr)):i[-1]+int(.06*sr)] if len(i) else x
def lpc(w,p):
    r=np.correlate(w,w,'full')[len(w)-1:len(w)+p];r=r.copy();r[0]*=1.0008;r[0]+=1e-9;a=np.zeros(p+1);a[0]=1;e=r[0]
    for i in range(1,p+1):
        k=-(r[i]+a[1:i]@r[i-1:0:-1])/e;b=a.copy();a[1:i]=b[1:i]+k*b[i-1:0:-1];a[i]=k;e*=1-k*k
    return a,max(e,0)
def whisper(x,sr=SR,p=28,seed=1):
    """the same mouth shapes, driven by breath in place of the voice"""
    n=int(sr*.026)//2*2;h=n//4;w=np.hanning(n+1)[:n];r=np.random.default_rng(seed);y=np.zeros(len(x)+n);x_=np.r_[x,np.zeros(n)];pre=lfilter([1,-.94],1,x_)
    for i in range(0,len(x),h):
        f=pre[i:i+n]*w
        if np.sqrt((f**2).mean())<1e-5: continue
        a,e=lpc(f,p);a=a*(.992**np.arange(p+1));u=r.normal(size=n)*np.sqrt(e/(w**2).sum());g=lfilter([1.],a,u*w);y[i:i+n]+=g
    y=y[:len(x)]/1.5;y=sosfilt(butter(2,320/(sr/2),'high',output='sos'),y);return sosfilt(butter(2,9000/(sr/2),'low',output='sos'),y)
def level(x,db=-20.):
    e=np.sqrt(np.convolve(x**2,np.ones(1200)/1200,'same'));r=np.sqrt((x[e>e.max()*.25]**2).mean());x=x*10**(db/20)/max(r,1e-6);return np.tanh(x*1.15)/1.15
_r=np.random.default_rng(4);_t=np.arange(int(SR*1.1))/SR;IR=_r.normal(size=len(_t))*np.exp(-_t/.24)*(1-np.exp(-_t/.012));IR=sosfilt(butter(1,[260/(SR/2),3800/(SR/2)],'band',output='sos'),IR);IR/=np.sqrt((IR**2).sum())
def room(x,wet=.20):
    y=np.r_[x,np.zeros(int(SR*.55))];e=np.zeros_like(y)
    for d,g in((.013,.34),(.021,.25),(.034,.20),(.047,.13)): k=int(d*SR);e[k:]+=y[:-k]*g
    return y+e*wet*1.6+fftconvolve(y,IR)[:len(y)]*wet*1.15
# speaker: voice number, size (raises pitch and mouth together), pace
WHO=dict(A=(3,1.18,1.0),C=(1,1.15,.97),B=(4,1.25,1.03),G=(0,1.22,1.0),M=(5,1.36,1.0),V=(3,1.0,.95),X=(4,.93,.80),Y=(3,1.0,.78))
def line(text,who,wh=.5,speed=1.,wet=.2,seed=1,db=-20.):
    sid,k,sp=WHO[who];x,sr=say(text,sid,speed*sp/k,16);x=trim(x,sr);y=rs(x,sr,sr*k);y=rs(y,SR,sr);y=y/max(1e-6,np.abs(y).max())*.5
    if wh>0:
        w=whisper(y,seed=seed);w*=np.sqrt((y**2).mean())/max(1e-6,np.sqrt((w**2).mean()));y=w if wh>=1 else sosfilt(butter(1,180/(SR/2),'high',output='sos'),y)*(1-wh)+w*wh*.95
    return room(level(y,db),wet)
def add(a,b,at=0,g=1.):
    n=max(len(a),at+len(b));o=np.zeros(n);o[:len(a)]+=a;o[at:at+len(b)]+=b*g;return o
def all_(parts,wh,hero,gap=.20):
    """three voices together: every part is spoken by each of them in the same time, so the syllables fall on one another"""
    out=np.zeros(0)
    for i,(t,sec) in enumerate(parts):
        seg=np.zeros(int((sec+.9)*SR))
        for j,(w,g) in enumerate((('A',1.),('C',.55),(hero,.55))):
            sp=.9;y=None
            for _ in range(3):
                sid,k,_p=WHO[w];x,sr=say(t,sid,sp/k,16);x=trim(x,sr);y=rs(rs(x,sr,sr*k),SR,sr);d=len(y)/SR
                if abs(d-sec)<.04: break
                sp*=d/sec
            y=y/max(1e-6,np.abs(y).max())*.5;q=whisper(y,seed=3+i*5+j);q*=np.sqrt((y**2).mean())/np.sqrt((q**2).mean());y=level(sosfilt(butter(1,180/(SR/2),'high',output='sos'),y)*(1-wh)+q*wh*.95);n=min(len(y),len(seg));seg[:n]+=y[:n]*g
        k=len(out);o=np.zeros(k+int((sec+gap)*SR));o[:k]=out;e=min(len(seg),len(o)-k);o[k:k+e]+=seg[:e];out=o
    return np.tanh(room(out,.24)*.62)
def ghost(text,who='X',wh=.45,speed=.9,db=-20.):
    y=line(text,who,wh,speed,0.,7,db);d=rs(y,1000,1030);o=add(y,d,int(.028*SR),.6);t=np.arange(int(SR*1.9))/SR;h=np.random.default_rng(8).normal(size=len(t))*np.exp(-t/.42);h=sosfilt(butter(1,[220/(SR/2),3000/(SR/2)],'band',output='sos'),h);h/=np.sqrt((h**2).sum());o=np.r_[o,np.zeros(int(SR*.9))];return np.tanh(o*.75+fftconvolve(o,h)[:len(o)]*.42)
P_=dict(p1=('재밌겠다. 빨리 해 보자!',.8,1.),p2=('불 붙인다.',.5,1.),p3=('야! 또 네가 그랬지!',.18,1.05),p4=('얘들아?',.45,.85),p5=('다들, 어디 있어?',.45,.85),p6=('장난치지 마. 하나도 안 웃겨.',.4,.88))
L_=dict(a1=('아, 조용히 좀 해! 경비 아저씨한테 들키겠다.','A',1.,1.),c1=('저번에 하영이가 해 봤는데, 엄청 무서웠대.','C',1.,1.),b1=('크크크. 지렸다던데?','B',1.,1.),
 b2=('큰 불은 켜지 마. 스탠드만 켜.','B',.5,1.),c2=('초는 내가 가져왔어.','C',.5,1.),a2=('종이랑 빨간 펜. 꼭 빨간색이어야 한대.','A',.5,1.),b3=('그 휴대폰은 뭐야?','B',.5,1.),a3=('분실물 상자에 있던 거. 주인이 없대.','A',.5,1.),a4=('명심해. 끝날 때까지, 절대로 손 놓으면 안 돼.','A',.6,.92),
 c3=('움직인다. 진짜 움직여!','C',.65,1.),b4=('크크크크! 내가 했는데? 표정 봐, 대박!','B',.12,1.05),a6=('야! 심장 떨어지는 줄 알았잖아!','A',.12,1.05),c5=('또 장난치면 죽어, 진짜.','C',.2,1.),b5=('알았어, 알았어. 이번엔 진짜 안 할게.','B',.4,1.),
 c6=('구? 해?','C',.5,.8),b6=('아니야! 이번엔 진짜 나 아니라고! 손에 힘도 안 줬어!','B',.12,1.06),a7=('그럼, 누가 쓴 거야?','A',.85,.85),c7=('불이, 왜 이래?','C',.7,.95),a8=('손 놓지 마! 놓으면 안 돼!','A',.12,1.06))
def wire(y,lo=420,hi=3300,dr=2.2,hum=.004):
    """through an old loudspeaker or a telephone"""
    y=sosfilt(butter(3,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),y);y=np.tanh(y/max(1e-6,np.abs(y).max())*dr)/dr;t=np.arange(len(y))/SR;y=y+hum*np.sign(np.sin(2*np.pi*120*t))+np.random.default_rng(2).normal(size=len(y))*hum*.8;return y
def hallway(y,k=.55,d=1.6):
    t=np.arange(int(SR*d))/SR;h=np.random.default_rng(5).normal(size=len(t))*np.exp(-t/(d*.24));h=sosfilt(butter(1,[300/(SR/2),2600/(SR/2)],'band',output='sos'),h);h/=np.sqrt((h**2).sum());y=np.r_[y,np.zeros(int(SR*d*.6))];return y*.8+fftconvolve(y,h)[:len(y)]*k
# chapter 1 after the first two floors
NEW=dict(d1=('아, 아. 마이크 테스트.','B',0.,.95,'pa'),d2=('야, 너 아직 학교야? 문이 다 잠겼어. 오 학년 교실로 올라와.','B',0.,.90,'pa'),d3=('근데, 너 뒤에, 누구야?','B',.12,.80,'pa'),
 e1=('내 이름이, 생각이 안 나.','C',.75,.80,'hall'),e2=('얼굴이 사진에 남아야, 이름이 돌아온대.','A',.70,.85,'hall'),e3=('다 찍었어? 그럼 나가. 뒤돌아보지 말고.','A',.70,.88,'hall'),
 f1=('나야. 나, 집에 왔는데.','A',.25,.92,'tel'),f2=('우리 아파트 승강기에, 없는 층이, 하나 더 있어.','A',.35,.85,'tel'),f3=('거기서 누가, 자꾸 내 이름을 불러.','A',.55,.80,'tel'))
HERO=dict(q1=('어? 여기, 삼층인데.',.45,.92),q2=('교문이다! 조금만 더!',.15,1.05),q3=('왜, 안 따라오지?',.45,.85),q4=('여보세요?',.2,.92),q5=('너 괜찮아? 지금 어디야?',.15,1.),q6=('여보세요? 여보세요!',.1,1.))
if __name__=='__main__':
    from hear import hear
    o={};G='/home/claude/game/'
    for k,(t,w,wh,sp) in L_.items(): o[k]=(line(t,w,wh,sp),t)
    for k,(t,wh,sp) in P_.items():
        for s in 'GM': o[k+s.lower()]=(line(t,s,wh,sp),t)
    for s in 'GM':
        for k,t in(('all1',[('분신사바.',1.0),('분신사바.',1.0),('오셨으면.',.80),('동그라미를 그려 주세요.',1.75)]),('all2',[('분신사바.',1.0),('분신사바.',1.0),('누구세요?',.85),('무엇을 원하세요?',1.25)])): o[k+s.lower()]=(all_(t,.5,s),' '.join(q for q,_ in t))
    sc=line('꺄악!','C',0,1.,.3,db=-15.);sc=add(sc,line('꺄아악!','A',0,1.,.3,db=-15.),int(.05*SR),.9);o['yell']=(np.tanh(sc*.9),'꺄악')
    for k,t,w,wh,sp in(('g_mask1','나, 예뻐?','X',.35,.85),('g_mask2','거짓말.','X',.35,.8),('g_mask3','그럼, 너도 똑같이 만들어 줄게.','X',.4,.95),('g_mask4','대답해.','X',.35,.85),('g_leg','내 다리 내놔!','X',.25,1.),('g_tag','무궁화 꽃이, 피었습니다.','Y',.3,1.),('g_help','구해 줘.','X',.9,.7),('g_shoot','찍어 줘.','X',.95,.7)): o[k]=(ghost(t,w,wh,sp),t)
    for k,(t,w,wh,sp,fx) in NEW.items():
        y=line(t,w,wh,sp,0. if fx!='hall' else .1);y=hallway(wire(y,360,4200,1.5,.002)*1.1,.34,1.6) if fx=='pa' else wire(y,380,3300,1.8)*1.1 if fx=='tel' else hallway(y,.5);o[k]=(np.tanh(y),t)
    for k,(t,wh,sp) in HERO.items():
        for s in 'GM': o[k+s.lower()]=(line(t,s,wh,sp),t)
    for k,t,sp in(('l_up','올라갑니다.',.92),('l_down','내려갑니다.',.92),('l_over','정원이, 초과되었습니다.',.88),('l_one','한 명은, 내려 주세요.',.80),('l_open','문이 열립니다.',.92)): o[k]=(np.tanh(hallway(wire(line(t,'V',0.,sp,0.),300,5200,1.3,.001),.18,.7)),t)
    for k,t,w,wh,sp in(('g_cook','많이 먹어야지. 남기면, 안 돼.','X',.3,.88),('g_clap','박수. 박수 쳐 줘.','Y',.45,.80),('g_run','받아! 바통 받아!','Y',.08,1.0),('g_thanks','고마워.','X',.9,.75)): o[k]=(ghost(t,w,wh,sp),t)
    # the later the night, the more somebody else uses the loudspeaker; and voices close behind her
    for k,t,wh,sp in(('t1','찾았다. 거기, 있네.',.25,.80),('t2','뛰지 마. 발소리, 다 들려.',.30,.82),('t3','숨어도, 소용없어.',.35,.76)): y=line(t,'B',wh,sp,0.);y=hallway(wire(add(y,rs(y,1000,890)*.8,int(.012*SR),.55),340,3600,1.9,.004)*1.1,.36,1.7);o[k]=(np.tanh(y),t)
    for k,t,w,wh,sp in(('w1','어디 가?','C',.95,.76),('w2','나, 여기 있어.','A',.95,.74),('w3','뒤에, 있는데.','C',.95,.72),('w4','같이 있자.','A',.95,.74)): o[k]=(ghost(t,w,wh,sp),t)
    S=[np.zeros(int(SR*.1))];p=len(S[0]);T={}
    for k,(y,t) in o.items():
        y=y[:max(1,np.where(np.abs(y)>.0035)[0][-1]+int(.05*SR))];n=int(SR*.03);y=y.copy();y[:120]*=np.linspace(0,1,120);y[-n:]*=np.linspace(1,0,n);print(k.ljust(8),round(len(y)/SR,2),t,'|',hear(y,SR));T[k]=[round(p/SR,3),round(len(y)/SR,3)];S+=[y,np.zeros(int(SR*.12))];p+=len(y)+int(SR*.12)
    x=np.concatenate(S);pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','56k',G+'snd/voice.mp3'],stdin=subprocess.PIPE);pr.communicate(x.astype('<f4').tobytes())
    open(G+'js/lines.js','w').write('// where every spoken line sits in snd/voice.mp3: start, length in seconds (made by tools/voice.py, synthetic voices)\nexport const LN='+json.dumps(T,separators=(',',':'))+';\n');print('total',round(len(x)/SR,1),'s',os.path.getsize(G+'snd/voice.mp3')//1024,'KB')
