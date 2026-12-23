import sys,time; sys.path.insert(0,'.')
from lib import *
S={}
def sc(f): S[f.__name__]=f; return f
@sc
def animal():
    reset(); o=blob(W(452,262),(2.02,1.2,2.05),mat('#f39ab6',bump=.4,bs=8,col2='#ec86a8'),cut=0,seg=64,wob=.02,ws=1.2); solid(o,.08,-1)
    blob(W(452,262,.1),(1.97,1.05,2.0),mat('#fbd3df',sss=.5,bump=.25,bs=4,col2='#f8c4d3',cs=2),cut=0,seg=48,wob=.02,ws=1.2)
    nucleo(420,225,80,.12); rer(420,225,[92,106,120,133],-74,76,.1)
    m=mat('#35a39c',bump=.2)
    for p in ([(280,338),(292,324),(308,332),(322,322),(338,334),(334,350),(318,346),(302,352),(286,346),(280,338)],[(300,352),(306,366),(322,370),(338,362),(334,350)],[(322,322),(330,306),(346,310),(350,326),(338,334)],[(306,366),(296,376),(312,386),(328,380),(322,370)]): tube([W(x,y,random.uniform(-.1,.12)) for x,y in p],.055,m)
    golgi(548,364,.8,-24,-.05); mito(330,132,1,-30,.0); mito(600,190,.95,70,0); mito(410,420,1.05,8,0)
    dots([W(498,424,-.05)],.17,mat('#d23a4a',bump=.5,bs=14)); dots([W(300,280,-.02),W(530,310,.1)],.12,mat('#6bbf59',bump=.4,bs=14)); dots([W(280,250,.1),W(470,390,.1),W(600,300,.1),W(566,280,.2),W(360,390,.1)],[.06,.07,.06,.05,.06],mat('#f7c6d4',bump=.1))
    for x,y,a in ((520,92,.35),(552,118,1.92)):
        c=W(x,y,-.05); ax=Vector((math.cos(a),0,-math.sin(a))); u=Vector((0,1,0)); v=ax.cross(u)
        for i in range(9):
            for j in range(3):
                h=i*6.283/9+j*.17; q=.075+j*.016; p=c+(u*math.cos(h)+v*math.sin(h))*q; cyl(p-ax*.19,p+ax*.19,.0135,mat('#f2c230',bump=0),seg=8)
    dots([W(random.uniform(570,625),random.uniform(235,300),random.uniform(-.05,.2)) for _ in range(26)]+[W(602,276,-.05),W(590,260,-.05)]+[W(random.uniform(300,520),random.uniform(385,410),random.uniform(0,.2)) for _ in range(18)],.024,mat('#4b2a91',bump=0))
@sc
def vegetal():
    reset(); m=mat('#8cc46c',bump=.6,bs=14,col2='#6fae52'); 
    for c,sz in ((W(451,57,.35),(3.96,1.1,.2)),(W(451,453,.35),(3.96,1.1,.2)),(W(263,255,.35),(.2,1.1,4.1)),(W(639,255,.35),(.2,1.1,4.1))): box(c,sz,m,.07)
    p=mat('#f0a3bd',bump=.2); 
    for c,sz in ((W(451,71,.4),(3.6,.9,.07)),(W(451,439,.4),(3.6,.9,.07)),(W(277,255,.4),(.07,.9,3.7)),(W(625,255,.4),(.07,.9,3.7))): box(c,sz,p,.03)
    box(W(451,255,.75),(3.7,.1,3.9),mat('#f0fbe2',bump=.25,bs=4,col2='#d3ebbb',cs=2),.02)
    blob(W(458,280,.35),(1.36,.55,1.2),mat('#bfe2f7',rough=.08,sss=.1,bump=.05,bs=3,trans=.55,coat=1),seg=48,sup=3,wob=.05)
    nucleo(338,126,46,.1); cloroP(478,108,1.05,4); cloroP(306,372,.9,78); cloroP(496,424,.62,0); mito(572,412,.6,-24); mito(300,250,.62,90); golgi(382,420,.27,0); 
    rer(508,128,[40,50,60],-38,36,.1)
    for y in (232,272): cyl(W(622,y,-.08),W(652,y,-.08),.075,mat('#f7fbef',bump=0)); cyl(W(618,y,-.1),W(656,y,-.1),.035,mat('#f0a3bd',bump=0))
    dots([W(random.uniform(290,430),random.uniform(170,200),.1) for _ in range(5)]+[W(random.uniform(580,615),random.uniform(90,200),.1) for _ in range(22)]+[W(random.uniform(290,330),random.uniform(290,330),.1) for _ in range(12)],.022,mat('#4b2a91',bump=0))
