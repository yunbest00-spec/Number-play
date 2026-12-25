"""Lines of chapters 2, 3 and 4: snd/voice3.mp3, voice4.mp3, voice5.mp3 (each is fetched with its chapter). python3 voice3.py; spoken lines are kept in /tmp/vc, so a second run is quick"""
from voice import *
import re,hashlib
C='/tmp/vc/';os.makedirs(C,exist_ok=True)
def kept(f,*a):
    h=C+hashlib.md5(repr((f.__name__,a)).encode()).hexdigest()+'.npy'
    if os.path.exists(h): return np.load(h)
    y=f(*a);np.save(h,y.astype(np.float32));return y
G='/home/claude/game/'
WHO.update(S=(1,1.27,.86),J=(4,.80,.72),U=(3,1.04,.86),K=(4,1.34,1.02))
# who: A Harin, B Doyun, C Seoa, S the girl who sleeps, J the wooden one, V loudspeaker. fx: tel, pa, hall, far, ''
KIDS=dict(ha1=('승강기 타지 마. 아니, 타야 돼. 나, 여기서 못 나가겠어.','A',.35,.95,'tel'),ha2=('위층에서 누가, 자꾸 뛰어.','A',.40,.88,'hall'),ha3=('내 방에 공책 있어. 거기 다 적어 놨어.','A',.85,.85,'hall'),ha4=('방금 그 단추, 눌러. 나, 거기 있어.','A',.45,.85,'tel'),ha5=('옥상이야! 빨리 올라와!','A',.05,1.05,'far'),
 ha6=('왔구나. 네 이름 잊어버릴까 봐, 계속 외우고 있었어.','A',.35,.90,''),ha7=('그 휴대폰 주인 말이야. 천사백사 호 언니야. 이름은, 한윤슬.','A',.35,.90,''),ha8=('언니는 살아 있어. 병원에서, 일 년째 자고 있대.','A',.40,.86,''),
 ha9=('나는 밖에서 창문을 볼게. 불이 켜지면, 전화할게.','A',.20,.94,''),ha10=('둘 다 잡히면, 이름 불러 줄 사람이 없잖아.','A',.30,.88,''),ha11=('야, 큰일 났어. 공원 쪽 가로등이, 다 꺼졌어.','A',.25,.98,'tel'),ha12=('우리는 여기서 계속 부를게. 소리 나는 쪽으로 돌아와.','A',.20,.92,''),ha13=('해 뜬다.','A',.25,.85,''),ha14=('사 층 창문에, 누가 서 있어. 너 말고.','A',.45,.88,'tel'),
 do1=('아, 아. 코드 블루, 코드 블루. 크크, 나야, 나.','B',0.,.98,'pa'),do2=('근데 이거 장난 아니야. 나보고 자꾸, 칠 번이래.','B',.15,.88,'pa'),do3=('푸하! 안 죽었어! 진짜 추웠다고!','B',.05,1.08,''),do4=('누가 부르길래, 대답했지. 그다음부터 기억이 안 나.','B',.30,.90,''),do5=('무서우면 노래라도 불러. 나는, 하나도 안 무서워.','B',.30,.95,''),do6=('우리 넷 다 있지? 하나, 둘, 셋, 넷.','B',.10,.98,''),
 se1=('내 이름이, 뭐였지?','C',.75,.78,'hall'),se2=('고마워. 나, 이제 생각났어.','C',.30,.86,''),se3=('어? 이 사진, 뒤에 누구야?','C',.20,.92,''),cal1=('여기야! 이쪽이야!','A',.02,1.0,'far'),cal2=('이쪽! 이쪽으로 와!','B',.02,1.02,'far'),
 y1=('내 방이야. 들어와도 돼.','S',.80,.86,'hall'),y2=('나도, 찾아 줘.','S',.60,.76,'tel'),y3=('마지막 한 장이, 남았어. 공원에, 있어.','S',.60,.80,''),y4=('그 사람 얼굴을, 찾아 줘.','S',.72,.74,''),y5=('엄마.','S',.45,.80,''),y6=('나, 다녀왔어.','S',.45,.80,''))
HERO=dict(h21=('나 왔어. 어디 있어?',.30,.92),h22=('무슨 소리야? 여보세요?',.20,1.),h23=('분명히, 팔 층을 눌렀는데.',.45,.88),h24=('이 아파트, 팔 층이 끝이잖아.',.50,.86),h25=('여기 있었구나!',.10,1.02),h26=('가자. 집에 가자.',.25,.92),
 h31=('나 혼자 들어가?',.30,.95),h32=('또 너냐? 어디야, 거기!',.12,1.02),h33=('너, 여기 들어가 있었어?',.15,.98),h34=('이 언니야. 휴대폰 주인.',.50,.86),h41=('금방 올게.',.25,.92),h42=('내가 알아. 내가 기억해.',.25,.90),h43=('왜 자꾸 따라와! 대체 누구야!',.05,1.05),h44=('얼굴을, 보여 줘.',.35,.86),h45=('미안해. 몰랐어.',.45,.80),h46=('하나, 둘, 셋!',.05,1.0),h47=('찾았다!',.10,1.02))
