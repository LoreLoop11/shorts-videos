# models for the five "if you..." opening frames
import os
_e8=__file__; _x8=open(_e8.rsplit('/',1)[0]+'/exp7.py').read().split("clear()\nfor n in (os.environ")[0].replace('__file__','_e8')
exec(_x8); J={}
from math import sin,cos,pi
def line(P_,r,c,w=0): [rod(a,b,r,c,w=w) for a,b in zip(P_,P_[1:])]
def slab(c,s,col,r=.25,w=.02,n=8): # rounded plate in the x-z plane, s=(w,h), depth d along y
    x0,z0=s[0]/2-r,s[1]/2-r; P_=[]
    for k,(sx,sz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))): P_+=[(sx*x0+r*cos((k+i/n)*pi/2),sz*z0+r*sin((k+i/n)*pi/2)) for i in range(n+1)]
    m=len(P_); d=s[2]; V=[(c[0]+x,c[1]-d/2,c[2]+z) for x,z in P_]+[(c[0]+x,c[1]+d/2,c[2]+z) for x,z in P_]; F_=[tuple(range(m)),tuple(range(m,2*m))[::-1]]+[(i,m+i,m+(i+1)%m,(i+1)%m)[::-1] for i in range(m)]
    o=mesh('s',V,F_,mat(col,.5),w,None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def holed(c,s,col,hc,hr,d=.2,w=.018,N=48): # square plate with a round hole (x-z plane)
    V=[];F_=[]
    for y in(-d/2,d/2):
        for ring in(0,1):
            for i in range(N):
                a=i*2*pi/N; ca,sa=cos(a),sin(a)
                if ring==0: V.append((hc[0]+hr*ca,c[1]+y,hc[1]+hr*sa))
                else:
                    t=min(((c[0]+(s[0]/2 if ca>0 else -s[0]/2))-hc[0])/ca if abs(ca)>1e-6 else 9e9,((c[2]+(s[1]/2 if sa>0 else -s[1]/2))-hc[1])/sa if abs(sa)>1e-6 else 9e9); V.append((hc[0]+t*ca,c[1]+y,hc[1]+t*sa))
    for i in range(N):
        j=(i+1)%N; F_+=[(i,N+i,N+j,j),(2*N+i,2*N+j,3*N+j,3*N+i),(i,j,2*N+j,2*N+i),(N+i,3*N+i,3*N+j,N+j)]
    o=mesh('h',V,F_,mat(col,.5),w,None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def apple(x,y,z,r=.085,c='#e0242e',w=.006,v=2):
    q=setm(ico((x,y,z),r,c,v+1,.92,w,0),mat(c,.25)); rod((x,y,z+r*.75),(x+r*.2,y,z+r*1.25),r*.10,'#5a3418',w=0); l=ico((x+r*.42,y,z+r*1.12),r*.30,'#5faf3a',2,.35,0,0); return q
def frame(c,s,hw,col,r,w): # rounded ring plate in the x-z plane, bar width hw
    P_=[];n=8
    for k in(0,1):
        W2,H2,rr=s[0]/2-k*hw,s[1]/2-k*hw,max(.05,r-k*hw)
        for j,(sx,sz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))): P_+=[(sx*(W2-rr)+rr*cos((j+i/n)*pi/2),sz*(H2-rr)+rr*sin((j+i/n)*pi/2)) for i in range(n+1)]
    m=len(P_)//2; V=[(c[0]+x,c[1]+y*s[2]/2,c[2]+z) for y in(-1,1) for x,z in P_]; F_=[]
    for i in range(m):
        j=(i+1)%m; F_+=[(i,j,m+j,m+i),(2*m+i,3*m+i,3*m+j,2*m+j),(i,2*m+i,2*m+j,j),(m+i,m+j,3*m+j,3*m+i)]
    o=mesh('f',V,F_,mat(col,.5),w,None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
AP=('#e0242e','#cf1c2a','#ea3a34','#d8302a')
@A
def cadoor(): # sealed apple-room door, 3.2 wide, face at y=-.16, ground z=0
    CR2,GN,GD2='#f6ecd2','#2f9a58','#217844'; cx,cz=0,1.86
    frame((0,.10,cz),(3.62,3.62,.30),.34,GN,.42,.022); frame((0,-.03,cz),(3.36,3.36,.10),.22,GD2,.36,.014)
    # the leaf has a round window
    hx,hz=-.42,2.45
    holed((0,-.13,cz),(3.02,3.02),CR2,(hx,hz),.56,.16)
    for s_ in(-1,1): B((0,-.225,cz+s_*1.42),(2.9,.04,.10),'#e2d4b0',bev=.01,w=.005); B((s_*1.42,-.225,cz),(.10,.04,2.9),'#e2d4b0',bev=.01,w=.005)
    setm(tor((hx,-.235,hz),.63,.085,GN,(H,0,0),w=.014),mat(GN,.35)); [setm(cyl((hx+.63*cos(a),-.325,hz+.63*sin(a)),.030,.03,'#d4dae6',(H,0,0),w=.005,v=12),mat('#d4dae6',.3,.5)) for a in[i*2*pi/12 for i in range(12)]]
    for i in range(36): # bolts round the frame
        u=i/36*4; k=int(u); f=u-k; h=1.70; p=((-h+2*h*f,h),(h,h-2*h*f),(h-2*h*f,-h),(-h,-h+2*h*f))[k]
        if max(abs(p[0]),abs(p[1]))>1.6 and min(abs(p[0]),abs(p[1]))>1.5: continue
        setm(cyl((p[0],-.10,cz+p[1]),.050,.05,'#d4dae6',(H,0,0),w=.007,v=16),mat('#d4dae6',.3,.5)); cyl((p[0],-.13,cz+p[1]),.026,.03,'#aab2c4',(H,0,0),w=.003,v=6)
    for z in(.72,1.86,3.0): # big hinges
        slab((-1.26,-.25,z),(.92,.24,.07),'#3f7fd0',.10,.012); setm(cyl((-1.72,-.24,z),.085,.40,'#d4dae6',w=.010),mat('#d4dae6',.3,.5)); [cyl((x,-.30,z),.030,.03,'#eef1f6',(H,0,0),w=.004,v=12) for x in(-1.45,-1.20,-.95)]
    # dogs that clamp the edge
    for x,z,a in((.0,3.30,0),(.95,3.30,0),(1.50,2.75,H),(1.50,1.05,H),(0,.42,0),(.95,.42,0)):
        o=B((x,-.27,z),(.20,.10,.38),'#3f7fd0',bev=.03,w=.011); o.rotation_euler=(0,a,0); cyl((x,-.34,z),.045,.05,'#d4dae6',(H,0,0),w=.006)
    # lever: pivot plate + long chrome bar with red grip
    slab((1.02,-.235,1.72),(.34,.62,.05),'#c8ccd8',.10,.010); setm(cyl((1.02,-.32,1.80),.11,.16,'#d4dae6',(H,0,0),w=.011),mat('#d4dae6',.25,.6)); setm(rod((1.02,-.40,1.80),(.52,-.44,1.60),.045,'#d4dae6',w=.010),mat('#d4dae6',.25,.6)); setm(rod((.56,-.44,1.615),(.16,-.46,1.455),.070,'#e0242e',w=.012),mat('#e0242e',.3))
    # signs
    slab((.82,-.235,2.62),(.94,.58,.03),'#ffc42e',.06,.010); text('NO AIR',(.82,-.256,2.72),.205,'#1c1822'); text('INSIDE',(.82,-.256,2.51),.205,'#1c1822')
    slab((-.42,-.235,1.20),(1.05,.34,.03),'#e0242e',.06,.009); text('KEEP SHUT',(-.42,-.256,1.20),.155,'#ffffff')
    # oxygen gauge on top of the frame
    rod((1.1,.08,3.6),(1.1,.02,3.95),.05,'#aab2c4',w=.009); setm(cyl((1.1,-.02,4.14),.32,.14,'#d4dae6',(H,0,0),w=.014,v=40),mat('#d4dae6',.3,.5)); cyl((1.1,-.10,4.14),.27,.02,'#ffffff',(H,0,0),w=0,v=40); [rod((1.1+.20*cos(a),-.115,4.14+.20*sin(a)),(1.1+.25*cos(a),-.115,4.14+.25*sin(a)),.010,'#1c1822',w=0) for a in[pi*(-.2+i*1.4/8) for i in range(9)]]; rod((1.1,-.12,4.14),(1.1-.17,-.12,4.14-.10),.014,'#e0242e',w=0); cyl((1.1,-.125,4.14),.03,.02,'#1c1822',(H,0,0),w=0); text('AIR',(1.1,-.118,4.00),.085,'#1c1822')
    # what you see through the window: a mountain of apples in a cold room
    B((hx,1.9,hz),(3.0,.05,3.0),'#a8ccdf',w=0); B((hx,1.0,hz-1.1),(3.0,1.8,.05),'#8a9aa8',w=0)
    for j in range(10):
        for i in range(9):
            for k in range(3):
                z=hz-.80+j*.135; y=.25+k*.20+j*.13
                if abs(i-4)*.155>.95-max(0,j-4)*.15: continue
                apple(hx+(i-4+.5*((j+k)%2))*.155+R(-.01,.01),y,z+R(-.01,.01),.088,random.choice(AP),.005,1)
    export('cadoor')
@A
def crate(): # wooden crate heaped with apples, 1.0 x .8, 0.62 high
    for z in(.10,.28,.46): B((0,-.39,z),(1.0,.03,.15),random.choice(('#d0a060','#c89452')),w=.008); B((0,.39,z),(1.0,.03,.15),'#c08c4c',w=.008); [B((s*.49,0,z),(.03,.78,.15),'#c89858',w=.008) for s in(-1,1)]
    [B((sx*.45,sy*.35,.28),(.07,.07,.56),'#a8743c',w=.008) for sx in(-1,1) for sy in(-1,1)]; B((0,0,.04),(.98,.78,.04),'#8a5e30',w=.006); B((0,0,.42),(.94,.74,.03),'#7a2018',w=0)
    for i in range(6):
        for k in range(5): apple(-.38+i*.152+R(-.01,.01),-.30+k*.150+R(-.01,.01),.50+.10*(1-((i-2.5)/2.6)**2)*(1-((k-2)/2.4)**2)+R(-.01,.01),.085,random.choice(AP),.006,1)
    apple(-.1,-.05,.68,.085,AP[0],.006,1); apple(.10,.05,.69,.085,AP[2],.006,1); export('crate')
@A
def proj(): # 1910s film projector, light goes toward +x, base z=0. about 2.3 m tall
    BK_,BR2,CH='#2c3446','#d8a040','#d4dae6'; IR='#3a4459'
    M_=lambda o,c,a=.3,b=.6:setm(o,mat(c,a,b))
    for sx,sy in((-.55,-.28),(-.55,.28),(.50,-.28),(.50,.28)): rod((sx*1.25,sy*1.5,.03),(sx*.62,sy*.8,.92),.050,IR,w=.012); cyl((sx*1.25,sy*1.5,.03),.10,.06,BK_,w=.010)
    [rod((-.55*.95,sy*1.1,.45),(.50*.95,sy*1.1,.45),.026,IR,w=.008) for sy in(-.28,.28)]; B((0,0,.96),(1.72,.66,.10),BK_,bev=.03,w=.014); M_(B((0,-.335,.96),(1.72,.02,.03),BR2,w=0),BR2)
    # lamp house: iron box with glowing slots and a chimney
    B((-.50,0,1.40),(.72,.58,.80),'#b8402e',bev=.05,w=.016); B((-.50,0,1.83),(.80,.66,.07),BK_,bev=.02,w=.012); [B((-.50,-.298,1.22+k*.095),(.44,.02,.035),BK_,w=0) for k in range(5)]; [setm(B((-.50,-.304,1.22+k*.095),(.40,.02,.020),'#ffffff',w=0),glow('#ffb040',2.6)) for k in range(5)]
    cyl((-.50,0,2.02),.13,.34,BK_,w=.013); cyl((-.50,0,2.24),.20,.07,BK_,r2=.13,w=.012); [M_(tor((-.50,0,1.93+k*.16),.135,.018,BR2,w=.004),BR2) for k in range(2)]; M_(tor((-.20,-.30,1.72),.035,.010,BR2,(H,0,0),w=.003),BR2)
    [M_(cyl((-.50+sx*.31,-.298,1.40+sz*.34),.020,.02,BR2,(H,0,0),w=.003,v=12),BR2) for sx in(-1,1) for sz in(-1,1)]
    M_(rod((-.14,0,1.42),(.12,0,1.42),.15,BR2,w=.012),BR2); M_(rod((.10,0,1.42),(.16,0,1.42),.19,CH,w=.010),CH)
    # the head: gate, sprockets, lens
    B((.38,0,1.42),(.40,.34,.72),BK_,bev=.05,w=.015); B((.38,-.185,1.42),(.34,.04,.64),'#46526c',bev=.03,w=.008)
    M_(rod((.58,0,1.42),(.92,0,1.42),.105,BR2,w=.012),BR2); M_(rod((.86,0,1.42),(1.00,0,1.42),.135,BR2,w=.012),BR2); setm(cyl((1.005,0,1.42),.105,.02,'#ffffff',(0,H,0),w=0),glow('#fff0c0',3.0)); [M_(tor((.66+.09*k,0,1.42),.108,.014,CH,(0,H,0),w=.003),CH) for k in range(2)]
    for z in(1.66,1.20): M_(cyl((.38,-.25,z),.085,.10,CH,(H,0,0),w=.008),CH); [cyl((.38+.088*cos(a),-.25,z+.088*sin(a)),.012,.07,CH,(H,0,0),w=0,v=6) for a in[i*pi/6 for i in range(12)]]; M_(cyl((.38,-.31,z),.03,.03,BR2,(H,0,0),w=.004),BR2)
    setm(B((.30,-.212,1.43),(.10,.02,.12),'#ffffff',w=0),glow('#ffe0a0',3.2)); B((.30,-.208,1.43),(.16,.02,.18),'#14141c',w=.004)
    # reels: top feed, bottom take-up
    def reel(x,z,r,fill):
        for y in(-.30,-.16):
            M_(tor((x,y,z),r,.022,CH,(H,0,0),w=.008),CH); [M_(rod((x+.07*cos(a),y,z+.07*sin(a)),(x+r*cos(a),y,z+r*sin(a)),.020,CH,w=.005),CH) for a in[i*2*pi/6+.3 for i in range(6)]]; M_(cyl((x,y,z),.085,.03,BR2,(H,0,0),w=.006),BR2)
        o=cyl((x,-.23,z),fill,.11,'#8a5a3a',(H,0,0),w=.006,v=40); [tor((x,-.23,z),fill*(1-k*.18),.058,('#7a4c30','#9a6a46')[k%2],(H,0,0),w=0) for k in range(3)]
        M_(cyl((x,-.34,z),.035,.05,BR2,(H,0,0),w=.005),BR2)
    rod((.38,-.06,1.74),(.20,-.06,2.34),.045,IR,w=.011); rod((.20,-.06,2.34),(.20,-.20,2.34),.035,IR,w=.008); reel(.20,2.34,.46,.36)
    rod((.38,-.06,1.10),(.46,-.06,.62),.040,IR,w=.010); rod((.46,-.06,.62),(.46,-.20,.62),.035,IR,w=.008); reel(.46,.62,.36,.20)
    # the film strip with its frames
    def strip(P_):
        for a,b in zip(P_,P_[1:]):
            d=Vector(b)-Vector(a); L_=d.length; an=math.atan2(d.z,d.x); m_=Vector(a)+d/2; o=B(tuple(m_),(L_*1.04,.095,.008),'#4a2c1c',w=.003,bev=0); o.rotation_euler=(0,-an,0)
    strip([(.20+.36*cos(a),-.23,2.34+.36*sin(a)) for a in(-.2,-.45,-.7)]+[(.49,-.245,1.98),(.47,-.25,1.80),(.46,-.25,1.68)]); strip([(.30,-.25,1.64),(.285,-.25,1.56),(.28,-.25,1.50)]); strip([(.28,-.25,1.36),(.285,-.25,1.28),(.30,-.25,1.22)]); strip([(.46,-.25,1.18),(.50,-.25,1.05),(.56,-.245,.92),(.62,-.23,.78),(.64,-.23,.72)])
    M_(cyl((.38,-.24,1.0),.0001,.001,CH,w=0),CH); export('proj')
@A
def crank(): # crank on the side of the head, pivot at origin, handle out at r=.24 along +x
    c='#d4dae6'; setm(cyl((0,0,0),.055,.10,'#d8a040',(H,0,0),w=.008),mat('#d8a040',.3,.6)); setm(rod((0,-.05,0),(.26,-.05,0),.026,c,w=.007),mat(c,.3,.6)); rod((.26,-.03,0),(.26,-.22,0),.040,'#8a4a24',w=.009); export('crank')
BZ=('#5a3a28','#7a4c2c','#3e2a22')
@A
def turk(): # bronze turkey facing -y, feet z=0, ~1.0 tall
    body=[blob((0,.06,.50),(.27,.34,.28)),blob((0,-.14,.50),(.25,.24,.27)),blob((0,-.20,.62),(.17,.17,.20)),blob((0,.34,.56),(.14,.20,.15)),blob((-.20,.06,.34),(.12,.15,.15)),blob((.20,.06,.34),(.12,.15,.15))]
    melt(body,.022,7,lambda p:'#4a3026' if p[2]>.30 else '#3a2620',.014)
    for s in(-1,1): # wings with layered feathers
        w_=ico((s*.265,.08,.50),.20,'#6a452c',3,1,.011,0); w_.scale=(.36,1.25,.88); [ico((s*(.315-.006*k),.02+.085*k,.40+.01*k),.085,('#c98f4e','#e8d8b8','#8a5e38')[k%3],2,1,.007,0).__setattr__('scale',(.30,.60,1.25)) for k in range(4)]
    for row,(r,z,n,c,c2) in enumerate(((.66,.60,13,'#6a4028','#f0e2c4'),(.47,.60,11,'#8a5632','#2c1e1c'))): # the fan
        for i in range(n):
            a=(i-(n-1)/2)*(2.45/(n-1)); d=Vector((sin(a),0,cos(a))); b=Vector((0,.40-.05*row,.50)); u=b+d*r*.56
            o=ico(tuple(u),.5,c,3,1,.016/1,0); o.scale=(.155,.040,r*.90); o.rotation_euler=(0,a,0)
            e=b+d*(r*.93); q=ico(tuple(e+Vector((0,-.018,0))),.5,c2,3,1,.0,0); q.scale=(.120,.040,.115); q.rotation_euler=(0,a,0)
    nk=melt(chain([(0,-.24,.70,.110),(0,-.33,.84,.072),(0,-.35,.96,.062),(0,-.36,1.04,.080)])+[blob((0,-.38,1.07),(.088,.10,.090))],.012,5,lambda p:'#d83a3a' if p[2]<.93 else '#7fb4dc',.012)
    for i in range(8): a=i*2.4; ico((.055*cos(a),-.40+.02*sin(a),.80+.018*i),.030,'#e04040',2,1,.004,0) # wattles
    melt(chain([(0,-.455,1.085,.026),(.028,-.50,1.03,.024),(.040,-.505,.95,.020),(.040,-.50,.90,.022)]),.006,3,lambda p:'#e83a3a',.007) # snood
    cyl((0,-.50,1.055),.034,.11,'#f2b53a',(H+.25,0,0),r2=.004,w=.008,v=16)
    for s in(-1,1): ico((s*.070,-.425,1.115),.050,'#ffffff',3,1,.008,0); ico((s*.076,-.468,1.115),.020,'#16121a',2,1,0,0)
    for s in(-1,1): rod((s*.11,.02,.30),(s*.12,-.01,.05),.024,'#d88a4a',w=.008); [rod((s*.12,-.01,.03),(s*.12+k*.07,-.13+.03*abs(k),.015),.017,'#d88a4a',w=.006) for k in(-1,0,1)]; rod((s*.12,-.01,.03),(s*.12,.07,.015),.015,'#d88a4a',w=.005)
    export('turk')
def banana(loc,an,tilt,L=.30,r=.032,c='#6fae2e',tip='#3a4a1a',w=.006):
    def f():
        n=11; m=12; V=[];F_=[]; R0=L*.72
        for i in range(n):
            u=i/(n-1); a=(u-.5)*1.55; x=R0*sin(a); z=R0*(1-cos(a)); rr=r*(1-abs(2*u-1)**5*.62)*(1 if 0<i<n-1 else .55); tx,tz=cos(a),sin(a)
            V+=[(x-tz*rr*cos(k*2*pi/m),rr*sin(k*2*pi/m),z+tx*rr*cos(k*2*pi/m)) for k in range(m)]
        F_=[(i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k) for i in range(n-1) for k in range(m)]+[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]
        o=mesh('b',V,F_,mat(c,.45),w,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
        for q in o.data.polygons: q.use_smooth=len(q.vertices)==4
        a=.775; rod((R0*sin(a),0,R0*(1-cos(a))),(R0*sin(a)+.035,0,R0*(1-cos(a))+.042),r*.36,shade(c,.72),w=w*.7); ico((-R0*sin(a),0,R0*(1-cos(a))),r*.34,tip,2,1,0,0)
    e=grp(f,loc,0,1); e.rotation_euler=(tilt,0,an); return e
@A
def bnch(): # hanging green bunch, top z=0, 1.05 long, r~.3
    rod((0,0,.06),(0,0,-1.02),.040,'#5a7a2a',w=.008)
    for j in range(6):
        for i in range(10):
            a=i*2*pi/10+j*.31; z=-.14-j*.155; rr=.115
            def f(a=a): pass
            e=banana((0,0,0),0,0,.30-.008*j,.036,random.choice(('#6fae2e','#7cba36','#62a028')),w=.006); e.rotation_euler=(0,-1.15,0); e2=bpy.data.objects.new('p',None); bpy.context.collection.objects.link(e2); e.parent=e2; e.location=(.17,0,.02); e2.location=(0,0,z); e2.rotation_euler=(0,0,a)
    export('bnch')
@A
def ban1(): # the one ripe banana, big and detailed, lying along x, middle at origin
    banana((0,0,-.05),0,0,.42,.050,'#ffd21e','#5a3a1a',.010); [ico((-.10+.07*k,-.049,-.05+.012*abs(k-1)),.012,'#8a5a20',2,.5,0,0) for k in range(4)]; slab((.0,-.055,-.045),(.075,.055,.006),'#e0303a',.02,.003); export('ban1')
@A
def ddoor(): # dome entrance: frame, canopy. opening 1.5 x 2.3, face y=0 toward -y
    BL,BD='#2f7ad0','#1f5ca8'; OW,OH=1.56,2.34
    for s in(-1,1): B((s*(OW/2+.14),.35,OH/2),(.28,1.0,OH),BL,bev=.03,w=.018); B((s*(OW/2+.14),-.17,OH/2),(.12,.05,OH-.1),'#ffffff',bev=.01,w=.006); [setm(cyl((s*(OW/2+.14),-.20,z),.030,.03,'#d4dae6',(H,0,0),w=.005,v=12),mat('#d4dae6',.3,.5)) for z in(.3,.9,1.5,2.1)]
    B((0,.35,OH+.20),(OW+.56,1.0,.40),BL,bev=.03,w=.018); slab((0,-.19,OH+.20),(1.72,.30,.03),'#ffc42e',.05,.009); text('KEEP SHUT',(0,-.21,OH+.20),.22,'#1c1822'); B((0,.35,.02),(OW+.56,1.0,.04),'#8a94a8',w=.010)
    for s in(-1,1): B((s*.62,-.28,OH+.56),(.26,.20,.18),'#f4f6fa',bev=.03,w=.010); setm(B((s*.62,-.39,OH+.56),(.18,.03,.11),'#ffffff',w=0),glow('#ff4a3a',1.6))
    export('ddoor')
@A
def dleaf(): # the door leaf, hinge at origin, reaches toward +x, 1.5 x 2.26
    BL='#2f7ad0'; W_,H_=1.50,2.26
    for x in(.09,W_-.09): B((x,0,H_/2),(.18,.09,H_),BL,bev=.02,w=.014)
    for z in(.15,H_-.10,1.02): B((W_/2,0,z),(W_,.09,.20 if z!=.15 else .30),BL,bev=.02,w=.014)
    setm(B((W_/2,0,1.60),(W_-.34,.02,1.0),'#bfe4f4',w=0),mat('#bfe4f4',.1,.1)); setm(B((W_/2,0,.62),(W_-.34,.02,.66),'#bfe4f4',w=0),mat('#bfe4f4',.1,.1)); [rod((W_/2-.35,-.02,1.25+k*.0),(W_/2+.0,-.02,1.9),.012,'#ffffff',w=0) for k in(0,)]
    for y in(-1,1): setm(rod((W_-.10,y*.13,.85),(W_-.10,y*.13,1.42),.030,'#d4dae6',w=.008),mat('#d4dae6',.25,.6)); [rod((W_-.10,0,z),(W_-.10,y*.13,z),.020,'#aab2c4',w=.005) for z in(.87,1.40)]
    B((W_/2,-.05,1.02),(.9,.02,.15),'#ffffff',bev=.01,w=.004); text('ONE AT A TIME',(W_/2,-.064,1.02),.092,'#e0242e'); export('dleaf')
@A
def tnet(): # tennis net
    [rod((s*2.6,0,0),(s*2.6,0,1.05),.05,'#3a4459',w=.012) for s in(-1,1)]; B((0,0,1.0),(5.2,.03,.09),'#ffffff',w=.007); [rod((-2.6+i*.2,0,.08),(-2.6+i*.2,0,.96),.008,'#2c3446',w=0) for i in range(27)]; [rod((-2.6,0,.12+k*.14),(2.6,0,.12+k*.14),.008,'#2c3446',w=0) for k in range(7)]; export('tnet')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
