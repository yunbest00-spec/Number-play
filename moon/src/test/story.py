import os,time,sys
OUT='/home/claude/work/st';os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT): os.remove(OUT+'/'+f)
FROM=float(os.environ.get('FROM','0'));TO=float(os.environ.get('TO','999'));EVERY=float(os.environ.get('EVERY','99'));SEX=os.environ.get('SEX','girl')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("async sex=>{const G=__G;if(sex==='boy'){const u=await import('./js/ui.js');G.save.look=JSON.parse(JSON.stringify(u.DEF.boy));G.me()&&G.remake&&await G.remake()}G.UI.first(0);G.save.named=1;G.manual=1;G.nodraw=1;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));G.begin()}",SEX)
await g.evaluate("""()=>{window.adv=async(n,dt)=>{for(let i=0;i<n;i++){let k=0;while(!__G.pump){await new Promise(r=>setTimeout(r,4));if(++k>2500||err.length||__G.mode!=='cine')return false}const p=__G.pump;p(dt);await new Promise(r=>setTimeout(r,0))}return true}}""")
await g.wait_for_function("__G.mode==='cine'",timeout=60000)
t=0;last='';hold=0;n=0;since=0;w0=time.time()
while True:
    ok=await g.evaluate("adv(5,.05)")
    t+=.25;since+=.25
    if not ok: print('stopped at',round(t,2),await g.evaluate("[__G.mode,JSON.stringify(err)]"));break
    s=await g.evaluate("document.querySelector('#sub p').classList.contains('s')?document.querySelector('#sub p').textContent:''")
    if s!=last: last=s;hold=.75;since=0
    if hold>0:
        hold-=.25
        if hold<=0: cap=True
        else: cap=False
    else: cap=since>=2.0 and abs((since-2.0)%EVERY)<.01
    if cap and FROM<=t<=TO:
        await g.evaluate("()=>{__G.nodraw=0}");await g.evaluate("adv(1,.02)");await g.screenshot(path=f'{OUT}/{n:03d}.jpg',type='jpeg',quality=86,timeout=90000);await g.evaluate("()=>{__G.nodraw=1}");print(n,round(t,2),s[:40],flush=True);n+=1
    if t>TO: break
print('took',round(time.time()-w0))
