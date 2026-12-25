import os
C=int(os.environ.get('C','2'));ZZ=json.loads(os.environ.get('ZS','[5,6,7]'))
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));addEventListener('error',e=>err.push(e.message));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.save.all=1;G.begin(true,null,"""+str(C)+""");
window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n-1;i++)G.frame(dt);G.nodraw=0;G.frame(dt);G.nodraw=1};window.sum=()=>JSON.stringify([G.L.ZID,G.mode,G.book.map(r=>[r.id,r.z,r.room,r.done,r.img.length>0]),Object.entries(G.locks),[G.P.p.x,G.P.p.y,G.P.p.z].map(v=>+v.toFixed(1)),G.bag,Math.round(G.batt),G.lift,G.pt,G.SEARCH.filter(s=>s.done).length])}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000);await g.evaluate("run(4)")
import math
for z in ZZ:
    await g.evaluate("""async z=>{const G=__G;G.mode='load';for(const r of G.book)if(r.z<z){r.done=1;r.img='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='}if(G.L.ZID!==z)await G.ch.c.go(z);G.mode='play';G.grace=99;run(90);const s=G.W_()&&G.L.SAVES[1];G.SEARCH[2].done=1;G.SEARCH[4].done=1}""",z)
    await g.evaluate("""()=>{const G=__G,o=G.L.SAVES[1];Object.assign(G.P.p,{x:o[2]+Math.sin(o[4])*.8,y:o[1]*3.9,z:o[3]+Math.cos(o[4])*.8});G.P.cy=o[4]+Math.PI;run(8)}""");print('act',await g.evaluate("__G.act()&&__G.act().k"));await g.evaluate("__G.onAct()");print('   ',await g.evaluate("[__G.booking,__G.stalker.st,__G.stalker.on,__G.pt,document.querySelector('#sub p').textContent,__G.ghosts.map(g=>g.id+' '+g.st)]"));await asyncio.sleep(2.2);await snap(f'sb{z}')
    await g.wait_for_function("!__G.booking",timeout=15000);a=await g.evaluate("sum()");await g.evaluate("run(4)");await g.evaluate("__G.api.quit()");await g.wait_for_function("__G.mode==='title'",timeout=30000);await g.evaluate("run(4)");await asyncio.sleep(.9);await snap(f'st{z}')
    await g.evaluate("document.querySelector('[data-k=load]').click()");await asyncio.sleep(.5);await snap(f'sl{z}');await g.evaluate("__G.UI.panel('slots',0)")
    n=await g.evaluate("[__G.save.slots.map(s=>[s.k,s.z,s.where,JSON.stringify(s).length]),localStorage.dalgeuneul.length]");print(n)
    await g.evaluate("()=>{const G=__G;G.begin(false,G.save.slots.find(s=>s.k==='pt'))}");await g.wait_for_function("__G.mode==='play'",timeout=60000);await g.evaluate("run(4)");b=await g.evaluate("sum()");print('same' if a==b else 'DIFF\n '+a+'\n '+b)
    # caught: wakes at the book
    await g.evaluate("()=>{const G=__G;G.P.p.x+=2;G.stalker.wake({x:G.P.p.x+3,y:G.P.p.y,z:G.P.p.z});G.grace=0;G.caught('saw')}");await g.wait_for_function("__G.mode==='down'",timeout=9000);await g.wait_for_function("__G.mode==='play'",timeout=40000);print('woke',await g.evaluate("[[__G.P.p.x,__G.P.p.y,__G.P.p.z].map(v=>+v.toFixed(1)),document.querySelector('#sub p').textContent]"))

# the page of the chapters
await g.evaluate("()=>__G.api.quit()");await g.wait_for_function("__G.mode==='title'",timeout=30000);await g.evaluate("run(4)");await asyncio.sleep(.8)
print(await g.evaluate("[...document.querySelectorAll('#title .mb')].map(b=>b.dataset.k+':'+b.textContent.trim())"));await snap(f'cp{C}a')
await g.evaluate("()=>{document.querySelector('[data-k=start]').click()}");await asyncio.sleep(1.0);await snap(f'cp{C}b')
print(await g.evaluate("[err,__G.R.info.memory]"))
