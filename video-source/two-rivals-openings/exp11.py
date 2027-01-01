# models for the five "one seller, two rivals" opening frames
import os
_eb=__file__; _xb=open(_eb.rsplit('/',1)[0]+'/exp8.py').read().split("clear()\nfor n in (os.environ")[0].replace('__file__','_eb')
exec(_xb); J={}
def fixn(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); [setattr(q,'use_smooth',True) for q in o.data.polygons]; return o
def spline(HN,t):
    t=max(0,min(t,.99999))*(len(HN)-1); i=int(t); f=t-i; g=lambda j:Vector(HN[max(0,min(len(HN)-1,j))][:3]); a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def tube(HN,c,w=.012,K=40,n=18,rf=None,rough=.6): # smooth tapered tube, points (x,y,z,r)
    V=[]; up=Vector((0,1,0))
    for i in range(K):
        t=i/(K-1); p=spline(HN,t); d=(spline(HN,min(1,t+.01))-spline(HN,max(0,t-.01))).normalized(); u=d.cross(up if abs(d.dot(up))<.95 else Vector((1,0,0))).normalized(); v=d.cross(u)
        q=t*(len(HN)-1); j=min(int(q),len(HN)-2); r=HN[j][3]+(HN[j+1][3]-HN[j][3])*(q-j)
        if rf: r*=rf(t)
        V+=[tuple(p+u*r*cos(k*2*pi/n)+v*r*sin(k*2*pi/n)) for k in range(n)]
    F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(K-1) for k in range(n)]+[tuple(range(n)),tuple((K-1)*n+k for k in range(n))]
    return fixn(mesh('tb',V,F_,mat(c,rough),w,None,True))
def chs(P_,st=.05): # dense blob chain along a spline
    O=[]; L=sum((Vector(a[:3])-Vector(b[:3])).length for a,b in zip(P_,P_[1:])); n=max(4,int(L/st))
    for i in range(n+1):
        t=i/n; q=t*(len(P_)-1); j=min(int(q),len(P_)-2); r=P_[j][3]+(P_[j+1][3]-P_[j][3])*(q-j); O.append(blob(tuple(spline(P_,t)),(r,r,r)))
    return O
