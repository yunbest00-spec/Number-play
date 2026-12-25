import os,time,sys,json
# pictures of the opening only at given moments: AT='[t,...]' (seconds)
OUT='/home/claude/work/st2';os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT): os.remove(OUT+'/'+f)
AT=json.loads(os.environ['AT']);SEX=os.environ.get('SEX','girl')
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("async sex=>{const G=__G;if(sex==='boy'){const u=await import('./js/ui.js');G.save.look=JSON.parse(JSON.stringify(u.DEF.boy));G.me()&&G.remake&&await G.remake()}G.UI.first(0);G.save.named=1;G.manual=1;G.nodraw=1;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));G.begin()}",SEX)
await g.evaluate("""()=>{window.adv=async(n,dt)=>{for(let i=0;i<n;i++){let k=0;while(!__G.pump){await new Promise(r=>setTimeout(r,4));if(++k>2500||err.length||__G.mode!=='cine')return false}const p=__G.pump;p(dt);await new Promise(r=>setTimeout(r,0))}return true}}""")
await g.wait_for_function("__G.mode==='cine'",timeout=60000)
t=0.;w0=time.time()
for i,a in enumerate(AT):
    n=round((a-t)/.05)
    if n>0:
        ok=await g.evaluate(f"adv({n},.05)");t+=n*.05
        if not ok: print('stopped at',round(t,2),await g.evaluate("[__G.mode,JSON.stringify(err)]"));break
    await g.evaluate("()=>{__G.nodraw=0}");await g.evaluate("adv(1,.01)");t+=.01;await g.screenshot(path=f'{OUT}/{i:03d}.jpg',type='jpeg',quality=88,timeout=90000);await g.evaluate("()=>{__G.nodraw=1}")
    print(i,round(t,2),await g.evaluate("document.querySelector('#sub p').classList.contains('s')?document.querySelector('#sub p').textContent:''"),flush=True)
print('took',round(time.time()-w0))
