/* Modelos 3D: girarlos, ponerlos en el lugar con realidad aumentada, verlos con la cámara o proyectarlos como holograma */
const SITIO='https://cesar385.github.io/biologia-general/',ENMARCO=(()=>{try{return self!==top}catch(e){return true}})(),
BASE=location.protocol.startsWith('http')?'modelos/':SITIO+'modelos/',
CEL=/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)||(navigator.maxTouchPoints>1&&/Mac/.test(navigator.userAgent)),
RA={id:null,eje:-1,sin:false,visto:new Set(),lib:null,cierra:null};
const MODS=(()=>{const o=[];EJES.forEach((e,i)=>e.temas.forEach((t,j)=>(t.f||[]).forEach(f=>{if(MOD[f]&&!o.some(m=>m.id===f))o.push({id:f,e:i,t:j,tt:t.t})})));return o})();
const conGL=()=>{try{const c=document.createElement('canvas');return !!(c.getContext('webgl2'))}catch(e){return false}};
const libRA=()=>RA.lib||(RA.lib=new Promise((si,no)=>{if(!conGL())return no('gl');if(customElements.get('model-viewer'))return si();
 const c=[BASE+'model-viewer.min.js','https://cdn.jsdelivr.net/npm/@google/model-viewer@4.1.0/dist/model-viewer.min.js'],p=k=>{if(k>=c.length){RA.lib=null;return no()}const s=document.createElement('script');s.type='module';s.src=c[k];s.onload=()=>customElements.whenDefined('model-viewer').then(si);s.onerror=()=>{s.remove();p(k+1)};document.head.append(s)};p(0)}));
const visor=(id,o={})=>{const v=document.createElement('model-viewer');v.setAttribute('src',BASE+id+'.glb');v.setAttribute('alt','Modelo 3D: '+MOD[id].t);v.setAttribute('interaction-prompt','none');v.setAttribute('camera-orbit',o.orbita||'20deg 75deg 105%');v.setAttribute('min-camera-orbit','auto auto 30%');v.setAttribute('exposure','1');v.setAttribute('loading','eager');
 if(!o.quieto){v.setAttribute('camera-controls','');v.setAttribute('touch-action',o.full?'none':'pan-y')}
 if(o.sombra)v.setAttribute('shadow-intensity','.7');
 if(o.ar){v.setAttribute('ar','');v.setAttribute('ar-modes','webxr scene-viewer quick-look');v.setAttribute('ar-scale','auto');v.innerHTML='<span slot="ar-button"></span>'}
 if(o.puntos)MOD[id].L.forEach((l,n)=>{const b=document.createElement('button');b.className='pt';b.slot='hotspot-'+n;b.dataset.position=`${l[1]}m ${l[2]}m ${l[3]}m`;b.dataset.n=n;b.textContent=n+1;b.setAttribute('aria-label','Punto '+(n+1)+(RA.sin?'':': '+l[0]));v.append(b)});
 return v};
const carga=(v,caja)=>{v.classList.add('esp');const p=document.createElement('p');p.className='cg';p.setAttribute('role','status');p.textContent='Cargando el modelo…';caja.append(p);
 v.addEventListener('progress',e=>{const t=e.detail.totalProgress;if(t<1)p.textContent='Cargando el modelo… '+Math.round(t*100)+' %'});v.addEventListener('load',()=>{p.remove();v.classList.remove('esp')});v.addEventListener('error',e=>{if(e.detail&&e.detail.type==='webglcontextlost')return;p.textContent='No se pudo cargar el modelo. Revisá la conexión y volvé a tocarlo.'})};
const avisoRA=h=>{$('raMsg').innerHTML=h;$('raMsg').hidden=!h};
const alSitio=q=>`${q} hay que abrir la página publicada: <a href="${SITIO}#ra" target="_blank" rel="noopener">cesar385.github.io/biologia-general</a>. Desde ahí el celular te pide permiso para la cámara.`;