DG,DG2,DB,DBK='#3fa35a','#2f8449','#f4d98c','#e8b84a'
@A
def drag(): # sitting dragon facing +x, about 4 m to the shoulders, neck joint near (1.05,0,3.35)
    belly=lambda p:-(p[0]-(.62+.10*math.sin(p[2]*1.2)-abs(p[1])*.9+(.0 if p[2]<2.4 else .55*(p[2]-2.4))))
    O=[blob((-.15,0,1.15),(1.05,.98,1.10)),blob((.05,0,2.0),(.82,.80,.95)),blob((.28,0,2.65),(.62,.62,.62))]
    O+=chs([(.28,0,2.6,.52),(.42,0,3.15,.40),(.75,0,3.62,.33),(1.15,0,3.95,.32)],.09)
    for s in(-1,1): O+=[blob((.15,s*.82,.72),(.72,.40,.72)),blob((.62,s*.95,.20),(.52,.30,.20))]; O+=chs([(.35,s*.62,2.35,.26),(.72,s*.88,1.85,.19),(1.12,s*.66,1.72,.16),(1.34,s*.52,1.78,.17)],.05)
    O+=chs([(-.7,0,.75,.60),(-1.5,-.1,.38,.40),(-2.2,-.7,.26,.27),(-2.5,-1.6,.20,.18),(-2.2,-2.4,.16,.10),(-1.7,-2.8,.14,.045)],.07)
    bf=lambda p:min(spv(p,(1.02,0,1.35),(.62,.62,1.02)),spv(p,(.98,0,2.45),(.50,.46,.95)),spv(p,(1.42,0,3.45),(.55,.30,.62)))
    melt(O,.034,7,lambda p:DB if bf(p)<0 else DG,.030,bf)
    for s in(-1,1): # claws, toes
        for k in(-1,0,1): tube([(1.05,s*.95+k*.16,.16,.075),(1.20,s*.95+k*.17,.14,.06),(1.34,s*.95+k*.18,.04,.008)],'#fff6df',.008,14,12)
        for k in(-1,0,1): tube([(1.42,s*.52+k*.085,1.76,.055),(1.56,s*.52+k*.10,1.72,.04),(1.64,s*.52+k*.10,1.60,.006)],'#fff6df',.007,14,12)
    P_=[(.95,0,4.18),(.52,0,3.86),(.16,0,3.42),(-.10,0,3.02),(-.42,0,2.62),(-.72,0,2.15),(-.98,0,1.66),(-1.20,0,1.18),(-1.52,-.06,.80),(-1.88,-.30,.62),(-2.25,-.70,.52)]
    for i,p in enumerate(P_): s=(.24,.28,.32,.36,.38,.38,.36,.32,.26,.20,.16)[i]; d=Vector((-.75+.0*i,0,.75)) if i<9 else Vector((-.3,0,.9)); tube([(p[0],p[1],p[2]-.08,s*.52),(p[0]+d.x*s*.6,p[1],p[2]+d.z*s*.6,s*.30),(p[0]+d.x*s*1.15-.06,p[1],p[2]+d.z*s*1.0,.012)],DBK,.014,14,12)
    tube([(-1.72,-2.78,.14,.03),(-1.5,-2.95,.15,.15),(-1.25,-3.1,.16,.01)],DBK,.012,14,12)
    for i in range(46): # scales
        a=R(-2.5,2.5); z=R(.7,3.0); rr=1.02-.13*abs(z-1.2) if z<2 else .88-.28*(z-2); x=-.12+.12*z-rr*abs(math.cos(a*.62))*1.0; y=rr*.95*math.sin(a*.62)
        if abs(y)<.25: continue
    export('drag')
@A
def dwin(): # one wing, root at the origin, opening toward +y, bones then skin
    S_=(0,0,0); E1=(-.25,1.0,1.15); T_=[(-.35,3.1,1.55),(-.45,2.75,.10),(-.5,1.95,-.75),(-.5,1.0,-1.05)]
    tube([(0,0,0,.15),(-.15,.5,.66,.12),(*E1,.11)],DG,.016,20)
    for i,t in enumerate(T_): m_=[(E1[k]+t[k])/2+(0,0,.16)[k] for k in range(3)]; tube([(*E1,.095),(*m_,.065),(*t,.018)],DG,.014,24)
    tube([(*E1,.09),(E1[0]+.05,E1[1]+.02,E1[2]+.25,.055),(E1[0]+.16,E1[1],E1[2]+.38,.008)],'#fff6df',.010,12)
    R_=[(0,0,-.25)]; ring=[T_[0]]
    def sc(a,b,dip,n=10): # scalloped edge
        o=[]
        for i in range(n+1): t=i/n; p=Vector(a).lerp(Vector(b),t); c=Vector(E1); k=dip*4*t*(1-t); o.append(p.lerp(c,k))
        return o
    ed=sc(T_[0],T_[1],.20)+sc(T_[1],T_[2],.20)[1:]+sc(T_[2],T_[3],.18)[1:]+sc(T_[3],(0.,.05,-.9),.16)[1:]
    V=[];n=len(ed);K=8
    for j in range(K+1):
        for i,e in enumerate(ed): t=i/(n-1); root=Vector(E1).lerp(Vector((0,.02,-.05)),max(0,(t-.55)/.45)); p=root.lerp(e,j/K); p.x-=.16*math.sin(j/K*pi)*abs(math.sin(t*4*pi)); V.append(tuple(p))
    F_=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(K) for i in range(n-1)]
    V2=[(v[0]-.03,v[1],v[2]) for v in V]; N=len(V); F2=[tuple(reversed([q+N for q in f])) for f in F_]
    o=mesh('sk',V+V2,F_+F2,mat('#f0a03c',.8),.014,None,True); [setattr(q,'use_smooth',True) for q in o.data.polygons]
    export('dwin')
