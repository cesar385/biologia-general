{
const $=i=>document.getElementById(i),KEY='bio-libre-1';
let S={done:{},ini:'',fin:'',dias:[1,2,3,4,5,6],q:{},mudo:{},txt:{},chk:{},pend:false,sim:null,or:[3,2,120],rs:'3-2'};
const merge=o=>{if(o&&typeof o==='object')for(const k in S)if(k in o&&o[k]!=null)S[k]=o[k]};
try{merge(JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
const iso=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
const dia=s=>{const [a,b,c]=s.split('-').map(Number);return new Date(a,b-1,c)};
const mas=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const fmt=d=>d.toLocaleDateString('es-AR',{weekday:'short',day:'numeric',month:'short'}).replace(/\./g,'');
const ROM=['','I','II','III','IV','V'];
if(!S.ini)S.ini=iso(new Date());if(!S.fin||S.fin==='2027-02-17')S.fin='2027-03-01';
const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};

/* ---------- láminas ---------- */
const DEF='<defs><marker id="fl" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.2" markerHeight="4.2" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>';
const norm=s=>String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[|:.,()]/g,' ').replace(/\b(el|la|los|las|de|del|un|una)\b/g,' ').replace(/\s+/g,' ').trim();
const lev=(a,b)=>{let p=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){const q=[i];for(let j=1;j<=b.length;j++)q[j]=Math.min(q[j-1]+1,p[j]+1,p[j-1]+(a[i-1]!==b[j-1]));p=q}return p[b.length]};
const nom=l=>l[4].replace('|',' ');
const acierta=(id,l,v)=>{if(FIGS[id].cs)return v.trim()===l[4]||(v.trim()!==''&&l[5].includes(norm(v)));const n=norm(v);if(!n)return false;return [nom(l),...l[5]].some(a=>{a=norm(a);return n===a||(a.length>5&&n[0]===a[0]&&lev(n,a)<=(a.length>10?2:1))})};
const dibujo=(id,mudo,ch)=>{const f=FIGS[id],r=ch?19:14,z=ch?21:15;
 return `<svg viewBox="${ch?'196 10 508 500':'-35 10 970 500'}" role="img" aria-label="${mudo?'Gráfico mudo':'Lámina'}: ${esc(f.t)}">${DEF}${fondo(id,esq[id])}${puntos(id,esq[id]).map((l,i)=>{const c=l[0]==='c',x=c?l[2]:l[0]==='l'?218:682,y=c?l[3]:l[1],w=l[7]==='w';
 return `<g class="num" data-n="${i}">${c?'':`<path d="M${x} ${y}L${l[2]} ${l[3]}" stroke="${K.w}" stroke-width="5"/><path d="M${x} ${y}L${l[2]} ${l[3]}" stroke="${K.ink}" stroke-width="2"/><circle cx="${l[2]}" cy="${l[3]}" r="4" fill="${K.ink}"/>`}<circle cx="${x}" cy="${y}" r="${r}" fill="${K.ink}" stroke="${K.w}" stroke-width="2"/><text x="${x}" y="${y+z*.35}" text-anchor="middle" font-size="${z}" font-weight="700" fill="#fff">${i+1}</text>${mudo||(ch&&!c)?'':c?l[4].split('|').map((t,j)=>`<text x="${x}" y="${y+r+17+j*17}" text-anchor="middle" font-size="${ch?18:16}" font-weight="700" fill="${w?'#fff':K.ink}">${t}</text>`).join(''):`<text x="${l[0]==='l'?x-21:x+21}" y="${y+6}" text-anchor="${l[0]==='l'?'end':'start'}" font-size="17" font-weight="600" fill="${K.ink}">${nom(l)}</text>`}</g>`}).join('')}</svg>`};