@sc
def proca():
    reset(); 
    def cap(rx,rz,ry,col,th,**k): o=blob(W(444,260),(rx,ry,rz),mat(col,bump=.5,bs=12,**k),cut=0,seg=64,sup=3.4); solid(o,th,-1)
    cap(1.6,1.2,1.1,'#f2cf74',.13,col2='#e6b94e'); cap(1.47,1.07,1.0,'#79bf62',.12,col2='#5ea94c'); cap(1.35,.95,.9,'#ee8fae',.08)
    blob(W(444,260,.03),(1.29,.84,.84+.05),mat('#fdeaf0',sss=.5,bump=.25,bs=5,col2='#f9d5e0',cs=3),cut=0,seg=48,sup=3.4)
    P=[]; 
    for i in range(150):
        a=i*2.399+random.uniform(-.4,.4); q=.52*math.sqrt(random.random()); P.append(W(432,262,random.uniform(.0,.3))+Vector((q*1.25*math.cos(a),0,q*.95*math.sin(a))))
    Q=[P.pop(0)]
    while P: 
        P.sort(key=lambda v:(v-Q[-1]).length); Q.append(P.pop(min(1,len(P)-1)))
    tube(Q,.026,mat('#4b2a91',bump=.2),cyc=True,res=4)
    c=W(530,214,-.05); tube([c+Vector((.15*math.cos(i*.785),.03*math.sin(i*2),.15*math.sin(i*.785))) for i in range(8)],.028,mat('#d23a4a',bump=.2),cyc=True)
    R=[]
    while len(R)<110:
        x,y=random.uniform(320,568),random.uniform(172,348)
        if ((x-432)/88)**2+((y-262)/68)**2>1 and abs((x-444)/128)**3.4+abs((y-260)/88)**3.4<.85 and math.hypot(x-530,y-214)>26: R.append(W(x,y,random.uniform(.0,.2)))
    dots(R+[W(366,310,-.03)],.034,mat('#2f9c94',bump=.3,bs=30))
    tube([W(598+i*2.2,262+13*math.sin(i*.42),.12*math.cos(i*.42)) for i in range(42)],.042,mat('#5b3aa0',bump=.3))
    for i in range(46):
        a=i/46*6.283; x,z=math.cos(a),math.sin(a); n=(abs(x)**3.4+abs(z)**3.4)**(-1/3.4)
        if abs(a)<.2 or a>6.1: continue
        s0=W(444,260,.25)+Vector((1.57*x*n,0,1.17*z*n)); d=Vector((x*.8,0,z)); L=random.uniform(.22,.36); tube([s0,s0+d*L*.5+Vector((random.uniform(-.04,.04),0,0)),s0+d*L],.014,mat('#8a62c4',bump=0),res=3)
@sc
def fago():
    reset(8); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.92); bmesh.ops.rotate(bm,verts=bm.verts,cent=(0,0,0),matrix=Matrix.Rotation(math.radians(31.7),3,'Y'))
    for v in bm.verts: v.co.z*=1.08
    vs=[v.co.copy() for v in bm.verts]; bm2=bm.copy(); g=[f for f in bm.faces if f.calc_center_median().y<-.3 and f.calc_center_median().x>-.12]; bmesh.ops.delete(bm,geom=g,context='FACES'); me=bpy.data.meshes.new('h'); bm.to_mesh(me); o=link(me,mat('#a98add',bump=.7,bs=16,col2='#8f6fcb'),False); o.location=W(450,133); solid(o,.08,-1); bev(o,.03)
    E=[(e.verts[0].co.copy(),e.verts[1].co.copy()) for e in bm.edges]; dots([W(450,133)+a.lerp(b,k/7) for a,b in E for k in range(8)],.05,mat('#b89ce6',bump=.3,bs=20))
    P=[]
    for L in range(6):
        for i in range(22):
            a=i/22*6.283; q=.72-.1*L; P.append(W(450,133)+Vector((q*math.cos(a+L),q*math.sin(a+L)*.75,(-.5+.045*i/2+L*.02+(.5 if L%2 else 0))*math.cos(L*.4))))
    tube(P,.05,mat('#d23a4a',bump=.3,bs=25),res=4)
    cyl(W(450,212),W(450,232),.17,mat('#f2bf3f',bump=.2)); y=mat('#3aa39d',bump=.5,bs=20)
    for i in range(12):
        for k in range(8): a=k*.785+i*.35; dots([W(450,240+i*10)+Vector((.16*math.cos(a),.16*math.sin(a),0))],.085,y)
    cyl(W(450,360),W(450,376),.42,mat('#f2bf3f',bump=.3),seg=6,bv=.03); m=mat('#5b3aa0',bump=.2)
    for a,b,d in ((416,-1,-.25),(484,1,-.25),(425,-1,.3),(475,1,.3)):
        k=114 if d<0 else 80; X=450+b*k; tube([W(450+b*36,368,d*.6),W(X,300 if d<0 else 318,d),W(X+b*36,444,d*1.6)],.038,m,smooth=False); dots([W(X,300 if d<0 else 318,d),W(X+b*36,442,d*1.6)],.055,m)
    blob(W(450,560,.4),(2.6,1.6,1.15),mat('#ee9ab5',bump=1,bs=9,col2='#e27f9f'),seg=64,wob=.05,ws=4)