@A
def dhed(): # dragon head facing +x with a wide open mouth; origin at the neck joint
    up=lambda p:DG
    melt([blob((.10,0,.12),(.42,.40,.38)),blob((.42,0,.20),(.36,.33,.26)),blob((.78,0,.17),(.34,.27,.18)),blob((1.05,0,.18),(.20,.24,.17)),blob((1.08,.13,.27),(.12,.10,.10)),blob((1.08,-.13,.27),(.12,.10,.10)),blob((.28,.24,.40),(.20,.13,.15)),blob((.28,-.24,.40),(.20,.13,.15))],.022,5,up,.022)
    melt([blob((.10,0,-.14),(.34,.32,.24)),*[blob((.30+i*.10,0,-.24-i*.055),(.18,.26-.012*i,.10)) for i in range(7)]],.018,6,lambda p:DB if p[2]+.20+.36*(p[0]-.1)<0 else DG,.020,lambda p:p[2]+.20+.36*(p[0]-.1))
    q=ico((.42,0,-.10),1,'#8a1420',4,1,0,0); q.scale=(.42,.235,.14); q.rotation_euler=(0,.30,0)
    tube([(.35,0,-.20,.11),(.65,0,-.31,.10),(.86,0,-.36,.07),(.98,0,-.34,.02)],'#ff6a78',.006,20)
    for s in(-1,1):
        for i in range(6): x=.50+i*.118; L_=(.10,.11,.12,.13,.17,.13)[i]; yy=s*(.245-.006*i*i*.6); tube([(x,yy,.07,.040),(x+.01,yy,.07-L_*.5,.028),(x+.02,yy,.07-L_,.004)],'#fffdf2',.006,10,10)
        for i in range(5): x=.44+i*.115; yy=s*(.235-.012*i); z0=-.20-.055*i-.0; tube([(x,yy,z0-.02,.034),(x,yy,z0+.05,.022),(x,yy,z0+.11,.004)],'#fffdf2',.006,10,10)
        C=Vector((.40,s*.245,.44)); setm(ico(C,.135,'#fffbe0',4,1,.012,0),mat('#fff2a8',.15)); D=Vector((.55,s*.62,-.02)).normalized(); q=ico(C+D*.105,1,'#1a1218',4,1,0,0); q.scale=(.030,.032,.075); q.rotation_euler=D.to_track_quat('X','Z').to_euler(); ico(C+D*.135+Vector((0,0,.035)),.016,'#ffffff',3,1,0,0)
        tube([(.16,s*.20,.60,.05),(.36,s*.27,.575,.065),(.58,s*.24,.50,.045)],DG2,.010,16) # angry brow
        ico((1.20,s*.10,.30),.032,'#12301c',3,1,0,0)
        tube([(.02,s*.20,.40,.105),(-.22,s*.30,.66,.085),(-.50,s*.34,.80,.055),(-.80,s*.30,.80,.008)],'#f6e6bc',.014,30,18,lambda t:1+.05*sin(t*50)*(1-t))
        tube([(-.05,s*.33,.15,.09),(-.25,s*.55,.20,.05),(-.45,s*.72,.28,.006)],DBK,.011,16)
    for i in range(4): x=.05-i*.13; tube([(x,0,.44-.05*i,.11),(x-.13,0,.60-.05*i,.06),(x-.26,0,.68-.05*i,.008)],DBK,.011,12,12)
    export('dhed')
