import asyncio,os,re,subprocess,json
from playwright.async_api import async_playwright as P
css='''@page{size:A4;margin:16mm 15mm 17mm}*{box-sizing:border-box}body{margin:0;font:10.8pt/1.45 Inter,Figtree,Arial,sans-serif;color:#2a1650;-webkit-print-color-adjust:exact}
h1,h2,h3{line-height:1.15;margin:0;break-after:avoid}h1{font-size:23pt}h2{font-size:16pt;margin:16pt 0 6pt}h3{font-size:12.5pt}.eje{break-before:page}.lead{margin:5pt 0 8pt;font-size:11.5pt}p{orphans:3;widows:3}
.falta{border:1.5pt dashed #5b2fa8;border-radius:7pt;padding:7pt 10pt;margin:8pt 0;break-inside:avoid}article{border-top:1pt solid #dccde8;padding:10pt 0 6pt}.pg{color:#67587f;font-size:9.5pt;margin-top:2pt;break-after:avoid}ul{margin:4pt 0;padding-left:14pt}li{margin:2.5pt 0;break-inside:avoid}
.lee{margin-top:5pt}.lee p{margin:0 0 6.5pt;font-size:11pt;line-height:1.5}.rep{border:1pt solid #dccde8;border-radius:7pt;padding:6pt 10pt;margin-top:5pt;box-decoration-break:clone;-webkit-box-decoration-break:clone;font-size:10pt}.rep b:first-child{break-after:avoid}.ver{margin:0 0 5pt;font-size:10pt;font-weight:700;color:#5b2fa8}.rueda svg{width:100%;display:block}.rel{break-inside:avoid;border-left:4pt solid;padding:2pt 0 2pt 10pt;margin:9pt 0}.rel p{margin:3pt 0;font-size:10.3pt}.ojo{background:#fdeef3;border-radius:6pt;padding:6pt 9pt;margin-top:5pt;break-inside:avoid}table{border-collapse:collapse;width:100%;font-size:9.8pt;margin:7pt 0}thead{display:table-header-group}tr{break-inside:avoid}th,td{text-align:left;vertical-align:top;padding:3.5pt 6pt;border-bottom:.7pt solid #dccde8}th{background:#fbd3de}
.junto{break-inside:avoid}.pb{break-before:page}.pb>h2{margin-top:0}.map{position:relative;width:100%;aspect-ratio:680/480;margin-top:6pt}.map svg{position:absolute;inset:0;width:100%}.root{position:absolute;left:50%;top:50%;width:19%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:#3b1d73;color:#fff;display:grid;place-items:center;text-align:center;font-weight:700;font-size:11pt;line-height:1.15;padding:6pt}.ram{position:absolute;width:35%;transform:translateY(-50%);border:2pt solid;border-radius:7pt;background:#fff;padding:4pt 8pt;font-size:9.5pt;line-height:1.3}.ram b{font-size:11pt}.ram div{border-top:.6pt solid #dccde8;padding:1.6pt 0}
svg{font-family:Inter,Arial,sans-serif}.lam{break-inside:avoid;border-top:1pt solid #dccde8;padding:9pt 0}.lam svg{width:78%;display:block;margin:3pt auto}.lam ol{columns:2;column-gap:16pt;margin:4pt 0 0;padding-left:18pt;font-size:9.8pt}
.mudo{break-inside:avoid;border-top:1pt solid #dccde8;padding:9pt 0 12pt}.mg{display:grid;grid-template-columns:58% 1fr;gap:16pt;align-items:center;margin-top:5pt}.mg svg{width:100%}.mg ol{padding-left:20pt;margin:0}.mg li{margin:0;height:19pt}.mg i{display:block;border-bottom:.9pt solid #67587f;height:14pt}
.q{break-inside:avoid;border-top:.7pt solid #dccde8;padding:7pt 0}.ops{display:grid;grid-template-columns:1fr 1fr;gap:2pt 14pt;margin-top:3pt}.pts{display:grid;grid-template-columns:1fr 1fr;gap:2pt 14pt;margin-top:4pt;font-size:10pt}.r{margin:4pt 0;break-inside:avoid}.r span{color:#67587f}
.tapa{height:262mm;background:#fbd3de;border-radius:10pt;padding:22mm 16mm;display:flex;flex-direction:column}.tapa h1{font-size:38pt}.tapa p{font-size:14pt;max-width:120mm}.tapa svg{width:100%;margin-top:auto}
.toc a{display:flex;justify-content:space-between;color:inherit;text-decoration:none;font-weight:700;border-bottom:.7pt solid #dccde8;padding:4.5pt 0}.toc h1{margin-bottom:8pt}.toc a.s{font-weight:400;padding:2.6pt 0 2.6pt 14pt}.toc em{font-style:normal}.plan td:first-child{white-space:nowrap}.plan{font-size:9pt}.plan td{padding:2.4pt 5pt}.plan td:last-child{width:92pt}'''
js=open('data.js').read()+open('desarrollo.js').read()+open('relaciones.js').read()+open('oral.js').read()+open('figs.js').read()+open('figs2.js').read()+open('imgp.js').read()+open('real.js').read()+open('figs3.js').read(); O='../biologia-general-contenidos.pdf'
def html(pg): return f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Biología general, examen libre</title><style>{css}</style><body><script>window.PG={json.dumps(pg)};{js}{open("print.js").read()}</script></body></html>'
async def m():
  async with P() as p:
    b=await p.chromium.launch(); pg={}
    for k in range(2):
      open('print.html','w').write(html(pg)); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e))
      await g.goto('file://'+os.path.abspath('print.html')); toc=await g.evaluate('TOC')
      await g.pdf(path=O,prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<i></i>',footer_template='<div style="width:100%;text-align:center;font:9px Arial;color:#67587f"><span class="pageNumber"></span></div>',outline=True,tagged=True)
      T=[re.sub(r'\s+',' ',x) for x in subprocess.run(['pdftotext','-layout',O,'-'],capture_output=True,text=True).stdout.split('\f')]
      pos=2
      for t in toc:
        for i in range(pos,len(T)):
          if t[1] in T[i] or t[1][:38] in T[i]: pg[t[0]]=i+1; pos=i; break
        else: print('sin pagina',t)
    print(len(T)-1,pg); await b.close()
asyncio.run(m())
