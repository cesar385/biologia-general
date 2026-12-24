"""Genera un PDF por tema y uno por eje. Uso: python3 mkpdf_temas.py [carpeta de salida]"""
import asyncio,os,re,sys
from playwright.async_api import async_playwright as P
O=sys.argv[1] if len(sys.argv)>1 else '../pdf'; os.makedirs(O,exist_ok=True)
css=re.search(r"css='''(.*?)'''",open('mkpdf.py').read(),re.S)[1]+'.sup{font-weight:700;color:#5b2fa8;font-size:10pt;margin-bottom:3pt}h1{font-size:21pt}'
js=''.join(open(f+'.js').read() for f in 'data desarrollo relaciones oral figs figs2 imgp real figs3 pdfs'.split())
pr=open('print.js').read(); pr=pr[:pr.index('const TODAS=')]
async def m():
  async with P() as p:
    b=await p.chromium.launch(); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e))
    f=os.path.abspath('print.html'); open(f,'w').write(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><style>{css}</style><body><script>{js}{pr}{open("temas.js").read()}</script></body></html>')
    await g.goto('file://'+f)
    for x in await g.evaluate('LISTA'):
      await g.evaluate('([n,k])=>arma(n,k).then(()=>1)',[x['n'],x['k']]); await g.wait_for_timeout(150)
      t=re.sub('<[^>]+>','',x['t']).replace('&','&amp;')
      await g.pdf(path=f"{O}/{x['f']}",prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<i></i>',footer_template=f'<div style="width:100%;padding:0 15mm;display:flex;justify-content:space-between;font:9px Arial;color:#67587f"><span>{t}</span><span><span class="pageNumber"></span> de <span class="totalPages"></span></span></div>',outline=True,tagged=True)
    os.remove(f); await b.close()
asyncio.run(m())
