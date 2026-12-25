# films short scenes of the real game: SCN = name of a scene below, frames every EV steps of 1/30 s, sheet = work/film_<name>.jpg
import os
from PIL import Image,ImageDraw,ImageFont
import io
SCN=os.environ.get('SCN','walk').split(',');EV=int(os.environ.get('EV','4'));CROP=[float(v) for v in os.environ['CROP'].split(',')] if os.environ.get('CROP') else None;COLS=int(os.environ.get('COLS','6'));PRE=os.environ.get('PRE','film_');SEX=os.environ.get('SEX','girl');HUD=os.environ.get('HUD','0')=='1'
FN=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18,index=1)
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""async sex=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));if(sex==='boy'){const u=await import('./js/ui.js');G.save.look=JSON.parse(JSON.stringify(u.DEF.boy));await G.remake()}G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>1,set:()=>true});G.pick=['g_cook','g_mask','g_curtain','g_leg','g_lift','g_plaster','g_tag','g_runner'];G.begin(true)}""",SEX)
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("""()=>{const G=__G;G.UI.fade(0,1);G.stalker.sleep();G.stalker.wk=0;G.night.sc=G.night.ur=1e9;for(const q of G.ghosts)q.cool=1e9;G.keepq=1;
 window.go=async(n,dt=1/30)=>{for(let i=0;i<n;i++){if(window.hook)window.hook(dt);G.batt=100;G.nodraw=i<n-1;if(G.pump){const p=G.pump;p(dt)}else G.frame(dt);await 0;await 0;if(i%10===9)await new Promise(r=>setTimeout(r,0))}G.nodraw=1};
 window.at=(x,z,cy,cp=-.10,y=0)=>{const P=G.P,s=G.N.snap({x,y,z})||{x,y,z};Object.assign(P.p,s);P.cy=P.yaw=cy;P.cp=cp;P.sp=P.vx=P.vz=0;P.pv=null;P.act=0;G.In.x=G.In.y=G.In.run=0;if(P.hide)G.leave()};window.set=(x,y,run)=>{G.In.x=x;G.In.y=y;G.In.run=run?1:0}}""")
if not HUD: await g.evaluate("()=>{document.querySelector('#hud').style.opacity=0}")
if os.environ.get('EXP'): await g.evaluate("e=>{__G.R.toneMappingExposure=+e}",os.environ['EXP'])
async def film(name,steps,cols=COLS,ev=EV,w=430):
    im=[];t=0
    for s in steps:
        if isinstance(s,tuple): await g.screenshot(path=f'/home/claude/work/{s[1]}.jpg',type='jpeg',quality=90,timeout=90000);continue
        if isinstance(s,str): await g.evaluate(s);continue
        n=int(round(s*30))
        while n>0:
            k=min(ev,n);await g.evaluate("n=>go(n)",k);n-=k;t+=k/30
            b=await g.screenshot(type='jpeg',quality=90,timeout=90000);i=Image.open(io.BytesIO(b)).convert('RGB');i=i.crop(tuple(int(v*(i.width if q%2==0 else i.height)) for q,v in enumerate(CROP))) if CROP else i;i=i.resize((w,int(w*i.height/i.width)),Image.LANCZOS);ImageDraw.Draw(i).text((6,3),f'{t:.2f}',font=FN,fill=(255,220,90));im.append(i)
    r=(len(im)+cols-1)//cols;o=Image.new('RGB',(im[0].width*cols,im[0].height*r))
    for k,i in enumerate(im): o.paste(i,(k%cols*i.width,k//cols*i.height))
    MAXW=int(os.environ.get('MAXW','1900'));o=o.resize((MAXW,int(o.height*MAXW/o.width)),Image.LANCZOS) if o.width>MAXW else o;o.save(f'/home/claude/work/{PRE}{name}.jpg',quality=88);print(name,len(im),o.size,await g.evaluate("[err,window.fr]"),flush=True)
SC=dict(
 walk=["at(20,36.4,Math.PI/2)",.4,"set(0,1,0)",1.4,"set(0,1,1)",1.6,"set(0,0,0)",1.2,"__G.P.cy+=2.4",1.0],
 door=["at(6.6,41.4,Math.PI/2,-.08,3.9)",.2,"set(0,0,0)"],
)
_n={'g':g,'json':json,'os':os,'SC':SC,'asyncio':asyncio,'SCN':SCN,'Image':Image,'ImageDraw':ImageDraw,'FN':FN,'io':io};exec('async def _f():\n'+'\n'.join('    '+l for l in open('/home/claude/work/'+os.environ.get('SCF','film_sc.py')).read().split('\n')),_n);await _n['_f']()
for n in SCN: await film(n,SC[n])