const esq={},modo={},banco={},foco={};
const figHTML=id=>`<div class="fig" data-fig="${id}"></div>`;
const pinta=el=>{const id=el.dataset.fig,f=FIGS[id],m=modo[id]||'l',ch=el.clientWidth<620,ans=S.mudo[id]=S.mudo[id]||{},cor=banco[id+'c'];
 el.innerHTML=`<div class="row" style="justify-content:space-between"><h3>${f.t}</h3><div class="row">${IMG[id]&&f.d?`<button data-e="1">${esq[id]?'Ver realista':'Ver esquema'}</button>`:''}<button data-m="l" aria-pressed="${m==='l'}">Lámina</button><button data-m="m" aria-pressed="${m==='m'}">Gráfico mudo</button></div></div><div class="lam"><div class="dib">${dibujo(id,m==='m',ch)}</div><div>${m==='l'?`<ol>${f.L.map((l,i)=>`<li data-i="${i}"><span class="nn">${i+1}</span><span><b>${nom(l)}.</b> ${l[6]}</span></li>`).join('')}</ol>`:
 `<ol>${f.L.map((l,i)=>{const v=ans[i]||'',ok=acierta(id,l,v);return `<li data-i="${i}" class="${cor?(ok?'si':'mal'):''}"><span class="nn" style="margin-top:8px">${i+1}</span><span><input id="m-${id}-${i}" data-k="${i}" value="${esc(v)}" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="${f.t}, número ${i+1}">${cor?`<span class="fb">${ok?'Bien':'Es: '+nom(l)}</span>`:''}</span></li>`}).join('')}</ol>${banco[id]?`<div class="chips">${banco[id].map(t=>`<button data-w="${esc(t)}">${t}</button>`).join('')}</div>`:''}<div class="row" style="margin-top:10px"><button class="go" data-a="c">Corregir</button><button data-a="b">${banco[id]?'Ocultar palabras':'Banco de palabras'}</button><button data-a="r">Borrar</button></div>${cor?`<p role="status"><b>${f.L.filter((l,i)=>acierta(id,l,ans[i]||'')).length} de ${f.L.length}</b> correctos.</p>`:''}`}</div></div>`};
const figs=root=>root.querySelectorAll('[data-fig]').forEach(pinta);
let ancho=innerWidth<620;addEventListener('resize',()=>{const n=innerWidth;if(n!==ancho){ancho=n;clearTimeout(window.rz);window.rz=setTimeout(()=>{if(!document.activeElement.matches('input,textarea'))document.querySelectorAll('section:not([hidden]) [data-fig]').forEach(pinta);lineas()},150)}});
document.addEventListener('click',e=>{const el=e.target.closest('[data-fig]');if(!el)return;const id=el.dataset.fig,b=e.target.closest('button'),n=e.target.closest('.num');
 if(n){el.querySelectorAll('li').forEach(l=>l.classList.toggle('on',l.dataset.i===n.dataset.n));const q=el.querySelector(`#m-${id}-${n.dataset.n}`);if(q)q.focus();return}
 if(!b)return;const D=b.dataset;
 if(D.e)esq[id]=!esq[id];else if(D.m)modo[id]=D.m;else if(D.a==='c')banco[id+'c']=true;else if(D.a==='b')banco[id]=banco[id]?null:shuf(FIGS[id].L.map(nom));else if(D.a==='r'){S.mudo[id]={};banco[id+'c']=false}
 else if(D.w){const L=FIGS[id].L,a=S.mudo[id];let k=foco[id];if(k==null||(a[k]||'')!=='')k=L.findIndex((_,i)=>!(a[i]||''));if(k<0)return;a[k]=D.w;foco[id]=null;save();pinta(el);return}
 save();pinta(el)});
document.addEventListener('focusin',e=>{const el=e.target.closest('[data-fig]');if(el&&e.target.dataset.k)foco[el.dataset.fig]=+e.target.dataset.k});
document.addEventListener('input',e=>{const t=e.target,el=t.closest('[data-fig]');if(el&&t.dataset.k){(S.mudo[el.dataset.fig]=S.mudo[el.dataset.fig]||{})[t.dataset.k]=t.value;save()}else if(t.dataset.txt){S.txt[t.dataset.txt]=t.value;save()}});

