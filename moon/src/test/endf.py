import io,os
from PIL import Image,ImageDraw,ImageFont
FN=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18,index=1);W=int(os.environ.get('W','480'));EV=float(os.environ.get('EV','1.2'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""async sex=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));if(sex==='boy'){const u=await import('./js/ui.js');G.save.look=JSON.parse(JSON.stringify(u.DEF.boy));await G.remake()}G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.begin(true)}""",os.environ.get('SEX','girl'))
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("async()=>{const G=__G;G.stalker.sleep();await G.ch.c.go(4);for(const q of G.ghosts){q.done=1;q.st='gone';q.a.root.visible=false}for(const r of G.book){r.done=1}G.UI.fade(0,1);G.P.p.z=35.2;G.P.p.x=.2;G.ch.home();window.adv=async(n,dt)=>{for(let i=0;i<n;i++){let k=0;while(!G.pump){await new Promise(r=>setTimeout(r,4));if(++k>1500)return false}const p=G.pump;G.nodraw=i<n-1;p(dt);await new Promise(r=>setTimeout(r,0))}G.nodraw=1;return true}}")
im=[];t=0
while t<90:
    ok=await g.evaluate(f"adv({round(EV/.05)},.05)");t+=EV
    if not ok: break
    if os.environ.get('DBG') and t>24: print(round(t,1),await g.evaluate("(()=>{const a=__G.me(),V=__G.cam.position.constructor,h=a.b[4].getWorldPosition(new V());return JSON.stringify([+h.y.toFixed(2),+(h.x).toFixed(2),a.mv.c.n,+a.mv.t.toFixed(0),(a.pn||0),a.gz&&+a.gz.p.toFixed(2),a.gz&&+a.gz.y.toFixed(2),+a.b[0].position.y.toFixed(3),a.sk&&a.sk.v])})()"))
    if await g.evaluate("!!document.querySelector('#ring2.s')") : await g.evaluate("()=>{const b=document.querySelector('#ring2 .btn');b&&b.click()}")
    b=await g.screenshot(type='jpeg',quality=88,timeout=90000);i=Image.open(io.BytesIO(b)).convert('RGB');i=i.resize((W,int(W*i.height/i.width)),Image.LANCZOS);ImageDraw.Draw(i).text((6,3),f'{t:.1f}',font=FN,fill=(255,220,90));im.append(i)
c=4;r=(len(im)+c-1)//c;o=Image.new('RGB',(c*W,r*im[0].height))
for k,i in enumerate(im):o.paste(i,(k%c*W,k//c*i.height))
o.save('/home/claude/work/endf.jpg',quality=86);print(len(im),o.size,await g.evaluate("[err,__G.mode]"))