@sc
def membrana():
    reset(20); H=mat('#ee7f9f',bump=.15,coat=.6); L=mat('#f0b445',bump=0); occ=lambda x,d:(abs(x-362)<44 and abs(d-.2)<.55) or (abs(x-520)<48 and abs(d-.1)<.6)
    HP=[]
    for r in range(9):
        d=-.35+r*.2
        for i in range(22):
            x=246+i*19.5+(r%2)*9.7
            if x>656 or occ(x,d): continue
            for y,s in ((210,1),(318,-1)):
                j=random.uniform(-2,2); HP.append(W(x,y+j,d))
                if r<3:
                    for q in (-4,4): tube([W(x+q*.6,y+j+s*7,d),W(x+q+random.uniform(-3,3),y+s*26,d),W(x+q+random.uniform(-3,3),y+s*49,d)],.026,L,res=2)
    dots(HP,.098,H)
    v=mat('#8a62c4',bump=.6,bs=9,col2='#7650b4')
    for i in range(6):
        a=i*1.047+.52; c=(362+27*math.cos(a),.2+.27*math.sin(a))
        tube([W(c[0]+4*math.cos(k*1.3),182+k*8.6,c[1]+.04*math.sin(k*1.3)) for k in range(20)],.125,v,res=5)
    blob(W(520,262,.1),(.42,.45,.95),mat('#3aa39d',bump=.6,bs=7,col2='#2c8a86'),wob=.35,ws=2.2,seg=48); blob(W(602,356,-.05),(.36,.3,.21),mat('#ec7f3e',bump=.6,bs=9),wob=.35,ws=2)
    for x in (300,440,460): tube([W(x,222,-.42),W(x+2,240,-.42),W(x-1,256,-.42)],.055,mat('#f7e07a',bump=.1)); dots([W(x,222,-.42)],.06,mat('#f7e07a',bump=.1))
    g=mat('#68b85a',bump=.2)
    def su(ps): dots([W(x,y,-.1) for x,y in ps],.075,g)
    su([(520,164),(520,150),(511,139),(502,129),(530,139),(539,129),(493,119),(548,119)]); su([(270,196),(270,182),(262,171),(279,171),(255,160)]); su([(610,196),(612,182),(604,170)])
@sc
def mitoG():
    reset(); o=blob(W(450,260),(2.1,1.3,1.4),mat('#e8783a',bump=.4,bs=8,col2='#d9652a'),cut=0,seg=64); solid(o,.07,-1); o=blob(W(450,260,.02),(1.93,1.15,1.23),mat('#f0a05e',bump=.3,bs=8),cut=0,seg=64); solid(o,.06,-1)
    blob(W(450,260,.04),(1.88,1.1,1.18),mat('#fce0c4',sss=.5,bump=.3,bs=5,col2='#f8cfa8',cs=3),cut=0,seg=48); m=mat('#f0a05e',bump=.25,bs=9); k=mat('#8a4a1e',bump=0)
    for i,x in enumerate(range(300,601,50)):
        h=123*math.sqrt(max(0,1-((x-450)/193)**2)); l=h*1.42; s=1 if i%2 else -1; y0=260-s*(h-3); y1=y0+s*l; n=[]
        L=[(x-9,y0),(x-9,(y0+y1)/2),(x-9,y1-s*9)]+[(x-9*math.cos(a*.314),y1-s*9+s*9*math.sin(a*.314)) for a in range(1,10)]+[(x+9,y1-s*9),(x+9,(y0+y1)/2),(x+9,y0)]
        ribbon([W(a+1.5*math.sin(b*.09),b,0) for a,b in L],-.02,.75,.055,m)
        for j in range(int(l/9)): n+= [W(x+q,y0+s*(8+j*9),random.uniform(-.02,.06)) for q in (-14,14)]
        dots(n,.022,k)
    c=W(425,392,-.02)
    tube([W(430,200,-.04)+Vector((.13*math.cos(i*.785),.03*math.sin(i*2),.09*math.sin(i*.785))) for i in range(8)],.024,mat('#d23a4a',bump=.1),cyc=True); dots([W(x,y,.02) for x,y in ((326,220),(378,340),(476,330),(528,290),(575,240),(470,196),(330,300),(424,330),(574,290),(372,260),(525,340))],.05,mat('#4b2a91',bump=.4,bs=25))
