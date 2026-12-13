import sys,pathlib
from playwright.sync_api import sync_playwright
src,out=sys.argv[1],sys.argv[2]
css="@font-face{font-family:'Inter';font-style:normal;font-weight:100 900;src:url(file:///tmp/interfull/InterVariable.ttf) format('truetype')}"
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=css))
    pg.route('**/fonts.gstatic.com/**',lambda r:r.abort())
    pg.goto('file://'+str(pathlib.Path(src).resolve()));pg.wait_for_timeout(1200)
    print('inter loaded:',pg.evaluate("document.fonts.check('800 12px Inter')"))
    pg.pdf(path=out,format='Letter',print_background=True,prefer_css_page_size=True)
