import sys,glob
from PIL import Image
pre,W=sys.argv[1],int(sys.argv[2]);ks=sys.argv[3:];R=[]
for k in ks:
    fs=sorted(glob.glob(f'/home/claude/work/{pre}_{k}_*.jpg'),key=lambda f:int(f.split('_')[-1][:-4]));r=[]
    for f in fs:
        m=Image.open(f);w,h=m.size;m=m.crop((int(w*.22),int(h*.05),int(w*.78),int(h*.80)));r.append(m.resize((W,int(m.height*W/m.width)),Image.LANCZOS))
    q=Image.new('RGB',(W*len(r),r[0].height))
    for j,m in enumerate(r):q.paste(m,(j*W,0))
    R.append(q)
o=Image.new('RGB',(max(r.width for r in R),sum(r.height for r in R)));y=0
for r in R:o.paste(r,(0,y));y+=r.height
o.save('/home/claude/work/chk.jpg',quality=88);print(o.size)