@sc
def cloroG():
    reset(14); o=blob(W(450,260),(2.1,1.3,1.4),mat('#5fae4f',bump=.4,bs=8,col2='#4a9a42'),cut=0,seg=64); solid(o,.07,-1); o=blob(W(450,260,.02),(1.96,1.15,1.26),mat('#8fcb78',bump=.3,bs=8),cut=0,seg=64); solid(o,.05,-1)
    blob(W(450,260,.05),(1.92,1.1,1.22),mat('#dcf0cc',sss=.5,bump=.3,bs=5,col2='#c9e6b2',cs=3),cut=0,seg=48); g=mat('#2f8038',bump=.35,bs=14,col2='#256b2e')
    def gr(x,y,n,d,r=.33):
        for i in range(n): cyl(W(x,y+i*15,d),W(x,y+i*15+11,d),r,g,seg=48,bv=.05)
    gr(327,214,7,.05); gr(469,184,8,.0); gr(587,216,6,.05); gr(400,205,5,.55,.28); gr(535,190,6,.55,.28)
    for a,b,y in ((345,455,246),(345,455,306),(485,575,230),(485,575,276)): box(W((a+b)/2,y,.05),((b-a)/100,.42,.05),mat('#4fa04c',bump=.2),.02)
    blob(W(400,344,-.05),(.32,.22,.15),mat('#fffaf0',bump=.1,coat=.6),wob=.1); tube([W(524,338,-.05)+Vector((.15*math.cos(i*.785),.05*math.sin(i*.785),.1*math.sin(i*.785))) for i in range(8)],.024,mat('#d23a4a',bump=.1),cyc=True)
    dots([W(random.uniform(300,600),random.uniform(160,370),.35) for _ in range(40)],.026,mat('#5b3aa0',bump=0))
@sc
def adn3():
    reset(); A,B=mat('#8a62c4',bump=.25),mat('#3f7fc4',bump=.25); col={'A':'#dc4a55','T':'#f4c84a','G':'#6cbf5c','C':'#7fc0ea'}; P=[[],[]]; f=lambda y:(y-20)/480*6.283*1.45
    ph=2.3
    for y in range(8,513,8):
        for k in (0,1): a=f(y)+k*ph; P[k].append(W(450+95*math.cos(a),y,-.95*math.sin(a)))
    tube(P[0],.1,A,res=8); tube(P[1],.1,B,res=8)
    seq='ATGCCGTAAGCTTGCATCGATTGC'; 
    for i in range(24):
        y=20+i*21; a,b=[W(450+95*math.cos(f(y)+k*ph),y,-.95*math.sin(f(y)+k*ph)) for k in (0,1)]; m=(a+b)/2; c=seq[i]; q={'A':'T','T':'A','G':'C','C':'G'}[c]
        cyl(a,a.lerp(b,.48),.062,mat(col[c],bump=.1),seg=16); cyl(b,b.lerp(a,.48),.062,mat(col[q],bump=.1),seg=16); dots([a,b],.14,mat('#f0924a',bump=.2))
@sc
def cromo():
    reset(); v=mat('#7d55bd',bump=.7,bs=14,col2='#6a44a8'); ye=mat('#f2bf3f',bump=.6,bs=14); og=mat('#ec7f3e',bump=.6,bs=14)
    for s in (-1,1):
        K=[(64,52),(52,110),(36,155),(15,190),(38,240),(58,300),(71,370),(78,462)]
        def at(u):
            u*=len(K)-1; k=min(int(u),len(K)-2); g=u-k; p=[K[max(0,min(len(K)-1,k+o))] for o in (-1,0,1,2)]; h=lambda j:.5*(2*p[1][j]+(p[2][j]-p[0][j])*g+(2*p[0][j]-5*p[1][j]+4*p[2][j]-p[3][j])*g*g+(3*p[1][j]-p[0][j]-3*p[2][j]+p[3][j])*g**3); return h(0),h(1)
        N=1500
        for part,(m,u0,u1) in enumerate(((ye,0,.07),(v,.07,.63),(og,.63,.675),(v,.675,.93),(ye,.93,1))):
            P=[]
            for i in range(int(N*u0),int(N*u1)+4):
                u=min(1,i/N); x,y=at(u); a=i*.42; env=.24*(.55 if abs(y-190)<14 else 1)*min(1,(u+.02)*18,(1.02-u)*18); q=env*(1+.12*math.sin(i*1.7)); P.append(W(450+s*x,y)+Vector((q*math.cos(a),q*math.sin(a),.035*math.sin(i*.9))))
            tube(P,.052,m,res=3)
        tube([W(450+s*at(i/40)[0],at(i/40)[1]) for i in range(1,40)],.2,mat('#4a2c86'))
    blob(W(450,190,-.05),(.26,.3,.2),mat('#2f1766',bump=.8,bs=18),wob=.2,ws=3)
