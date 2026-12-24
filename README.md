# Biología general, examen libre

**Abrir la página:** https://cesar385.github.io/biologia-general/ (desde el celular, los modelos 3D están en https://cesar385.github.io/biologia-general/#ra)

Plan de estudio interactivo para rendir Biología general como estudiante libre: cinco ejes del programa, 44 temas desarrollados, mapas mentales, un mapa que relaciona los 44 temas entre sí, 82 láminas (56 con vista realista en 3D) con gráfico mudo, cuestionarios, simulacro escrito y guion para la exposición oral.

- `index.html`: la página completa. Se abre con doble clic, sin instalar nada.
- `biologia-general-contenidos.pdf`: el mismo contenido para leer o imprimir.
- `pdf/`: un PDF por cada uno de los 44 temas y uno por cada eje completo.
- `laminas/`: las 56 imágenes realistas, modeladas en 3D para este proyecto.
- `modelos/`: 24 modelos para girar, ver en realidad aumentada o como holograma (sección «En 3D»), y el visor [`<model-viewer>`](https://modelviewer.dev) de Google (Apache 2.0).
- `modelos3d/`: los modelos de Blender en Python (paquete `bpy`).
- `src/`: los archivos de origen.

Las páginas citadas corresponden al PDF del Curtis usado para estudiar, que no está incluido en este repositorio.

## Modificar el contenido

Los textos están en `src/desarrollo.js`; los resúmenes, cuestionarios y sesiones, en `src/data.js`; las láminas, en `src/figs.js`, `src/figs2.js` y `src/figs3.js`; las relaciones entre temas, en `src/relaciones.js`; la exposición oral, en `src/oral.js`.

```
cd src
python3 mkimg.py    # prepara las imágenes 3D
python3 build.py    # genera index.html
python3 mkpdf_temas.py  # genera un PDF por tema y por eje
python3 mkpdf.py    # genera el PDF (necesita Playwright con Chromium y pdftotext)
```