@A
def dogb(): # big brown dog lunging toward +x, all four legs, feet on z=0
    C1,C2='#b8743a','#f6e6cc'
    O=chs([(-.34,0,.62,.185),(-.10,0,.60,.185),(.12,0,.63,.205),(.28,0,.69,.185),(.36,0,.78,.145)],.02)
    for s in(-1,1): O+=chs([(-.40,s*.12,.58,.13),(-.50,s*.13,.36,.085),(-.60,s*.13,.22,.055),(-.52,s*.13,.05,.055)],.025)+[blob((-.47,s*.13,.045),(.085,.060,.045))]
    O+=chs([(.24,.12,.56,.11),(.34,.13,.32,.065),(.36,.13,.05,.055)],.025)+[blob((.41,.13,.045),(.085,.060,.045))]+chs([(.26,-.12,.58,.11),(.46,-.13,.46,.070),(.62,-.13,.34,.055)],.025)+[blob((.67,-.13,.33),(.075,.055,.05))]
    O+=chs([(-.52,0,.68,.075),(-.66,.02,.78,.052),(-.74,.05,.94,.042),(-.70,.08,1.06,.03)],.02)
    fl=lambda p:min((p[2]-.13)*6,spv(p,(.66,-.13,.32),(.14,.12,.11)),spv(p,(.44,0,.56),(.20,.17,.26)))
    melt(O,.0115,9,lambda p:C2 if fl(p)<0 else C1,.013,fl)
    # head
    H=Vector((.50,0,.98)); b=lambda l,s:blob((H.x+l[0],l[1],H.z+l[2]),s)
    hf=lambda p:min(spv(p,(H.x+.25,0,H.z-.02),(.145,.13,.115)),spv(p,(H.x+.12,0,H.z+.13),(.13,.034,.12)))
    melt(chs([(.36,0,.80,.135),(.46,0,.92,.13)],.03)+[b((0,0,.02),(.185,.175,.165)),b((.17,0,-.03),(.14,.105,.080)),b((.25,0,-.02),(.07,.085,.065))],.011,5,lambda p:C2 if hf(p)<0 else C1,.012,hf)
    melt([b((.06,0,-.12),(.10,.09,.05)),b((.14,0,-.155),(.11,.075,.035)),b((.20,0,-.170),(.06,.06,.03))],.009,4,lambda p:C2,.010); q=ico((H.x+.13,0,H.z-.105),1,'#7a1a26',4,1,0,0); q.scale=(.11,.070,.035)
    tube([(H.x+.12,0,H.z-.13,.045),(H.x+.24,.0,H.z-.155,.048),(H.x+.29,.04,H.z-.22,.042),(H.x+.29,.05,H.z-.29,.02)],'#ff7f92',.007,20); q=ico((H.x+.315,0,H.z+.015),1,'#1a1218',4,1,.006,0); q.scale=(.035,.045,.032)
    for s in(-1,1):
        C=H+Vector((.135,s*.082,.085)); setm(ico(C,.058,'#ffffff',4,1,.008,0),mat('#ffffff',.18)); D=Vector((.9,s*.25,-.02)).normalized(); q=ico(C+D*.044,1,'#1a1218',4,1,0,0); q.scale=(.018,.028,.030); q.rotation_euler=D.to_track_quat('X','Z').to_euler(); ico(C+D*.060+Vector((0,0,.014)),.0075,'#ffffff',3,1,0,0)
        o=tube([(H.x-.02,s*.13,H.z+.13,.05),(H.x-.06,s*.215,H.z+.10,.075),(H.x-.09,s*.255,H.z-.02,.075),(H.x-.08,s*.25,H.z-.12,.03)],'#7a4420',.011,20)
    tor((.405,0,.845),.140,.022,'#d8303c',(0,.75,0),w=.007); ico((.535,0,.755),.032,'#ffc42e',4,1,.007,0)
    export('dogb')
