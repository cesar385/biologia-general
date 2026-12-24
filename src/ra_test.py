"""Prueba la sección 3D en tamaño celular, con cámara simulada"""
import http.server,threading,os
from playwright.sync_api import sync_playwright
O='/home/claude/out';D='/home/claude/modelos'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        p=p.split('?')[0]; return D+p[8:] if p.startswith('/modelos') else O+'/plan-biologia-general.html'
s=http.server.ThreadingHTTPServer(('127.0.0.1',8124),H);threading.Thread(target=s.serve_forever,daemon=True).start()
UA='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Mobile Safari/537.36'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'])
    for n,kw in(('d',dict(viewport={'width':1280,'height':850})),('m',dict(viewport={'width':390,'height':800},user_agent=UA,has_touch=True,is_mobile=True))):
        c=b.new_context(**kw);c.grant_permissions(['camera','gyroscope','accelerometer','magnetometer'],origin='http://127.0.0.1:8124');g=c.new_page();g.set_default_timeout(25000)
        g.on('pageerror',lambda e:print('ERR',e,(e.stack or '')[:500]));g.on('console',lambda x:x.type=='error' and 'font' not in x.text and print('C',x.text[:200]))
        listo=lambda q:(g.wait_for_function(f"(()=>{{const v=[...document.querySelectorAll('{q} model-viewer')];return v.length&&v.every(m=>m.loaded)}})()"),g.wait_for_timeout(2500))
        g.goto('http://127.0.0.1:8124/#ra');listo('#raCaja')
        print(n,'modelos',g.locator('#raTira button').count(),'overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        g.locator('#raLista button').nth(4).click();g.screenshot(path=f'../pg/ra-{n}.png',full_page=True)
        g.locator('#raSin').click();listo('#raCaja');print(g.locator('#raLista b').all_inner_texts()[:3])
        g.locator('#raCaja .pt').nth(0).click();print(g.locator('#raLista b').all_inner_texts()[:3]);g.locator('#raSin').click()
        g.locator('#raAR').click();print('AR:',g.locator('#raMsg').inner_text()[:120])
        g.locator('#raTira [data-id=fago]').click();listo('#raCaja')
        for bt,o in(('#raCam','cam'),('#raHol','hol')):
            g.locator(bt).click();listo('.raF');print(o,g.locator('.raI').inner_text(),g.evaluate("document.querySelector('.raF video').videoWidth"))
            vis=lambda:g.evaluate("[...document.querySelectorAll('.raF .pt')].filter(b=>getComputedStyle(b).display!='none').map(b=>b.textContent)")
            print('  de entrada',vis());g.screenshot(path=f'../pg/ra-{n}-{o}0.png')
            pt=g.evaluate("(()=>{const v=document.querySelector('.raF model-viewer'),h=v.queryHotspot('hotspot-0').canvasPosition;return [h.x+4,h.y+4]})()");g.mouse.click(*pt);g.wait_for_timeout(500);print('  toque',vis(),g.locator('.raI').inner_text());g.screenshot(path=f'../pg/ra-{n}-{o}1.png')
            g.mouse.click(8,250);g.wait_for_timeout(200);print('  toque afuera',vis())
            g.locator('.raF [data-p]').click();g.locator('.raS button').nth(1).click();g.wait_for_timeout(400);print('  lista',vis(),g.locator('.raI').inner_text());g.screenshot(path=f'../pg/ra-{n}-{o}.png')
            if o=='cam':
                g.locator('[data-g]').click();g.wait_for_timeout(300);g.evaluate("""()=>{const e=(a,b,g)=>dispatchEvent(new DeviceOrientationEvent('deviceorientation',{alpha:a,beta:b,gamma:g}));e(10,60,0);e(0,60,0);}""");print('  giro derecha 10°:',g.evaluate("document.querySelector('.mv').style.transform"));g.evaluate("dispatchEvent(new DeviceOrientationEvent('deviceorientation',{alpha:10,beta:70,gamma:0}))");print('  arriba 10°:',g.evaluate("document.querySelector('.mv').style.transform"))
                g.go_back()
            else: g.locator('[data-x]').click()
            g.wait_for_timeout(400);print('  cerrado',g.locator('.raF').count()==0,g.url[-4:],'cámara apagada')
        g.locator('#raPir').click();listo('.raF');g.screenshot(path=f'../pg/ra-{n}-pir.png');g.keyboard.press('Escape');g.wait_for_timeout(300);print('pir cerrado',g.locator('.raF').count()==0)
        g.evaluate("document.querySelector('#raCaja model-viewer').dispatchEvent(new CustomEvent('ar-status',{detail:{status:'session-started'}}))")
        g.locator('.raAp>button').click();g.locator('.raAp .raS button').nth(2).click();g.wait_for_timeout(400);print('RA:',g.locator('.raAp p').inner_text());g.locator('#raCaja').screenshot(path=f'../pg/ra-{n}-ar.png')
        g.evaluate("document.querySelector('#raCaja model-viewer').dispatchEvent(new CustomEvent('ar-status',{detail:{status:'not-presenting'}}))");print('vuelve',g.locator('#raCaja .pt').all_inner_texts(),g.locator('.raAp').count())
        g.locator('#raLeer').click();g.wait_for_timeout(300);print(g.url[-6:]);c.close()
    b.close()
