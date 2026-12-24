import bpy,bmesh,math,random,os
from mathutils import Vector,Matrix,Euler,noise
LOW=bool(os.environ.get('LOW'))
W=lambda x,y,d=0:Vector(((x-450)/100,d,(260-y)/100))
def reset(tilt=0,seed=1):
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(seed); MATS.clear()
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=int(os.environ.get('SPP','48')); c.use_denoising=True; c.max_bounces=8; c.transparent_max_bounces=12
    n=int(os.environ.get('RES','1000')); s.render.resolution_x=s.render.resolution_y=n; s.render.film_transparent=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.55
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=5; o=bpy.data.objects.new('c',cam); s.collection.objects.link(o); s.camera=o
    t=math.radians(tilt); o.location=(0,-20*math.cos(t),20*math.sin(t)); o.rotation_euler=(math.pi/2-t,0,0)
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.95,.93,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    for p,e,sz,col in [((-4,-7,6),700,3,(1,.96,.9)),((6,-6,1),180,5,(.85,.9,1)),((0,-3,-6),90,5,(1,.85,.9))]:
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; l.color=col; q=bpy.data.objects.new('l',l); s.collection.objects.link(q); q.location=p; q.rotation_euler=(Vector((0,0,0))-Vector(p)).to_track_quat('-Z','Y').to_euler()
MATS={}
def hexc(h):
    h=h.lstrip('#'); f=lambda v:((v/255+.055)/1.055)**2.4 if v>10 else v/255/12.92
    return tuple(f(int(h[i:i+2],16)) for i in (0,2,4))+(1,)
def mat(col,rough=.38,sss=.25,bump=.25,bs=9,trans=0,alpha=1,metal=0,coat=.3,col2=None,cs=4,ior=1.45):
    k=(col,rough,sss,bump,bs,trans,alpha,metal,coat,col2,cs)
    if k in MATS: return MATS[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=hexc(col); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Transmission Weight'].default_value=trans; I['Alpha'].default_value=alpha; I['IOR'].default_value=ior
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.3,.15,.1); I['Subsurface Scale'].default_value=.3; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.25
    if bump or col2:
        tc=nt.nodes.new('ShaderNodeTexCoord'); ns=nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=bs; ns.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],ns.inputs['Vector'])
        if bump:
            bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.06; nt.links.new(ns.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
        if col2:
            n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=cs; nt.links.new(tc.outputs['Object'],n2.inputs['Vector']); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.38; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=hexc(col); r.color_ramp.elements[1].color=hexc(col2); nt.links.new(n2.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],I['Base Color'])
    MATS[k]=m; return m
def link(me,m,smooth=True):
    o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth and hasattr(me,'polygons'): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def solid(o,t,off=0):
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=t; s.offset=off; s.use_even_offset=False; return o
def bev(o,w,n=3):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=n; b.limit_method='ANGLE'; return o
def blob(c,r,m,seg=32,wob=0,ws=1.5,rot=0,cut=None,keep=None,sup=2):
    """elipsoide; cut: descarta lo que quede delante de esa profundidad local (media cascara)"""
    if not hasattr(r,'__len__'): r=(r,r,r)
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg*2,v_segments=seg,radius=1)
    # polos segun Y para que el corte frontal quede limpio
    bmesh.ops.rotate(bm,verts=bm.verts,cent=(0,0,0),matrix=Matrix.Rotation(math.pi/2,3,'X'))
    if cut is not None:
        g=[f for f in bm.faces if f.calc_center_median().y<cut]; bmesh.ops.delete(bm,geom=g,context='FACES')
    sd=random.random()*50
    for v in bm.verts:
        p=v.co.copy()
        if sup!=2:
            n=(abs(p.x)**sup+abs(p.z)**sup)**(1/sup); q=math.hypot(p.x,p.z)
            if n>1e-6: p.x*=q/n; p.z*=q/n
        f=1+wob*noise.noise(p*ws+Vector((sd,0,0)))
        v.co=Vector((p.x*r[0]*f,p.y*r[1]*f,p.z*r[2]*f))
    me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); o=link(me,m); o.location=c; o.rotation_euler=(0,rot,0); return o
