import sys,time; sys.path.insert(0,'.')
from scenes import *
R=random.uniform
def bolas(at,bo,s=1,r=.13):
    C={'O':('#d8404e',1.15),'H':('#f3f0f7',.72),'C':('#4a4560',1),'N':('#3f7fc4',1.05),'P':('#ec8a3e',1.25)}
    for a,b in bo: cyl(W(*at[a][1:]),W(*at[b][1:]),.045*s,mat('#b9b6c6',bump=0,sss=0),seg=14)
    for e,x,y,d in at: dots([W(x,y,d)],r*s*C[e][1],mat(C[e][0],bump=0,sss=.1,coat=1))
def hoja(p,dr,L,w,m,up=(0,-1,0)):
    dr=Vector(dr).normalized(); sd=dr.cross(Vector(up)).normalized(); n=sd.cross(dr); bm=bmesh.new(); RR=[]
    for i in range(11):
        t=i/10; q=w*math.sin(math.pi*min(1,t*.93+.05))**.8*(1-.25*t); c=Vector(p)+dr*L*t-n*(.18*L*t*t); RR.append([bm.verts.new(c+sd*q*k+n*abs(k)*q*.3) for k in (-1,-.5,0,.5,1)])
    for a,b in zip(RR,RR[1:]):
        for k in range(4): bm.faces.new((a[k],b[k],b[k+1],a[k+1]))
    me=bpy.data.meshes.new('h'); bm.to_mesh(me); o=link(me,m); solid(o,.012); return o
VE=lambda:mat('#5fae4f',bump=.3,bs=12,col2='#4a9a42'); VO=lambda:mat('#3c8a3e',bump=.4,bs=10,col2='#2f7434'); TI=lambda:mat('#8a5a3c',bump=.8,bs=14,sss=0,coat=0,col2='#74482e')
def planta(x,y,h,n=6,d=0,s=1,col=None,lean=0):
    m=col or VE(); P=[W(x+lean*t*t*20+2*math.sin(t*5),y-h*t,d) for t in [k/6 for k in range(7)]]; tube(P,.035*s,m,radii=[1.2,1.1,1,.9,.8,.7,.5])
    for i in range(n):
        t=.25+.72*i/max(1,n-1); k=min(5,int(t*6)); c=P[k].lerp(P[k+1],t*6-k); a=i*2.4; hoja(c,(math.cos(a),math.sin(a)*.5,.45),(.34+.1*(1-t))*s,.13*s,m)
def tierra(x0,x1,y,h,d0=-.5,d1=.8,c='#7a5238',c2='#5f3e29',hb=None):
    bm=bmesh.new(); N=40; top=[[bm.verts.new(W(x0+(x1-x0)*i/N,y-(hb(i/N) if hb else 0)*1.0,d0+(d1-d0)*j/10)+Vector((0,0,.03*noise.noise(Vector((i*.4,j*.5,1)))))) for j in range(11)] for i in range(N+1)]
    for i in range(N):
        for j in range(10): bm.faces.new((top[i][j],top[i+1][j],top[i+1][j+1],top[i][j+1]))
    f=[bm.verts.new(W(x0+(x1-x0)*i/N,y+h,d0)) for i in range(N+1)]
    for i in range(N): bm.faces.new((f[i],f[i+1],top[i+1][0],top[i][0]))
    me=bpy.data.meshes.new('t'); bm.to_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return link(me,mat(c,bump=1,bs=16,sss=0,coat=0,col2=c2,cs=5,rough=.9),False)
def arbol(x,y,s=1,t='r',d=0):
    if t=='p':
        cyl(W(x,y,d),W(x,y-22*s,d),.05*s,TI())
        for k in range(5): cyl(W(x,y-(12+k*15)*s,d),W(x,y-(38+k*15)*s,d),(.3-.05*k)*s,VO(),.02*s,seg=18)
    elif t=='s':
        tube([W(x,y,d),W(x+3*s,y-26*s,d),W(x,y-44*s,d)],.045*s,TI()); 
        for q in (-22,0,22): blob(W(x+q*s,y-(48+(4 if q==0 else 0))*s,d+R(-.1,.1)),(.3*s,.28*s,.09*s),VE(),wob=.4,ws=3,seg=16)
    else:
        cyl(W(x,y,d),W(x,y-40*s,d),.07*s,TI(),.05*s)
        for q in range(8): a=q*2.4; r=.2*s*(q%4)/2.2; blob(W(x,y-(56+q*2.5)*s,d)+Vector((r*math.cos(a),r*math.sin(a),0)),R(.2,.27)*s,VO() if q%2 else VE(),wob=.5,ws=4,seg=16)
def pasto(x0,x1,y,n,h=.2,d=(-.4,.6),m=None):
    m=m or VE()
    for _ in range(n): p=W(R(x0,x1),y,R(*d)); tube([p,p+Vector((R(-.04,.04),0,h*.6)),p+Vector((R(-.12,.12),0,h*R(.8,1.2)))],.014,m,radii=[1,.8,.2],res=2)
