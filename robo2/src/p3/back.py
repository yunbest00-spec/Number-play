import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,w,h in [a.split(',') for a in sys.argv[1:]]:
        pg=b.new_page(viewport={'width':int(w),'height':int(h)});pg.goto(f'http://localhost:8123/p3/back_{n}.html');pg.wait_for_timeout(400);pg.screenshot(path=f'cut/{n}_back.png',omit_background=True)
    b.close()
