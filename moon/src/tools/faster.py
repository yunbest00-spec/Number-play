"""The talk of the opening goes faster at the same pitch: takes snd/voice.mp3 apart, shortens the lines named below and puts it together again. Run once only; then run lips.py."""
import json,re,subprocess,numpy as np,os,sys
G='/home/claude/game/';SR=24000;SRC=sys.argv[1]
K={k:1.16 for k in'a1 c1 b1 b2 c2 a2 b3 a3 a4 c3 b4 a6 c5 b5 b6 c7 a8 p1g p1m p2g p2m p3g p3m all1g all1m all2g all2m'.split()};K.update(a7=1.08,c6=1.0,p4g=1.05,p4m=1.05,p5g=1.08,p5m=1.08,p6g=1.10,p6m=1.10)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
q=open(G+'js/lines.js').read();L=json.loads(re.search(r'LN=(\{.*?\});',q,re.S).group(1));O=[k for k,v in sorted(L.items(),key=lambda e:e[1][0]) if len(v)<3 or not v[2]]
S=[np.zeros(int(.1*SR),np.float32)];p=len(S[0]);a=b=0
for k in O:
    s,l=L[k][:2];y=x[int(s*SR):int((s+l)*SR)];f=K.get(k,1)
    if f!=1: y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={f}','-f','f32le','-'],input=y.tobytes(),capture_output=True).stdout,np.float32)
    y=y.copy();y[:48]*=np.linspace(0,1,48);y[-240:]*=np.linspace(1,0,240);a+=l*(k in K);b+=len(y)/SR*(k in K);L[k]=[round(p/SR,3),round(len(y)/SR,3)];gap=np.zeros(int(.12*SR),np.float32);S+=[y,gap];p+=len(y)+len(gap)
o=np.concatenate(S);P=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','64k',G+'snd/voice.mp3'],stdin=subprocess.PIPE);P.communicate(o.tobytes())
i=q.index('LN=')+3;j=q.index('};',i)+1;open(G+'js/lines.js','w').write(q[:i]+json.dumps(L,separators=(',',':'))+q[j:]);print(len(O),'lines; opening',round(a,1),'->',round(b,1),'s; file',round(len(o)/SR,1),'s',os.path.getsize(G+'snd/voice.mp3')//1024,'KB')