GH=dict(g_cart=('박스, 있어?','Y',.35,.80),g_seat=('옆에, 타.','X',.35,.80),g_dine=('밥 먹어.','Y',.30,.82),g_tub=('물 좀, 잠가 줄래?','Y',.42,.80),g_ceil=('위에, 없지롱!','K',.10,1.),g_peep=('누구세요?','Y',.35,.82),
 g_nurse=('주사, 맞을 시간이에요.','Y',.30,.82),g_xray=('숨, 참으세요.','X',.35,.80),g_surg=('가만히, 계세요.','X',.35,.80),g_doll=('나랑, 놀자.','K',.25,.86),g_morg=('추워.','X',.70,.70),g_wheel=('밀어, 줘.','Y',.45,.78),
 g_swing=('밀어 줘. 더 세게.','K',.30,.84),g_pond=('들어와. 안 깊어.','Y',.45,.78),g_crow=('가지 마.','X',.55,.72),g_bier=('어허, 이제 가면. 언제 오나.','X',.30,.78),g_dark=('올려다, 봐.','J',.45,.80),g_mound=('비켜. 여기, 내 자리야.','Y',.35,.80))
KIDS['y4b']=KIDS['y4'][:4]+('tel',)
OLDM=dict(j1=('이제야, 보는구나.',.30,.80),j2=('나는 문을 지켰다. 그것이, 밖으로 나가지 못하게.',.28,.84),j3=('나무가 베이고, 톱이 박힌 채로, 너희를 쫓았다.',.28,.84),j4=('휴대폰을 다오. 이제, 문을 닫겠다.',.28,.82),j5=('돌아보지 말고, 집에 가거라.',.30,.80))
if __name__=='__main__':
    from hear import hear
    o={}
    def fx_(y,fx):
        if fx=='tel': return np.tanh(wire(y,380,3300,1.8)*1.1)
        if fx=='pa': return np.tanh(hallway(wire(y,360,4200,1.5,.002)*1.1,.34,1.6))
        if fx=='hall': return np.tanh(hallway(y,.5))
        if fx=='far': y=sosfilt(butter(1,1900/(SR/2),'low',output='sos'),y);return np.tanh(hallway(y,1.05,2.2)*1.1)
        return np.tanh(y)
    for k,(t,w,wh,sp,fx) in KIDS.items(): o[k]=(fx_(kept(line,t,w,wh,sp,0. if fx in('tel','pa') else .1 if fx in('hall','far') else .2),fx),t)
    for k,(t,wh,sp) in HERO.items():
        for s in 'GM': o[k+s.lower()]=(kept(line,t,s,wh,sp),t)
    for k,(t,w,wh,sp) in GH.items(): o[k]=(kept(ghost,t,w,wh,sp),t)
    for k,(t,wh,sp) in OLDM.items():
        y=kept(line,t,'J',wh,sp,.1);lo=rs(y,1000,1260);n=min(len(y),len(lo));y=add(y*.8,lo[:len(y)],int(.006*SR),.55);t_=np.arange(len(y))/SR;y=y*(1+.13*np.sin(2*np.pi*31*t_));o[k]=(np.tanh(hallway(y*1.1,.45,2.0)),t)
    for k,t,sp in(('l_none','다음은, 없는 층입니다.',.80),('l_down1','지하, 일 층입니다.',.90),('l_seven','칠 층입니다.',.90),('l_four','사 층입니다.',.86),('pa1','면회 시간이 끝났습니다. 남은 분은, 병실로 들어가 주세요.',.90),('pa2','칠 번 환자분. 자리로, 돌아가 주세요.',.86)): o[k]=(np.tanh(hallway(wire(kept(line,t,'V',0.,sp,0.),300,5200,1.3,.001),.18 if k[0]=='l' else .36,.7 if k[0]=='l' else 1.7)),t)
    CH=lambda k:4 if re.match(r'(ha1[23]|do[56]|se|cal|y4b|y[56]|h4|j\d|g_(swing|pond|crow|bier|dark|mound))',k) else 3 if re.match(r'(ha9|ha1[014]|do|h3|pa|y[34]|g_(nurse|xray|surg|doll|morg|wheel))',k) else 2
    T={}
    for c in(2,3,4):
        S=[np.zeros(int(SR*.1))];p=len(S[0])
        for k,(y,t) in o.items():
            if CH(k)!=c: continue
            y=y[:max(1,np.where(np.abs(y)>.0035)[0][-1]+int(.05*SR))];n=int(SR*.03);y=y.copy();y[:120]*=np.linspace(0,1,120);y[-n:]*=np.linspace(1,0,n);print(c,k.ljust(8),round(len(y)/SR,2),t,'|',hear(y,SR),flush=True);T[k]=[round(p/SR,3),round(len(y)/SR,3),c];S+=[y,np.zeros(int(SR*.12))];p+=len(y)+int(SR*.12)
        x=np.concatenate(S);f=G+f'snd/voice{c+1}.mp3';pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','56k',f],stdin=subprocess.PIPE);pr.communicate(x.astype('<f4').tobytes());print('chapter',c,round(len(x)/SR,1),'s',os.path.getsize(f)//1024,'KB',flush=True)
    q=open(G+'js/lines.js').read();L=json.loads(re.search(r'LN=(\{.*?\});',q,re.S).group(1));L={k:v for k,v in L.items() if len(v)<3 or v[2]<2};L.update(T);open(G+'js/lines.js','w').write('// where every spoken line sits: start, length in seconds, file (0 or none = snd/voice.mp3, 1 = voice2 ... 4 = voice5); made by tools/voice.py, voice2.py and voice3.py, synthetic voices\nexport const LN='+json.dumps(L,separators=(',',':'))+';\n')
