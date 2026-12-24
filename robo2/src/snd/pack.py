# all short sounds in two files, small ones in mono: a tick at 0.05 s shows the game where time starts (every phone adds its own delay to an mp3)
import glob,json,subprocess,wave,numpy as np,os,sys
sys.path.insert(0,'.');from kit import SR,N,wav
import fx,stings
fx.S.update(stings.S);BIG=set('spin whirl ko boom clang engine merge critUp critHit fin merged evo win lose quake water beam siren heal roar alarm'.split());J={};tot=0
for q,name in enumerate(('s_fx','s_big')):
    X=[np.zeros((2,N(.25)))];X[0][:,N(.05):N(.05)+22]=.9;t=.25
    for k in fx.S:
        n=k.split('_')[0]
        if (n in BIG)!=bool(q):continue
        with wave.open(f'out/{k}.wav')as f:x=np.frombuffer(f.readframes(f.getnframes()),np.int16).reshape(-1,2).T/32768
        if not q:x=np.repeat(x.mean(0)[None],2,0)
        J.setdefault(n,[]).append([q,round(t,4),round(x.shape[1]/SR,3)]);g=N(.05);X+=[x,np.zeros((2,g))];t+=(x.shape[1]+g)/SR
    X=np.concatenate(X,1);wav('out/_all.wav',X);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','out/_all.wav','-ac',str(1+q),'-c:a','libmp3lame','-q:a','4',f'../dist/a/{name}.mp3'],check=True);print(name,round(t,1),'s',os.path.getsize(f'../dist/a/{name}.mp3')//1024,'KB','memory',round(t*48000*4*(1+q)/1e6),'MB')
# spoken lines (already changed by voice.py), a file of their own
if glob.glob('out/say/*.wav'):
    X=[np.zeros((2,N(.25)))];X[0][:,N(.05):N(.05)+22]=.9;t=.25
    for f in sorted(glob.glob('out/say/*.wav')):
        with wave.open(f)as w:x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).T/32768
        J['say_'+os.path.basename(f)[:-4]]=[[2,round(t,4),round(x.shape[1]/SR,3)]];g=N(.05);X+=[x,np.zeros((2,g))];t+=(x.shape[1]+g)/SR
    wav('out/_all.wav',np.concatenate(X,1));subprocess.run(['ffmpeg','-y','-loglevel','error','-i','out/_all.wav','-ac','1','-c:a','libmp3lame','-q:a','4','-map_metadata','-1','../dist/a/s_say.mp3'],check=True);print('s_say',round(t,1),'s',os.path.getsize('../dist/a/s_say.mp3')//1024,'KB')
json.dump(J,open('../src/fx.json','w'),separators=(',',':'));print(len(J),'names',sum(map(len,J.values())),'sounds')