@sc
def mitosis():
    reset(); a,b='#d8404e','#3a7cc6'; X=lambda x,y,c,s,r:cro(x,y,c,s,r,-.02); Y=lambda x,y,c,s,r:cro(x,y,c,s,r,-.02,True)
    def huso(x,y,w=48,n=8):
        for i in range(n):
            k=(i/(n-1)-.5)*2; tube([W(x-w,y,.1),W(x,y+k*46,.12+.1*math.cos(k)),W(x+w,y,.1)],.009,mat('#a07ad0',bump=0),res=2)
        for q in (-1,1): dots([W(x+q*w,y,0),W(x+q*(w+3),y+4,0)],.035,mat('#f2bf3f',bump=0))
    celula(310,110,62,56); nucleo(310,110,33,.05)
    celula(450,110,62,56); dots([W(450+40*math.cos(i*.31),110+40*math.sin(i*.31),0) for i in range(20)],.024,mat('#8a62c4')); X(434,96,a,.75,20); X(466,98,b,.75,-20); X(436,128,a,.52,-40); X(466,130,b,.52,40)
    celula(590,110,62,56); huso(590,110); [X(590,y,b if i%2 else a,.6,90) for i,y in enumerate((74,98,122,146))]
    celula(310,340,68,56); huso(310,340,52); [(Y(284,y-4,b if i%2 else a,.75,-90),Y(336,y-4,b if i%2 else a,.75,90)) for i,y in enumerate((316,334,352,370))]
    celula(450,340,68,56)
    for x in (418,482): blob(W(x,340,.1),(.27,.2,.27),mat('#c9b2ee',bump=.3),cut=0); Y(x-7,334,a,.55,0); Y(x+8,346,b,.55,0)
    for x in (555,629): celula(x,340,38,46); nucleo(x,340,21,.05)
@sc
def meiosis():
    reset(); a,b='#d8404e','#3a7cc6'; X=lambda x,y,c,s,r=0,cols=None:cro(x,y,c,s,r,-.02,False,cols); Y=lambda x,y,c,s,r=0:cro(x,y,c,s,r,-.02,True)
    celula(310,110,62,56); X(290,98,a,.95); X(311,98,b,.95,0); X(314,142,a,.5); X(330,142,b,.5); dots([W(300.5,104,-.12)],.045,mat('#f2bf3f'))
    celula(450,110,62,56); tube([W(450,60,.1),W(450,160,.1)],.008,mat('#a07ad0',bump=0)); X(432,90,a,.7,90); X(468,90,b,.7,90); X(434,132,b,.5,90); X(466,132,a,.5,90)
    celula(590,110,68,56); X(552,92,a,.7); X(552,132,b,.5); X(628,92,b,.7); X(628,132,a,.5)
    for x,c,d in ((278,a,b),(346,b,a)): celula(x,340,34,50); X(x,320,c,.62,90); X(x,358,d,.48,90)
    for x,c,d in ((414,a,b),(486,b,a)): celula(x,340,34,50); Y(x-14,320,c,.6,-90); Y(x+14,320,c,.6,90); Y(x-14,358,d,.46,-90); Y(x+14,358,d,.46,90)
    for x,y,c,d in ((560,312,a,b),(620,312,a,b),(560,370,b,a),(620,370,b,a)): celula(x,y,28,27); Y(x-8,y,c,.55); Y(x+9,y+2,d,.42)
@sc
def osmosis():
    reset(12); X=(300,450,600); C=('#e4f2fb','#bcdaf1','#8fbfe4')
    for x,c in zip(X,C):
        for y in (160,360): box(W(x,y,.9),(1.36,.1,1.4),mat(c,bump=.1,rough=.2),.1)
    def rbc(x,y,r,dimp):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=32,radius=1)
        for v in bm.verts:
            q=math.hypot(v.co.x,v.co.y); v.co.z*= (1-dimp)+dimp*(.1+1.15*q*q)*.62
        me=bpy.data.meshes.new('g'); bm.to_mesh(me); o=link(me,mat('#d23340',bump=.12,sss=.35,coat=.5)); o.scale=(r,r,r); o.location=W(x,y); o.rotation_euler=(math.radians(70),math.radians(14),0)
    rbc(300,155,.53,0); rbc(450,155,.44,1); blob(W(600,155),.3,mat('#b8283a',bump=.3)); 
    for i in range(46):
        z=1-2*(i+.5)/46; a=i*2.4; q=math.sqrt(1-z*z); d=Vector((q*math.cos(a),q*math.sin(a),z)); cyl(W(600,155)+d*.24,W(600,155)+d*.42,.06,mat('#b8283a',bump=.3),.012,seg=10)
    g=mat('#8cc46c',bump=.6,bs=14,col2='#6fae52')
    for i,x in enumerate(X):
        for c,s in ((W(x,308,.35),(1.08,.8,.12)),(W(x,400,.35),(1.08,.8,.12)),(W(x-49,354,.35),(.12,.8,1.0)),(W(x+49,354,.35),(.12,.8,1.0))): box(c,s,g,.04)
        r=((.43,.39),(.38,.34),(.25,.23))[i]; blob(W(x,354,.3),(r[0],.3,r[1]),mat('#f4b7ca',bump=.2),sup=(5,3.2,2)[i],wob=(0,.03,.22)[i],ws=2.5); blob(W(x,354,.02),(r[0]*(.86,.72,.55)[i],.1,r[1]*(.84,.7,.55)[i]),mat('#a9d8f5',rough=.1,bump=.05,coat=1),sup=(5,3.2,2)[i])