/* ---------- mapas ---------- */
const COL=[K.red,K.db,'#c98a12',K.dg,K.vio,K.or];
const mapa=m=>`<div class="map" id="mapa"><svg aria-hidden="true"></svg><div class="root">${m.r}</div>${m.b.map((b,i)=>`<div class="ram" style="--c:${COL[i]};grid-column:${i%2?3:1};grid-row:${Math.floor(i/2)+1}"><button aria-expanded="true">${b[0]}</button><ul>${b[1].map(x=>`<li>${x}</li>`).join('')}</ul></div>`).join('')}</div>`;
const lineas=()=>{traza($('mapa'),COL);traza($('mapaR'),null)};
const traza=(m,C)=>{if(!m||!m.clientWidth||!m.querySelector('.root'))return;const o=m.getBoundingClientRect(),r=m.querySelector('.root').getBoundingClientRect(),una=getComputedStyle(m).gridTemplateColumns.split(' ').length<2;
 m.firstChild.innerHTML=[...m.querySelectorAll('.ram')].map((n,i)=>{const b=n.getBoundingClientRect(),y=b.top-o.top+(una?24:b.height/2);let d;if(una)d=`M12 ${r.bottom-o.top}V${y-14}Q12 ${y} 26 ${y}`;else{const L=i%2===0,x1=(L?r.left+14:r.right-14)-o.left,y1=r.top+r.height/2-o.top+(Math.floor(i/2)-1)*34,x2=(L?b.right:b.left)-o.left,c=(x1+x2)/2;d=`M${x1} ${y1}C${c} ${y1} ${c} ${y} ${x2} ${y}`}return `<path d="${d}" fill="none" stroke="${C?C[i]:n.dataset.c}" stroke-width="5" stroke-linecap="round"/>`}).join('')};

/* ---------- cuestionarios ---------- */
const orden={};
const preg=(e,i,pre='')=>{const q=EJES[e].quiz[i],k=e+'-'+i,a=pre?(S.sim&&S.sim.r||{})[k]:S.q[k],o=orden[k]=orden[k]||shuf([0,1,2,3]);
 return `<div class="preg" data-q="${k}" data-pre="${pre}"><b>${esc(q[0])}</b><div class="ops">${o.map(j=>`<button data-j="${j}" ${a!=null?'disabled':''} class="${a!=null?(j===0?'si':j===a?'mal':''):''}">${q[1][j]}</button>`).join('')}</div>${a!=null?`<p role="status"><b style="color:var(${a===0?'--ok':'--no'})">${a===0?'Correcto.':'No.'}</b> ${q[2]}${q[3]?` <span class="mut">Curtis,&nbsp;p.&nbsp;${q[3]}.</span>`:''}</p>`:''}</div>`};
const desa=(e,i)=>{const d=EJES[e].dev[i],k=e+'-'+i;return `<div class="preg"><b>${d[0]}</b><textarea data-txt="${k}" id="t-${k}" aria-label="Tu respuesta" placeholder="Escribí tu respuesta sin mirar el libro">${esc(S.txt[k]||'')}</textarea><details style="margin-top:8px"><summary class="lk" style="cursor:pointer;padding:8px 0">Corregir con los puntos que no pueden faltar</summary><div class="chk">${d[1].map((x,n)=>`<label><input type="checkbox" data-chk="${k}-${n}" id="c-${k}-${n}" ${S.chk[k+'-'+n]?'checked':''}><span>${x}</span></label>`).join('')}</div></details></div>`};
let soloMal=false,eje=0;
const marca=e=>{const n=EJES[e].quiz.length,h=EJES[e].quiz.filter((_,i)=>S.q[e+'-'+i]!=null).length,b=EJES[e].quiz.filter((_,i)=>S.q[e+'-'+i]===0).length;return {n,h,b}};
const pintaQuiz=()=>{const c=$('quiz');if(!c)return;const m=marca(eje);$('qres').textContent=m.h?`${m.b} correctas de ${m.h} respondidas (${m.n} en total)`:`${m.n} preguntas`;c.innerHTML=EJES[eje].quiz.map((_,i)=>preg(eje,i)).join('')};
document.addEventListener('click',e=>{const b=e.target.closest('[data-j]');if(!b)return;const p=b.closest('[data-q]'),k=p.dataset.q,[a,i]=k.split('-').map(Number),pre=p.dataset.pre;if(pre)S.sim.r[k]=+b.dataset.j;else S.q[k]=+b.dataset.j;save();p.outerHTML=preg(a,i,pre);if(pre)notaSim();else{const m=marca(eje);$('qres').textContent=`${m.b} correctas de ${m.h} respondidas (${m.n} en total)`}});
document.addEventListener('change',e=>{const c=e.target.dataset.chk;if(c){S.chk[c]=e.target.checked;save()}});