# ---- EJE I
@sc
def experimento():
    reset(10)
    for x,h,n in ((350,95,5),(550,190,9)):
        cyl(W(x,420),W(x,335),.42,mat('#c9693f',bump=.3,bs=10,sss=0,coat=.1,rough=.7),.56,bv=.03); cyl(W(x,345),W(x,330),.6,mat('#c9693f',bump=.3,bs=10,sss=0,coat=.1,rough=.7),bv=.04); blob(W(x,331),(.53,.53,.07),mat('#4f3423',bump=1,bs=18,sss=0,coat=0),wob=.2,ws=6)
        planta(x,330,h,n,-.05,1.35 if h>100 else 1)
    dots([W(550+R(-45,45),324,R(-.5,-.2)) for _ in range(26)],.03,mat('#f4f1ea',bump=0)); box(W(450,428,.2),(4.1,1.8,.1),mat('#d9b98c',bump=.3,bs=6,sss=0,col2='#c9a676'),.04)
    for x in (462,): 
        for k in range(11): cyl(W(x,330-k*20,-.1),W(x+(12 if k%5 else 20),330-k*20,-.1),.012,mat('#3a3550',bump=0),seg=6)
        cyl(W(x,332,-.1),W(x,126,-.1),.018,mat('#3a3550',bump=0))
@sc
def corcho():
    reset(); w=mat('#b9824e',bump=.8,bs=12,sss=.1,coat=0,rough=.8,col2='#9c683a')
    def celda(cx,cy,r,m,dep,o=0):
        P=[W(cx+r*math.cos(k*math.pi/3+math.pi/6)+R(-2,2),cy+r*math.sin(k*math.pi/3+math.pi/6)+R(-2,2)) for k in range(6)]; P.append(P[0]); ribbon([P[0].lerp(P[1],.5)]+P[1:6]+[P[0],P[0].lerp(P[1],.5)],0,dep,.055,m)
    for i in range(5):
        for j in range(8):
            x=252+i*38+(j%2)*19; y=72+j*33
            if x<436: celda(x,y,21,w,.5)
    box(W(338,190,.55),(2.0,.05,2.9),mat('#6e4526',bump=.5,sss=0),.01)
    v=mat('#a9cf8a',bump=.4,bs=12,col2='#8fbf6e')
    for i in range(3):
        for j in range(4):
            x=484+j%2*20+i*62; y=84+j*70
            if x>655: continue
            for c,s in ((W(x,y-33,.25),(.62,.6,.05)),(W(x,y+33,.25),(.62,.6,.05)),(W(x-31,y,.25),(.05,.6,.7)),(W(x+31,y,.25),(.05,.6,.7))): box(c,s,v,.015)
            box(W(x,y,.5),(.6,.05,.65),mat('#eef8dc',bump=.2),.01); nucleo(x+R(-12,12),y+R(-14,14),10,.1); blob(W(x+3,y+3,.35),(.24,.1,.27),mat('#c5e6f7',rough=.1,bump=0,trans=.4),sup=3)
@sc
def labo():
    reset(12); st=mat('#c98f5a',bump=.4,bs=6,sss=0,col2='#b57b47')
    box(W(450,452,.3),(4.2,2,.12),mat('#e8e4ee',bump=0,sss=0,rough=.2),.04)
    for y in (180,238): box(W(320,y,.1),(1.5,.5,.1),st,.03)
    for x in (249,391): box(W(x,210,.1),(.1,.5,.9),st,.03)
    for x,c,l in ((275,'#5da9dc',190),(305,'#e9bd4a',170),(335,'#d8404e',205),(365,'#6cbf5c',185)):
        cyl(W(x,110,.1),W(x,250,.1),.105,GL(),bv=.09); cyl(W(x,l,.1),W(x,248,.1),.088,mat(c,rough=.1,bump=0,coat=1),bv=.07)
    P=[(9,96),(9,140),(46,232),(44,244),(0,246)]
    def rev(cx,prof,m,d=0,yo=0):
        bm=bmesh.new(); N=48; V=[[bm.verts.new(W(cx+r*math.cos(a*6.2832/N),y+yo,d+r/100*math.sin(a*6.2832/N))) for a in range(N)] for r,y in prof]
        for a,b in zip(V,V[1:]):
            for k in range(N): bm.faces.new((a[k],a[(k+1)%N],b[(k+1)%N],b[k]))
        me=bpy.data.meshes.new('v'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); return link(me,m)
    rev(470,[(14,86),(12,90),(12,130),(50,228),(48,240),(0,242)],GL()); rev(470,[(0,196),(35,196),(47,229),(45,238),(0,240)],mat('#b77fd6',rough=.1,bump=0,coat=1))
    rev(590,[(24,70),(21,76),(21,236),(32,240),(0,242)],GL()); rev(590,[(0,150),(18,150),(18,234),(0,235)],mat('#5da9dc',rough=.1,bump=0,coat=1))
    for k in range(9): box(W(586,100+k*15,-.22),(.1 if k%2 else .17,.01,.012),mat('#3a3550',bump=0),.002)
    rev(320,[(0,404),(66,404),(68,400),(68,378),(64,378),(64,396),(0,396)],GL(),-.1,38); rev(320,[(0,390),(63,390),(63,396),(0,397)],mat('#f0c4a0',rough=.3,bump=0),-.1,38); 
    for _ in range(16): a=R(0,6.28); q=R(.05,.5); dots([W(320,427,-.1)+Vector((q*math.cos(a),q*math.sin(a),0))],R(.03,.06),mat('#f7f0d2',bump=.2))
    c=mat('#5b3aa0',bump=0,sss=0,coat=1); a,b=W(470,420,-.4),W(600,318,-.4); u=(a-b).normalized()
    cyl(b,b.lerp(a,.5),.1,c,.085); cyl(b.lerp(a,.5),b.lerp(a,.72),.06,mat('#efedf4',bump=0,sss=0),.045); cyl(b.lerp(a,.72),a,.045,mat('#f0c85a',bump=0,trans=.4),.012); cyl(b-u*.02,b-u*.16,.05,mat('#3a3550',bump=0)); cyl(b-u*.16,b-u*.2,.085,mat('#d8404e',bump=0))