@sc
def endo():
    reset()
    for x,y in ((345,130),(560,130),(345,370),(560,370)): celula(x,y,92,82); nucleo(x-28,y-14,29,.05)
    mito(452,176,.72,40,-.3); mito(596,158,.8,20); mito(378,342,.7,20); mito(598,338,.7,20); cloroP(430,432,.75,-30,-.3); cloroP(574,412,.9,8)
GL=lambda:mat('#e6f3fa',rough=.02,sss=0,bump=0,trans=1,coat=1,ior=1.12)
def frasco(x,y,r,nivel,col,cuello,d=0):
    R=r/100; o=blob(W(x,y,d),R,GL(),seg=48); 
    q=R*.93; h=(y-nivel)/100; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=48,radius=q); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,h),plane_no=(0,0,1),clear_outer=True); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary]); me=bpy.data.meshes.new('q'); bm.to_mesh(me); o=link(me,mat(col,rough=.12,bump=0,sss=.35,coat=.8)); o.location=W(x,y,d)
    if cuello: tube([W(a,b,d) for a,b in cuello],.085,GL(),res=10)
def llama(x,y,s=1):
    for k,c in ((1,'#ef7a2c'),(.62,'#f8c545')): 
        tube([W(x,y+30*s*k+0,-.02 if k<1 else 0),W(x-2*s,y+12*s*k,0),W(x+2*s,y-10*s,0),W(x,y-34*s*k,0)],.13*s*k,mat(c,bump=0,sss=.6),radii=[.75,1,.55,.04])
@sc
def micro():
    reset(); K1=mat('#3a3550',rough=.3,bump=.05,sss=0,metal=.6,coat=1); K2=mat('#6b56a8',rough=.3,bump=.04,sss=0,coat=1); ST=mat('#d4d2dc',rough=.18,bump=0,sss=0,metal=1); BR=mat('#e0b24a',rough=.2,bump=0,sss=0,metal=1)
    box(W(435,458,.1),(2.5,1.5,.28),K1,.1); box(W(500,452,.35),(.9,.8,.3),K2,.1)
    tube([W(500,450,.3),W(502,380,.3),W(502,300,.3),W(490,220,.3),W(455,170,.28),W(410,152,.15)],.27,K2,res=10)
    a=W(392,150); ax=Vector((math.sin(math.radians(18)),0,math.cos(math.radians(18)))); at=lambda h,x=0,d=0:a+ax*(h/100)+Vector((ax.z,0,-ax.x))*(x/100)+Vector((0,d,0))
    cyl(at(-30),at(92),.21,mat('#efedf4',rough=.25,bump=0,sss=0,coat=1),bv=.03); cyl(at(90),at(97),.235,ST); cyl(at(96),at(124),.17,K1,bv=.03); cyl(at(122),at(128),.2,K1); cyl(at(127),at(129),.12,mat('#9fd0ee',rough=.02,bump=0,sss=0,coat=1))
    cyl(at(-32),at(-44),.31,K1,.31,bv=.04); cyl(at(-44),at(-62),.31,ST,.2)
    for x,L,c in ((-21,38,'#3aa39d'),(0,54,'#e0b02e'),(20,34,'#d23a4a')):
        cyl(at(-56,x,-.02*abs(x)/10),at(-60-L*.7,x*1.25),.085,ST,.075); cyl(at(-60-L*.7,x*1.25),at(-60-L,x*1.3),.075,ST,.035); cyl(at(-68,x*1.05),at(-72,x*1.07),.09,mat(c,bump=0,sss=0))
    box(W(385,308,.05),(1.92,1.4,.15),K1,.05); box(W(378,298,-.2),(.95,.34,.03),mat('#bfe3f5',rough=.03,bump=0,sss=0,trans=.7,coat=1),.01); dots([W(379,296,-.2)],.05,mat('#ee6f94',bump=.2))
    for x,q in ((318,1),(440,-1)): tube([W(x,300,-.3),W(x+q*4,291,-.3),W(x+q*20,290,-.3),W(x+q*34,295,-.3)],.03,ST)
    cyl(W(379,318),W(379,334),.29,K1); cyl(W(379,334),W(379,350),.27,ST,.15); 
    em=mat('#ffe9a0',bump=0,sss=.5); cyl(W(379,444,-.05),W(379,404,-.05),.27,K1,.24,bv=.04); cyl(W(379,405,-.05),W(379,398,-.05),.2,em)
    for r,l,c in ((.24,.62,K1),(.14,.8,ST)): 
        o=cyl(W(488,352,-.1),W(488,352,-l),r,c,bv=.02)
    for i in range(28): a2=i*.2244; c=W(488,352)+Vector((.24*math.cos(a2),0,.24*math.sin(a2))); cyl(c+Vector((0,-.3,0)),c+Vector((0,-.6,0)),.014,K1,seg=6,bv=.001)
