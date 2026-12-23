# picture of sounds: python3 spec.py out.png name name ...
import sys,wave,numpy as np
from PIL import Image,ImageDraw
from scipy.signal import stft
L=sys.argv[2:];W,H=300,170;C=5;im=Image.new('RGB',(W*C,(H+16)*((len(L)+C-1)//C)),(12,14,24));d=ImageDraw.Draw(im)
def cm(v):v=np.clip(v,0,1)[...,None];s=np.array([[8,8,30],[70,20,120],[210,60,80],[255,190,60],[255,255,230]],float);x=v*4;i=np.minimum(x.astype(int),3);u=x-i;return(s[i[...,0]]*(1-u)+s[i[...,0]+1]*u).astype(np.uint8)
for q,n in enumerate(L):
    with wave.open(f'out/{n}.wav')as f:x=np.frombuffer(f.readframes(f.getnframes()),np.int16).reshape(-1,2).astype(float).mean(1)/32768;sr=f.getframerate()
    fr,t,Z=stft(x,sr,nperseg=1024,noverlap=896);P=20*np.log10(np.abs(Z)+1e-6);yf=np.geomspace(40,16000,H)[::-1];ix=np.clip(np.searchsorted(fr,yf),0,len(fr)-1);G=P[ix][:,np.linspace(0,P.shape[1]-1,W).astype(int)];im.paste(Image.fromarray(cm((G+85)/70)),(q%C*W,q//C*(H+16)+16));d.text((q%C*W+4,q//C*(H+16)+2),f'{n} {len(x)/sr:.2f}s',fill=(255,255,255))
    for hz in(100,300,1000,3000,10000):y=q//C*(H+16)+16+int(np.searchsorted(-yf,-hz));d.line([(q%C*W,y),(q%C*W+6,y)],fill=(255,255,255))
im.save(sys.argv[1],quality=88)