/* ---------- eje ---------- */
const tabla=t=>`<table class="${t[0].length>3?'stack':''}"><thead><tr>${t[0].map(h=>`<th>${h}</th>`).join('')}</tr></thead><tbody>${t.slice(1).map(r=>`<tr>${r.map((c,i)=>`<td data-l="${t[0][i]||''}">${i?c:`<b>${c}</b>`}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
/* En la página publicada el PDF se descarga; desde un archivo suelto o dentro de Claude se abre el del sitio */
const aPDF=(f,txt,cls,nom)=>{const loc=location.protocol.startsWith('http')&&!ENMARCO;return `<a class="${cls}" href="${loc?'':SITIO}pdf/${f}" ${loc?`download="${f}"`:'target="_blank" rel="noopener"'} aria-label="${esc(nom)}">${txt}</a>`};
const verEje=n=>{eje=n;const E=EJES[n];$('v-eje').innerHTML=`<div class="band head"><div class="in"><h2>Eje ${E.n}. ${E.t}</h2><p>${E.s}</p><div class="row"><button data-ir="s-tem">Temas</button><button data-ir="s-map">Mapa mental</button><button data-ir="s-qui">Cuestionario</button><button data-ir="s-dev">Para desarrollar</button>${aPDF(pdfEje(n),"Descargar el eje completo en PDF","bpdf",`Descargar en PDF el eje ${E.n} completo`)}</div><div class="falta"><b>Lo que no cubre tu Curtis.</b> ${E.falta}</div><ol id="idx">${E.temas.map((t,k)=>`<li><a href="#" data-tema="${k}">${t.t}</a>${aPDF(pdfTema(n,k),"PDF","ipdf",`Descargar en PDF: ${t.t}`)}</li>`).join('')}</ol></div></div>
<div class="band" id="s-tem"><div class="in">${E.temas.map((t,k)=>`<article class="tema" id="tema-${k}"><div><h3>${t.t}</h3><div class="pg">${t.p?'Curtis, PDF p. '+t.p:'No está en tu PDF'}</div><a class="lk" style="display:inline-block;padding:10px 0" href="#relaciones" data-rel="${n}-${k}">Relacionar con el resto</a><br>${aPDF(pdfTema(n,k),"Descargar en PDF","bpdf",`Descargar en PDF: ${t.t}`)}</div><div><div class="lee">${t.d}</div>${t.tb?tabla(t.tb):''}<div class="rep"><b>Para repasar</b><ul>${t.c.map(x=>`<li>${x}</li>`).join('')}</ul></div>${t.ojo?`<div class="ojo"><b>Ojo:</b> ${t.ojo}</div>`:''}</div><div class="tfig">${t.f.map(figHTML).join('')}</div></article>`).join('')}</div></div>
<div class="band alt" id="s-map"><div class="in"><div class="row" style="justify-content:space-between"><h2>Mapa mental</h2><button id="bTap" aria-pressed="false">Tapar las hojas</button></div><p>Tapá las hojas, decí en voz alta qué va en cada rama y tocá su título para comprobar.</p>${mapa(E.mapa)}</div></div>
<div class="band" id="s-qui"><div class="in"><h2>Cuestionario</h2><div class="row" style="margin:12px 0"><span id="qres" style="font-weight:600"></span><button id="bMal">Rehacer las que fallé</button><button id="bCero">Empezar de cero</button></div><div id="quiz"></div></div></div>
<div class="band alt" id="s-dev"><div class="in"><h2>Para desarrollar por escrito</h2><p>Respondé como en el examen y después tildá los puntos que incluiste.</p>${E.dev.map((_,i)=>desa(n,i)).join('')}</div></div>`;pintaQuiz();figs($('v-eje'));requestAnimationFrame(lineas)};
$('v-eje').addEventListener('click',e=>{const rr=e.target.closest('[data-rel]');if(rr){S.rs=rr.dataset.rel;save();return}const l=e.target.closest('[data-tema]');if(l){e.preventDefault();$('tema-'+l.dataset.tema).scrollIntoView();return}const b=e.target.closest('button');if(!b)return;
 if(b.dataset.ir)$(b.dataset.ir).scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
 else if(b.id==='bTap'){const v=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',v);b.textContent=v?'Mostrar las hojas':'Tapar las hojas';document.querySelectorAll('.ram').forEach(r=>{r.classList.toggle('tap',v);r.firstChild.setAttribute('aria-expanded',!v)})}
 else if(b.parentNode.classList.contains('ram')){const t=b.parentNode.classList.toggle('tap');b.setAttribute('aria-expanded',!t)}
 else if(b.id==='bMal'||b.id==='bCero'){EJES[eje].quiz.forEach((_,i)=>{const k=eje+'-'+i;if(b.id==='bCero'||S.q[k]>0){delete S.q[k];delete orden[k]}});save();pintaQuiz()}});

/* ---------- plan ---------- */
const DN=['do','lu','ma','mi','ju','vi','sá'];
const plan=()=>{const hoy=dia(iso(new Date())),fin=dia(S.fin),pen=SES.map((_,i)=>i).filter(i=>!S.done[i]),hecho=Object.values(S.done).includes(iso(hoy));let d=dia(S.ini);if(d<hoy)d=hoy;if(hecho&&+d===+hoy)d=mas(d,1);
 const D=[];for(;d<fin&&D.length<800;d=mas(d,1))if(S.dias.includes(d.getDay()))D.push(d);
 const f={};pen.forEach((s,i)=>{if(D.length)f[s]=D[D.length>=pen.length&&pen.length>1?Math.round(i*(D.length-1)/(pen.length-1)):Math.floor(i*D.length/pen.length)]});return {f,D,pen,hoy,fin}};
const verPlan=()=>{const {f,D,pen,hoy,fin}=plan(),n=SES.length,h=n-pen.length,falt=Math.round((fin-hoy)/864e5);
 $('fIni').value=S.ini;$('fEx').value=S.fin;$('dias').innerHTML=[1,2,3,4,5,6,0].map(d=>`<button data-d="${d}" aria-pressed="${S.dias.includes(d)}">${DN[d]}</button>`).join('');
 const r=D.length?pen.length/D.length:0;
 $('res').innerHTML=`<div class="bar"><i style="width:${h/n*100}%"></i></div><b>${h} de ${n} sesiones hechas.</b> ${falt>0?`Faltan ${falt} días.`:falt===0?'Rendís hoy. ¡Éxitos!':'La fecha de examen ya pasó: poné la nueva.'} ${pen.length&&falt>0?(D.length?(r<=1?'Alcanza con una sesión por día de estudio.':`Necesitás unas ${r.toFixed(1).replace('.',',')} sesiones por día de estudio.${r>3?' Es muy ajustado: priorizá los ejes IV y II.':''}`):'No quedan días de estudio: sumá alguno o cambiá la fecha.'):''}`;
 $('bPend').setAttribute('aria-pressed',S.pend);
 $('lista').innerHTML=SES.map((s,i)=>{if(S.pend&&S.done[i])return '';const x=f[i],es=x&&+x===+hoy;return `<div class="ses ${S.done[i]?'ok':''} ${es?'hoy':''}"><input type="checkbox" data-s="${i}" id="s-${i}" ${S.done[i]?'checked':''} aria-label="Hecha: ${esc(s[1])}"><div class="mut">${S.done[i]?'Hecha el '+fmt(dia(S.done[i])).replace(/^\S+ /,''):x?(es?'<b style="font-size:16px;color:var(--vio)">Hoy</b>':fmt(x)):'Sin fecha'}</div><div class="tx"><label for="s-${i}"><b>${s[1]}</b></label><div class="mut">${s[3]}</div></div><div class="sm"><div>${/^\d/.test(s[2])&&s[0]?'PDF p. '+s[2]:s[2][0].toUpperCase()+s[2].slice(1)}</div><a href="${s[0]?'#eje-'+s[0]:'#examen'}">${s[0]?'Ir al eje '+ROM[s[0]]:'Ir a examen'}</a></div></div>`}).join('')};
$('v-plan').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.d){const d=+b.dataset.d;S.dias=S.dias.includes(d)?S.dias.filter(x=>x!==d):[...S.dias,d];save();verPlan();document.querySelector(`[data-d="${d}"]`).focus()}else if(b.id==='bPend'){S.pend=!S.pend;save();verPlan()}});
$('lista').addEventListener('change',e=>{const i=e.target.dataset.s;if(i==null)return;if(e.target.checked)S.done[i]=iso(new Date());else delete S.done[i];save();verPlan();$('s-'+i)?.focus()});
$('fIni').addEventListener('change',e=>{if(e.target.value){S.ini=e.target.value;save();verPlan()}});
$('fEx').addEventListener('change',e=>{if(e.target.value){S.fin=e.target.value;S.auto=0;save();verPlan()}});
$('bCopy').addEventListener('click',()=>{const c=btoa(unescape(encodeURIComponent(JSON.stringify(S))));navigator.clipboard.writeText(c).then(()=>$('codMsg').textContent='Copiado.').catch(()=>{$('cod').value=c;$('cod').select();$('codMsg').textContent='Copialo del recuadro.'})});
$('bLoad').addEventListener('click',()=>{try{merge(JSON.parse(decodeURIComponent(escape(atob($('cod').value.trim())))));S.auto=0;save();verPlan();$('codMsg').textContent='Avance cargado.'}catch(e){$('codMsg').textContent='Ese código no es válido. Copialo entero.'}});

/* ---------- láminas y examen ---------- */
let fil=0;const verLam=()=>{$('filtro').innerHTML=['Todas','Eje I','Eje II','Eje III','Eje IV','Eje V'].map((t,i)=>`<button data-f="${i}" aria-pressed="${i===fil}">${t}</button>`).join('');$('galeria').innerHTML=EJES.filter((_,i)=>!fil||i===fil-1).flatMap(E=>E.figs).map(figHTML).join('');figs($('galeria'))};
$('filtro').addEventListener('click',e=>{const b=e.target.closest('[data-f]');if(b){fil=+b.dataset.f;verLam()}});
let bol=null,mazo=[];const verBol=v=>{const E=EJES[bol[0]],t=E.temas[bol[1]];$('bol').innerHTML=`<div class="sm">Eje ${E.n}</div><h3>${t.t}</h3>${v?`<ul>${t.c.map(x=>`<li>${x}</li>`).join('')}</ul>`:'<p>Respondé con una definición, un ejemplo y una relación con las unidades que elegiste.</p>'}`};
const saca=()=>{if(!mazo.length)mazo=shuf(EJES.flatMap((E,i)=>E.temas.map((_,j)=>[i,j])));bol=mazo.pop();verBol(false)};
$('bBol').addEventListener('click',saca);$('bVer').addEventListener('click',()=>verBol(true));
const arma=()=>{const todas=EJES.flatMap((E,i)=>E.quiz.map((_,j)=>[i,j]));S.sim={d:EJES.map(E=>Math.floor(Math.random()*E.dev.length)),q:shuf(todas).slice(0,10),r:{}};save();verSim()};
const notaSim=()=>{const v=Object.values(S.sim.r);$('nota').textContent=v.length?`${v.filter(x=>x===0).length} correctas de ${v.length} respondidas`:''};
const verSim=()=>{$('sim').innerHTML=`<h3>Desarrollo</h3>${S.sim.d.map((i,e)=>desa(e,i)).join('')}<h3 style="margin-top:28px">Opción múltiple</h3><p id="nota" style="font-weight:600"></p>${S.sim.q.map(q=>preg(q[0],q[1],'s')).join('')}`;notaSim()};
$('bSim').addEventListener('click',arma);
let hasta=0,queda=5400e3,tic=0;const pintaR=()=>{const q=Math.max(0,hasta?hasta-Date.now():queda),s=Math.ceil(q/1000);$('reloj').textContent=`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;if(!q&&hasta){clearInterval(tic);hasta=0;queda=5400e3;$('reloj').textContent='Tiempo cumplido';$('bRel').textContent='Reiniciar reloj'}};
$('bRel').addEventListener('click',()=>{if(hasta){queda=hasta-Date.now();hasta=0;clearInterval(tic);$('bRel').textContent='Seguir'}else{hasta=Date.now()+queda;tic=setInterval(pintaR,500);$('bRel').textContent='Pausar'}pintaR()});

/* ---------- relacionar ---------- */
const largo=id=>{const [e,t]=id.split('-');return EJES[e].temas[t].t};
const opts=EJES.map((E,e)=>`<optgroup label="Eje ${E.n}. ${PRE[e]}">${E.temas.map((t,i)=>`<option value="${e}-${i}">${t.t}</option>`).join('')}</optgroup>`).join('');
$('rSel').innerHTML=$('rA').innerHTML=$('rB').innerHTML=opts;$('rA').value='1-5';$('rB').value='4-8';
$('ley').innerHTML=EJES.map((E,e)=>`<span><i style="background:${CE[e]}"></i>Eje ${E.n}, ${PRE[e].toLowerCase()}</span>`).join('');
$('hilos').innerHTML=HILOS.map(h=>`<div class="hilo"><div><h3>${h[0]}</h3><div class="mut">${h[1]}</div></div><ul style="margin:0">${h[2].map((x,e)=>`<li><b>Eje ${EJES[e].n}:</b> ${x}.</li>`).join('')}</ul></div>`).join('');
let tapR=false;
const verRel=()=>{const id=S.rs in vecinos?S.rs:'3-2',[e,t]=id.split('-').map(Number);$('rSel').value=id;$('rueda').innerHTML=rueda(id);const sc=$('rueda').parentNode;sc.scrollLeft=(sc.scrollWidth-sc.clientWidth)/2;
 $('mapaR').className='map'+(tapR?' tapR':'');$('mapaR').innerHTML=`<svg aria-hidden="true"></svg><div class="root" style="background:${CE[e]}"><span>${nomT(e,t)}</span></div>${deTema(e,t).map((g,i)=>`<div class="ram" data-c="${CE[g.eje]}" style="--c:${CE[g.eje]};grid-column:${i%2?3:1};grid-row:${Math.floor(i/2)+1};padding-top:10px"><b style="font:700 18px Gabarito,sans-serif">Eje ${EJES[g.eje].n}. ${PRE[g.eje]}</b>${g.rel.map(r=>`<div class="rl"><button data-ir-t="${r.v}">${largo(r.v)}</button><p>${r.x}</p></div>`).join('')}</div>`).join('')}`;requestAnimationFrame(lineas)};
const elige=(id,baja)=>{S.rs=id;save();verRel();if(baja)$('r-map').scrollIntoView()};
$('rueda').addEventListener('click',e=>{const n=e.target.closest('[data-t]');if(n)elige(n.dataset.t)});
$('rSel').addEventListener('change',e=>elige(e.target.value));
$('mapaR').addEventListener('click',e=>{const b=e.target.closest('[data-ir-t]');if(b)return elige(b.dataset.irT,true);const p=e.target.closest('.rl p');if(p)p.classList.toggle('ve')});
$('rTap').addEventListener('click',e=>{tapR=!tapR;e.target.setAttribute('aria-pressed',tapR);e.target.textContent=tapR?'Mostrar las explicaciones':'Tapar las explicaciones';verRel()});
let salto=null;$('rLeer').addEventListener('click',()=>{const [e,t]=S.rs.split('-');salto=t;location.hash='#eje-'+(+e+1)});
const cadena=v=>{const a=$('rA').value,b=$('rB').value,c=camino(a,b),caj=id=>`<b style="background:${CE[id[0]]}">${largo(id)}</b>`;$('cad').innerHTML=a===b?'<p>Elegí dos temas distintos.</p>':!v?caj(a)+'<p>¿Cómo los unirías? Pensalo un minuto y después mirá una respuesta posible.</p>'+caj(b):c.map((id,i)=>caj(id)+(i<c.length-1?`<p>${conDe(id,c[i+1],true)}</p>`:'')).join('')};
for(const i of['rA','rB'])$(i).addEventListener('change',()=>cadena(false));$('rVer').addEventListener('click',()=>cadena(true));
$('rAz').addEventListener('click',()=>{const ks=shuf(Object.keys(vecinos));$('rA').value=ks[0];$('rB').value=ks.find(k=>k[0]!==ks[0][0]);cadena(false)});

/* ---------- exposición oral ---------- */
let en0=0,enT=0;
const verOral=()=>{const [a,b,T]=S.or;$('orA').value=a;$('orB').value=b;$('orT').value=T;$('guion').innerHTML=guion(a,b,T).map((g,i)=>`<div class="gb" data-g="${i}"><div class="gm">${g.d}–${g.h} min</div><div><h3>${g.tit}</h3><p>${g.txt}</p><p class="mut">Pizarrón: ${g.dib}.</p></div></div>`).join('')};
$('orA').innerHTML=$('orB').innerHTML=EJES.map((E,i)=>`<option value="${i}">Eje ${E.n}. ${PRE[i]}</option>`).join('');
const paraEn=()=>{clearInterval(enT);en0=0;$('bEn').textContent='Empezar ensayo';$('enR').textContent=''};
for(const [k,i] of[['orA',0],['orB',1],['orT',2]])$(k).addEventListener('change',e=>{const v=+e.target.value,o=S.or[i];if(i<2&&v===S.or[1-i])S.or[1-i]=o;S.or[i]=v;save();paraEn();verOral()});
const tickEn=()=>{const s=Math.floor((Date.now()-en0)/1000),m=s/60,G=guion(...S.or),k=G.findIndex(g=>m<g.h);$('enR').textContent=`${Math.floor(m)}:${String(s%60).padStart(2,'0')}`+(k<0?' · Tiempo cumplido':` · ${G[k].tit}`);document.querySelectorAll('.gb').forEach((d,i)=>d.classList.toggle('hoy',i===k))};
$('bEn').addEventListener('click',()=>{if(en0){paraEn();document.querySelectorAll('.gb').forEach(d=>d.classList.remove('hoy'))}else{en0=Date.now();$('bEn').textContent='Terminar ensayo';enT=setInterval(tickEn,1000);tickEn()}});

/* ---------- navegación ---------- */
/*RA*/
const ruta=()=>{const h=location.hash.slice(1);if(h.startsWith('model-viewer'))return;const m=h.match(/^eje-([1-5])$/),v=m?'eje':h==='laminas'?'lam':h==='relaciones'?'rel':h==='examen'?'ex':h==='ra'?'ra':'plan';
 for(const x of['plan','eje','lam','rel','ex','ra'])$('v-'+x).hidden=x!==v;
 document.querySelectorAll('nav a').forEach(a=>{const on=a.hash==='#'+(v==='plan'?'plan':h);if(on){a.setAttribute('aria-current','page');const n=a.parentNode;n.scrollLeft=a.offsetLeft-n.clientWidth/2+a.offsetWidth/2}else a.removeAttribute('aria-current')});
 $('v-eje').innerHTML='';$('raCaja').innerHTML='';$('galeria').innerHTML='';
 if(m)verEje(m[1]-1);else if(v==='lam')verLam();else if(v==='rel'){verRel();cadena(true)}else if(v==='ra')verRA();else if(v==='ex'){if(!S.sim)arma();else verSim();if(!bol)saca();verOral()}else verPlan();scrollTo(0,0);if(m&&salto!=null){$('tema-'+salto).scrollIntoView();salto=null}};
$('heroPic').innerHTML=`<svg viewBox="215 35 470 445" role="img" aria-label="Modelo de una célula animal">${real('animal')}</svg>`;
addEventListener('hashchange',ruta);ruta();
}