@sc
def insulina():
    reset(); az=mat('#3f7fc4',bump=.2); ro=mat('#d8404e',bump=.2)
    an=lambda cx,cy,r,a0,a1,m,w=.05: tube([W(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)),0) for a in range(a0,a1+1,10)],w,m)
    an(318,98,42,-60,240,az); 
    for i in range(12): cyl(W(420+i*9,72+8*math.sin(i*.9),.0),W(420+i*9,92-8*math.sin(i*.9),0),.018,mat('#c9c3d6',bump=0),seg=8)
    tube([W(414+i*5,72+8*math.sin(i*.5)) for i in range(23)],.045,ro); tube([W(414+i*5,92-8*math.sin(i*.5)) for i in range(23)],.045,ro)
    an(450,205,40,-50,230,az); an(450,205,40,-130,-50,ro,.06)
    o=blob(W(450,345),(1.25,.6,.62),mat('#f0cd84',bump=.5,bs=12,col2='#e2b75e'),cut=0,seg=48,sup=3); solid(o,.07,-1); blob(W(450,345,.05),(1.18,.5,.55),mat('#fdf1da',sss=.5,bump=.2),cut=0,seg=40,sup=3)
    P=[W(405+22*math.cos(i*.6)+R(-9,9),345+20*math.sin(i*.6)+R(-7,7),.1) for i in range(32)]; tube(P,.022,mat('#5b3aa0',bump=.1),cyc=True)
    an(498,345,20,-50,230,az,.032); an(498,345,20,-130,-50,ro,.04)
    for x,y in ((560,432),(596,446),(632,430),(612,470),(576,474)): blob(W(x,y),.15,mat('#f2a63f',bump=.6,bs=8,col2='#e58f2a'),wob=.6,ws=2.5)
    g=mat('#8f88a3',bump=0,sss=0)
    for a,b in (((352,140),(408,176)),((478,112),(468,152)),((450,254),(450,278)),((540,396),(570,414))): cyl(W(*a),W(*b),.025,g); A,B=W(*a),W(*b); cyl(B,B+(B-A).normalized()*.13,.07,g,.002)
@sc
def anticuerpo():
    reset(); A=mat('#8a62c4',bump=.7,bs=7,col2='#7650b4'); B=mat('#3aa39d',bump=.7,bs=7,col2='#2c8a86'); V=mat('#f2bf3f',bump=.7,bs=7,col2='#e5a92c')
    for s in (-1,1):
        blob(W(450+s*26,360),(.27,.3,.42),A,wob=.4,ws=2); blob(W(450+s*24,290),(.25,.3,.36),A,wob=.4,ws=2); tube([W(450+s*20,262),W(450+s*26,244),W(450+s*38,232)],.055,A)
        blob(W(450+s*62,208),(.24,.3,.34),A,wob=.4,ws=2,rot=s*.7); blob(W(450+s*104,164),(.24,.3,.34),V,wob=.4,ws=2,rot=s*.7)
        blob(W(450+s*92,238),(.22,.28,.33),B,wob=.4,ws=2,rot=s*.7); blob(W(450+s*136,194),(.22,.28,.33),B,wob=.4,ws=2,rot=s*.7)
        blob(W(450+s*148,128,.0),.3,mat('#d8404e',bump=.6,bs=9,col2='#c23440'),wob=.5,ws=2.5)
    tube([W(428,268,-.3),W(472,268,-.3)],.03,mat('#f4e27a',bump=0)); tube([W(428,278,-.3),W(472,278,-.3)],.03,mat('#f4e27a',bump=0))
