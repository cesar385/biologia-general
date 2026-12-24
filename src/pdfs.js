/* Nombre del PDF de cada tema y de cada eje: lo usan la página y mkpdf_temas.py */
const slug=t=>t.replace(/<[^>]+>/g,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,60).replace(/-$/,'');
const pdfTema=(n,k)=>`eje-${n+1}-tema-${String(k+1).padStart(2,'0')}-${slug(EJES[n].temas[k].t)}.pdf`,pdfEje=n=>`eje-${n+1}-completo.pdf`;
