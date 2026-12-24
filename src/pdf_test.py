"""Cada enlace de descarga tiene que llevar a un PDF que existe"""
import http.server,threading,os
from playwright.sync_api import sync_playwright
O='/home/claude/out'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        p=p.split('?')[0]; return O+p if p.startswith('/pdf/') else O+'/plan-biologia-general.html'
s=http.server.ThreadingHTTPServer(('127.0.0.1',8125),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();tot=0
    for w in(1280,390):
        g=b.new_page(viewport={'width':w,'height':850});g.on('pageerror',lambda e:print('ERR',e))
        for n in range(1,6):
            g.goto(f'http://127.0.0.1:8125/#eje-{n}');g.wait_for_timeout(300)
            h=g.eval_on_selector_all('#v-eje a[download]','a=>a.map(x=>x.getAttribute("href"))');falta=[x for x in h if not os.path.exists(O+'/'+x)];t=g.locator('.tema').count()
            print(w,n,'temas',t,'enlaces',len(h),'ok' if len(h)==2*t+1 else 'MAL','faltan',falta,'desborde',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        g.goto('http://127.0.0.1:8125/#eje-4');g.wait_for_timeout(300);g.screenshot(path=f'../pg/pdf-{w}.png');g.locator('#tema-2').scroll_into_view_if_needed();g.evaluate("document.getElementById('tema-2').scrollIntoView()")
        g.screenshot(path=f'../pg/pdft-{w}.png')
        with g.expect_download() as d: g.locator('#tema-2 .bpdf').click()
        print(d.value.suggested_filename,os.path.getsize(d.value.path()))
    g.goto('file:///home/claude/out/plan-biologia-general.html#eje-1');print(g.locator('.bpdf').nth(1).get_attribute('href'));b.close()