def tube(pts,r,m,cyc=False,res=6,radii=None,smooth=True):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=min(res,1) if LOW else res; cu.use_fill_caps=True; cu.resolution_u=4 if LOW else 8
    if smooth and len(pts)>2:
        s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
        for i,p in enumerate(pts):
            b=s.bezier_points[i]; b.co=p; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=radii[i] if radii else 1
    else:
        s=cu.splines.new('POLY'); s.points.add(len(pts)-1)
        for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=radii[i] if radii else 1
    s.use_cyclic_u=cyc; o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); return o
def cyl(a,b,r,m,r2=None,seg=40,bv=0):
    a=Vector(a);b=Vector(b);bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=(b-a).length)
    me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); o=link(me,m); o.location=(a+b)/2; o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); bev(o,bv or min(r,.05)*.3); 
    return o
def box(c,s,m,bv=.05,rot=0):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,verts=bm.verts,vec=s); me=bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free(); o=link(me,m); o.location=c; o.rotation_euler=(0,rot,0); bev(o,bv,5); return o
def dots(ps,r,m):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=LOW and 1 or 2,radius=1); me=bpy.data.meshes.new('d'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    for i,p in enumerate(ps):
        o=bpy.data.objects.new('d',me); bpy.context.scene.collection.objects.link(o); q=r[i] if hasattr(r,'__len__') else r; o.location=p; o.scale=(q,q,q)
def ribbon(pts,d0,d1,t,m):
    """lamina: polilinea en el plano x-z extruida en profundidad"""
    bm=bmesh.new(); n=6; R=[[bm.verts.new((p[0],d0+(d1-d0)*j/n,p[2])) for j in range(n+1)] for p in pts]
    for i in range(len(R)-1):
        for j in range(n): bm.faces.new((R[i][j],R[i+1][j],R[i+1][j+1],R[i][j+1]))
    me=bpy.data.meshes.new('r'); bm.to_mesh(me); bm.free(); o=link(me,m); solid(o,t); bev(o,t*.45,4); return o
rot2=lambda x,z,a:(x*math.cos(a)-z*math.sin(a),x*math.sin(a)+z*math.cos(a))
def T(c,a,s):  # transforma puntos locales (x,y svg) a mundo
    ca,sa=math.cos(a),math.sin(a)
    return lambda x,y,d=0:Vector((c.x+(x*ca-y*sa)*s/100,c.y+d*s,c.z-(x*sa+y*ca)*s/100))
# --- organelas
def nucleo(x,y,r,d=0):
    c=W(x,y,d); R=r/100; blob(c,R,mat('#b79be8',bump=.5,bs=14,col2='#8a62c4',cs=9),cut=0,seg=40); solid(bpy.context.scene.collection.objects[-1],R*.09,-1)
    blob(c+Vector((0,R*.3,0)),R*.86,mat('#d9c8f0',sss=.4),seg=32,cut=0)
    m=mat('#4b2a91',bump=.4,bs=20)
    for i in range(7):
        a=random.random()*6.28; q=R*(.25+.35*random.random()); p=[]
        for k in range(7):
            a+=random.uniform(-.7,.9); q=max(R*.1,min(R*.7,q+random.uniform(-.25,.25)*R)); p.append(c+Vector((q*math.cos(a),R*random.uniform(-.05,.35),q*math.sin(a))))
        tube(p,R*.045,m,res=4)
    blob(c+Vector((R*.32,-R*.02,R*.12)),R*.26,mat('#2f1766',bump=.8,bs=30),wob=.12,ws=3)
def mito(x,y,s,deg,d=0):
    c=W(x,y,d);a=math.radians(deg);t=T(c,a,s); o=blob(c,(.42*s,.24*s,.23*s),mat('#e8783a',bump=.35,bs=16,col2='#d2602a'),rot=a,cut=-.25,seg=24); solid(o,.035*s,-1)
    blob(c+Vector((0,.04*s,0)),(.375*s,.2*s,.185*s),mat('#fbd9b8'),rot=a,cut=0,seg=20)
    m=mat('#e8783a',bump=.2)
    P=[]
    for i,xx in enumerate(range(-30,31,8)):
        h=17*math.sqrt(max(.05,1-(xx/38)**2)); P+= [t(xx-2,h*(-.9 if i%2 else .9),-.03),t(xx+2,h*(.55 if i%2 else -.55),-.03)]
    ribbon(P,c.y-.05*s,c.y+.12*s,.026*s,m)
def golgi(x,y,s,deg,d=0):
    c=W(x,y,d);t=T(c,math.radians(deg),s)
    for i in range(5):
        w=44-i*4; pts=[t(w*u,i*11+13*(1-u*u),0) for u in [k/8-1 for k in range(17)]]
        ribbon(pts,c.y-.2*s,c.y+.2*s,.055*s,mat('#f3bd3c' if i%2 else '#e39a1e',bump=.2))
        for u in (-1,1): dots([t(w*u,i*11,q) for q in (-.12,.02,.14)],.05*s,mat('#f3bd3c',bump=.2))
    dots([t(-56,-8,-.1),t(58,-2,-.05),t(20,72,-.1),t(-14,76,0),t(48,50,-.12)],[.075*s,.09*s,.08*s,.06*s,.07*s],mat('#f6cf5e',bump=.2))
def cloroP(x,y,s,deg,d=0):
    c=W(x,y,d);a=math.radians(deg);t=T(c,a,s); o=blob(c,(.45*s,.26*s,.25*s),mat('#5fae4f',bump=.3,bs=16,col2='#3f8f3f'),rot=a,cut=-.2,seg=24); solid(o,.03*s,-1)
    blob(c+Vector((0,.05*s,0)),(.4*s,.2*s,.21*s),mat('#c9e8b4'),rot=a,cut=0,seg=20)
    for i in range(4):
        for j in range(4):
            xx=-28+i*18; yy=-9+j*6; cyl(t(xx-6.5,yy,-.02),t(xx+6.5,yy,-.02),.024*s,mat('#2c7a35',bump=.1),seg=12); 
def rer(x,y,rs,a0,a1,d=0,rib=True):
    for k,r in enumerate(rs):
        pts=[]
        for i in range(33):
            a=math.radians(a0+(a1-a0)*i/32); q=r+2.2*math.sin(i*1.1+k); pts.append(W(x+q*math.cos(a),y+q*math.sin(a),0))
        ribbon(pts,d-.22+.03*k,d+.45,.055,mat('#5b9bd8' if k%2 else '#3f7fc4',bump=.15))
        if rib:
            P=[]
            for i in range(26):
                a=math.radians(a0+(a1-a0)*(i+.5*(k%2))/26)
                for dd in (-.16,.02): P.append(W(x+(r+4.5)*math.cos(a),y+(r+4.5)*math.sin(a),d+dd+random.uniform(-.04,.04)))
            dots(P,.021,mat('#3b1d73',bump=0))
def cro(x,y,col,s=1,deg=0,d=0,one=False,cols=None):
    c=W(x,y,d);t=T(c,math.radians(deg),s)
    def arm(p,cc):
        P=[]; N=46
        for i in range(N+1):
            u=i/N*(len(p)-1); k=min(int(u),len(p)-2); f=u-k; X=p[k][0]+(p[k+1][0]-p[k][0])*f; Y=p[k][1]+(p[k+1][1]-p[k][1])*f; h=i*1.9
            P.append(t(X+2.1*math.cos(h),Y,.021*math.sin(h)))
        tube(P,.03*s,mat(cc,bump=.3,bs=25),res=4)
    if one: arm([(-12,14),(-8,3),(0,-3),(8,3),(12,14)],col)
    else:
        for i,sg in enumerate((-1,1)): 
            if cols and i: arm([(9,-20),(6,-8),(2.5,0),(5,8)],cols[0]); arm([(5,8),(9,20)],cols[1])
            else: arm([(sg*9,-20),(sg*6,-8),(sg*2.5,0),(sg*6,8),(sg*9,20)],col)
    dots([t(0,-2 if one else 0,-.03)],.045*s,mat('#2a1650'))
def celula(x,y,a,b,col='#f6a9c0',col2=None,th=.05,dep=.5,inner='#fde3ea'):
    o=blob(W(x,y),(a/100,dep,b/100),mat(col,bump=.35,bs=10,col2=col2),cut=0,seg=40,wob=.02); solid(o,th,-1)
    blob(W(x,y,.05),(a/100-.03,dep*.85,b/100-.03),mat(inner,sss=.5,bump=.15,bs=5),cut=0,seg=36)
def render(n):
    s=bpy.context.scene; s.render.filepath=f'/home/claude/r3d/out/{n}.png'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True)
