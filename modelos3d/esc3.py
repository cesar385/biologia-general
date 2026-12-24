import sys,time; sys.path.insert(0,'.')
from esc2 import *
import esc2
def flecha(a,b,c='#8f88a3',r=.028,d=0):
    A,B=W(*a,d),W(*b,d); m=mat(c,bump=0,sss=0); cyl(A,B,r,m); cyl(B,B+(B-A).normalized()*r*5.5,r*2.8,m,.002)
# ---- EJE IV
@sc
def aguamol():
    reset(); C=[(450,250,90),(322,130,30),(590,140,200),(330,390,150),(580,390,-20)]; H={}
    for i,(x,y,a) in enumerate(C):
        at=[('O',x,y,0)]
        for k,s in enumerate((-52,52)): q=math.radians(a+s); at.append(('H',x+46*math.cos(q),y+46*math.sin(q),0)); H[i,k]=at[-1][1:3]
        bolas(at,[(0,1),(0,2)],1,.3)
    def pte(p,q):
        A,B=W(*p),W(*q); [dots([A.lerp(B,t)],.032,mat('#5b3aa0',bump=0)) for t in (.28,.4,.52,.64,.76)]
    pte(H[0,0],C[4][:2]); pte(H[0,1],C[3][:2]); pte(H[1,0],C[0][:2]) if 0 else None
    for i in (1,2):
        k=min((0,1),key=lambda k:math.hypot(H[i,k][0]-450,H[i,k][1]-250)); pte(H[i,k],(450,250))
@sc
def biomol():
    reset(); g=[('O',352,70,-.05)]+[('C',330,130,.1),('C',286,146,-.05),('C',258,112,.1),('C',276,68,-.05),('C',318,50,.1)]
    g=[('C',300+42*math.cos(k*1.047),110+36*math.sin(k*1.047),.1*(-1)**k) for k in range(1,6)]+[('O',342,110,.1)]
    b=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)]; at=list(g)
    for k in range(4): c=at[k]; dx,dy=c[1]-300,c[2]-110; at.append(('O',300+dx*1.72,110+dy*1.72,c[3])); b.append((k,len(at)-1)); at.append(('H',300+dx*2.0,110+dy*2.2,c[3])); b.append((len(at)-2,len(at)-1))
    c=at[4]; at.append(('C',c[1]+22,c[2]-34,c[3])); b.append((4,len(at)-1)); at.append(('O',c[1]+58,c[2]-36,c[3])); b.append((len(at)-2,len(at)-1)); bolas(at,b,.8,.17)
    a=[('N',500,110,0),('C',545,130,0),('C',592,106,0),('O',596,62,0),('O',632,132,0),('H',470,130,0),('H',494,76,0),('H',530,166,-.15),('H',560,166,.15),('H',655,116,0)]; bolas(a,[(0,1),(1,2),(2,3),(2,4),(0,5),(0,6),(1,7),(1,8),(4,9)],.8,.17)
    at=[];b=[]
    for k in range(13):
        x,y=278+k*24,226+(9 if k%2 else -9); at.append(('C',x,y,0)); 
        if k: b.append((3*(k-1) if k>1 else 0,len(at)-1))
        s=1 if k%2 else -1; at.append(('H',x-3,y+s*21,-.12)); b.append((3*k,len(at)-1)); at.append(('H',x+3,y+s*21,.12)); b.append((3*k,len(at)-1))
    n=len(at); at+=[('C',590,217,0),('O',606,190,0),('O',614,238,0),('H',636,232,0)]; b+=[(36,n),(n,n+1),(n,n+2),(n+2,n+3)]; bolas(at,b,.62,.15)
    P=[('P',290,400,0),('O',262,378,0),('O',268,430,0),('O',310,368,0),('O',322,418,0),('C',356,402,0),('C',392,412,.05),('O',416,382,0),('C',446,396,.05),('C',438,432,-.05),('C',402,440,0),('O',394,470,0),('N',484,380,0),('C',508,408,0),('N',546,404,0),('C',560,372,0),('C',536,344,0),('C',498,350,0),('N',480,322,0),('C',502,298+6,0),('N',532,314,0),('N',600,366,0)]
    P=[(e,x,y+16,d) for e,x,y,d in P]; bolas(P,[(0,1),(0,2),(0,3),(0,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,10),(10,6),(10,11),(8,12),(12,13),(13,14),(14,15),(15,16),(16,17),(17,12),(17,18),(18,19),(19,20),(20,16),(15,21)],.75,.16)
@sc
def cubos():
    reset(22); m=mat('#ee8fae',bump=.1,coat=.5); 
    def cub(x,y,n,L,gap):
        q=L/n
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if n>2 and 0<i<n-1 and 0<j<n-1 and 0<k<n-1: continue
                    c=W(x,y)+Matrix.Rotation(.6,3,'Z')@Vector(((i-(n-1)/2)*(q+gap),(j-(n-1)/2)*(q+gap),(k-(n-1)/2)*(q+gap))); o=box(c,(q,q,q),m,q*.07); o.rotation_euler=(0,0,.6)
    cub(306,235,1,.86,0); cub(446,235,2,.86,.07); cub(588,235,4,.8,.055)