# ---- EJE II
@sc
def redi():
    reset(10); cr=mat('#c4555a',bump=.7,bs=9,col2='#e9b8ae',cs=3); mo=mat('#2c2840',bump=.2,coat=.8); la=mat('#f7efd9',bump=.1)
    def mosca(x,y,d=-.3,s=1): 
        blob(W(x,y,d),(.085*s,.05*s,.05*s),mo,seg=12); dots([W(x+9*s,y-1,d)],.045*s,mat('#a83240',bump=0))
        for q in (-1,1): hoja(W(x,y-3,d),(-.6,q*.5,.6),.17*s,.045*s,mat('#dfe8f2',rough=.1,bump=0,alpha=.6))
    for x,k in ((310,0),(450,1),(590,2)):
        cyl(W(x,190),W(x,360),.55,GL(),bv=.1); cyl(W(x,184),W(x,194),.5,GL()); blob(W(x,336),(.42,.35,.16),cr,wob=.4,ws=2)
        if k==1:
            blob(W(x,186),(.56,.56,.1),mat('#f4f0e6',bump=1,bs=40,sss=.2,coat=0),wob=.15,ws=5); tube([W(x+53*math.cos(a*.4),196,.53*math.sin(a*.4)) for a in range(16)],.025,mat('#b57b47',bump=0),cyc=True)
        if k==2: cyl(W(x,196),W(x,168),.46,mat('#b9824e',bump=.8,bs=14,sss=0,coat=0),.52)
    for p in ((290,150),(330,128),(318,212),(340,300)): mosca(*p,-.4,1.25)
    for p in ((436,168),(468,150)): mosca(*p,-.4,1.25)
    for p in ((570,130),(612,142)): mosca(*p,-.4,1.25)
    for _ in range(9): x=310+R(-32,32); y=R(322,336); tube([W(x,y,-.42),W(x+4,y-3,-.44),W(x+9,y,-.42)],.026,la)
    dots([W(450+R(-25,25),176,R(-.35,-.1)) for _ in range(10)],.018,la); box(W(450,372,.2),(4.2,1.9,.12),mat('#d9b98c',bump=.3,bs=6,sss=0,col2='#c9a676'),.04)
@sc
def germina():
    reset(10); tierra(240,660,330,120); se=mat('#d9a565',bump=.3,bs=10,col2='#c98f4e'); ra=mat('#f3e8cf',bump=.2)
    blob(W(280,352,-.55),(.15,.12,.2),se)
    blob(W(365,350,-.55),(.15,.12,.2),se,rot=.5); tube([W(368,362,-.55),W(372,385,-.56),W(366,410,-.56)],.035,ra,radii=[1,.8,.2]); tube([W(360,338,-.55),W(352,322,-.53),W(360,312,-.5)],.035,VE())
    def raiz(x,n,l):
        for i in range(n): a=R(-.9,.9); tube([W(x,335,-.53),W(x+a*22,335+l*.5,-.55),W(x+a*34+R(-6,6),335+l*R(.7,1),-.56)],.022,ra,radii=[1,.7,.15],res=3)
    raiz(465,6,70); planta(465,330,85,3,-.3,1); raiz(585,14,100); planta(585,330,215,12,-.3,1.5); 
    for p in ((600,180),(570,215)): 
        c=W(*p,-.55); [blob(c+Vector((.075*math.cos(a*1.257),0,.075*math.sin(a*1.257))),(.07,.03,.07),mat('#f5dff0',bump=.1),seg=10) for a in range(5)]; dots([c+Vector((0,-.04,0))],.045,mat('#f2bf3f'))
@sc
def tipos():
    reset(); ne=mat('#8a62c4',bump=.4,bs=9,col2='#a98add'); rj=mat('#d8404e',bump=.15,coat=.6)
    c=W(320,110); blob(c,(.27,.24,.25),ne,wob=.4,ws=2); dots([W(320,110,-.2)],.1,mat('#3b1d73'))
    for i in range(8):
        a=i*.785+.5
        if abs(a-6.0)<.4: continue
        p=Vector((math.cos(a),R(-.3,.3),math.sin(a))); q=c+p*R(.5,.65); tube([c+p*.15,c+p*.35+Vector((0,0,R(-.05,.05))),q],.07,ne,radii=[1.2,.7,.35])
        for k in (-1,1): z=Vector((p.x*math.cos(k*.5)-p.z*math.sin(k*.5),0,p.x*math.sin(k*.5)+p.z*math.cos(k*.5))); tube([q,q+z*.2],.028,ne,radii=[1,.4])
    A=[(340,122),(390,140),(440,130),(500,144),(560,132),(612,142)]; tube([W(*p) for p in A],.045,ne)
    for i in range(6): x=385+i*36; f=lambda x:[(A[k][1]+(A[k+1][1]-A[k][1])*(x-A[k][0])/(A[k+1][0]-A[k][0])) for k in range(5) if A[k][0]<=x<=A[k+1][0]][0]; cyl(W(x,f(x)),W(x+28,f(min(610,x+28))),.095,mat('#f2cf74',bump=.2),bv=.05)
    for a in (-.7,-.2,.3,.8): tube([W(612,142),W(632,142+a*22),W(648,142+a*42)],.03,ne,radii=[1,.7,.8]); dots([W(648,142+a*42)],.05,ne)
    for x,y,t in ((290,270,60),(330,300,20),(275,320,75),(322,252,-30)):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=1)
        for v in bm.verts: q=math.hypot(v.co.x,v.co.y); v.co.z*=(.1+1.15*q*q)*.62
        me=bpy.data.meshes.new('g'); bm.to_mesh(me); o=link(me,rj); o.scale=(.25,)*3; o.location=W(x,y,R(-.1,.2)); o.rotation_euler=(math.radians(t),math.radians(t*.4),0)
    ep=mat('#f3a8bd',bump=.3,col2='#ee93ad')
    for i in range(4): 
        for j in range(2): box(W(400+i*36,262+j*44,.1*j),(.34,.4,.42),ep,.07); dots([W(400+i*36,266+j*44,-.18+.1*j)],.09,mat('#7650b4'))
    for i in range(4): 
        for k in range(5): tube([W(388+i*36+k*6,241,-.05),W(388+i*36+k*6,232,-.05)],.016,ep)
    mu=mat('#c94a4f',bump=.3,bs=8,col2='#b03a42')
    for j in range(3):
        cyl(W(556,252+j*30,.1*(j%2)),W(658,246+j*30,.1*(j%2)),.13,mu,bv=.06)
        for k in range(12): cyl(W(562+k*8,251.6+j*30-k*.47,.1*(j%2)),W(564.5+k*8,251.4+j*30-k*.47,.1*(j%2)),.134,mat('#f0a9a4',bump=0),seg=24)
    es=mat('#dfe6f5',bump=.1,coat=.8); blob(W(300,430),(.2,.13,.12),es,wob=.05); cyl(W(318,430),W(340,430),.055,mat('#ec8a3e',bump=.3),.03); tube([W(340+i*7,430+9*math.sin(i*.75)) for i in range(20)],.022,es,radii=[1-.04*i for i in range(20)])
    o=blob(W(590,425),.52,mat('#f7d9a8',bump=.3,col2='#f2ca8a'),cut=0,seg=40); solid(o,.05,-1); blob(W(590,425,.05),.45,mat('#fdeccb',sss=.5),cut=0); blob(W(598,418),.14,mat('#8a62c4',bump=.4)); dots([W(590+56*math.cos(a*.33),425+56*math.sin(a*.33),R(-.05,.1)) for a in range(19)],.06,mat('#f3a8bd',bump=.2))