@A
def catb(): # smug grey cat sitting, facing -y, feet z=0
    C1,C2='#8a90a8','#f4f2f6'
    O=[blob((0,.06,.17),(.175,.20,.17)),blob((0,.03,.32),(.135,.15,.17)),blob((0,-.01,.44),(.105,.11,.12))]
    for s in(-1,1): O+=chs([(s*.065,-.06,.36,.06),(s*.06,-.125,.18,.042),(s*.06,-.135,.04,.040)],.018)+[blob((s*.06,-.155,.030),(.046,.062,.032)),blob((s*.15,.0,.10),(.075,.13,.10)),blob((s*.155,-.10,.03),(.045,.075,.032))]
    O+=chs([(.06,.22,.08,.050),(.24,.20,.045,.045),(.31,.02,.040,.042),(.24,-.13,.038,.036),(.15,-.19,.036,.022)],.018)
    cf=lambda p:min(spv(p,(0,-.15,.36),(.075,.10,.16)),spv(p,(.06,-.15,.03),(.07,.09,.06)),spv(p,(-.06,-.15,.03),(.07,.09,.06)),spv(p,(.17,-.20,.03),(.07,.07,.06)))
    melt(O,.0088,6,lambda p:C2 if cf(p)<0 else C1,.010,cf)
    H=Vector((0,-.05,.64)); b=lambda l,s:blob((H.x+l[0],H.y+l[1],H.z+l[2]),s)
    melt([b((0,0,0),(.165,.145,.135)),b((.07,-.06,-.045),(.085,.08,.065)),b((-.07,-.06,-.045),(.085,.08,.065)),b((0,-.115,-.045),(.058,.045,.042))],.0088,4,lambda p:C2 if spv(p,(0,H.y-.15,H.z-.085),(.135,.11,.085))<0 else C1,.010,lambda p:spv(p,(0,H.y-.15,H.z-.085),(.135,.11,.085)))
    for s in(-1,1):
        tube([(s*.098,H.y+.01,H.z+.09,.068),(s*.120,H.y+.01,H.z+.165,.040),(s*.135,H.y+.01,H.z+.235,.005)],C1,.010,14); q=ico((s*.113,H.y-.040,H.z+.135),1,'#f4a6b0',3,1,0,0); q.scale=(.022,.014,.042); q.rotation_euler=(0,s*.2,0)
        C=H+Vector((s*.066,-.098,.025)); setm(ico(C,.046,'#c8e85a',4,1,.007,0),mat('#cdea5e',.15)); q=ico(C+Vector((s*.004,-.039,-.006)),1,'#1a1218',4,1,0,0); q.scale=(.013,.011,.026); ico(C+Vector((s*.004+.008,-.050,.008)),.0055,'#ffffff',3,1,0,0)
        n=24;m=8;L_=.0505;rx=mathutils.Matrix.Rotation(.52,3,'X')@mathutils.Matrix.Rotation(s*.22,3,'Y'); V=[tuple(C+rx@Vector((L_*sin(a)*cos(b_),L_*sin(a)*sin(b_),L_*cos(a)))) for a in[1.25*i/(m-1) for i in range(m)] for b_ in[j*2*pi/n for j in range(n)]]; mesh('lid',V,[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m-1) for j in range(n)],mat('#737990',.7),.005,None,True)
        P_=[(0,-.170,-.062),(s*.022,-.168,-.080),(s*.052,-.158,-.078),(s*.078,-.140,-.056)]; [rod(H+Vector(a),H+Vector(c),.0045,'#33202a',w=0) for a,c in zip(P_,P_[1:])]
        for k in(-1,0,1): rod(H+Vector((s*.07,-.140,-.045+k*.014)),H+Vector((s*.215,-.150,-.040+k*.035)),.0028,'#33202a',w=0)
    q=ico(H+Vector((0,-.163,-.038)),1,'#f08090',3,1,.004,0); q.scale=(.019,.014,.013)
    for k in(-1,0,1): tube([(k*.042,H.y-.085,H.z+.115,.010),(k*.035,H.y-.03,H.z+.138,.013),(k*.03,H.y+.05,H.z+.128,.004)],'#5c6178',0,10,8)
    tor((0,-.02,.525),.098,.016,'#2f8ad8',(.12,0,0),w=.006); ico((0,-.125,.508),.024,'#ffc42e',4,1,.006,0)
    export('catb')
