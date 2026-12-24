"""Exporta las escenas como .glb livianos y ubica los rotulos en 3D.
Color y sombra van en una textura chica por material (u = sombra, v = mezcla de tonos): asi se ven igual en Android y en iPhone."""
import os; os.environ['LOW']='1'
import sys,json,time; sys.path.insert(0,'/home/claude/r3d')
from esc3 import *
from mathutils.bvhtree import BVHTree
import lib, numpy as np
LAB=json.load(open('/home/claude/r3d/lab.json')); OUT='/home/claude/modelos/'; os.makedirs(OUT,exist_ok=True)
ESC=.085; MAXV=42000
def exportar(n,key):
    S[n](); sc=bpy.context.scene; cam=sc.camera
    info={m.name:k for k,m in lib.MATS.items()}
    for o in sc.objects:
        if o.hide_render: o.hide_viewport=True
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    G={}
    for o in list(sc.objects):
        if o.type not in('MESH','CURVE') or o.hide_render: continue
        e=o.evaluated_get(dg); me=e.to_mesh(); 
        if not me or not len(me.polygons): continue
        me.calc_loop_triangles(); M=np.array(o.matrix_world); V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        T=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3); mi=np.empty(len(me.loop_triangles),int); me.loop_triangles.foreach_get('material_index',mi)
        if np.linalg.det(M[:3,:3])<0: T=T[:,::-1]
        for k in np.unique(mi):
            nm=me.materials[min(k,len(me.materials)-1)].name if len(me.materials) else 'x'; t=T[mi==k]; u,inv=np.unique(t,return_inverse=True); g=G.setdefault(nm,[[],[],0]); g[0].append(V[u]); g[1].append(inv.reshape(-1,3)+g[2]); g[2]+=len(u)
        e.to_mesh_clear()
    AV=np.concatenate([np.concatenate(g[0]) for g in G.values()]); off=0; AT=[]
    for g in G.values(): AT.append(np.concatenate(g[1])+off); off+=g[2]
    bvh=BVHTree.FromPolygons(AV.tolist(),np.concatenate(AT).tolist()); tot=len(AV)
    R=cam.matrix_world.to_3x3(); f=R@Vector((0,0,-1)); r=R@Vector((1,0,0)); u=R@Vector((0,1,0)); L=[]
    for nom,x,y,d in LAB[key]['L']:
        p=None
        for dx,dy in ((0,0),(4,0),(-4,0),(0,4),(0,-4),(9,0),(-9,0),(0,9),(0,-9),(14,10),(-14,-10),(16,0),(-16,0),(0,18),(0,-22),(0,-36),(0,-60)):
            q=bvh.ray_cast(cam.location+r*((x+dx-450)/100)+u*((260-y-dy)/100),f)
            if q[0]: p=q[0]; break
        if p is None: print('   sin punto',n,nom); continue
        L.append((nom,p,d))
    lo,hi=AV.min(0),AV.max(0); ct=(lo+hi)/2; base=np.array([ct[0],ct[1],lo[2]])
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    rng=np.random.default_rng(1); dirs=rng.normal(size=(18,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]; D=[Vector(d) for d in dirs]
    nv=0
    for nm,g in G.items():
        k=info.get(nm,('#ffb040',.4,0,0,9,0,1,0,0,None,4)); V=np.concatenate(g[0]); T=np.concatenate(g[1]); me=bpy.data.meshes.new(nm); me.from_pydata(V.tolist(),[],T.tolist()); o=bpy.data.objects.new(nm,me); sc.collection.objects.link(o)
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); bm.to_mesh(me); bm.free()
        if tot>MAXV:
            md=o.modifiers.new('d','DECIMATE'); md.ratio=max(.06,MAXV/tot); bpy.context.view_layer.update(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=m2; me=m2
        for e in me.edges: pass
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); 
        a=np.array(hexc(k[0])[:3]); b=np.array(hexc(k[9])[:3]) if k[9] else a*.86; mx=np.maximum(np.maximum(a,b),1e-4); C=np.empty((len(me.vertices),2))
        me.update()
        for i,v in enumerate(me.vertices):
            p=v.co; no=v.normal; t=max(0,min(1,(noise.noise(p*(k[10]*.8)+Vector((3.1,7.7,1.3)))+.22)/.44)); h=c=0
            for d in D:
                q=d if d.dot(no)>0 else -d; c+=1
                if bvh.ray_cast(p+no*.012,q,.7)[0]: h+=1
            ao=1-.62*(h/c)**1.15; C[i]=(.5+ao*31)/32,(.5+t*15)/16
        uv=me.uv_layers.new(name='UV'); li=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',li); uv.data.foreach_set('uv',C[li].astype('f').ravel())
        X=np.ones((16,32,4)); lin=(a+(b-a)*np.linspace(0,1,16)[:,None])[:,None,:]*np.linspace(0,1,32)[None,:,None]; X[:,:,:3]=np.where(lin<=.0031308,lin*12.92,1.055*np.clip(lin,1e-9,None)**(1/2.4)-.055)
        im=bpy.data.images.new('t'+nm,32,16); im.pixels.foreach_set(X.astype('f').ravel()); im.update(); im.pack()
        for v in me.vertices: v.co=Vector((np.array(v.co)-base)*ESC)
        al=k[6]*(1 if k[5]<.5 else .6 if k[5]<.7 else .24); m=bpy.data.materials.new('M'); m.use_nodes=True; N=m.node_tree; P=N.nodes['Principled BSDF'].inputs
        tx=N.nodes.new('ShaderNodeTexImage'); tx.image=im; tx.extension='EXTEND'; N.links.new(tx.outputs[0],P['Base Color'])
        P['Roughness'].default_value=max(.28,k[1]); P['Metallic'].default_value=k[7]*.8; P['Alpha'].default_value=al
        if al<1: m.surface_render_method='BLENDED'
        me.materials.clear(); me.materials.append(m); nv+=len(me.vertices)
    bpy.ops.export_scene.gltf(filepath=OUT+key+'.glb',export_format='GLB',export_yup=True,export_apply=True,export_vertex_color='NONE',export_texcoords=True,export_animations=False,export_cameras=False,export_lights=False)
    pos=[[a,*[round(float(z),4) for z in ((p[0]-base[0])*ESC,(p[2]-base[2])*ESC,-(p[1]-base[1])*ESC)],d] for a,p,d in L]
    return nv,pos,[round(float(z*ESC),3) for z in (hi-lo)]
if __name__=='__main__':
    J=json.load(open(OUT+'r.json')) if os.path.exists(OUT+'r.json') else {}
    for a in sys.argv[1:]:
        n,_,key=a.partition(':'); key=key or n; t=time.time(); nv,L,dim=exportar(n,key); J[key]={'t':LAB[key]['t'],'L':L,'dim':dim}; print('OK',key,nv,'verts',round(os.path.getsize(OUT+key+'.glb')/1e6,2),'MB',len(L),'rotulos',round(time.time()-t),'s',flush=True)
        json.dump(J,open(OUT+'r.json','w'),ensure_ascii=False)