@sc
def nucleo3():
    reset(); o=blob(W(440,265),1.75,mat('#a98add',bump=.4,bs=7,col2='#9474cf'),cut=0,seg=64); solid(o,.06,-1); o=blob(W(440,265,.0),1.6,mat('#b99be6',bump=.4,bs=7,col2='#a285d6'),cut=0,seg=64); solid(o,.06,-1)
    blob(W(440,265,.05),1.53,mat('#e2d5f5',sss=.5,bump=.2,bs=4,col2='#d3c1ee',cs=2),cut=0,seg=48)
    for a in range(12):
        t=a*.5236+.26; c=W(440,265,-.02)+Vector((1.65*math.cos(t),0,1.65*math.sin(t))); n=Vector((math.cos(t),0,math.sin(t))); cyl(c-n*.13,c+n*.13,.1,mat('#f2bf3f',bump=.3),bv=.03); cyl(c-n*.16,c+n*.16,.045,mat('#3b1d73',bump=0))
    random.seed(4)
    for k in range(16):
        a=R(0,6.28); q=R(.5,1.3); P=[]
        for _ in range(9): a+=R(-.2,.55); q=max(.5,min(1.36,q+R(-.22,.22))); P.append(W(440,265,R(-.05,.4))+Vector((q*math.cos(a),0,q*math.sin(a))))
        tube(P,.03,mat('#4b2a91' if k%2 else '#6a44b0',bump=.3,bs=20),res=3)
    blob(W(420,250,-.05),.44,mat('#2f1766',bump=1,bs=16,col2='#452586'),wob=.2,ws=3); dots([W(420,250,-.42)+Vector((R(-.3,.3),0,R(-.3,.3))) for _ in range(14)],.03,mat('#8a62c4',bump=0))
    for k in range(3):
        r=196+k*17; ribbon([W(440+(r+2.5*math.sin(i*1.2))*math.cos(math.radians(a)),265+(r+2.5*math.sin(i*1.2))*math.sin(math.radians(a)),0) for i,a in enumerate(range(-42-k*4,30+k*3,3))],-.2,.4,.05,mat('#3f7fc4',bump=.1)); dots([W(440+(r+5)*math.cos(math.radians(a)),265+(r+5)*math.sin(math.radians(a)),-.15) for a in range(-42,30,4)],.024,mat('#3b1d73',bump=0))
@sc
def endomem():
    reset(); 
    o=blob(W(250,120),(.95,.6,.95),mat('#a98add',bump=.4,bs=7),cut=0,seg=48); solid(o,.07,-1); blob(W(250,120,.05),(.86,.5,.86),mat('#d9c8f0',sss=.5),cut=0); blob(W(268,120,-.05),.25,mat('#2f1766',bump=.8,bs=18),wob=.15)
    rb=mat('#3b1d73',bump=0)
    for k in range(5):
        x=362+k*20; pts=[W(x+5*math.sin(i*.6+k),50+i*8,0) for i in range(20)]; ribbon(pts,-.25,.4,.075,mat('#5b9bd8' if k%2 else '#3f7fc4',bump=.15)); dots([W(x+7+5*math.sin(i*.6+k),50+i*8,-.2) for i in range(0,20,2)],.028,rb)
    v=mat('#f2a5bd',bump=.2,coat=.5); dots([W(478,150,-.1),W(496,186,-.1),W(470,204,-.05)],.1,v)
    for i in range(6):
        w=62-i*5; pts=[W(520+w*u,236+i*17+15*(1-u*u),0) for u in [k/10-1 for k in range(21)]]; ribbon(pts,-.28,.35,.08,mat('#f3bd3c' if i%2 else '#e39a1e',bump=.2)); [dots([W(520+u*w,236+i*17,q) for q in (-.2,.05,.25)],.065,mat('#f3bd3c',bump=.2)) for u in (-1,1)]
    dots([W(500,372,-.1),W(470,398,-.1),W(545,374,-.1)],.12,v); dots([W(590,350,-.1)],.17,mat('#d23a4a',bump=.6,bs=14))
    me=mat('#ee7f9f',bump=.4,bs=9,col2='#e26c90'); ribbon([W(244+i*8,462-10*math.exp(-((244+i*8-400)/30)**2)*0,0) for i in range(24)]+[W(434,452),W(428,436),W(436,422)],-.4,.6,.1,me); ribbon([W(500,422),W(508,436),W(502,452)]+[W(512+i*8,462) for i in range(19)],-.4,.6,.1,me)
    pr=mat('#7dbb4f',bump=.4); dots([W(454,436,-.2),W(480,444,-.2),W(466,462,-.2),W(446,480,-.2),W(488,484,-.2),W(470,496,-.2)],.055,pr); dots([W(478,150,-.2),W(496,186,-.2),W(500,372,-.23),W(470,398,-.23)],.035,pr)
    for a,b in (((446,120),(462,134)),((500,206),(508,222)),((510,352),(505,358)),((466,412),(467,424))): flecha(a,b,r=.018,d=-.3)
@sc
def citoesq():
    reset(); A,B=mat('#3aa39d',bump=.3,bs=20),mat('#7fd0c8',bump=.3,bs=20)
    for i in range(27):
        for k in range(13): a=k*6.2832/13; dots([W(262+i*14.5+k*1.6,110)+Vector((0,.42*math.cos(a),.42*math.sin(a)))],.105,A if i%2 else B)
    c1,c2=mat('#d8404e',bump=.3,bs=20),mat('#ee8f8a',bump=.3,bs=20)
    for i in range(36):
        for k in (0,1): a=i*.42+k*math.pi; dots([W(258+i*11.2+k*5,265)+Vector((0,.12*math.cos(a),.13*math.sin(a)))],.105,c1 if k else c2)
    for k in range(8):
        a0=k*.785; tube([W(256+i*8,410)+Vector((0,.17*math.cos(a0+i*.16),.17*math.sin(a0+i*.16))) for i in range(50)],.075,mat('#8a62c4' if k%2 else '#a98add',bump=.4,bs=25),res=4)
@sc
def enzsus():
    reset(); E=mat('#8a62c4',bump=.5,bs=6,col2='#7650b4'); s1,s2=mat('#f2bf3f',bump=.2),mat('#ec7f3e',bump=.2)
    def enz(x,y,ab=0):
        o=blob(W(x,y),(.62,.5,.6),E,wob=.25,ws=1.8,seg=48); c=[blob(W(x+q,y-44,-.12),(.2,.5,.26),mat('#ffffff')) for q in (-15,15)]
        for k in c: b=o.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=k; k.hide_render=True
    def sus(x,y,j=1): 
        q=15 if j else 24; blob(W(x-q,y,-.15),(.18,.3,.23),s1); blob(W(x+q,y,-.15),(.18,.3,.23),s2); 
        if j: cyl(W(x-8,y,-.2),W(x+8,y,-.2),.075,mat('#d8404e',bump=0))
    enz(312,210); sus(312,96); enz(450,210); sus(450,168); enz(590,210); sus(590,92,0)
    flecha((312,128),(312,146),d=-.2); flecha((370,215),(384,215)); flecha((508,215),(522,215)); flecha((572,142),(566,126),d=-.2); flecha((608,142),(614,126),d=-.2)