@A
def sbag(): # a money bag held by the neck; neck at the origin, hangs down, front -y
    random.seed(2); q=melt([blob((0,0,-.30),(.19,.165,.18)),blob((0,0,-.20),(.13,.12,.14)),blob((0,0,-.08),(.065,.06,.10))],.010,4,lambda p:'#d2a566',.011)
    tor((0,0,-.045),.058,.017,'#c8303a',w=.005); [tube([(cos(a)*.03,sin(a)*.03,-.04,.030),(cos(a)*.075,sin(a)*.07,.045,.040),(cos(a)*.10,sin(a)*.09,.075,.012)],'#c29250',.006,10,10) for a in[i*1.047 for i in range(6)]]
    cyl((0,-.158,-.30),.092,.02,'#ffc42e',(H,0,0),w=.006,v=32); text('$',(0,-.172,-.302),.150,'#5a3a10'); export('sbag')
def tower(x,y,r,h,c,rf,win_=1):
    cyl((x,y,h/2),r,h,c,w=.03,v=24); cyl((x,y,h+.12),r*1.16,.34,shade(c,1.06),w=.03,v=24); [B((x+cos(a)*r*1.05,y+sin(a)*r*1.05,h+.42),(r*.34,r*.34,.34),shade(c,1.04),w=.02) for a in[i*pi/4 for i in range(8)]] if not rf else cyl((x,y,h+.3+r*1.5),r*1.28,r*3.0,rf,r2=.02,w=.03,v=24)
    if win_: [B((x,y-r-.0,z),(r*.30,.10,r*.62),'#2c3350',w=.012,bev=.02) for z in(h*.72,h*.40)]
    if rf: rod((x,y,h+.3+r*3.0),(x,y,h+.3+r*3.0+1.0),.04,'#5a4030',w=.01); B((x+.42,y,h+r*3.0+1.05),(.8,.03,.42),'#ffc42e',w=.014)
@A
def cstl(): # castle for the background, about 12 wide, 12 high
    W_='#d8d0e0'
    B((0,0,2.4),(9,1.6,4.8),W_,w=.03); [B((-4.1+i*.92,-.7,5.0),(.5,.3,.5),W_,w=.02) for i in range(10)]
    for x,r,h,rf in((-4.6,1.0,6.4,'#3f6fc8'),(4.6,1.0,6.4,'#3f6fc8'),(-1.7,.85,8.2,'#3f6fc8'),(1.9,.95,9.4,'#c8404a')): tower(x,-.2,r,h,W_,rf)
    B((0,-.85,1.2),(1.9,.12,2.4),'#7a4a2a',w=.03); cyl((0,-.85,2.4),.95,.12,'#7a4a2a',(H,0,0),w=.03); [B((-.6+i*.4,-.95,1.5),(.05,.05,3.0),'#4a2c1a',w=0) for i in range(4)]
    for i in range(60): B((R(-4.3,4.3),-.82,R(.3,4.5)),(R(.3,.55),.04,.20),shade(W_,R(.90,.97)),w=0,bev=.02)
    export('cstl')
@A
def hous(): # suburban house facing -y, 5.4 wide
    B((0,0,1.35),(5.2,3.6,2.7),'#f4ead2',w=.02); [B((0,-1.82,.18+k*.27),(5.2,.03,.02),'#d8ccb0',w=0) for k in range(10)]
    V=[(-2.95,-2.15,2.62),(2.95,-2.15,2.62),(2.95,2.15,2.62),(-2.95,2.15,2.62),(-2.95,0,4.5),(2.95,0,4.5)]
    fix=mesh('rf',V,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],mat('#c8503c',.8),.02); [B((0,-2.17+k*.36,2.66+k*.314),(5.94,.05,.05),'#a83c2c',w=0,rot=(.72,0,0)) for k in range(1,6)]; B((0,-2.18,2.60),(6.0,.10,.16),'#ffffff',w=.012)
    B((-.0,-1.84,1.05),(.95,.10,2.1),'#3a6fb0',w=.014); ico((.34,-1.92,1.0),.05,'#ffc42e',2,1,.005,0); B((0,-1.84,2.2),(1.3,.14,.14),'#ffffff',w=.01); B((0,-2.2,.08),(1.6,.8,.16),'#b8b0a8',w=.012)
    [win(x,-1.83,1.45,1.0,1.0,0) for x in(-1.6,1.6)]; B((1.6,.6,4.4),(.5,.5,1.3),'#b06a52',w=.014)
    for x in(-2.0,-1.3,1.25,1.95): ico((x,-2.25,.34),.36,random.choice(('#4f9a4a','#5cae54')),2,.9,.012,.15)
    export('hous')