/* En la cámara y en realidad aumentada el modelo va limpio: solo se marca la parte elegida, con su nombre */
const soloUna=(v,id,n)=>v.querySelectorAll('.pt').forEach(b=>{const on=+b.dataset.n===n;b.classList.toggle('on',on);b.textContent=on?MOD[id].L[n][0]:+b.dataset.n+1});
const tiraPartes=id=>`<div class="raS" role="group" aria-label="Partes del modelo">${MOD[id].L.map((l,i)=>`<button data-n="${i}" aria-pressed="false">${esc(l[0])}</button>`).join('')}</div>`;
const marcaTira=(d,n)=>d.querySelectorAll('.raS button').forEach(b=>{const on=+b.dataset.n===n;b.setAttribute('aria-pressed',on);if(on)b.parentNode.scrollLeft=b.offsetLeft-b.parentNode.clientWidth/2+b.offsetWidth/2});
function panelAR(v,id){const d=document.createElement('div');d.className='raAp';d.innerHTML=`<p role="status" hidden></p>${tiraPartes(id)}<button data-p aria-pressed="false">Ver las partes</button>`;let n=-1;const t=d.querySelector('.raS'),i=d.querySelector('p');t.hidden=true;
 const pone=k=>{n=k;soloUna(v,id,k);marcaTira(d,k);i.hidden=k<0;if(k>=0)i.innerHTML=`<b>${esc(MOD[id].L[k][0])}</b> ${esc(MOD[id].L[k][4])}`};
 d.addEventListener('beforexrselect',e=>e.preventDefault());
 d.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;e.stopPropagation();if('p' in b.dataset){t.hidden=!t.hidden;b.setAttribute('aria-pressed',!t.hidden);b.textContent=t.hidden?'Ver las partes':'Ocultar las partes';if(t.hidden)pone(-1)}else pone(+b.dataset.n===n?-1:+b.dataset.n)});
 return d}

function verRA(){if(!RA.id){RA.id='animal';
  $('raEjes').innerHTML=['Todos',...EJES.map(e=>'Eje '+e.n)].map((t,i)=>`<button data-e="${i-1}">${t}</button>`).join('');
  $('raEjes').addEventListener('click',e=>{const b=e.target.closest('button');if(b){RA.eje=+b.dataset.e;tiraRA()}});
  $('raTira').addEventListener('click',e=>{const b=e.target.closest('button');if(b)eligeRA(b.dataset.id)});
  $('raLista').addEventListener('click',e=>{const b=e.target.closest('button');if(b)marcaRA(+b.dataset.n)});
  $('raCaja').addEventListener('click',e=>{const b=e.target.closest('.pt');if(b)marcaRA(+b.dataset.n)});
  $('raSin').addEventListener('click',()=>{RA.sin=!RA.sin;RA.visto.clear();eligeRA(RA.id)});
  $('raGira').addEventListener('click',()=>{const v=$('raCaja').querySelector('model-viewer');if(v)$('raGira').setAttribute('aria-pressed',v.toggleAttribute('auto-rotate'))});
  $('raAR').addEventListener('click',ponerRA);$('raCam').addEventListener('click',()=>camaraRA(false));$('raHol').addEventListener('click',()=>camaraRA(true));$('raPir').addEventListener('click',piramideRA);
  $('raLeer').addEventListener('click',()=>{const m=MODS.find(m=>m.id===RA.id);salto=m.t;location.hash='#eje-'+(m.e+1)});
  $('raQR').innerHTML=QR;$('raQR').parentNode.hidden=CEL}
 tiraRA();eligeRA(RA.id)}
function tiraRA(){[...$('raEjes').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.e===RA.eje));
 $('raTira').innerHTML=MODS.filter(m=>RA.eje<0||m.e===RA.eje).map(m=>`<button data-id="${m.id}" aria-pressed="${m.id===RA.id}"><img src="${IMG[m.id]}" alt="" loading="lazy"><span>${esc(MOD[m.id].t.replace(' (modelo 3D)',''))}</span></button>`).join('')}