@sc
def atp():
    reset(); 
    P=[('N',276,300,0),('C',300,334,0),('N',342,330,0),('C',356,294,0),('C',330,262,0),('C',290,266,0),('N',318,222,0),('C',282,206,0),('N',262,232,0),('N',398,286,0)]
    P=[('N',258,150,0),('C',282,120,0),('C',320,128,0),('C',332,166,0),('N',306,192,0),('C',270,186,0),('N',348,100,0),('C',378,120,0),('N',368,158,0),('N',272,82,0)]
    b=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(2,6),(6,7),(7,8),(8,3),(1,9)]
    P+=[('C',392,212,0),('O',428,234,0),('C',416,272,0),('C',376,280,.05),('C',360,240,-.05),('O',364,316,0),('O',322,244,0),('C',446,300,0)]; b+=[(8,10),(10,11),(11,12),(12,13),(13,14),(14,10),(13,15),(14,16),(12,17)]
    n=len(P); 
    P+=[('O',450,340,0),('P',482,366,0),('O',462,400,0),('O',508,336,0),('O',516,392,0),('P',552,372,0),('O',544,332,0),('O',560,412,0),('O',590,352,0),('P',620,378,0),('O',646,350,0),('O',604,414,0),('O',644,410,0)]
    b+=[(17,n),(n,n+1),(n+1,n+2),(n+1,n+3),(n+1,n+4),(n+4,n+5),(n+5,n+6),(n+5,n+7),(n+5,n+8),(n+8,n+9),(n+9,n+10),(n+9,n+11),(n+9,n+12)]; bolas(P,b,1,.17)
@sc
def cadena():
    reset(); H=mat('#ec9a5e',bump=.15,coat=.5); T=mat('#f0b445',bump=0)
    def oc(x): return any(abs(x-c)<w for c,w in ((290,29),(366,29),(442,29),(578,30)))
    for r in range(4):
        for i in range(40):
            x=246+i*10.6+(r%2)*5
            if x>656 or oc(x): continue
            for y,s in ((192,1),(248,-1)): dots([W(x,y,r*.12-.1)],.056,H); r<2 and tube([W(x,y+s*4,r*.12-.1),W(x+R(-2,2),y+s*26,r*.12-.1)],.017,T,res=2)
    for x,c,d in ((290,'#8a62c4','#7650b4'),(366,'#3aa39d','#2c8a86'),(442,'#3f7fc4','#3370b2')): blob(W(x,220),(.3,.32,.5),mat(c,bump=.6,bs=8,col2=d),wob=.35,ws=2.2,seg=40)
    g=mat('#6cbf5c',bump=.5,bs=9,col2='#58a64a'); 
    for k in range(9): a=k*.698; cyl(W(578+20*math.cos(a),186,.2*math.sin(a)),W(578+20*math.cos(a),250,.2*math.sin(a)),.065,g,bv=.05)
    cyl(W(578,250),W(578,274),.06,g)
    for k in range(6): a=k*1.047; blob(W(578+22*math.cos(a),292,.22*math.sin(a)),(.2,.2,.24),mat('#8fd07e' if k%2 else '#5aa94c',bump=.5,bs=9),wob=.2,seg=20)
    h=mat('#d8404e',bump=0,coat=1); dots([W(x+R(-6,6),y+R(-6,6),R(-.3,.2)) for x,y in ((318,60),(345,86),(392,58),(420,92),(470,62),(500,96),(530,64),(560,90),(612,60),(630,100),(270,90),(640,140),(520,140),(300,400),(470,430),(610,430))],.06,h)
    for x in (290,366,442): flecha((x,166),(x,124),'#d8404e',.032,-.35)
    flecha((578,116),(578,170),'#d8404e',.032,-.35); e=mat('#ffe27a',bump=0); dots([W(x,y,-.42) for x,y in ((300,262),(318,244),(338,232),(366,226),(392,226),(418,230),(442,240))],.05,e)
    blob(W(268,318),(.24,.2,.17),mat('#f2bf3f',bump=.4),wob=.3); flecha((272,298),(284,276),r=.02); 
    bolas([('O',462,352,0),('H',444,366,0),('H',480,366,0)],[(0,1),(0,2)],1,.13); flecha((444,276),(454,322),r=.02); at=mat('#ec7f3e',bump=.2); [dots([W(x+k*12,384-k*3,0) for k in range(3)],.075,at) for x in (550,590)]; flecha((578,328),(578,358),r=.02)