@A
def pfen(): # white picket fence along y, 1.2 long per bay, 6 bays, starts at the origin
    for i in range(7): B((0,i*1.5,.52),(.13,.13,1.04),'#ffffff',bev=.02,w=.010); ico((0,i*1.5,1.10),.085,'#ffffff',3,1,.009,0)
    for z in(.34,.76): B((0,4.5,z),(.05,9.0,.10),'#f0ecf4',bev=.01,w=.008)
    for i in range(45):
        y=.13+i*.2
        if min(abs(y-k*1.5) for k in range(7))<.09: continue
        B((-.045,y,.46),(.035,.12,.76),'#ffffff',bev=.008,w=.007); cyl((-.045,y,.88),.060,.10,'#ffffff',r2=.004,v=4,w=.006)
    export('pfen')
@A
def wal1(): # a stone wall seen end on: 1.3 thick, 24 deep, 15 high, front end at y=0
    random.seed(5); cs=('#c8a07a','#bb9068','#d4ae88','#b08660','#c49a72'); T_,D_,Z_=1.3,24,15.0; B((0,D_/2+.05,Z_/2),(T_-.06,D_-.02,Z_-.02),'#8a6848',w=.03,bev=0)
    bh=.36; z=0; j=0
    while z<Z_-.01:
        x=-T_/2-(.3 if j%2 else 0)
        while x<T_/2-.01:
            a,b=max(x,-T_/2),min(x+.62,T_/2); x+=.62
            if b-a>.08: B(((a+b)/2,.0,z+bh/2),(b-a-.022,.10,bh-.022),random.choice(cs),w=.006,bev=.03)
        for s in(-1,1):
            y=-(.35 if j%2 else 0)
            while y<D_:
                L_=.80 if y<9 else 1.9; a,b=max(y,0),min(y+L_,D_); y+=L_
                if b-a>.08 and(a<13 or j%2): B((s*T_/2,(a+b)/2,z+bh/2),(.08,b-a-.026,bh-.026),random.choice(cs),w=.005 if a<8 else 0,bev=.025 if a<6 else 0)
        z+=bh; j+=1
    for i in range(10): B((0,.45+i*2.4*.9,Z_+.30),(T_+.16,.9,.60),cs[i%5],w=.02,bev=.04)
    B((0,D_/2,Z_+.05),(T_+.22,D_+.1,.14),'#a88058',w=.02)
    export('wal1')
@A
def lad1(): # very tall ladder along z, 15.6 long, .62 wide
    for s in(-1,1): rod((s*.31,0,0),(s*.29,0,15.6),.050,'#e0a84c',w=.011); B((s*.31,0,.04),(.13,.13,.10),'#3a3440',w=.008)
    for i in range(39): rod((-.31,0,.34+i*.39),(.31,0,.34+i*.39),.032,'#f0c070',w=.008)
    export('lad1')
@A
def cotg(): # small village cottage, 2.6 wide
    B((0,0,.85),(2.4,2.0,1.7),'#fbf0d8',w=.018); [B((x,-1.02,.85),(.10,.05,1.7),'#7a4a2a',w=.006) for x in(-1.16,1.16,-.45,.45)]; B((0,-1.02,1.62),(2.4,.05,.12),'#7a4a2a',w=.006)
    mesh('rf',[(-1.45,-1.25,1.62),(1.45,-1.25,1.62),(1.45,1.25,1.62),(-1.45,1.25,1.62),(-1.35,0,3.0),(1.35,0,3.0)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],mat('#d8a040',.9),.018)
    B((0,-1.04,.55),(.62,.06,1.1),'#8a5230',w=.010); [win(x,-1.03,.98,.42,.46,1) for x in(-.80,.80)]; B((.8,.4,2.9),(.3,.3,.8),'#a8988c',w=.012); export('cotg')