function eligeRA(id){if(id!==RA.id)RA.visto.clear();RA.id=id;avisoRA('');const m=MODS.find(m=>m.id===id);
 [...$('raTira').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.id===id));
 $('raT').textContent=MOD[id].t.replace(' (modelo 3D)','');$('raTema').textContent=`Eje ${EJES[m.e].n}: ${m.tt}`;$('raSin').setAttribute('aria-pressed',RA.sin);$('raGira').setAttribute('aria-pressed',false);
 listaRA();const c=$('raCaja');c.innerHTML='';
 const p=document.createElement('p');p.className='cg';p.textContent='Preparando el visor…';c.append(p);
 libRA().then(()=>{if(RA.id!==id||c.querySelector('model-viewer'))return;c.innerHTML='';const v=visor(id,{puntos:1,ar:1,sombra:1});let pan=null;v.addEventListener('ar-status',e=>{const st=e.detail.status;
  if(st==='session-started'&&!pan){v.classList.add('limpio');soloUna(v,id,-1);pan=panelAR(v,id);v.append(pan)}
  if((st==='not-presenting'||st==='failed')&&pan){pan.remove();pan=null;v.classList.remove('limpio');soloUna(v,id,-1);listaRA()}
  if(st==='failed')avisoRA('La realidad aumentada no pudo arrancar en este celular. Probá con <b>Verlo con la cámara</b>, que funciona en cualquiera.')});c.append(v);carga(v,c)}).catch(e=>{RA.lib=null;p.textContent=e==='gl'?'Este navegador no puede mostrar gráficos 3D. Actualizalo o activá la aceleración por hardware en su configuración, o abrí la página en el celular.':'No se pudo cargar el visor 3D. Hace falta conexión a internet: revisala y volvé a tocar el modelo.'})}
function listaRA(n=-1){$('raLista').innerHTML=MOD[RA.id].L.map((l,i)=>{const oc=RA.sin&&!RA.visto.has(i);return `<li><button data-n="${i}" aria-pressed="${i===n}"><i>${i+1}</i><span><b>${oc?'¿Qué es?':esc(l[0])}</b>${i===n&&!oc?`<small>${esc(l[4])}</small>`:''}</span></button></li>`}).join('')}
function marcaRA(n){RA.visto.add(n);const f=document.activeElement&&document.activeElement.closest('#raLista');listaRA(n);if(f)$('raLista').querySelector(`[data-n="${n}"]`).focus();$('raCaja').querySelectorAll('.pt').forEach(b=>b.classList.toggle('on',+b.dataset.n===n))}

function ponerRA(){const v=$('raCaja').querySelector('model-viewer');
 if(ENMARCO)return avisoRA(alSitio('Para ponerlo en tu mesa'));
 if(!CEL)return avisoRA('Esto se hace desde el celular. Escaneá el código QR de más abajo y tocá el mismo botón ahí.');
 if(!v||!v.loaded)return avisoRA('Esperá a que termine de cargar el modelo y volvé a tocar el botón.');
 if(!v.canActivateAR)return avisoRA('Este navegador no tiene realidad aumentada. En Android abrí la página con Chrome y en iPhone con Safari. Si tu celular es viejo, <b>Verlo con la cámara</b> funciona igual.');
 avisoRA('');v.activateAR()}

/* Pantalla completa: base común */
function abreRA(cls,html){const d=document.createElement('div'),antes=document.activeElement;d.className='raF '+cls;d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-label',cls==='pir'?'Holograma con pirámide':'Modelo sobre la cámara');d.innerHTML=html;document.body.append(d);document.documentElement.style.overflow='hidden';
 const fin=[];let vivo=true,lock=null;
 const cerrar=()=>{if(!vivo)return;vivo=false;fin.forEach(f=>f());if(lock)lock.release().catch(()=>{});removeEventListener('popstate',pop);document.removeEventListener('keydown',tec);d.remove();document.documentElement.style.overflow='';if(document.fullscreenElement)document.exitFullscreen().catch(()=>{});if(history.state&&history.state.ra)history.back();if(antes&&antes.focus)antes.focus({preventScroll:true})},
 pop=()=>cerrar(),tec=e=>{if(e.key==='Escape')cerrar();if(e.key==='Tab'){const f=[...d.querySelectorAll('button:not([hidden])')];if(e.shiftKey&&document.activeElement===f[0]){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&document.activeElement===f[f.length-1]){e.preventDefault();f[0].focus()}}};
 try{history.pushState({ra:1},'')}catch(e){}
 addEventListener('popstate',pop);document.addEventListener('keydown',tec);
 if(d.requestFullscreen&&CEL)d.requestFullscreen().catch(()=>{});
 if(navigator.wakeLock)navigator.wakeLock.request('screen').then(l=>{lock=l;if(!vivo)l.release()}).catch(()=>{});
 const x=d.querySelector('[data-x]');x.addEventListener('click',cerrar);x.focus();return {d,fin,vive:()=>vivo,cerrar}}

