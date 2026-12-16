from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,w,h in [("en/index",1360,900),("en/point-video",1360,900),("en/bal",1360,900),("en/index",390,800),("index",1360,900)]:
        pg=b.new_page(viewport={'width':w,'height':h})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        pg.goto(f'http://localhost:8765/{name}.html'); pg.wait_for_timeout(500)
        pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))"); pg.wait_for_timeout(3000)
        f='/tmp/e_'+name.replace('/','_')+f'_{w}.png'; pg.screenshot(path=f, full_page=True); print(name,w,errs, pg.evaluate('document.documentElement.scrollWidth'))
    b.close()
