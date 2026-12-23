# convierte ../laminas/*.webp en img.js
import base64,glob,os
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
open('img.js','w').write('const IMG={\n'+',\n'.join(f'{os.path.basename(p)[:-5]}:"data:image/webp;base64,{b(p)}"' for p in sorted(glob.glob('../laminas/*.webp')))+'};\n')