function camaraRA(holo){if(ENMARCO)return avisoRA(alSitio('Para usar la cámara'));avisoRA('');const id=RA.id,
 F=abreRA('cam',`<video playsinline muted autoplay></video><div class="cono" aria-hidden="true"></div><div class="mv"></div><p class="raI" role="status">Pidiendo permiso para la cámara…</p><div class="raB"><button data-x>Cerrar</button><button data-h aria-pressed="${holo}">Holograma</button><button data-g aria-pressed="false">Fijar en el lugar</button><button data-p aria-pressed="false">Partes</button></div>${tiraPartes(id)}`),
 d=F.d,q=s=>d.querySelector(s),I=q('.raI'),ayuda='Un dedo gira, dos dedos agrandan o mueven. Tocá una parte del modelo para saber qué es.';let hayCam=false,sel=false;
 const di=t=>{I.textContent=t};
 d.classList.toggle('holo',holo);
 q('[data-h]').addEventListener('click',e=>e.currentTarget.setAttribute('aria-pressed',d.classList.toggle('holo')));
 let V=null,nS=-1;const T=q('.raS');T.hidden=true;
 const pone=n=>{if(!V)return;nS=n;sel=n>=0;soloUna(V,id,n);marcaTira(d,n);if(n<0)return di(ayuda);const l=MOD[id].L[n];I.innerHTML=`<b>${esc(l[0])}</b> ${esc(l[4])}`};
 q('[data-p]').addEventListener('click',e=>{T.hidden=!T.hidden;e.currentTarget.setAttribute('aria-pressed',!T.hidden);d.classList.toggle('conS',!T.hidden)});
 T.addEventListener('click',e=>{const b=e.target.closest('button');if(b)pone(+b.dataset.n===nS?-1:+b.dataset.n)});
 /* Un toque corto sobre el modelo marca la parte más cercana; arrastrar solo gira */
 const toque=v=>{let a=null,dedos=0;v.addEventListener('pointerdown',e=>{dedos=e.isPrimary?1:2;a=e.isPrimary&&!e.target.closest('.pt')?[e.clientX,e.clientY,e.timeStamp]:null});
  v.addEventListener('pointerup',e=>{if(!a||dedos>1||Math.hypot(e.clientX-a[0],e.clientY-a[1])>9||e.timeStamp-a[2]>450)return;a=null;const h=v.positionAndNormalFromPoint(e.clientX,e.clientY);if(!h)return pone(-1);
   let m=-1,dm=.035;MOD[id].L.forEach((l,i)=>{const x=Math.hypot(l[1]-h.position.x,l[2]-h.position.y,l[3]-h.position.z);if(x<dm){dm=x;m=i}});if(m<0){pone(-1);di('Ahí no hay una parte marcada. Probá en otro lugar o elegila en «Partes».')}else pone(m)})};
 libRA().then(()=>{if(!F.vive())return;const v=visor(id,{puntos:1,full:1,orbita:'20deg 75deg 150%'});q('.mv').append(v);carga(v,d);
  V=v;v.classList.add('limpio');v.setAttribute('disable-tap','');toque(v)}).catch(()=>di('No se pudo cargar el visor 3D. Revisá la conexión.'));
 const pide=navigator.mediaDevices&&navigator.mediaDevices.getUserMedia?navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:{ideal:'environment'},width:{ideal:1280}}}):Promise.reject({name:'NoHay'});
 pide.then(s=>{if(!F.vive())return s.getTracks().forEach(t=>t.stop());F.fin.push(()=>s.getTracks().forEach(t=>t.stop()));const v=q('video');v.srcObject=s;v.play().catch(()=>{});hayCam=true;if(!sel)di(ayuda)})
 .catch(e=>{const n=e&&e.name;di(n==='NotAllowedError'||n==='SecurityError'?'La cámara está bloqueada. Tocá el candado o los ajustes junto a la dirección, permití la cámara y volvé a entrar. Mientras tanto lo ves sobre fondo oscuro.':n==='NotFoundError'?'No encontré una cámara en este equipo. Lo ves sobre fondo oscuro.':n==='NoHay'?'Este navegador no deja usar la cámara acá. Abrí cesar385.github.io/biologia-general en Chrome o Safari.':'No se pudo abrir la cámara. Cerrá otras aplicaciones que la estén usando y volvé a entrar.')});
 /* Fijar: el modelo queda en una dirección del espacio y se corre al mover el celular */
 let cero=null,oye=false,hubo=false;const G=q('[data-g]'),mv=q('.mv'),R=Math.PI/180;
 const mira=e=>{if(e.beta==null)return;hubo=true;const a=e.alpha*R,b=e.beta*R,g=e.gamma*R,x=-(Math.cos(a)*Math.sin(g)+Math.sin(a)*Math.sin(b)*Math.cos(g)),y=-(Math.sin(a)*Math.sin(g)-Math.cos(a)*Math.sin(b)*Math.cos(g)),z=-Math.cos(b)*Math.cos(g),yaw=Math.atan2(x,y)/R,pit=Math.asin(Math.max(-1,Math.min(1,z)))/R;
  if(!cero)cero=[yaw,pit];let dy=yaw-cero[0];dy=((dy+540)%360)-180;const k=Math.max(innerWidth,innerHeight)/62;mv.style.transform=`translate3d(${(-dy*k*Math.cos(pit*R)).toFixed(1)}px,${((pit-cero[1])*k).toFixed(1)}px,0)`};
 const suelta=()=>{removeEventListener('deviceorientation',mira);oye=false;cero=null;mv.style.transform='';G.setAttribute('aria-pressed',false)};F.fin.push(suelta);
 G.addEventListener('click',async()=>{if(oye){suelta();return di(ayuda)}
  try{if(window.DeviceOrientationEvent&&DeviceOrientationEvent.requestPermission&&await DeviceOrientationEvent.requestPermission()!=='granted')return di('Sin permiso para el sensor de movimiento no se puede fijar. Lo demás funciona igual.')}catch(e){return di('Este celular no deja usar el sensor de movimiento. Lo demás funciona igual.')}
  oye=true;hubo=false;G.setAttribute('aria-pressed',true);addEventListener('deviceorientation',mira);di('Quedó fijo ahí. Mové el celular y volvé a apuntar: sigue en su lugar.');
  setTimeout(()=>{if(oye&&!hubo){suelta();di('Este equipo no tiene sensor de movimiento, así que no se puede fijar. Lo demás funciona igual.')}},1500)})}