@sc
def arvejas():
    reset(); am=mat('#f0cd4a',bump=.12,coat=.7); ve=mat('#7dbb4f',bump=.12,coat=.7); d=mat('#8f88a3',bump=0,sss=0)
    blob(W(370,90),.3,am); blob(W(530,90),.3,ve); [tube([W(442,82+a),W(458,98-a)],.035,d) for a in (0,16)]
    for x in (450,): blob(W(x,235),.3,am)
    pod=mat('#8cc46c',bump=.4,bs=8,col2='#74ae54'); o=blob(W(450,400),(1.75,.5,.45),pod,cut=0,seg=48,wob=.03); solid(o,.06,-1); blob(W(450,400,.03),(1.68,.42,.39),mat('#cfe6b4',sss=.5),cut=0,seg=40); tube([W(276,398),W(256,386),W(244,390)],.05,pod); tube([W(624,402),W(642,408)],.04,pod,radii=[1,.2])
    for x,m in zip((340,412,486,560),(am,am,am,ve)): blob(W(x,400,-.05),.33,m)
    for a,b in (((390,130),(434,192)),((510,130),(466,192)),((450,276),(450,330))): A,B=W(*a),W(*b); cyl(A,B,.022,d); cyl(B,B+(B-A).normalized()*.13,.065,d,.002)
@sc
def homologos():
    reset(); 
    def cr(x,cs,b):
        m=mat(cs,bump=.6,bs=14); bn={}
        for s in (-1,1):
            K=[(22,60),(20,130),(9,200),(20,280),(26,360),(28,440)]
            seg=[(0,.1,m),(.1,.17,b[0]),(.17,.6,m),(.6,.68,b[1]),(.68,.84,m),(.84,.9,b[2]),(.9,1,m)]
            def at(u): u*=5; k=min(4,int(u)); f=u-k; f=f*f*(3-2*f) if 0 else f; return K[k][0]+(K[k+1][0]-K[k][0])*f,K[k][1]+(K[k+1][1]-K[k][1])*f
            for u0,u1,mm in seg:
                P=[]
                for i in range(int(900*u0),int(900*u1)+3): u=min(1,i/900); X,Y=at(u); e=.17*(.6 if abs(Y-200)<14 else 1)*min(1,(u+.03)*14,(1.03-u)*14); P.append(W(x+s*X,Y)+Vector((e*math.cos(i*.45),e*math.sin(i*.45),0)))
                tube(P,.045,mm,res=3)
            tube([W(x+s*at(i/30)[0],at(i/30)[1]) for i in range(1,30)],.14,m)
        dots([W(x,200,-.05)],.2,mat('#2f1766',bump=.6))
    g=lambda c:mat(c,bump=.6,bs=14); cr(360,'#d8404e',(g('#f2bf3f'),g('#3b1d73'),g('#7fc0ea'))); cr(540,'#3f7fc4',(g('#f2bf3f'),g('#f7f0ff'),g('#7fc0ea')))
