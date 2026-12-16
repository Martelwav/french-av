import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,w,h in [("index",1360,900),("point-video",1360,900),("bal",1360,900),("index",390,800),("bal",390,800)]:
        pg=b.new_page(viewport={'width':w,'height':h})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        pg.goto(f'http://localhost:8765/{name}.html'); pg.wait_for_timeout(500)
        pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
        pg.wait_for_timeout(3500)
        pg.screenshot(path=f'/tmp/s_{name}_{w}.png', full_page=True)
        print(name,w,'errors:',errs)
    b.close()