function piramideRA(){avisoRA('');const id=RA.id,F=abreRA('pir',`<div class="cr">${[0,90,180,270].map(a=>`<div style="--a:${a}deg"></div>`).join('')}<i aria-hidden="true"></i></div><div class="raB"><button data-x>Cerrar</button><button data-p aria-pressed="false">Pausar</button></div>`);
 let gira=true,t0=0,ang=0,r;F.d.querySelector('[data-p]').addEventListener('click',e=>{gira=!gira;e.currentTarget.setAttribute('aria-pressed',!gira);F.d.classList.toggle('ver',!gira)});
 libRA().then(()=>{if(!F.vive())return;const cs=[...F.d.querySelectorAll('.cr>div')],vs=cs.map((c,k)=>{const v=visor(id,{quieto:1,orbita:`${-k*90}deg 80deg 100%`});c.append(v);return v});carga(vs[0],F.d);
  const paso=t=>{if(gira&&t0)ang+=(t-t0)*.0005;t0=t;vs.forEach(v=>{if(v.loaded)v.resetTurntableRotation(ang)});r=requestAnimationFrame(paso)};r=requestAnimationFrame(paso);F.fin.push(()=>cancelAnimationFrame(r))}).catch(()=>{const p=document.createElement('p');p.className='cg';p.textContent='No se pudo cargar el visor 3D. Revisá la conexión.';F.d.append(p)})}