@sc
def reinos():
    reset(8); vi=mat('#8a62c4',bump=.4,bs=12,col2='#a98add')
    for x,y,a in ((290,80,.4),(322,112,-.5),(284,134,1.1)): c=W(x,y); d=Vector((math.cos(a),0,math.sin(a)))*.17; cyl(c-d,c+d,.085,vi,bv=.08); dots([c-d,c+d],.085,vi)
    dots([W(330+i*13,70+3*(i%2)) for i in range(4)],.075,mat('#3aa39d',bump=.3)); tube([W(330+i*5,150+8*math.sin(i*.9),.08*math.cos(i*.9)) for i in range(13)],.035,mat('#ec7f3e',bump=.2))
    pr=mat('#bfe0a8',rough=.15,bump=.2,trans=.35,coat=1); blob(W(590,110),(.62,.35,.3),pr,rot=.35,wob=.12); blob(W(585,112,-.25),(.17,.1,.12),mat('#7650b4',bump=.3)); dots([W(622,94,-.25),W(556,126,-.25)],.075,mat('#7fc0ea',bump=0)); dots([W(604,124,-.28),W(566,106,-.28)],.05,mat('#5fae4f'))
    for i in range(44): a=i/44*6.283; x,z=.62*math.cos(a),.3*math.sin(a); X,Z=x*math.cos(.35)+z*math.sin(.35),-x*math.sin(.35)+z*math.cos(.35); p=W(590,110)+Vector((X,0,Z)); n=Vector((X,0,Z*1.8)).normalized(); tube([p,p+n*.1+Vector((.03,0,0))],.008,pr,res=2)
    def hongo(x,y,s): cyl(W(x,y),W(x,y-62*s),.1*s,mat('#f7efe0',bump=.3),.075*s); o=blob(W(x,y-60*s),(.4*s,.4*s,.3*s),mat('#c9503f',bump=.2,coat=.7),seg=32); [v for v in [None]]; dots([W(x,y-60*s)+Vector((.4*s*math.sin(t)*math.cos(p),.4*s*math.sin(t)*math.sin(p),.3*s*math.cos(t))) for t,p in ((.3,1),(.7,4.4),(.8,5.3),(1.1,4),(1.1,4.9),(1.2,5.8),(.9,3.4))],.04*s,mat('#fff8ec',bump=.1)); blob(W(x,y-56*s),(.38*s,.38*s,.1*s),mat('#f0dfc4',bump=.5,bs=20))
    hongo(300,400,1.35); hongo(350,404,.8); pasto(262,378,404,40,.14,(-.2,.3))
    cyl(W(450,408),W(450,376),.17,mat('#c9693f',bump=.3,sss=0),.25); planta(450,376,120,11,0,1.35)
    st=mat('#ec7f3e',bump=.9,bs=16,col2='#e0672a'); 
    for i in range(5): a=math.pi/2+i*1.2566; d=Vector((math.cos(a),0,math.sin(a))); c=W(600,352); tube([c,c+d*.3,c+d*.62],.2,st,radii=[1,.7,.18]); dots([c+d*(.1+.09*k)+Vector((0,-.19+.02*k,0)) for k in range(6)],.028,mat('#fbd9b8',bump=0))
@sc
def virus3():
    reset(); c=W(450,260); o=blob(c,1.42,mat('#f0a3bd',bump=.9,bs=16,col2='#e98aa9'),seg=64,cut=-.02); solid(o,.1,-1); o=blob(c,1.26,mat('#fbd9e3',bump=.3),cut=0,seg=48); g=mat('#d8404e',bump=.5,bs=12); y=mat('#f2bf3f',bump=.4)
    for i in range(95):
        z=1-2*(i+.5)/95; a=i*2.39996; q=math.sqrt(1-z*z); d=Vector((q*math.cos(a),q*math.sin(a),z))
        if d.y<-.12: continue
        cyl(c+d*1.4,c+d*1.68,.035,g); dots([c+d*1.72+Vector(d.orthogonal().normalized())*.07*k for k in (-1,0,1)],.085,g)
    bm=bmesh.new(); 
    P=[(0,86),(52,62),(66,0),(36,-78),(0,-92),(-36,-78),(-66,0),(-52,62)]
    for x0,h in ((0,1),):
        me=bpy.data.meshes.new('k'); N=48; pf=[(0,.95),(.38,.86),(.6,.55),(.56,.1),(.42,-.45),(.26,-.84),(0,-.92)]; V=[[bm.verts.new((r*math.cos(k*6.2832/N),r*math.sin(k*6.2832/N),z)) for k in range(N)] for r,z in pf if r]
        for a,b in zip(V,V[1:]):
            for k in range(N): 
                if math.sin((k+.5)*6.2832/N)>-.25: bm.faces.new((a[k],a[(k+1)%N],b[(k+1)%N],b[k]))
        bm.to_mesh(me); o=link(me,mat('#8a62c4',bump=.7,bs=14,col2='#7650b4')); o.location=c; solid(o,.07,-1)
    for s in (-1,1): tube([c+Vector((s*.12+.2*math.cos(i*.5+s)*(1-.4*abs(i-16)/16),-.05+.12*math.sin(i*.5+s),.62-i*.04)) for i in range(34)],.045,mat('#3aa39d',bump=.2)); 
    dots([c+Vector((.2,-.15,.3)),c+Vector((-.18,-.15,-.3))],.12,y); dots([c+Vector((1.05*math.cos(a),R(-.05,.1),1.05*math.sin(a))) for a in (.3,1.2,2.2,2.9,3.8,4.6,5.5)],.075,mat('#7fc0ea',bump=.3))
