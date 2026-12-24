"""adds the pictures of floors 3-5 to the furniture sheet and draws the bigger sheet of door signs. Start from the first sheet: python3 tex2.py <first atlas>"""
import sys,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
F=lambda s,b=1:ImageFont.truetype(glob.glob('/usr/share/fonts/**/NotoSansCJK-%s.ttc'%('Bold' if b else 'Regular'),recursive=True)[0],s,index=1)
A=Image.open(sys.argv[1]).convert('RGB');K=4
def cell(x,y,w,h,bg):
    im=Image.new('RGB',(w*128*K,h*128*K),bg);return im,ImageDraw.Draw(im)
def put(im,x,y): A.paste(im.resize((im.width//K,im.height//K),Image.LANCZOS),(x*128,y*128))
u=K
for i,n in enumerate('35'):
    im,d=cell(0,5,1,1,'#0b0a0c');d.text((68*u,64*u),n,font=F(86*u),fill='#ff4a2a',anchor='mm');d.polygon([(88*u,50*u),(103*u,30*u),(118*u,50*u)],fill='#5e1810');put(im,i,5)
# jars
im,d=cell(0,0,1,1,'#0d1210');rnd=random.Random(4)
for r in range(2):
    d.rectangle((0,(58+r*64)*u,128*u,(64+r*64)*u),fill='#4a3524')
    for i in range(4):
        x=(6+i*31)*u;y=(10+r*64+rnd.randint(0,6))*u;w=25*u;h=(58+r*64)*u;c=rnd.choice(['#6d7a4c','#7d7046','#4f6a62','#7a5a44']);d.rounded_rectangle((x,y,x+w,h),4*u,fill=c,outline='#a8b8ac',width=u);d.rectangle((x+2*u,y-3*u,x+w-2*u,y+3*u),fill='#8f8f88')
        cx=x+w/2;cy=(y+h)/2+5*u;k=rnd.randint(0,3);dk='#2c3022'
        if k==0:d.ellipse((cx-7*u,cy-9*u,cx+7*u,cy+5*u),fill=dk);[d.line((cx,cy,cx+a*u,cy+13*u),fill=dk,width=2*u) for a in(-6,-2,2,6)]
        elif k==1:d.arc((cx-8*u,cy-10*u,cx+8*u,cy+8*u),20,320,fill=dk,width=4*u)
        elif k==2:d.ellipse((cx-8*u,cy-8*u,cx+8*u,cy+8*u),fill='#c9c4ae');d.ellipse((cx-3*u,cy-3*u,cx+3*u,cy+3*u),fill='#1c1a16')
        else:d.line([(cx-6*u,cy+9*u),(cx-2*u,cy-2*u),(cx+3*u,cy+3*u),(cx+5*u,cy-10*u)],fill=dk,width=4*u)
        d.rectangle((x+4*u,h-13*u,x+w-4*u,h-5*u),fill='#d8d2bc')
put(im,2,5)
# body chart
im,d=cell(0,0,1,1,'#d9d0b4');d.rectangle((4*u,4*u,124*u,124*u),outline='#6b5a3c',width=2*u);d.text((64*u,14*u),'우리 몸',font=F(14*u),fill='#7a1a14',anchor='mm');c='#a8463a'
d.ellipse((54*u,24*u,74*u,46*u),fill='#c98a74');d.rounded_rectangle((47*u,48*u,81*u,86*u),8*u,fill='#c98a74')
for s in(-1,1):d.line((64*u+s*16*u,52*u,64*u+s*25*u,84*u),fill='#c98a74',width=8*u);d.line((64*u+s*8*u,84*u,64*u+s*10*u,118*u),fill='#c98a74',width=10*u)
for i in range(5):d.arc((52*u,(50+i*6)*u,76*u,(60+i*6)*u),200,340,fill='#efe6cc',width=2*u)
d.ellipse((63*u,54*u,72*u,64*u),fill='#8a1c16');d.line((64*u,46*u,64*u,84*u),fill=c,width=2*u)
for y,t in((34,20),(60,14),(76,18)):d.line((84*u,y*u,96*u,(y-4)*u),fill='#5b4a34',width=u);d.line((98*u,(y-4)*u,(98+t)*u,(y-4)*u),fill='#5b4a34',width=3*u)
d.ellipse((57*u,31*u,62*u,36*u),fill='#1c1412');d.ellipse((66*u,31*u,71*u,36*u),fill='#1c1412');put(im,4,5)
# piano keys
im,d=cell(0,0,1,1,'#e6e0cd');n=21
for i in range(1,n):d.line((i*128*u/n,0,i*128*u/n,128*u),fill='#4a463c',width=u)
for i in range(n):
    if i%7 not in(2,6):x=(i+1)*128*u/n;d.rectangle((x-1.9*u,0,x+1.9*u,78*u),fill='#121011')
put(im,5,5)
# playbill of the winter show
im,d=cell(0,0,1,1,'#3a0d12')
for i in range(16):d.polygon([(64*u,120*u),((i*16-64)*u,0),((i*16-56)*u,0)],fill='#4a1218')
d.ellipse((38*u,20*u,90*u,72*u),fill='#e6d9b0');d.ellipse((58*u,36*u,70*u,50*u),fill='#1a0c0e');d.polygon([(54*u,86*u),(74*u,86*u),(69*u,48*u),(59*u,48*u)],fill='#1a0c0e')
d.text((64*u,96*u),'겨울 학예회',font=F(17*u),fill='#f0e2ba',anchor='mm');d.text((64*u,114*u),'관객이 돌아갈 때까지',font=F(9*u),fill='#c9a98c',anchor='mm');put(im,7,6)
A.save('../img/atlas.jpg',quality=91,subsampling=0)
N=['5-1','1학년','다목적실','화장실','보건실','행정실','도서관','식당','비상구','승강기','교무실','경비실','강당','2-4','상담실','과학실 1','과학실 2','준비실','동아리실','4-4','3-1','미술실','옥상','음악실','자치회실','실과실','빈 교실','5-4','5-3','5-2','교사실','6-1']
S=Image.new('RGB',(1024,1024),'#16203a');old=Image.open(sys.argv[1].replace('atlas','signs')).convert('RGB');S.paste(old.crop((0,0,1024,384)),(0,0));d=ImageDraw.Draw(S)
for i,t in enumerate(N):
    if i<12: continue
    x,y=i%4*256,i//4*128;d.rounded_rectangle((x+5,y+5,x+250,y+122),12,fill='#deddd6');f=F(62 if len(t)<4 else 54 if len(t)<5 else 48);d.text((x+128,y+60),t,font=f,fill='#22345c',anchor='mm')
S.save('../img/signs.jpg',quality=90);print('ok')
