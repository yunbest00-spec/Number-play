import asyncio,sys,json,base64
from playwright.async_api import async_playwright
src=open('/home/claude/game/tools/shot.py').read().split('async def main')[0];exec(src)
import numpy as np
async def main():
    jobs=json.load(open(sys.argv[1]));serve('/home/claude/game',8141)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);g=await b.new_page(viewport={'width':1600,'height':1000});g.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        await g.goto('http://127.0.0.1:8141/motion.html');await g.wait_for_function('window.ready',timeout=30000);cur=None
        for j in jobs:
            if j['who']!=cur: await g.evaluate('k=>pick(k)',j['who']);cur=j['who']
            r=np.array(await g.evaluate('([p,s,o])=>film(p,s,o)',[j['plan'],j['shots'],j.get('o',{})]));d=await g.evaluate("document.querySelector('canvas').toDataURL('image/jpeg',.9)")
            open(f"/home/claude/work/{j['n']}.jpg",'wb').write(base64.b64decode(d.split(',')[1]))
            if len(r):
                # while a foot stands flat its ankle must not move
                sl=[]
                for k in(2,7):
                    fl=(r[:,k+3]==0)&(np.abs(r[:,k+4])<.02);dx=np.hypot(np.diff(r[:,k]),np.diff(r[:,k+2]));m=fl[1:]&fl[:-1];sl.append(dx[m].max() if m.any() else 0)
                hy=r[:,12];kk=np.abs(np.diff(hy)).argmax();late=r[:,0]>1.5;print(j['n'],'slip per frame mm',[round(x*1000,2) for x in sl],'ankle low',round(min(r[:,3].min(),r[:,8].min()),3),'high',round(max(r[:,3].max(),r[:,8].max()),3),'hip',round(hy.min(),3),round(hy.max(),3),'late',round(hy[late].min(),3),round(hy[late].max(),3),'worst step mm',round(np.abs(np.diff(hy)).max()*1000,1),'at',round(r[kk,0],2),'late step',round(np.abs(np.diff(hy[late])).max()*1000,1))
        await b.close()
asyncio.run(main())