# ---- EJE III
@sc
def fosiles():
    reset(16); C=[('#c9b27e','#b59b64'),('#a9855a','#937047'),('#8d9a8a','#76836f'),('#7a6f80','#665b6d')]
    for i,(a,b) in enumerate(C):
        h=100; y=150+i*88; tierra(240,660,y,90,-.8 +0*i,.9,a,b,hb=lambda t,i=i:6*math.sin(t*6+i)) if i==0 else ribbon([W(240+k*21,y+44-6*math.sin(k*.3+i),0) for k in range(21)],-.8,.9,.89,mat(a,bump=1,bs=10,sss=0,coat=0,rough=.9,col2=b,cs=4))
    pasto(245,655,148,150,.13,(-.7,.8)); arbol(300,140,.8,'r',.5); arbol(600,142,.65,'r',.5)
    hu=mat('#f3ead2',bump=.4,bs=12,col2='#e2d3ae')
    P=[W(420+i*11,196+3*math.sin(i*.5),-.84) for i in range(9)]; tube([P[0],P[4],P[8]],.075,hu,radii=[1,.75,1.1]); dots([W(416,190,-.84),W(416,203,-.84),W(512,190,-.84),W(512,204,-.84)],.09,hu)
    tube([W(300+i*13,284+2*math.sin(i),-.86) for i in range(9)],.026,hu); 
    for i in range(7): [tube([W(312+i*12,284,-.86),W(318+i*12,284+s*(20-abs(i-2)*2.5),-.87)],.014,hu) for s in (-1,1)]
    blob(W(296,284,-.84),(.19,.07,.14),hu); [tube([W(404,284,-.86),W(426,284+s*17,-.86)],.03,hu,radii=[1,.3]) for s in (-1,1)]
    am=mat('#d9b26a',bump=.5,bs=10,col2='#c2954a'); S0=[]
    for i in range(110): a=i*.2; q=.045*math.exp(a*.105); S0.append((W(560,372,-.84)+Vector((q*math.cos(a),0,q*math.sin(a))),q))
    tube([p for p,_ in S0],.13,am,radii=[max(.06,q*1.25) for _,q in S0]); 
    for p,q in S0[50::2]: 
        c=W(560,372,-.84); d=(p-c).normalized(); tube([p-d*q*.18-Vector((0,q*.02,0)),p-Vector((0,.13*q*1.35,0)),p+d*q*.18],.012,mat('#a87a35',bump=0),res=2)
    tr=mat('#4f4458',bump=.4,coat=.6); blob(W(340,428,-.84),(.23,.1,.17),tr); 
    for i in range(9): blob(W(340,436+i*6.5,-.84),(.2-.012*i,.09,.045),tr,seg=14); blob(W(340,436+i*6.5,-.9),(.06,.07,.045),mat('#6b5e77',bump=.2),seg=10)
    dots([W(328,426,-.93),W(352,426,-.93)],.035,mat('#f2bf3f',bump=0))
@sc
def picos():
    reset()
    for x,y,cb,ca,k in ((330,140,'#6b5a4a','#cfc0a8',0),(560,140,'#8a9a5a','#e3dfb0',1),(330,370,'#4a4458','#b9b0c4',2),(560,370,'#5a4a3a','#d6b98a',3)):
        m=mat(cb,bump=.9,bs=26,sss=.1,coat=0,rough=.8,col2=ca,cs=5); c=W(x,y); blob(c,(.42,.38,.4),m,seg=40); blob(W(x-26,y+58),(.62,.48,.5),m,seg=40,rot=.5)
        dots([W(x+14,y-9,-.36)],.062,mat('#15101f',bump=0,coat=1,rough=.05)); dots([W(x+16,y-12,-.42)],.014,mat('#ffffff',bump=0))
        b=mat(('#4a4038','#8a7050','#3a3440','#6b5a48')[k],bump=.2,coat=.6); L,h,cu=((62,.25,10),(44,.09,2),(78,.12,16),(58,.17,20))[k]
        for s in (-1,1):
            P=[W(x+32+(L-(8 if s>0 else 0))*t,y+4+s*h*42*(1-t)+cu*t*t) for t in (0,.25,.5,.75,1)]; tube(P,h*.62,b,radii=[1.15,1,.75,.45,.06])
    se=mat('#c98f4e',bump=.4); [blob(W(x,y),(.12,.09,.09),se) for x,y in ((420,180),(436,198),(414,204))]
    g=mat('#7dbb4f',bump=.2); [dots([W(640+i*5,150+R(-1,1)-3*math.sin(i*.9))],.045,g) for i in range(5)]
    [blob(W(438+6*math.cos(a),400+14*math.sin(a)),(.09,.05,.12),mat('#e4567f',bump=.1)) for a in (0,1.3,2.6,3.9,5.2)]; cyl(W(438,414),W(438,470),.13,VO(),bv=.05)
    tube([W(634,424),W(648,446),W(640,470)],.06,mat('#f3e8cf',bump=.2)); dots([W(634,422)],.07,mat('#c98f4e'))
