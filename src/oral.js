/* Oral: cinco bloques por eje [título, qué decir, qué dibujar] y las relaciones entre cada par */
const ORAL=[
[['Qué estudia la biología','Objeto de estudio, niveles de organización y propiedades emergentes. Causas próximas y evolutivas.','Escalera de niveles, de molécula a biosfera'],
['De la historia natural a la ciencia','Linneo, Cuvier, Lamarck, Lyell; teoría celular; Darwin; Mendel; ADN. No fue un camino lineal.','Línea de tiempo'],
['Cómo se investiga','Hipótesis, control de variables, refutación y teoría. Por qué no hay un método único.','Recorrido de una investigación'],
['Los instrumentos cambian las preguntas','Resolución y aumento. Óptico, MET y MEB: qué permitió ver cada uno.','Microscopio óptico'],
['Ciencia y sociedad','Aportes en salud, producción y ambiente. Houssay, Leloir, Milstein. Dilemas éticos.','Cuadro de aportes']],
[['El origen de la vida','Generación espontánea refutada; Oparin y Haldane; Miller y sus límites; mundo de ARN.','Aparato de Miller'],
['La célula','Teoría celular, procariotas y eucariotas, endosimbiosis con sus evidencias.','Endosimbiosis'],
['Mendel','Diseño experimental, segregación, distribución independiente, cruzamiento de prueba.','Cuadro de Punnett'],
['Genes, cromosomas y variabilidad','Gen, alelo, locus; excepciones a Mendel; mutación y recombinación.','Par de homólogos con dos alelos'],
['Ordenar la diversidad','Taxonomía y filogenia, escuelas, de cinco reinos a tres dominios. Virus, viroides y priones.','Árbol de los tres dominios']],
[['Antes de Darwin','Fijismo, catastrofismo, Lamarck, Lyell y el tiempo geológico.','Cuadro Lamarck y Darwin'],
['Darwin y Wallace','Variación heredable, más crías que recursos, reproducción diferencial. Evidencias.','Esquema de la selección en pasos'],
['La teoría sintética','Genética de poblaciones, Hardy-Weinberg, mutación, deriva, flujo y selección.','Ecuación y tres curvas de selección'],
['Cómo aparecen especies nuevas','Concepto biológico, aislamiento reproductivo, tipos de especiación.','Modelos de especiación'],
['Macroevolución y controversias','Gradualismo, saltacionismo, equilibrios intermitentes, neutralismo, síntesis ampliada.','Ritmos del cambio']],
[['Arquitectura de la célula','Membrana, núcleo, endomembranas y citoesqueleto. Recorrido de una proteína secretada.','Célula animal o vegetal'],
['Intercambio con el medio','Mosaico fluido, transporte pasivo y activo, ósmosis en tres medios.','Tipos de transporte'],
['Energía','ATP y enzimas; respiración y fotosíntesis comparadas; quimiósmosis en las dos.','Mitocondria y cloroplasto, uno al lado del otro'],
['Reproducción celular','Ciclo celular, mitosis y meiosis, control y cáncer.','Meiosis con 2n = 4'],
['Información','ADN, replicación semiconservativa, transcripción y traducción, código genético.','De ADN a proteína']],
[['Niveles y ambiente','Población, comunidad, ecosistema. Factor limitante, hábitat y nicho. Unitarios y modulares.','Curva de tolerancia'],
['Poblaciones','Crecimiento J y S, capacidad de carga, factores densodependientes, estrategias r y K.','Curvas de crecimiento'],
['Comunidades','Competencia, predación, simbiosis, exclusión competitiva, sucesión.','Tabla de signos + − 0'],
['Energía y materia','Niveles tróficos, regla del 10 %, ciclos del carbono y del nitrógeno.','Pirámide y ciclo del carbono'],
['Cambio global','Efecto invernadero reforzado, pérdida de hábitat, eutrofización, casos regionales.','Ciclo del carbono con la acción humana']]
];
const REL={
'0-1':['Los experimentos de Redi, Pasteur y Miller son ejemplos de hipótesis puestas a prueba con controles.','Mendel aplicó matemática a la herencia: la biología se une con la estadística.','El microscopio hizo posible la teoría celular y el descubrimiento de los microorganismos.'],
'0-2':['La evolución es la teoría que unifica las ramas de la biología.','Muestra cómo cambia la ciencia: del fijismo al transformismo y a la síntesis.','Enseña qué significa «teoría»: una explicación muy probada, no una suposición.'],
'0-3':['El microscopio electrónico reveló las organelas: el instrumento abrió el campo.','La doble hélice reunió química, física y biología.','La biotecnología, como la insulina recombinante, nace de conocer el ADN.'],
'0-4':['La ecología necesita matemática, geología, química y ciencias sociales.','Los viajes de Humboldt y Darwin iniciaron el estudio de la distribución de los organismos.','El cambio global obliga a discutir la relación entre ciencia, política y sociedad.'],
'1-2':['La mutación y la recombinación producen la variabilidad sobre la que actúa la selección.','La genética de Mendel dio a Darwin el mecanismo de herencia que le faltaba: de ahí sale la teoría sintética.','Los tres dominios y los árboles filogenéticos representan la historia evolutiva.'],
'1-3':['Mitocondrias y cloroplastos provienen de bacterias: la endosimbiosis explica la célula actual.','Las leyes de Mendel se entienden con la meiosis: la separación de homólogos es la segregación.','El código genético casi universal es evidencia de un ancestro común.'],
'1-4':['La fotosíntesis de las cianobacterias llenó de oxígeno la atmósfera y cambió la biosfera.','Los reinos cumplen papeles distintos en el ecosistema: productores, consumidores, descomponedores.','La diversidad genética de una población influye en su posibilidad de resistir cambios ambientales.'],
'2-3':['Los errores de la replicación del ADN son mutaciones: la materia prima de la evolución.','La meiosis recombina alelos y multiplica las variantes disponibles para la selección.','Las secuencias de ADN y proteínas, como el citocromo c, permiten medir parentescos.'],
'2-4':['El ambiente es el que selecciona: competencia, predación y clima son presiones selectivas.','La coevolución une interacciones ecológicas y cambio evolutivo.','El cambio global modifica la selección y acelera extinciones.'],
'3-4':['Fotosíntesis y respiración son, a escala celular, los motores del ciclo del carbono.','La pérdida de calor en el metabolismo de cada célula explica por qué solo una parte de la energía pasa de nivel.','La fijación de nitrógeno por bacterias permite fabricar proteínas y ácidos nucleicos en toda la cadena.']};
const PRE=[['Biología como ciencia'],['Origen y diversidad'],['Evolución'],['Célula'],['Ecología']].map(x=>x[0]);
const rel=(a,b)=>REL[a<b?a+'-'+b:b+'-'+a];
const TIEM={90:[5,30,8,30,12,5],120:[7,40,10,40,16,7]};
const guion=(a,b,T)=>{const t=TIEM[T],o=[0,1,2,3,4].filter(x=>x!==a&&x!==b);let m=0;const R=[];const p=(tit,min,txt,dib)=>{R.push({d:m,h:m+min,tit,txt,dib});m+=min};
 p('Apertura',t[0],`Presentá los ejes ${EJES[a].n} y ${EJES[b].n}, por qué los elegiste y la idea que los une: ${rel(a,b)[0]}`,'Índice de la exposición en el pizarrón');
 ORAL[a].forEach(x=>p(`${PRE[a]}: ${x[0].toLowerCase().replace('darwin','Darwin').replace('wallace','Wallace').replace('mendel','Mendel')}`,t[1]/5,x[1],x[2]));
 p(`Puente entre los ejes ${EJES[a].n} y ${EJES[b].n}`,t[2],rel(a,b).slice(1).join(' '),'Flecha entre los dos ejes, con estas relaciones');
 ORAL[b].forEach(x=>p(`${PRE[b]}: ${x[0].toLowerCase().replace('darwin','Darwin').replace('wallace','Wallace').replace('mendel','Mendel')}`,t[3]/5,x[1],x[2]));
 p('Relación con los otros tres ejes',t[4],o.map(x=>`<b>Eje ${EJES[x].n}, ${PRE[x].toLowerCase()}.</b> ${rel(a,x)[0]} ${rel(b,x)[1]}`).join('<br>'),'Los cinco ejes en círculo, unidos con flechas');
 p('Cierre',t[5],'Volvé a la idea que une los dos ejes, nombrá una pregunta todavía abierta y proponé cómo lo enseñarías en la secundaria.','Dejá a la vista el esquema de los cinco ejes');return R};
