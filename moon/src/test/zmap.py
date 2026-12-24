import json,sys
from PIL import Image,ImageDraw
z=sys.argv[1];d=json.load(open(f'/home/claude/work/z{z}.json'));g=d['g'];K=16
W=int(50*K);H=int((g['z0']+g['h']*.4+1)*K);n=1 if z in'34' else 2
im=Image.new('RGB',(W*n,H),'#111');D=ImageDraw.Draw(im)
for l,i,j,y in d['cells']:
    if l>=n: continue
    x=g['x0']+i*.4;zz=g['z0']+j*.4;c='#3a4a3a' if (y%3.9)<.01 else '#6a6a2a';D.rectangle((l*W+x*K,zz*K,l*W+(x+.4)*K-1,(zz+.4)*K-1),fill=c)
for b in d['boxes']:
    l=1 if b['y0']>3.8 else 0
    if l>=n: continue
    c={'wall':'#ccc','prop':'#8a6a3a','hide':'#3a8adf'}.get(b['k'],'#f0f');D.rectangle((l*W+b['x0']*K,b['z0']*K,l*W+b['x1']*K,b['z1']*K),fill=c)
for s in d['spots'].items():
    s=s[1];D.ellipse((s['f']*W+(s['x']-.3)*K,(s['z']-.3)*K,s['f']*W+(s['x']+.3)*K,(s['z']+.3)*K),fill='#f33')
for s in d['saves']: D.ellipse((s[1]*W+(s[2]-.3)*K,(s[3]-.3)*K,s[1]*W+(s[2]+.3)*K,(s[3]+.3)*K),fill='#fb4')
im.save(f'/home/claude/work/zmap{z}.png');print(im.size)
