# phs.sh ids... : every ghost in the phone, two moments, one sheet of the phone pictures
cd /home/claude/work; L=""; for i in "$@"; do L="$L,ph_g_$i"; done; SCF=film_k.py SCN=${L:1} EV=60 HUD=1 python3 play2.py film.py 891x411 2>&1 | grep -v "^film\|^ph_\|KHR_par" | tail -5
python3 - "$@" <<'PY'
import sys
from PIL import Image,ImageDraw
L=[(i+k,Image.open(f'/home/claude/work/ph_{i}{k}.jpg').crop((195,20,710,390)).resize((630,452))) for i in sys.argv[1:] for k in '12'];w,h=630,452;c=3 if len(L)<7 else 4;o=Image.new('RGB',(w*c,h*-(-len(L)//c)))
for k,(n,i) in enumerate(L): o.paste(i,(k%c*w,k//c*h));ImageDraw.Draw(o).text((k%c*w+8,k//c*h+30),n,fill=(255,220,90))
(o if o.width<1950 else o.resize((1960,int(o.height*1960/o.width)),Image.LANCZOS)).save('/home/claude/work/phs.jpg',quality=90);print(o.size)
PY