@sc
def miller():
    reset(); G=GL(); 
    tube([W(330,340),W(330,240),W(330,145),W(346,130),W(400,130),W(480,130)],.075,G,res=10); tube([W(540,196),W(540,300),W(540,386),W(526,400),W(440,400),W(370,398)],.075,G,res=10); tube([W(540,372,0),W(540,392,0),W(526,402,0),W(440,402,0),W(384,400,0)],.05,mat('#c98a45',rough=.1,bump=0,coat=1))
    blob(W(540,130),.8,mat('#e9defa',rough=.02,sss=0,bump=0,trans=1,coat=1,ior=1.1),seg=48)
    ST=mat('#b9b6c6',rough=.2,bump=0,sss=0,metal=1)
    for q in (-1,1): cyl(W(540+q*82,66),W(540+q*18,122),.035,ST); cyl(W(540+q*70,76),W(540+q*56,89),.07,mat('#3a3550',bump=0,sss=0))
    e=bpy.data.materials.new('e'); e.use_nodes=True; b=e.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value=(1,.45,.08,1); b['Emission Strength'].default_value=9
    tube([W(524,122,-.1),W(531,113,-.12),W(535,127,-.1),W(542,116,-.12),W(546,126,-.1),W(556,122,-.1)],.02,e,smooth=False)
    tube([W(540,236),W(540,334)],.25,mat('#bfe0f5',rough=.02,sss=0,bump=0,trans=1,coat=1,ior=1.08),res=12); P=[W(540+13*math.cos(i*.5),244+i*.82,.13*math.sin(i*.5)) for i in range(100)]; tube(P,.022,mat('#4f97cf',rough=.05,bump=0,coat=1),res=4)
    for y in (238,332): cyl(W(540,y-4),W(540,y+4),.27,ST)
    frasco(330,376,58,384,'#5da9dc',None); dots([W(random.uniform(290,370),random.uniform(388,418),-.5) for _ in range(14)],[random.uniform(.02,.055) for _ in range(14)],mat('#ffffff',rough=.05,bump=0,sss=0,coat=1))
    llama(330,462,.75); cyl(W(330,498),W(330,482),.3,ST,.12); 
    for x in (316,336,344): tube([W(x,356,-.1),W(x+4,346,-.1),W(x-2,336,-.1)],.012,mat('#ffffff',bump=0))
@sc
def pasteur():
    reset(); n=lambda x:[(x,176),(x,120),(x+8,90),(x+34,78),(x+53,92),(x+50,116),(x+52,131),(x+66,134)]
    frasco(300,222,56,232,'#e9bd4a',n(300)); frasco(440,222,56,232,'#e9bd4a',n(440)); frasco(584,222,56,232,'#a9a050',[(584,176),(584,150),(584,128)])
    llama(300,312,.8); w=mat('#ffffff',rough=.05,bump=0,sss=0,coat=1); dots([W(random.uniform(265,335),random.uniform(236,262),-.52) for _ in range(12)],[random.uniform(.02,.045) for _ in range(12)],w)
    m=mat('#c0392b',bump=.3); dots([W(486,110,-.1),W(491,121,-.1),W(484,127,-.1),W(494,130,-.1),W(488,117,-.1)],.035,m); dots([W(584+random.uniform(-38,38),random.uniform(238,262),-.52) for _ in range(34)]+[W(570,112),W(590,104),W(580,92)],.035,m)
    tube([W(612,128),W(628,112),W(640,122),W(636,140)],.075,GL(),res=8)