@sc
def transporte():
    reset(14); H=mat('#ee7f9f',bump=.15,coat=.6); T=mat('#f0b445',bump=0); oc=lambda x:any(abs(x-c)<w for c,w in ((370,24),(455,28),(540,30),(625,34)))
    for r in range(5):
        for i in range(30):
            x=246+i*14.4+(r%2)*7
            if x>662 or oc(x): continue
            for y,s in ((206,1),(258,-1)): dots([W(x,y,r*.15-.1)],.075,H); r<2 and [tube([W(x+q,y+s*5,r*.15-.1),W(x+q+R(-2,2),y+s*25,r*.15-.1)],.018,T,res=2) for q in (-3,3)]
    v=mat('#8a62c4',bump=.5,bs=9,col2='#7650b4')
    for k in range(6): a=k*1.047+.5; cyl(W(370+15*math.cos(a),188,.1+.16*math.sin(a)),W(370+15*math.cos(a),274,.1+.16*math.sin(a)),.075,v,bv=.06)
    o=blob(W(455,232,.05),(.3,.3,.48),mat('#3aa39d',bump=.5,bs=8,col2='#2c8a86'),wob=.2,seg=48); k=blob(W(455,196,-.1),(.13,.4,.26),v); b=o.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=k; k.hide_render=True
    blob(W(540,234,.05),(.31,.3,.52),mat('#5fae4f',bump=.6,bs=8,col2='#438f3c'),wob=.35,ws=2,seg=40)
    ribbon([W(596,206),W(600,226),W(608,248),W(625,258),W(642,248),W(650,226),W(654,206)],-.15,.5,.13,H); o=blob(W(625,330),.23,H,cut=0,seg=28); solid(o,.09,-1)
    def b_(x,n,y,c,r=.055): 
        for i in range(n): dots([W(x-20+(i%3)*19,y+(i//3)*17,R(-.15,.1))],r,mat(c,bump=0,coat=1))
    b_(285,9,110,'#3f7fc4'); b_(285,2,310,'#3f7fc4'); b_(370,9,110,'#ec7f3e'); b_(370,2,310,'#ec7f3e'); b_(455,9,110,'#d8404e',.07); b_(455,2,310,'#d8404e',.07); dots([W(455,196,-.2)],.08,mat('#d8404e',bump=0,coat=1)); b_(540,9,110,'#8fd07e'); b_(540,2,320,'#8fd07e')
    dots([W(625,232,-.2),W(625,330,-.05)],.09,mat('#5b3aa0',bump=.4)); dots([W(568+k*9,300-k*4,-.2) for k in range(3)],.06,mat('#f2bf3f',bump=.1))
    for x in (285,370): flecha((x,174),(x,282),'#3a3550',.024,-.45)
    flecha((455,278),(455,300),'#3a3550',.024,-.45); flecha((540,294),(540,172),'#3a3550',.024,-.55)
@sc
def replica():
    reset(); A,B=mat('#3f7fc4',bump=.25,bs=20),mat('#d8404e',bump=.25,bs=20); co=['#f4c84a','#6cbf5c','#7fc0ea','#ee8f8a']
    def rung(p,q,i): cyl(p,q,.022,mat(co[i%4],bump=0),seg=10)
    for k in (0,math.pi): tube([W(244+i*5,256+16*math.cos(i*.33+k),.16*math.sin(i*.33+k)) for i in range(30)],.05,A)
    for i in range(1,29,2): rung(W(244+i*5,256+16*math.cos(i*.33),.16*math.sin(i*.33)),W(244+i*5,256-16*math.cos(i*.33),-.16*math.sin(i*.33)),i)
    def bez(p,t): u=1-t; return tuple(u**3*p[0][j]+3*u*u*t*p[1][j]+3*u*t*t*p[2][j]+t**3*p[3][j] for j in (0,1))
    up=[(404,250),(450,232),(478,120),(656,96)]; dn=[(404,262),(450,280),(478,392),(656,416)]
    for p in (up,dn): tube([W(*bez(p,i/24)) for i in range(25)],.055,A)
    nu=lambda t:(bez(up,t)[0]+9*(1-t)+4,bez(up,t)[1]+36); nd=lambda t:(bez(dn,t)[0]+9*(1-t)+4,bez(dn,t)[1]-36)
    tube([W(*nu(.42+.58*i/20)) for i in range(21)],.055,B)
    for i in range(3,25): 
        t=i/24
        if t>.45: rung(W(*bez(up,t)),W(*nu(t)),i)
        else: a=bez(up,t); rung(W(*a),W(a[0]+3,a[1]+17),i)
        a=bez(dn,t); seg=any(u<=t<=v for u,v in ((.3,.55),(.6,.8),(.85,1))); rung(W(*a),W(*nd(t)) if seg else W(a[0]+3,a[1]-17),i+1)
    for u,v in ((.3,.55),(.6,.8),(.85,1)): tube([W(*nd(u+(v-u)*i/8)) for i in range(9)],.055,B); tube([W(*nd(u+.045*i/3)) for i in range(4)],.068,mat('#ec7f3e',bump=.2))
    y=mat('#f2bf3f',bump=.5,bs=9,col2='#e5a92c')
    for k in range(6): a=k*1.047; blob(W(404,256)+Vector((.04*math.sin(a),.22*math.cos(a),.22*math.sin(a))),(.24,.17,.17),y,wob=.25,seg=24)
    x,z=nu(.4); blob(W(x,z-14),(.3,.26,.27),mat('#6cbf5c',bump=.6,bs=8,col2='#52a045'),wob=.4,ws=2,seg=40); x,z=nd(.575); blob(W(x,z+8,-.05),(.17,.17,.16),mat('#8a62c4',bump=.6,bs=9),wob=.4,ws=2,seg=30)
@sc
def hojacorte():
    reset(12); ep=mat('#dff0cf',rough=.15,bump=.1,coat=1,trans=.25); cl=mat('#3f9a45',bump=.3,bs=20,col2='#2f8038'); pa=mat('#a9d98f',rough=.2,bump=.15,trans=.3,coat=.8)
    box(W(450,82,.2),(4.1,1.3,.07),mat('#f5e7a8',rough=.08,bump=.05,coat=1),.03); box(W(450,470,.2),(4.1,1.3,.05),mat('#f5e7a8',rough=.08,bump=.05,coat=1),.02) if 0 else None
    for d in (-.2,.45): 
        for i in range(8): box(W(271+i*51,108,d),(.5,.62,.36),ep,.12)
    def cel(x,y,rx,rz,d,rot=0,n=9): 
        blob(W(x,y,d),(rx,.24,rz),pa,sup=2.6,seg=28,rot=rot); 
        for k in range(n): a=k*6.283/n; c=Vector((rx*.86*math.cos(a),-.17,rz*.88*math.sin(a))); blob(W(x,y,d)+c,(.06,.04,.045),cl,seg=10)
    for d in (.4,-.15): [cel(262+i*27+(6 if d>0 else 0),182,.125,.52,d,0,10) for i in range(15)]
    random.seed(5)
    for d in (.4,-.1):
        for x,y in ((268,268),(312,292),(356,262),(276,330),(330,346),(560,262),(604,290),(642,262),(590,340),(636,346),(300,392),(360,402),(548,400),(610,398)): cel(x+R(-5,5)+(d>0)*18,y+R(-4,4),R(.2,.27),R(.17,.23),d,R(-.6,.6),8)
    b=mat('#8fc47a',bump=.2); 
    for k in range(16): a=k*.3927; dots([W(456+58*math.cos(a),322+56*math.sin(a),0)],.125,b)
    for x,y,r in ((436,300,.13),(458,292,.15),(482,302,.12),(446,322,.11),(472,322,.12)): o=cyl(W(x,y,-.15),W(x,y,.4),r,mat('#d8604e',bump=.2)); cyl(W(x,y,-.17),W(x,y,.3),r*.68,mat('#5a1f22',bump=0))
    [cyl(W(x,y,-.15),W(x,y,.4),.075,mat('#5da9dc',bump=.2)) for x,y in ((430,346),(448,350),(466,350),(484,344),(440,362),(474,362))]
    for d in (-.2,.45):
        for i in range(8):
            if i==2: continue
            box(W(271+i*51,440,d),(.5,.62,.3),ep,.11)
    for s in (-1,1): tube([W(373+s*6,424,-.35),W(373+s*17,440,-.35),W(373+s*6,456,-.35)],.1,mat('#5fae4f',bump=.2),radii=[.8,1.15,.8]); dots([W(373+s*17,432,-.46),W(373+s*17,448,-.46)],.04,cl)
@sc
def entrecruz():
    reset(); r,a='#d8404e','#3f7fc4'
    def ct(P,cols): 
        T0=[W(*p) for p in P]; n=len(cols)
        for k,(c,u,v) in enumerate(cols):
            Q=[]; N=260
            for i in range(int(N*u),int(N*v)+2):
                t=min(1,i/N)*(len(T0)-1); j=min(int(t),len(T0)-2); f=t-j; p0,p1,p2,p3=[T0[max(0,min(len(T0)-1,j+o))] for o in (-1,0,1,2)]; h=.5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3); Q.append(h+Vector((.05*math.cos(i*.75),.05*math.sin(i*.75),0)))
            tube(Q,.062,mat(c,bump=.4,bs=22),res=4)
    def par(x,modo):
        L=[(x-34,70),(x-30,150),(x-28,215),(x-30,300),(x-34,400)]; Rr=[(2*x-p,q) for p,q in L]
        ct(L,[(r,0,1)]); ct(Rr,[(a,0,1)])
        if modo==0: ct([(x-12,70),(x-15,150),(x-18,215),(x-15,300),(x-12,400)],[(r,0,1)]); ct([(x+12,70),(x+15,150),(x+18,215),(x+15,300),(x+12,400)],[(a,0,1)])
        if modo==1: ct([(x-12,70),(x-15,150),(x-18,215),(x-13,265),(x+13,330),(x+13,400)],[(r,0,1)]); ct([(x+12,70),(x+15,150),(x+18,215),(x+13,265),(x-13,330),(x-13,400)],[(a,0,1)])
        if modo==2: ct([(x-12,70),(x-15,150),(x-18,215),(x-15,300),(x-12,400)],[(r,0,.74),(a,.74,1)]); ct([(x+12,70),(x+15,150),(x+18,215),(x+15,300),(x+12,400)],[(a,0,.74),(r,.74,1)])
        dots([W(x-23,215,-.05),W(x+23,215,-.05)],.15,mat('#2f1766',bump=.5))
    par(300,0); par(450,1); par(600,2); flecha((366,235),(380,235)); flecha((516,235),(530,235))
# ---- EJE V
@sc
def estolon():
    reset(14); tierra(240,660,335,120); ro=mat('#c0503f',bump=.2); ra=mat('#f0e3c6',bump=.2)
    def mata(x,s,fr):
        for i in range(int(7*s)+3):
            a=i*2.4; t=W(x,334,-.2); e=t+Vector((.55*s*math.cos(a),.35*s*math.sin(a),R(.75,1.0)*s)); tube([t,t.lerp(e,.5)+Vector((0,0,.12*s)),e],.02*s+.006,VE())
            for k in (-1,0,1): hoja(e,(math.cos(a)+k*.9*-math.sin(a),math.sin(a)*.6+k*.9*math.cos(a)*.6,.12),.36*s,.14*s,VO() if i%2 else VE(),(0,-.5,-1))
        for i in range(int(9*s)): q=R(-.9,.9); tube([W(x,336,-.53),W(x+q*22*s,336+40*s,-.55),W(x+q*34*s,336+R(60,95)*s,-.56)],.02,ra,radii=[1,.7,.15],res=3)
        for p,q in fr: tube([W(x,325,-.4),W(x+p*.6,285-q*.1,-.6),W(x+p,300+q,-.65)],.014,VE()); c=W(x+p,318+q,-.65); blob(c,(.13,.12,.17),mat('#d8303c',bump=.3,bs=22,coat=.8),wob=.1); dots([c+Vector((.11*math.sin(t)*math.cos(u),-.11*math.sin(u) if math.sin(u)>0 else -.02,.15*math.cos(t))) for t in (.7,1.3,1.9) for u in (.6,1.5,2.4)],.012,mat('#f7e07a',bump=0))
    mata(315,1.05,((-38,0),(36,-6))); mata(490,.75,()); mata(610,.5,())
    tube([W(322,330,-.3),W(370,300,-.45),(W(430,306,-.4)),W(488,332,-.3)],.035,ro); tube([W(494,330,-.3),W(530,306,-.42),W(575,312,-.4),W(609,333,-.3)],.03,ro)
@sc
def distrib():
    reset(38); random.seed(8)
    for x,m in ((302,0),(450,1),(598,2)):
        box(W(x,235,0),(1.36,1.9,.2),mat('#b9a06a',bump=.8,bs=8,sss=0,col2='#8fae5c',cs=3),.06); P=[]
        if m==0:
            while len(P)<14: p=(R(-.55,.55),R(-.8,.8)); (all(math.hypot(p[0]-q[0],p[1]-q[1])>.17 for q in P)) and P.append(p)
        if m==1: 
            for cx,cy in ((-.3,.5),(.32,.05),(-.22,-.55)):
                n=0
                while n<5: p=(cx+R(-.24,.24),cy+R(-.24,.24)); q=all(math.hypot(p[0]-t[0],p[1]-t[1])>.13 for t in P); P+= [p] if q else []; n+=q
        if m==2: P=[(-.48+.48*i,-.75+.375*j) for i in range(3) for j in range(5)]
        for a,b in P:
            c=W(x,225,b)+Vector((a,0,0)); cyl(c,c+Vector((0,0,.12)),.02,TI()); blob(c+Vector((0,0,.21)),R(.1,.12),VO(),wob=.4,ws=5,seg=12)
@sc
def nodulos():
    reset(); ra=mat('#eadcbb',bump=.5,bs=14,col2='#dbc796'); no=mat('#e6a58e',bump=.6,bs=12,col2='#d98b74')
    planta(330,150,115,8,0,1.3); tierra(240,430,150,340,.3,1.2,'#7a5238','#5f3e29'); tube([W(330,146),W(332,240),W(326,340),W(330,470)],.1,ra,radii=[1.2,1,.7,.2]); random.seed(3)
    for i in range(11):
        y=175+i*24; s=(-1)**i; P=[W(331,y),W(331+s*R(28,40),y+R(12,22),-.05),W(331+s*R(60,84),y+R(30,50),-.05)]; tube(P,.045,ra,radii=[1,.7,.25],res=4); 
        for t in (.35,.7): q=P[0].lerp(P[1],t) if R(0,1)<.5 else P[1].lerp(P[2],t); blob(q+Vector((0,-.05,-.05)),R(.07,.12),no,wob=.15,seg=16)
    o=blob(W(562,200),(.92,.5,.92),no,cut=0,seg=48,wob=.05); solid(o,.08,-1); blob(W(562,200,.05),(.83,.42,.83),mat('#f3c6b4',sss=.5,bump=.2,bs=5),cut=0,seg=40)
    for i in range(19): 
        q=.68*math.sqrt((i+.5)/19); a=i*2.4; c=W(562,200,.05)+Vector((q*math.cos(a),0,q*math.sin(a))); k=blob(c,.155,mat('#fbe3d8',bump=.1),cut=0,seg=16); solid(k,.02,-1)
        for _ in range(4): b=R(0,3.14); d=Vector((math.cos(b),0,math.sin(b)))*.035; e=c+Vector((R(-.07,.07),0,R(-.07,.07))); cyl(e-d,e+d,.024,mat('#7650b4',bump=0),seg=10,bv=.02)
    cyl(W(376,222,-.1),W(478,204,-.1),.012,mat('#8f88a3',bump=0)); hi=mat('#f2bf3f',bump=.2); 
    tube([W(500,400),W(560,404),W(655,396)],.2,ra); random.seed(6)
    for i in range(20): x=R(505,650); s=random.choice((-1,1)); tube([W(x+R(-20,20),400,-.22),W(x+R(-20,20),400+s*22,-.24),W(x+R(-30,30),400+s*R(36,52),-.2),W(x+R(-45,45),400+s*R(56,82),-.1)],.017,hi,res=3)
    dots([W(R(505,650),400+R(-18,18),-.22) for _ in range(12)],.05,hi)
@sc
def piramide():
    reset(15); C=[('#d8404e',35,122),('#ec7f3e',132,226),('#f2c64a',236,336),('#6cbf5c',346,444)]
    for k,(c,y0,y1) in enumerate(C):
        w=lambda y:(y-26)*.49/100
        bm=bmesh.new(); V=[[bm.verts.new((sx*w(y),sy*w(y)*.55+.2,(260-y)/100)) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))] for y in (y0,y1)]
        for i in range(4): bm.faces.new((V[0][i],V[0][(i+1)%4],V[1][(i+1)%4],V[1][i]))
        bm.faces.new(V[0][::-1]); bm.faces.new(V[1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('p'); bm.to_mesh(me); bev(link(me,mat(c,bump=.15,bs=6,coat=.6)),.04,4)
@sc
def agua():
    reset(14); 
    def alt(x,d): 
        m=1.9*math.exp(-(((x-320)/52)**2))*math.exp(-((d-.5)/.7)**2)+.55*math.exp(-(((x-258)/40)**2))*math.exp(-((d-.9)/.6)**2); base=.35-.0046*max(0,x-400) if x>400 else .35
        return base+m*(1+.25*noise.noise(Vector((x*.05,d*4,1))))+.05*noise.noise(Vector((x*.12,d*8,3)))
    bm=bmesh.new(); N,M=130,44; T0=[[bm.verts.new(((x-450)/100,d,alt(x,d))) for d in [-.8+2.2*j/M for j in range(M+1)]] for x in [240+420*i/N for i in range(N+1)]]
    for i in range(N): 
        for j in range(M): bm.faces.new((T0[i][j],T0[i+1][j],T0[i+1][j+1],T0[i][j+1]))
    f=[bm.verts.new((v[0].co.x,-.8,-2.0)) for v in T0]; [bm.faces.new((f[i],f[i+1],T0[i+1][0],T0[i][0])) for i in range(N)]
    me=bpy.data.meshes.new('t'); bm.to_mesh(me); m=mat('#a98a5e',bump=.8,bs=10,sss=0,coat=0,rough=.95,col2='#8fa85c',cs=2); o=link(me,m); w=mat('#ffffff',bump=.3,sss=.2); g=mat('#b98f62',bump=.8,bs=9,sss=0,coat=0,rough=.95,col2='#a37a50',cs=3); me.materials.append(w); me.materials.append(g); me.materials.append(mat('#8f8378',bump=1,bs=9,sss=0,coat=0,rough=.95))
    for p in me.polygons: c=p.center; p.material_index=1 if c.z>1.62+.12*noise.noise(Vector((c.x*6,c.y*6,0))) else 3 if c.z>.85 else 2 if abs(p.normal.y)>.9 and c.z<alt(c.x*100+450,-.8)-.01 and c.y<-.79 else 0
    box(((560-450)/100+.05,.3,-.32),(1.98,2.19,.5),mat('#3f8fcf',rough=.04,bump=.35,bs=9,coat=1,trans=.35),.01); box((.0,-.81,-1.75),(4.18,.03,.48),mat('#5da9dc',rough=.1,bump=.2,coat=1),.005)
    nu=mat('#ffffff',bump=.1,sss=.6,coat=0,rough=.9); gr=mat('#cdd3df',bump=.1,sss=.6,coat=0,rough=.9)
    for cx,cy,mm in ((322,58,gr),(566,64,nu)): [blob(W(cx+R(-42,42),cy+R(-10,8),.4+R(-.2,.2)),R(.16,.27),mm,wob=.3,ws=3,seg=20) for _ in range(13)]
    [cyl(W(x,y,.0),W(x-4,y+13,.0),.011,mat('#3f7fc4',bump=0)) for x,y in [(R(288,356),R(84,122)) for _ in range(26)]]
    ri=mat('#4f9fdf',rough=.05,bump=.1,coat=1); tube([Vector(((x-450)/100,d,alt(x,d)+.015)) for x,d in ((330,-.1),(352,-.25),(376,-.15),(398,-.35),(424,-.25),(446,-.4),(470,-.3))],.05,ri,radii=[.4,.6,.8,1,1.1,1.3,1.5])
    [arbol((x),260-100*alt(x,d),s,'r',d) for x,d,s in ((432,.1,.55),(410,.5,.5),(448,.7,.5),(390,.15,.42),(268,-.5,.4),(290,-.6,.38))]
    flecha((602,276),(602,112),'#d8404e',.035,-.7); flecha((434,186),(434,118),'#3f8f4f',.032,-.7); flecha((506,58),(420,58),'#3a3550',.026,-.3); flecha((300,262),(300,392),'#3f6fb0',.04,-.86)
@sc
def tierra3():
    reset(8); c=W(440,262); 
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=6,radius=1.6)
    for v in bm.verts: n=noise.fractal(v.co*1.15+Vector((3,1,7)),.8,2.1,6); v.co*=1+max(0,n+.12)*.05
    g=[f for f in bm.faces if f.calc_center_median().x>0 and f.calc_center_median().z>0 and f.calc_center_median().y<0]; bmesh.ops.delete(bm,geom=g,context='FACES'); me=bpy.data.meshes.new('e'); bm.to_mesh(me); o=link(me,mat('#2f78bd',rough=.12,bump=.05,coat=1)); o.location=c; me.materials.append(mat('#5fa04a',bump=.6,bs=14,sss=0,coat=0,col2='#b59b5a',cs=3)); me.materials.append(mat('#f7f7fb',bump=.2))
    for p in me.polygons: q=p.center; p.material_index=2 if abs(q.z)>1.42 else 1 if q.length>1.605 else 0
    def capa(r,m,front=True):
        for ax in range(3):
            bm=bmesh.new(); n=40; r0,r1=r; V=[[bm.verts.new({0:(0,-q*math.cos(t),q*math.sin(t)),1:(q*math.cos(t),0,q*math.sin(t)),2:(q*math.cos(t),-q*math.sin(t),0)}[ax]) for t in [math.pi/2*i/n for i in range(n+1)]] for q in (max(r0,.001),r1)]
            for i in range(n): bm.faces.new((V[0][i],V[0][i+1],V[1][i+1],V[1][i]))
            me=bpy.data.meshes.new('c'); bm.to_mesh(me); o=link(me,m); o.location=c
    capa((1.5,1.6),mat('#7a5a40',bump=.5,sss=0)); capa((.88,1.5),mat('#d9572e',bump=.5,bs=6,col2='#c2441f',cs=3)); capa((.42,.88),mat('#f0952e',bump=.3,bs=6)); capa((0,.42),mat('#fbe08a',bump=.1))
    nu=mat('#ffffff',bump=.3,sss=.3,alpha=.9); random.seed(2)
    for _ in range(26):
        a,b=R(2,5.6),R(-1,1); p=Vector((math.cos(a)*math.cos(b),-abs(math.sin(a)*math.cos(b)),math.sin(b)))
        if p.x>-.05 and p.z>-.05: continue
        for k in range(4): q=(p+Vector((R(-.12,.12),0,R(-.04,.04)))).normalized(); o=blob(c+q*1.68,(.13,.13,.035),nu,wob=.5,ws=4,seg=10); o.rotation_euler=q.to_track_quat('Z','Y').to_euler()
    A=blob(c,1.86,mat('#9fd4f7',rough=.02,sss=0,bump=0,trans=1,ior=1.03,coat=0),seg=64)
@sc
def biomas():
    reset(28); random.seed(9)
    def base(x,y,a,b): box(W(x,y+12,0),(1.26,1.0,.26),mat(a,bump=.8,bs=9,sss=0,coat=0,rough=.9,col2=b,cs=4),.05)
    X=(302,450,598); Y1,Y2=140,365
    base(X[0],Y1,'#4f7f3a','#3a6a2e'); [arbol(X[0]+R(-48,48),Y1,R(.75,1.15),'r',R(-.35,.4)) for _ in range(11)]; pasto(X[0]-58,X[0]+58,Y1,50,.16,(-.45,.45),VO())
    base(X[1],Y1,'#c9b25e','#b59b48'); [arbol(X[1]+q,Y1,s,'s',d) for q,s,d in ((-28,1.15,.2),(30,.9,-.15))]; pasto(X[1]-58,X[1]+58,Y1,130,.18,(-.45,.45),mat('#d6b95a',bump=.1))
    base(X[2],Y1,'#e3bd7c','#d6aa64'); [blob(W(X[2]+q,Y1+2,d),(.42,.3,.17),mat('#e6c283',bump=.4,bs=12,sss=0,coat=0),wob=.1) for q,d in ((-22,.25),(28,.1))]
    for q,d,h in ((-34,-.2,62),(24,-.3,44)):
        x=X[2]+q; tube([W(x,Y1,d),W(x,Y1-h,d)],.075,VO(),smooth=False); dots([W(x,Y1-h,d)],.075,VO()); [tube([W(x,Y1-h*.45,d),W(x+s*16,Y1-h*.45,d),W(x+s*17,Y1-h*.78,d)],.05,VO()) for s in (-1,1)]
    base(X[0],Y2,'#8fae4c','#7d9c40'); pasto(X[0]-60,X[0]+60,Y2,330,.24,(-.47,.47)); dots([W(X[0]+R(-50,50),Y2-R(18,24),R(-.4,.4)) for _ in range(16)],.03,mat('#f2bf3f',bump=0))
    base(X[1],Y2,'#5f6f4a','#e8edf2'); [arbol(X[1]+R(-50,50),Y2,R(.7,1.0),'p',R(-.35,.4)) for _ in range(9)]
    base(X[2],Y2,'#dfe7ee','#8f9a72'); [blob(W(X[2]+R(-50,50),Y2-2,R(-.4,.4)),(R(.06,.14),.08,R(.04,.09)),mat(random.choice(('#8d869c','#7f9a5c','#b5764a')),bump=.8,bs=14),wob=.4,seg=12) for _ in range(17)]; box(W(X[2]+15,Y2-3,.1),(.5,.28,.02),mat('#a9d8f0',rough=.03,bump=0,coat=1),.01)
@sc
def eutrofia():
    reset(12); random.seed(4)
    def lago(x,ag,al): 
        box(W(x,452,.2),(1.98,1.5,.3),mat('#a98a5e',bump=.9,bs=10,sss=0,coat=0,rough=.95,col2='#8f7148'),.04); box(W(x,300,.75),(1.94,.3,2.8),mat(ag,rough=.1,bump=.05,coat=1),.02); box(W(x,300,.25),(1.94,1.2,2.76),mat(ag,rough=.02,bump=0,sss=0,trans=.95,coat=1,ior=1.06),.02)
        for k in range(8): blob(W(x+R(-80,80),434,R(-.3,.3)),(R(.08,.16),.1,.08),mat('#8d869c',bump=.8),wob=.3,seg=12)
    def pez(x,y,c,s=1,f=1): 
        m=mat(c,bump=.4,bs=22,coat=.8); blob(W(x,y,-.42),(.24*s,.09*s,.13*s),m,seg=20); hoja(W(x-20*s,y,-.42),(-1,0,.55),.2*s,.06*s,m); hoja(W(x-20*s,y,-.42),(-1,0,-.55),.2*s,.06*s,m); hoja(W(x,y-10*s*f,-.42),(-.7,0,.9*f),.16*s,.05*s,m); dots([W(x+15*s,y-2*f,-.5)],.025*s,mat('#15101f',bump=0))
    lago(348,'#8fcdee',0); lago(556,'#7f9a4c',1)
    pez(320,240,'#ec7f3e'); pez(385,300,'#d8604e',.9); pez(310,350,'#e8a24a',.8); [tube([W(x,436,d),W(x+6,400,d),W(x-5,366,d),W(x+4,336+q,d)],.035,VO(),radii=[1,.9,.7,.3]) for x,d,q in ((272,-.2,0),(284,0,25),(410,-.1,-10),(422,.1,20),(400,.1,40))]; dots([W(300+R(-3,3),330-k*22,-.35) for k in range(7)],.03,mat('#ffffff',bump=0,coat=1))
    al=mat('#5f9a35',bump=1,bs=16,col2='#7fb544'); [blob(W(556+R(-88,88),164+R(-3,5),R(-.35,.6)),(R(.14,.26),R(.14,.2),R(.05,.1)),al,wob=.6,ws=4,seg=14) for _ in range(70)]; dots([W(556+R(-90,90),R(180,250),R(-.4,-.2)) for _ in range(90)],.022,al)
    pez(520,400,'#b9b3a8',1,-1); pez(600,412,'#a8a294',.9,-1); dots([W(556+R(-85,85),R(360,432),-.42) for _ in range(60)],.018,mat('#5b3aa0',bump=0))
    [cyl(W(x,y,-.3),W(x+10,y+14,-.3),.012,mat('#f2bf3f',bump=0)) for x,y in ()]
    sa=mat('#f6f2e8',bump=.4); o=blob(W(500,90),(.24,.18,.17),mat('#e9dcc0',bump=.4,bs=12),wob=.1); [dots([W(516+R(0,38),100+R(0,42),R(-.1,.1))],.027,sa) for _ in range(34)]
@sc
def econiv():
    reset(24); random.seed(3)
    def base(x,y): box(W(x,y+12,0),(1.85,1.15,.26),mat('#7a5238',bump=.8,bs=9,sss=0,coat=0,rough=.9),.05); box(W(x,y-1.5,0),(1.83,1.13,.05),mat('#7fa84a',bump=.8,bs=14,sss=0,coat=0,rough=.9,col2='#6b9440'),.02)
    pe=mat('#a9764a',bump=.5,bs=26,coat=.1,col2='#94633c')
    def capi(x,y,d,s=1,f=1): 
        blob(W(x,y-13*s,d),(.24*s,.15*s,.14*s),pe,seg=22,wob=.08); blob(W(x+f*23*s,y-22*s,d-.02),(.12*s,.09*s,.095*s),pe,seg=16); dots([W(x+f*26*s,y-26*s,d-.1*s)],.016*s,mat('#15101f',bump=0)); dots([W(x+f*17*s,y-31*s,d-.05*s)],.03*s,pe)
        for q in (-13,13): [cyl(W(x+q*s,y-8*s,d+e*.07*s),W(x+q*s,y,d+e*.07*s),.03*s,pe) for e in (-1,1)]
    base(340,150); capi(338,148,-.1,1.7)
    base(565,150); [capi(x,148,d,.95,f) for x,d,f in ((505,.2,1),(560,-.25,1),(612,.25,-1),(590,-.05,-1),(520,-.3,1))]
    def ave(x,y,d): m=mat('#ffffff',bump=.1); tube([W(x-2,y,d),W(x-2,y-22,d)],.012,mat('#ec7f3e',bump=0)); blob(W(x,y-27,d),(.13,.07,.08),m,rot=.3,seg=14); tube([W(x+8,y-31,d),W(x+15,y-40,d),W(x+11,y-50,d),W(x+17,y-53,d)],.025,m); cyl(W(x+17,y-53,d),W(x+28,y-51,d),.016,mat('#f2bf3f',bump=0),.004)
    def com(x,y): arbol(x-62,y,.95,'r',.25); arbol(x-30,y,.7,'r',.4); capi(x+5,y,-.1,.95); capi(x+42,y,.2,.8,-1); ave(x+66,y,-.2); pasto(x-85,x+85,y,110,.13,(-.5,.5)); [blob(W(x+q,y-3,-.4),(.05,.05,.035),mat('#c9503f',bump=.1)) for q in (-70,-58,-20)]
    base(340,380); com(340,378)
    base(565,380); com(560,378); box(W(615,375,-.3),(.66,.44,.06),mat('#4f9fdf',rough=.04,bump=.2,coat=1),.02); dots([W(642,268,.2)],.17,mat('#f6cf5e',bump=0)); nu=mat('#ffffff',bump=.1,sss=.6,coat=0); [blob(W(560+R(-24,24),272+R(-5,4),.3),R(.09,.14),nu,wob=.3,seg=14) for _ in range(8)]
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time(); S[n](); render(n); print('OK',n,round(time.time()-t),flush=True)
