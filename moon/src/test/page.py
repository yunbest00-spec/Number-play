import os
# the how-to page and the settings, as they look
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.begin(true,null,1)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
P=os.environ.get('PRE','pg')
await g.evaluate("async()=>{const G=__G;G.UI.fade(0,1);G.nodraw=0;G.frame(1/30);G.api.pause()}");await asyncio.sleep(.6);await snap(P+'0')
await g.evaluate("()=>{[...document.querySelectorAll('#dlg .btn')].find(b=>b.textContent==='귀신 찍는 법').click()}");await asyncio.sleep(1.2);await snap(P+'1')
await g.evaluate("()=>{const b=[...document.querySelectorAll('#dlg .btn')].find(b=>b.textContent==='알겠어요');b.click()}");await asyncio.sleep(.4)
print(await g.evaluate("[__G.paused,document.querySelector('#dlg h2').textContent,document.querySelector('#dlg .card').scrollHeight,document.querySelector('#dlg .card').clientHeight]"))
