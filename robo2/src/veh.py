import re,asyncio
from playwright.async_api import async_playwright
h=open('ref/veh.html').read()
sv=re.findall(r'<svg.*?</svg>',h,re.S)
print(len(sv),[ (re.search(r'viewBox="([^"]+)"',s) or [0,0])[1] for s in sv])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1300,'height':800})
        await pg.set_content('<body style="margin:0;background:#39424f;display:grid;grid-template-columns:repeat(4,1fr)">'+''.join(f'<div class=v style="width:310px">{s}</div>' for s in sv)+'</body>')
        await pg.screenshot(path='/tmp/veh.png');await b.close()
asyncio.run(main())
async def exp():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':700,'height':400},device_scale_factor=1)
        for i,s in enumerate(sv):
            await pg.set_content(f'<body style="margin:0;background:transparent"><div id=v style="width:640px;line-height:0">{s}</div>'+'<style>svg{width:640px;height:auto}</style></body>')
            await pg.locator('#v').screenshot(path=f'/tmp/v{i}.png',omit_background=True)
        await b.close()
asyncio.run(exp())
from PIL import Image
import numpy as np
for i,n in enumerate('police fire medi racer jet copter dump mixer fork dozer'.split()):
    im=Image.open(f'/tmp/v{i}.png').convert('RGBA');a=np.array(im)
    if n=='medi':
        r=a[:,:360].astype(int);m=(r[...,0]>150)&(r[...,1]<90)&(r[...,2]<100);ys,xs=np.where(m);yy=np.arange(a.shape[0])[:,None]
        z=m&(yy<a.shape[0]*.72)&(np.arange(360)[None]>90)&(np.arange(360)[None]<260);a[:,:360][z,:3]=(26,150,110);im=Image.fromarray(a)
    bb=im.getchannel('A').getbbox();im=im.crop(bb);im.save(f'dist/a/v_{n}.webp',quality=84,method=6);print(n,im.size)
