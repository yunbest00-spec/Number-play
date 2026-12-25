# listens to snd/voice.mp3, voice2.mp3 ... voice5.mp3 and writes how far and how wide the mouth is open in every line: js/lips.js, 20 pictures a second.
# one letter = opening 0..7 * 4 + shape 0..3 (0 = round like "o", 3 = wide like "i")
import json,re,subprocess,numpy as np
R='/home/claude/game/';SR=16000;FPS=20
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+'snd/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32);X=[rd('voice.mp3'),rd('voice2.mp3'),rd('voice3.mp3'),rd('voice4.mp3'),rd('voice5.mp3')]
LN=json.loads(re.search(r'LN=(\{.*?\});',open(R+'js/lines.js').read(),re.S).group(1))
ABC='0123456789abcdefghijklmnopqrstuv';W=int(SR*.040);win=np.hanning(W);fr=np.fft.rfftfreq(W*2,1/SR)
def band(P,a,b):m=(fr>=a)&(fr<b);return (P[:,m]*fr[m]).sum(1)/np.maximum(P[:,m].sum(1),1e-12)
out={}
for k,(t0,l,*v2) in LN.items():
    x=X[v2[0] if v2 else 0]
    n=int(np.ceil(l*FPS))+1;F=[]
    for i in range(n):
        c=int((t0+i/FPS)*SR);s=x[max(0,c-W//2):c+W//2];s=np.pad(s,(0,W-len(s)));F.append(np.diff(s,prepend=s[:1])*win)
    F=np.array(F);P=np.abs(np.fft.rfft(F,W*2))**2;v=((fr>180)&(fr<3800));e=np.sqrt(P[:,v].sum(1));hi=np.sqrt(P[:,fr>4200].sum(1))
    q=np.quantile(e,.93)+1e-9;a=np.clip(e/q,0,1.15)**.62;f1=band(P,220,1150);f2=band(P,900,3300)
    jaw=np.clip((f1-380)/(760-380),0,1)          # high first formant = the jaw is down
    op=a*(.42+.62*jaw);op[hi>e*1.1]*=.45;op[a<.16]=0  # hissing sounds are made with the teeth nearly closed
    wd=np.clip((f2-1350)/(2150-1350),0,1)
    k3=np.array([.22,.56,.22]);op=np.convolve(np.pad(op,1,'edge'),k3,'valid');wd=np.convolve(np.pad(wd,1,'edge'),k3,'valid')
    out[k]=''.join(ABC[int(round(np.clip(o,0,1)*7))*4+int(round(w*3))] for o,w in zip(op,wd))
open(R+'js/lips.js','w').write('// mouth of every spoken line, made by tools/lips.py from the sound itself\nexport const LIP='+json.dumps(out,separators=(',',':'))+';\n')
print(len(out),'lines',sum(map(len,out.values())),'letters');print('a1',out['a1']);print('yell',out['yell']);print('eekg',out['eekg']);print('nmg',out['nmg'])