@A
def staf(): # wizard's stick, 2.1 long along z, crystal at the top; the grip is at the origin
    tube([(0,0,-1.25,.040),(.02,0,-.5,.038),(-.015,0,.2,.042),(.02,0,.62,.055)],'#7a4a26',.010,30); 
    for a in(0,2.09,4.19): tube([(0,0,.55,.045),(cos(a)*.13,sin(a)*.13,.72,.032),(cos(a)*.12,sin(a)*.12,.90,.022),(cos(a)*.05,sin(a)*.05,1.0,.008)],'#8a5630',.008,18)
    q=ico((0,0,.80),.105,'#35b8ff',4,1,.007,0); setm(q,glow('#35b8ff',1.5)); export('staf')
@A
def thrn(): # golden throne facing -y, seat .62 high
    G_,RD='#ffc42e','#c02838'
    B((0,.10,.34),(1.15,.95,.56),G_,bev=.04,w=.016); B((0,.06,.66),(1.0,.85,.14),RD,bev=.05,w=.012); B((0,.52,1.55),(1.15,.14,2.0),G_,bev=.05,w=.016); B((0,.44,1.50),(.86,.06,1.60),RD,bev=.04,w=.010)
    for s in(-1,1): B((s*.56,.05,.98),(.15,.95,.13),G_,bev=.03,w=.012); cyl((s*.56,-.36,.80),.06,.36,G_,w=.010); ico((s*.56,-.42,.98),.10,G_,3,1,.010,0); cyl((s*.52,.52,2.66),.07,.28,G_,w=.010); ico((s*.52,.52,2.86),.11,RD,3,1,.010,0)
    for k in range(3): ico(((k-1)*.20,.50,2.66+.10*(k==1)),.085+.03*(k==1),G_,3,1,.010,0)
    [ico((x,.40,z),.03,G_,2,1,.003,0) for x in(-.22,.22) for z in(1.05,1.5,1.95)]; export('thrn')
@A
def cldk(): # fat storm cloud, about 7 wide, 2.4 thick
    random.seed(8); O=[blob((R(-2.9,2.9),R(-.9,.9),R(-.25,.35)+.5*(i%3==0)),(R(.7,1.15),)*3) for i in range(34)]
    for o in O: o.location.z+=.5*(1-abs(o.location.x)/3.2)
    melt(O,.055,12,lambda p:'#6a7096',.05); export('cldk')
@A
def corn(): # one healthy corn plant, 1.5 high
    random.seed(3); tube([(0,0,0,.028),(0,0,.8,.022),(0,0,1.45,.010)],'#5fa83c',.007,14)
    for i in range(6): a=i*2.3; z=.22+i*.19; tube([(0,0,z,.03),(cos(a)*.18,sin(a)*.18,z+.20,.042),(cos(a)*.36,sin(a)*.36,z+.12,.030),(cos(a)*.46,sin(a)*.46,z-.03,.004)],('#4f9a34','#6cb848')[i%2],.007,14,8)
    for a,z in((.6,.72),(3.4,.92)): tube([(cos(a)*.05,sin(a)*.05,z,.045),(cos(a)*.10,sin(a)*.10,z+.14,.055),(cos(a)*.13,sin(a)*.13,z+.28,.015)],'#ffd23a',.007,12,12)
    export('corn')
@A
def dead(): # dried up plant
    tube([(0,0,0,.022),(.03,0,.35,.018),(.14,0,.62,.012),(.26,.02,.60,.005)],'#a8803c',.006,16,8); [tube([(.02,0,.18+.12*i,.016),(cos(a)*.14,sin(a)*.14,.26+.1*i,.016),(cos(a)*.20,sin(a)*.20,.05+.1*i,.003)],'#c09a50',.005,12,6) for i,a in enumerate((.5,2.6,4.4))]; export('dead')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