@sc
def polillas():
    reset(); 
    def tronco(x,a,b,liq):
        bm=bmesh.new(); N=70; M=60; sd=x; V=[]
        for j in range(M+1):
            z=2.45-j*4.9/M; r=[]
            for i in range(N): t=math.pi+math.pi*i/(N-1); q=1+.09*noise.noise(Vector((math.cos(t)*5+sd,math.sin(t)*5,z*.7)))+.05*noise.noise(Vector((math.cos(t)*14,math.sin(t)*14,z*2+sd))); r.append(bm.verts.new((( x-450)/100+.98*q*math.cos(t),.98*q*math.sin(t)+.9,z)))
            V.append(r)
        for p,q in zip(V,V[1:]):
            for i in range(N-1): bm.faces.new((p[i],p[i+1],q[i+1],q[i]))
        me=bpy.data.meshes.new('k'); bm.to_mesh(me); link(me,mat(a,bump=1,bs=9,sss=0,coat=0,rough=.95,col2=b,cs=3))
        if liq: [blob(W(x+R(-70,70),R(30,490),.05+R(-.05,.1)),(R(.07,.16),.05,R(.06,.14)),mat('#dfe6d2',bump=1,bs=30,sss=0,coat=0),wob=.8,ws=4,seg=14) for _ in range(42)]
    tronco(345,'#b8ab98','#8d7f6c',1); tronco(560,'#3d3634','#28221f',0)
    def pol(x,y,osc,a=0):
        c=mat('#2b2628' if osc else '#ece6d8',bump=.5,bs=30,sss=0,coat=0,rough=.9,col2='#40383a' if osc else '#a79c8a',cs=14); p=W(x,y,-.13); r=lambda v:Vector((v[0]*math.cos(a)-v[1]*math.sin(a),0,v[0]*math.sin(a)+v[1]*math.cos(a)))
        for s in (-1,1): hoja(p+r((0,.1)),r((s*.8,-.45)),.52,.19,c); hoja(p+r((0,.0)),r((s*.42,-.8)),.36,.14,c)
        blob(p+Vector((0,-.06,-.04)),(.055,.055,.19),c,rot=-a,seg=14); [tube([p+r((s*.02,.14))+Vector((0,-.06,0)),p+r((s*.1,.26))+Vector((0,-.08,0))],.01,c) for s in (-1,1)]
    pol(345,150,0,.1); pol(345,350,1,-.15); pol(560,150,0,.1); pol(560,350,1,-.1)
@sc
def converge():
    reset()
    def cuerpo(x,y,L,h,m,panza,s=1):
        n=26; P=[W(x+L*(t-.5),y+4*math.sin(t*3),0) for t in [i/n for i in range(n+1)]]; r=[max(.05,(math.sin(math.pi*min(1,(t*1.0)**.62))**.9)*(1-.45*t)) for t in [i/n for i in range(n+1)]]; tube(P,h,m,radii=r,res=10); tube([p+Vector((0,-.07,-.1)) for p in P[2:20]],h*.86,panza,radii=[q*.98*min(1,.15+k*.28,.1+(17-k)*.2) for k,q in enumerate(r[2:20])],res=10)
    def aleta(p,dr,L,w,m,up=(0,-1,0)): hoja(W(*p),dr,L,w,m,up)
    g=mat('#7f8ea3',bump=.2,bs=20,coat=.6,col2='#6c7b92'); b=mat('#e9edf2',bump=.1,coat=.6); v=mat('#6e8a6a',bump=.5,bs=18,col2='#57734f'); c=mat('#cfd6b8',bump=.3); d=mat('#5a7fa8',bump=.05,coat=1); w=mat('#dfe9f3',bump=.05,coat=1)
    cuerpo(440,100,330,.46,g,b); aleta((424,86),(.5,0,.85),.62,.22,g); aleta((600,98),(.55,0,.85),.72,.17,g); aleta((600,102),(.6,0,-.7),.42,.13,g); aleta((400,130,-.3),(.5,-.4,-.7),.6,.17,g); [tube([W(362+i*7,92,-.4),W(364+i*7,112,-.4)],.01,mat('#3a3550',bump=0)) for i in range(5)]
    cuerpo(440,255,330,.44,v,c); tube([W(286,254),W(262,256),W(242,258)],.12,v,radii=[1.3,.7,.3]); aleta((430,240),(.45,0,.85),.5,.2,v); aleta((600,254),(.55,0,.8),.6,.17,v); aleta((600,258),(.55,0,-.85),.6,.17,v); aleta((380,286,-.3),(.4,-.4,-.8),.55,.17,v); aleta((510,276,-.2),(.4,-.4,-.7),.35,.12,v)
    cuerpo(440,410,330,.48,d,w); tube([W(290,412),W(262,417),W(246,419)],.11,d,radii=[1.4,.8,.5]); aleta((436,392),(.6,0,.75),.55,.2,d); aleta((375,440,-.3),(.5,-.4,-.7),.5,.17,d)
    for s in (-1,1): hoja(W(596,414),(.75,s*.75,.12),.55,.18,d,(0,0,1))
    for x,y in ((322,90),(316,246),(312,402)): dots([W(x,y,-.33)],.045,mat('#15101f',bump=0,coat=1))
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time(); S[n](); render(n); print('OK',n,round(time.time()-t),flush=True)