@sc
def homol():
    reset(); C=[mat(c,bump=.35,bs=12,sss=.35,coat=.1,col2=d,cs=5) for c,d in (('#e58f86','#d9776d'),('#f0d089','#e5bf6c'),('#eaa876','#df945c'),('#7fc3bc','#66b0a8'),('#b9a0de','#a48ad0'))]
    def hu(p,q,r,m): 
        P=[Vector(p).lerp(Vector(q),k/8) for k in range(9)]; tube(P,r,m,radii=[1.25,1.05,.78,.68,.66,.68,.78,1.05,1.2])
        ax=(Vector(q)-Vector(p)).normalized(); sd=Vector((ax.z,0,-ax.x)); dots([Vector(p)+sd*r*.55,Vector(p)-sd*r*.55,Vector(q)+sd*r*.55,Vector(q)-sd*r*.55],r*.85,m)
    def M(x,a,b,c,ds,w):
        y1=50+a; y2=y1+8+b; hu(W(x,56),W(x,50+a-5),w*1.15/100,C[0]); hu(W(x-w*.62-1,y1+10),W(x-w*.62-1,y1+b),w*.6/100,C[1]); hu(W(x+w*.62+1,y1+10),W(x+w*.62+1,y1+b),w*.6/100,C[2])
        for i in range(8): blob(W(x-11+(i%4)*7.4,y2+4+(i//4)*7,-.02),.05,C[3],seg=12,wob=.3,ws=2)
        n=len(ds)
        for i,(L,sp) in enumerate(ds):
            k=i-(n-1)/2; p=W(x+k*7,y2+20); q=W(x+k*sp,y2+18+L); seg=[0,.42,.72,.9,1] if L>60 else [0,.45,.8,1]
            for u,v in zip(seg,seg[1:]): hu(p.lerp(q,u+.015),p.lerp(q,v-.015),c*.62/100,C[4])
    M(292,120,100,6,[[58,17],[84,13],[92,12],[86,13],[72,14]],9); M(396,92,104,6,[[66,9],[84,9],[84,9],[66,9]],9); M(510,74,104,3.4,[[40,24],[170,30],[190,28],[180,26],[160,24]],6); M(618,54,48,8,[[70,13],[118,12],[136,12],[116,12],[76,13]],14)
@sc
def sintesis():
    reset(); box(W(451,120,.9),(4.14,.2,1.9),mat('#d9c8f3',bump=.3,bs=5,col2='#c9b4ec',cs=2),.1); e=mat('#8a62c4',bump=.4,bs=16)
    for dy in (0,11):
        ribbon([W(244+i*18.6,204+dy+3.6*i-.1*i*i,0) for i in range(11)],-.3,1,.055,e); ribbon([W(476+i*18.2,239+dy-1.0*i-.24*i*i,0) for i in range(11)],-.3,1,.055,e)
    A,B,R=mat('#3f7fc4',bump=.2),mat('#8a62c4',bump=.2),mat('#d8404e',bump=.2); f=lambda i:i*.36
    for k,m in ((0,A),(2.6,B)): tube([W(250+i*6.8,102+17*math.cos(f(i)+k),.17*math.sin(f(i)+k)) for i in range(60)],.036,m)
    for i in range(0,60,2):
        a,b=[W(250+i*6.8,102+17*math.cos(f(i)+k),.17*math.sin(f(i)+k)) for k in (0,2.6)]; cyl(a,b,.02,mat(('#f4c84a','#6cbf5c','#7fc0ea','#dc4a55')[i//2%4],bump=0),seg=8)
    blob(W(430,104,-.05),(.5,.42,.4),mat('#f2bf3f',bump=.6,bs=7,col2='#e0a52a',cs=3),wob=.35,ws=2,seg=40)
    tube([W(452,126,-.2),W(478,150,-.2),W(470,180,-.15),W(456,214,-.1),W(452,246,-.05),W(440,276,.2),W(430,310,.7)],.036,R)
    blob(W(450,316,.75),(.98,.55,.6),mat('#7fcdc6',bump=.7,bs=7,col2='#5cb5ae',cs=3),wob=.3,ws=2.2,seg=56); blob(W(450,398,.25),(1.0,.55,.26),mat('#2f9c94',bump=.7,bs=7,col2='#23857e',cs=3),wob=.3,ws=2.4,seg=56)
    tube([W(262+i*10,373+2*math.sin(i*.8),-.3) for i in range(39)],.045,R); co=['#f4c84a','#6cbf5c','#7fc0ea','#ec7f3e']
    for i in range(39): cyl(W(264+i*9.8,371,-.3),W(264+i*9.8,360,-.3),.026,mat(co[(i*7)%4],bump=0),seg=8)
    g=mat('#3f8f4f',bump=.3)
    for x in (426,474): tube([W(x-9,356,-.3),W(x-8,344,-.3),W(x-3,334,-.3),W(x-14,326,-.32),W(x-20,318,-.3),W(x-12,312,-.28),W(x-3,320,-.3),W(x-1,306,-.3)],.04,g); tube([W(x+9,356,-.3),W(x+8,344,-.3),W(x+3,334,-.3),W(x+14,326,-.32),W(x+20,318,-.3),W(x+12,312,-.28),W(x+4,320,-.3),W(x+2,306,-.3)],.04,g); tube([W(x-9,356,-.3),W(x,360,-.3),W(x+9,356,-.3)],.04,g)
    for (x,y),c in zip([(474,297),(426,297),(404,286),(384,271),(360,262),(334,258),(310,266),(290,282)],['#ec7f3e','#ee8fae','#f4c84a','#ec7f3e','#7fc0ea','#ee8fae','#6cbf5c','#f4c84a']): blob(W(x,y,-.32),.115,mat(c,bump=.3,bs=12),seg=16)
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time(); S[n](); render(n); print('OK',n,round(time.time()-t),flush=True)
