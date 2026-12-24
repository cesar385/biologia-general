# convierte ../laminas/*.webp en img.js
import base64,glob,os
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
open('img.js','w').write('const IMG={\n'+',\n'.join(f'{os.path.basename(p)[:-5]}:"data:image/webp;base64,{b(p)}"' for p in sorted(glob.glob('../laminas/*.webp')))+'};\n')
# version sobre blanco y en jpg para el PDF
import subprocess
os.makedirs('../jpg',exist_ok=True)
R={}
for p in sorted(glob.glob(d_:='../laminas/*.webp')):
    n=os.path.basename(p)[:-5]; o=f'../jpg/{n}.jpg'
    if n=='animal': R[n]='data:image/webp;base64,'+b(p); continue
    subprocess.run(['convert',p,'-background','white','-flatten','-quality','86',o],check=True); R[n]='data:image/jpeg;base64,'+b(o)
import json; open('imgp.js','w').write('const IMG='+json.dumps(R)+';\n')
