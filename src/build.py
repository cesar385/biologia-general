p=open('page.html',encoding='utf8').read()
for k,f in [('DATA','data.js'),('DES','desarrollo.js'),('RELA','relaciones.js'),('ORAL','oral.js'),('FIGS','figs.js'),('FIGS2','figs2.js'),('IMG','img.js'),('REAL','real.js'),('FIGS3','figs3.js'),('PDFS','pdfs.js'),('MODELOS','modelos.js'),('APP','app.js'),('RA','ra.js')]: p=p.replace(f'/*{k}*/',open(f,encoding='utf8').read())
open('../index.html','w',encoding='utf8').write(p);print(len(p))
