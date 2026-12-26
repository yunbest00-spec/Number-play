for at in [36.0,42.8,58.0,63.5,65.0,79.0]:
    await g.goto(g.url.split('?')[0]);await g.evaluate("()=>localStorage.clear()");await g.reload()
    await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
    await g.evaluate("()=>{const G=__G;G.UI.first(0);G.save.named=1;G.manual=1;G.nodraw=1;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));G.begin();window.adv=async n=>{for(let i=0;i<n;i++){let k=0;while(!__G.pump){await new Promise(r=>setTimeout(r,4));if(++k>1500||__G.mode!=='cine')return i}const p=__G.pump;p(.05);await new Promise(r=>setTimeout(r,0))}return n}}")
    await g.wait_for_function("__G.mode==='cine'",timeout=60000)
    a=await g.evaluate(f"adv({int(at*20)})");await g.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='건너뛰기'&&b.offsetParent);b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));b.click()}");c=await g.evaluate("adv(400)");await g.wait_for_timeout(700)
    print(at,a,c,await g.evaluate("[__G.mode,err,__G.me()&&__G.me().root.visible,document.querySelector('#sub p').textContent.slice(0,30)]"),flush=True)
