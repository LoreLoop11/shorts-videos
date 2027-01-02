# sleep experiment video: lab chair, lamp bank, horn speaker, knife switch, brain-wave machine, shock box, metronome, bed, road car, door in the mind
import os
_ee=__file__; _xe=open(_ee.rsplit('/',1)[0]+'/exp15.py').read().split("clear()\nfor n in (os.environ")[0].replace('__file__','_ee')
exec(_xe); J={}
from math import radians
def lathe(pr,n,c,at=(0,0,0),rot=(0,0,0),w=.006,rough=.25):
    V=[(r*cos(k*2*pi/n),r*math.sin(k*2*pi/n),z) for r,z in pr for k in range(n)]
    F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(pr)-1) for k in range(n)]; o=fixn(mesh('lt',V,F_,mat(c,rough),w)); o.location=at; o.rotation_euler=rot; return o
TEAL,TEAL2='#3f9c98','#2c7a78'; CHR='#d6dce8'; BRS='#f0b43c'; WD,WD2='#a8622e','#84481f'; INKB='#2a2430'
@A
def labc(): # padded lab chair facing -y, seat top z .52, arms with open leather cuffs
    cyl((0,.05,.03),.46,.06,STD,w=.014,v=40,bev=.01); cyl((0,.05,.17),.10,.26,CHR,w=.010,v=28); cyl((0,.05,.28),.20,.05,STD,w=.010,v=28); B((0,.02,.345),(.78,.74,.07),STL,bev=.02,w=.012)
    for i in range(3): B((-.245+.245*i,-.02,.45),(.245,.80,.15),TEAL,bev=.055,w=.012)
    for i in range(3): o=B((-.235+.235*i,.44,.98),(.235,.17,.94),TEAL,bev=.06,w=.012); o.rotation_euler[0]=-.10
    o=B((0,.53,.98),(.80,.05,1.02),STL,bev=.02,w=.012); o.rotation_euler[0]=-.10
    for x in(-.12,.12):
        for z in(.74,1.02,1.28): ico((x,.345+.10*(z-.98),z),.022,TEAL2,2,1,.004,0)
    for s in(-1,1): rod((s*.10,.56,1.42),(s*.10,.58,1.62),.022,CHR,w=.006)
    B((0,.54,1.72),(.52,.15,.26),TEAL,bev=.07,w=.012)
    for s in(-1,1):
        tube([(s*.47,.40,.60,.028),(s*.49,.36,.78,.028),(s*.49,.10,.82,.028),(s*.49,-.34,.80,.028),(s*.48,-.40,.64,.028),(s*.40,-.34,.40,.028)],CHR,.008,40,12); B((s*.49,-.02,.86),(.15,.62,.07),TEAL,bev=.03,w=.011)
        B((s*.49,-.24,.865),(.175,.085,.085),'#8a4f28',bev=.012,w=.009); B((s*.575,-.24,.87),(.012,.06,.05),BRS,bev=.004,w=.004)
    export('labc')
LP=((-.36,1.52),(.36,1.52),(0,.92))
@A
def strb(): # three flood lamps on a stand, facing -y. Lens centres at y=-.20, x/z = LP
    for a in(pi/2,pi/2+2*pi/3,pi/2-2*pi/3): rod((0,0,.42),(.52*cos(a),.52*sin(a),.03),.026,STD,w=.008); ico((.52*cos(a),.52*sin(a),.04),.045,DK,2,1,.006,0)
    rod((0,0,.20),(0,.05,1.86),.036,STL,w=.010); cyl((0,.02,.62),.06,.10,DK,w=.008,v=20)
    B((0,.07,1.52),(1.02,.05,.07),STL,bev=.01,w=.010); B((0,.07,.92),(.18,.05,.07),STL,bev=.01,w=.010)
    for x,z in LP:
        lathe([(.02,.20),(.09,.20),(.13,.14),(.20,.05),(.29,-.09),(.325,-.16),(.335,-.20),(.315,-.205),(.30,-.16)],44,'#e8553c',(x,-.02,z),(-H,0,0),.013,.35); 
        setm(tor((x,-.215,z),.322,.022,CHR,(H,0,0),w=.008),mat(CHR,.25)); cyl((x,-.10,z),.285,.01,'#fff3c4',(H,0,0),w=0,v=40); setm(ico((x,-.15,z),.09,'#fff6d0',3,1,0,0),mat('#fff6d0',.2))
        for k in range(5): tor((x,.06+.022*k,z),.155-.012*k,.008,'#b83a28',(H,0,0),w=0)
        rod((x-.10,.05,z),(x+.10,.05,z),.02,STL,w=.006)
        for a in range(4): q=a*pi/2+pi/4; rod((x+.32*cos(q),-.235,z+.32*sin(q)),(x+.10*cos(q),-.27,z+.10*sin(q)),.007,STD,w=0)
        tor((x,-.27,z),.10,.008,STD,(H,0,0),w=0)
    tube([(.0,.12,.92,.014),(.05,.30,.60,.014),(.12,.34,.10,.014),(.5,.5,.015,.014)],DK,.005,30,10); export('strb')
@A
def horn(): # big brass horn on a wooden amplifier, mouth toward -y, centre of the mouth (0,-.52,1.42)
    B((0,.10,.42),(.80,.62,.84),WD,bev=.035,w=.015); B((0,-.215,.42),(.68,.03,.70),'#e9d3a4',bev=.02,w=.008); B((0,.10,.86),(.86,.68,.05),WD2,bev=.015,w=.012)
    for i in range(3): x=-.21+.21*i; cyl((x,-.245,.24),.060,.05,DK,(H,0,0),w=.008,v=26); o=B((x+.02*(i-1),-.275,.262),(.012,.01,.05),WH,bev=0,w=0)
    cyl((0,-.235,.55),.165,.02,DK,(H,0,0),w=.008,v=40); cyl((0,-.248,.55),.145,.01,WH,(H,0,0),w=0,v=40)
    for k in range(9): a=pi*(.15+.7*k/8); rod((.115*cos(a),-.256,.52+.115*sin(a)),(.137*cos(a),-.256,.52+.137*sin(a)),.005,DK if k<6 else RED,w=0)
    rod((0,-.258,.50),(.085,-.258,.62),.007,RED,w=0)
    for s in(-1,1): cyl((s*.34,.10,-.0),.05,.05,DK,w=.006,v=18)
    setm(tube([(0,.18,.88,.055),(0,.26,1.02,.060),(0,.30,1.20,.070),(0,.20,1.36,.085),(0,.06,1.42,.100)],BRS,.011,40,24),mat(BRS,.28))
    N=10; V=[]; n=60; pr=[(.100,.06),(.120,-.04),(.16,-.16),(.23,-.29),(.33,-.41),(.47,-.50),(.56,-.52),(.575,-.505),(.55,-.49),(.45,-.465),(.31,-.38),(.21,-.27),(.14,-.15),(.095,-.03),(.075,.05)]
    for i,(r,y) in enumerate(pr):
        for k in range(n): a=k*2*pi/n; f=1+.035*abs(math.sin(a*N/2))*min(1,max(0,(r-.12)/.3)); V.append((r*f*cos(a),y,1.42+r*f*sin(a)))
    F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(pr)-1) for k in range(n)]; o=fixn(mesh('hn',V,F_,mat(BRS,.28),.014)); cyl((0,.045,1.42),.075,.01,'#4a2c14',(H,0,0),w=0,v=24)
    export('horn')
@A
def swth(): # knife switch board on a post, facing -y. Lever hinge (0,-.10,.98)
    B((0,.06,.62),(.12,.10,1.24),STD,bev=.01,w=.010); cyl((0,.06,.03),.30,.06,STD,w=.012,v=36); B((0,0,1.14),(.62,.08,.86),'#4a4f63',bev=.03,w=.015); B((0,-.045,1.14),(.52,.02,.76),'#f0e6cc',bev=.02,w=.008)
    for x in(-.10,.10): B((x,-.085,.98),(.045,.07,.11),BRS,bev=.008,w=.007); [B((x+d,-.095,1.36),(.014,.09,.13),BRS,bev=.004,w=.005) for d in(-.024,.024)]
    for x in(-.20,.20):
        for z in(.84,1.45): cyl((x,-.065,z),.022,.02,STL,(H,0,0),w=.005,v=14)
    V=[(.02,-.060,1.315-.22),(-.055,-.060,1.20-.10),(-.005,-.060,1.20-.10),(-.03,-.060,.99+.02),(.055,-.060,1.14),(.008,-.060,1.14)]
    text('ZAP!',(0,-.062,.84),.15,RED,(H,0,0),.004); export('swth')
@A
def swlv(): # its lever, hinge at the origin, points up (+z) when closed
    for x in(-.10,.10): B((x,0,.20),(.016,.045,.44),'#f6c860',bev=.004,w=.006)
    B((0,0,.43),(.30,.055,.05),DK,bev=.01,w=.008); rod((0,0,.44),(0,-.0,.56),.028,DK,w=.008); rod((-.17,0,.60),(.17,0,.60),.052,RED,w=.012); [ico((s*.17,0,.60),.055,RED,3,1,.012,0) for s in(-1,1)]; export('swlv')
@A
def eegm(): # brain-wave machine, front -y, 2.0 wide. Paper window: x -.62...62, z .98..1.40, tilted
    B((0,.10,.42),(2.0,.80,.84),'#5f8f9c',bev=.03,w=.016); B((0,.16,1.16),(2.0,.62,.70),'#74a6b2',bev=.05,w=.016); B((0,-.155,1.20),(1.42,.03,.56),'#3a4a58',bev=.02,w=.010)
    for s in(-1,1): cyl((s*.73,-.17,1.20),.062,.10,CHR,w=.007,v=28) if 0 else rod((s*.70,-.20,.94),(s*.70,-.20,1.46),.040,CHR,w=.008)
    for i in range(8): x=-.84+.24*i; cyl((x,-.325,.64),.060,.05,INKB,(H,0,0),w=.008,v=26); cyl((x,-.352,.64),.040,.01,CHR,(H,0,0),w=0,v=22); rod((x,-.36,.64),(x+.028*cos(i*2.1),-.36,.64+.03),.006,RED,w=0)
    for i in range(3): x=-.60+.60*i; B((x,-.315,.36),(.44,.03,.24),WH,bev=.015,w=.009); rod((x,-.335,.27),(x+.10*(i-1)+.04,-.335,.42),.008,RED,w=0); [rod((x+.17*cos(pi*(.15+.7*k/6)),-.333,.27+.17*sin(pi*(.15+.7*k/6))),(x+.145*cos(pi*(.15+.7*k/6)),-.333,.27+.145*sin(pi*(.15+.7*k/6))),.005,INKB,w=0) for k in range(7)]
    for i in range(6): ico((-.70+.28*i,-.06,1.525),.036,(RED,YE,'#3ad07a')[i%3],2,1,.006,0)
    B((0,.16,1.535),(1.80,.44,.05),'#4f7c88',bev=.015,w=.010)
    for x in(-.86,.86):
        for y in(-.18,.38): cyl((x,y,.03),.06,.06,DK,w=.007,v=18)
    for s in(-1,1): tube([(s*.86,-.33,.72,.018),(s*.86,-.40,.78,.018),(s*.86,-.40,.94,.018),(s*.86,-.17,1.0,.018)],CHR,.006,20,10)
    export('eegm')
@A
def zapb(): # shock box on the floor: coil on top with a brass ball
    B((0,0,.20),(.62,.44,.40),'#c8402e',bev=.03,w=.015); B((0,-.225,.20),(.50,.02,.28),'#f0e6cc',bev=.015,w=.008)
    mesh('blt',[(.045,-.240,.325),(-.075,-.240,.185),(-.008,-.240,.185),(-.045,-.240,.075),(.075,-.240,.225),(.008,-.240,.225)],[(0,1,2),(0,2,5),(2,3,4),(2,4,5)],mat('#ffc42e',.5),.010)
    for s in(-1,1): cyl((s*.18,-.245,.20),.045,.04,DK,(H,0,0),w=.007,v=22); cyl((s*.22,.08,.43),.035,.07,BRS,w=.006,v=18)
    cyl((0,.02,.43),.16,.06,DK,w=.010,v=32); cyl((0,.02,.66),.075,.42,WD,w=.008,v=24); [tor((0,.02,.48+.030*i),.088,.016,'#e88a3a',w=.003) for i in range(13)]; cyl((0,.02,.89),.13,.04,DK,w=.008,v=32); setm(ico((0,.02,1.01),.11,BRS,3,1,.010,0),mat(BRS,.2)); export('zapb')
@A
def metr(): # wooden metronome facing -y, 1.0 high, pendulum hinge (0,-.20,.20)
    V=[]; 
    for z,w_,d in((.06,.34,.27),(1.0,.13,.12)): V+=[(-w_,-d,z),(w_,-d,z),(w_,d,z),(-w_,d,z)]
    o=mesh('bd',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],mat(WD,.5),.016); m=o.modifiers.new('b','BEVEL'); m.width=.03; m.segments=3; o.modifiers.move(1,0)
    B((0,0,.045),(.80,.64,.09),WD2,bev=.025,w=.014); B((0,0,1.02),(.32,.30,.06),WD2,bev=.02,w=.011); ico((0,0,1.09),.05,BRS,3,1,.007,0)
    a=math.atan2(.15,.94); mesh('fc',[(-.24,-.262,.15),(.24,-.262,.15),(.10,-.150,.93),(-.10,-.150,.93)],[(0,1,2,3)],mat('#f6e8c4',.6),.006)
    for k in range(9): z=.28+.065*k; y=-.270+.143*(z-.15)/.78; w_=.17-.11*(z-.15)/.78; rod((-w_,y+.02,z),(-w_*.45,y+.02,z),.006,INKB,w=0); rod((w_,y+.02,z),(w_*.45,y+.02,z),.006,INKB,w=0)
    tor((.35,0,.30),.05,.014,BRS,(0,H,0),w=.005); [cyl((x,y,.0),.04,.04,DK,w=.005,v=16) for x in(-.32,.32) for y in(-.24,.24)]; export('metr')
@A
def mtpn(): # pendulum, hinge at the origin
    rod((0,0,0),(0,0,.92),.014,CHR,w=.006); mesh('wt',[(-.055,-.03,.58),(.055,-.03,.58),(.085,-.03,.72),(-.085,-.03,.72),(-.055,.03,.58),(.055,.03,.58),(.085,.03,.72),(-.085,.03,.72)],[(0,1,2,3),(5,4,7,6),(4,0,3,7),(1,5,6,2),(3,2,6,7),(4,5,1,0)],mat(RED,.3),.010); cyl((0,0,0),.035,.05,BRS,(H,0,0),w=.005,v=20); export('mtpn')
@A
def bedd(): # single bed along x, head at -x, mattress top z .62, width 1.1 in y
    for x,h in((-1.16,1.34),(1.16,.86)):
        B((x,0,h/2+.10),(.09,1.18,h-.25),WD,bev=.03,w=.014); B((x,0,h),(.13,1.26,.09),WD2,bev=.03,w=.012)
        for s in(-1,1): cyl((x,s*.60,h/2),.055,h,WD2,w=.010,v=22); ico((x,s*.60,h+.08),.075,BRS,3,1,.009,0)
    B((0,0,.34),(2.28,1.10,.16),WD,bev=.02,w=.013); B((0,0,.51),(2.22,1.06,.22),'#f4f0ff',bev=.08,w=.013)
    melt([blob((-.78,0,.70),(.27,.44,.12)),blob((-.98,-.34,.69),(.08,.08,.06)),blob((-.98,.34,.69),(.08,.08,.06)),blob((-.58,-.34,.69),(.08,.08,.06)),blob((-.58,.34,.69),(.08,.08,.06))],.014,6,lambda p:'#ffffff',.012); export('bedd')
@A
def blkt(): # puffy patchwork blanket over a sleeper lying along x, feet +x. Local z=0 is the mattress top
    O=[blob((-.16+.10*i,0,.02),(.16,.60,.30-.008*i)) for i in range(12)]+[blob((1.02,.0,.12),(.10,.34,.30))]+[blob((-.20+.14*i,s*.56,-.16),(.10,.06,.20)) for i in range(10) for s in(-1,1)]
    cs=('#3a6ad0','#5a8cf0','#ffd24a','#4a7ae0','#7aa6ff')
    melt(O,.018,7,lambda p:('#ffffff' if p[0]<-.20 else cs[(int((p[0]+2)/.19)+int((p[1]+2)/.21)*2)%5]),.014); export('blkt')
@A
def rcar(): # open-top 1950s car, nose toward -y, 1.9 wide, 4.4 long. Driver seat (.42,.35), seat top z .62
    C,C2='#f26a4a','#c94a30'
    def sec(y,w_,h,z0,r=.16,n=40): # rounded section
        P_=[]
        for k in range(n):
            a=2*pi*k/n; c,s=cos(a),sin(a); e=.45; P_.append((math.copysign(abs(c)**e,c)*w_,y,z0+h/2+math.copysign(abs(s)**e,s)*h/2))
        return P_
    V=[]; S_=[(-2.16,.60,.30,.46),(-2.10,.80,.46,.38),(-1.95,.90,.56,.34),(-1.4,.95,.64,.31),(-.75,.96,.68,.30),(-.55,.96,.68,.30)]; n=40
    for y,w_,h,z0 in S_: V+=sec(y,w_,h,z0)
    F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(S_)-1) for k in range(n)]+[tuple(range(n)),tuple((len(S_)-1)*n+k for k in range(n))]; fixn(mesh('hood',V,F_,mat(C,.25),.018))
    V=[]; S2=[(.95,.96,.66,.32),(1.5,.94,.64,.34),(1.95,.86,.56,.38),(2.15,.66,.38,.46)]
    for y,w_,h,z0 in S2: V+=sec(y,w_,h,z0)
    F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(S2)-1) for k in range(n)]+[tuple(range(n)),tuple((len(S2)-1)*n+k for k in range(n))]; fixn(mesh('boot',V,F_,mat(C,.25),.018))
    for s in(-1,1): B((s*.90,.20,.63),(.13,1.62,.60),C,bev=.05,w=.016); B((s*.965,.20,.70),(.02,1.5,.03),CHR,bev=.004,w=.005); B((s*.965,-1.3,.70),(.02,1.2,.03),CHR,bev=.004,w=.005); B((s*.975,.42,.82),(.03,.16,.03),CHR,bev=.008,w=.006)
    B((0,.20,.36),(1.7,1.6,.06),'#3a2a30',bev=0,w=0); B((0,.55,.52),(1.56,.62,.22),'#fff0d0',bev=.07,w=.012); o=B((0,.90,.82),(1.56,.18,.62),'#fff0d0',bev=.07,w=.012); o.rotation_euler[0]=-.14; B((0,-.50,.90),(1.66,.20,.18),C2,bev=.05,w=.012)
    # windscreen, steering wheel
    for s in(-1,1): rod((s*.80,-.60,.96),(s*.72,-.42,1.42),.026,CHR,w=.008)
    rod((-.72,-.42,1.42),(.72,-.42,1.42),.026,CHR,w=.008); rod((-.80,-.60,.97),(.80,-.60,.97),.024,CHR,w=.008)
    o=tor((.42,-.24,1.02),.20,.020,'#fff0d0',(H-.45,0,0),w=.008); rod((.42,-.48,.90),(.42,-.24,1.02),.022,CHR,w=.006); rod((.22,-.24,1.02),(.62,-.24,1.02),.014,CHR,w=.005)
    # nose: grille, lights, bumper
    B((0,-2.155,.60),(1.02,.06,.24),INKB,bev=.04,w=.010); [B((-.42+.105*i,-2.19,.60),(.028,.03,.20),CHR,bev=.005,w=.004) for i in range(9)]; B((0,-2.20,.60),(1.04,.02,.03),CHR,bev=.005,w=.004)
    for s in(-1,1): cyl((s*.70,-2.02,.74),.165,.20,CHR,(H,0,0),w=.012,v=36); cyl((s*.70,-2.125,.74),.135,.03,'#fff6cc',(H,0,0),w=.005,v=36); setattr(ico((s*.70,-2.130,.74),.125,'#fffbe6',3,1,0,0),'scale',(1,.34,1))
    o=rod((-.92,-2.26,.40),(.92,-2.26,.40),.066,CHR,w=.013); [ico((s*.92,-2.26,.40),.07,CHR,3,1,.013,0) for s in(-1,1)]; [B((s*.34,-2.33,.43),(.09,.07,.20),CHR,bev=.03,w=.009) for s in(-1,1)]; B((0,-2.335,.40),(.34,.01,.13),'#fff6dc',bev=.01,w=.007)
    rod((0,-2.05,.935),(0,-1.2,1.0),.016,CHR,w=.005); ico((0,-2.08,.96),.045,CHR,2,1,.006,0)
    for s in(-1,1):
        for y in(-1.35,1.38):
            cyl((s*.86,y,.34),.34,.22,'#2c2832',(0,H,0),w=.014,v=44,bev=.03); cyl((s*.975,y,.34),.235,.015,'#fff8ea',(0,H,0),w=0,v=40); cyl((s*.98,y,.34),.165,.02,CHR,(0,H,0),w=.004,v=32); ico((s*.985,y,.34),.055,RED,2,.5,0,0)
            V=[]; m=16
            for q in(0,1):
                for k in range(m+1): a=pi*(k/m); V.append((s*(.80+.17*q),y+.45*cos(a),.36+.45*math.sin(a)))
            o=mesh('arc',V,[(k,k+1,m+2+k,m+1+k) for k in range(m)],mat(C2,.3),.020)
    export('rcar')
@A
def mdor(): # heavy round-topped door, hinge at the origin (x=0), opens about z. 1.3 wide (to +x), 2.5 high, face -y
    def arch(w0,w1,h,y,nn=18):
        r=(w1-w0)/2; cx=(w0+w1)/2; P_=[(w0,y,0),(w1,y,0)]+[(cx+r*cos(pi*k/nn),y,h-r+r*math.sin(pi*k/nn)) for k in range(nn+1)]; return P_
    def slab(w0,w1,h,y0,y1,c,w):
        a=arch(w0,w1,h,y0); b=arch(w0,w1,h,y1); n=len(a); return fixn(mesh('sl',a+b,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],mat(c,.5),w))
    o=slab(0,1.3,2.5,-.07,.07,'#8a4fc0',.018); [setattr(q,'use_smooth',False) for q in o.data.polygons]
    for i in range(1,5): B((.26*i,-.072,1.05),(.022,.012,2.0),'#6a38a0',bev=0,w=0)
    for z in(.45,1.75): B((.62,-.085,z),(1.20,.03,.13),STD,bev=.01,w=.009); [ico((.12+.25*k,-.105,z),.03,STL,2,.7,.005,0) for k in range(5)]
    setm(ico((1.12,-.15,1.10),.075,BRS,3,1,.010,0),mat(BRS,.25)); cyl((1.12,-.09,1.10),.06,.06,BRS,(H,0,0),w=.006,v=24); export('mdor')
@A
def mfrm(): # its frame, opening 1.3 wide from x=0
    P_=[(-.11,0,0)]+[(-.11,0,z) for z in(.6,1.2,1.85)]; r=.76; cx=.65
    Q_=[(-.11,0,0,.12),(-.11,0,.9,.12),(-.11,0,1.80,.12)]+[(cx-r*cos(pi*k/8),0,1.86+r*math.sin(pi*k/8),.12) for k in range(1,8)]+[(1.41,0,1.80,.12),(1.41,0,.9,.12),(1.41,0,0,.12)]
    tube(Q_,'#ffb0c4',.016,90,18); export('mfrm')
@A
def tapr(): # roll of tape, axis y
    V=[]; lathe([(.10,-.055),(.17,-.055),(.17,.055),(.10,.055),(.10,-.055)],48,'#f0d08a',(0,0,0),(H,0,0),.012,.5); lathe([(.098,-.06),(.108,-.06),(.108,.06),(.098,.06),(.098,-.06)],40,'#b06a34',(0,0,0),(H,0,0),.004,.6); export('tapr')
@A
def jars(): # shelf clutter: specimen jars, books, skull-free
    for i,(x,c,h) in enumerate(((-.62,'#9be07a',.30),(-.40,'#ff9a6a',.24),(.30,'#7ac8f0',.28),(.56,'#e8a0f0',.22))): cyl((x,0,h/2),.09,h,c,w=.009,v=26); cyl((x,0,h+.03),.095,.06,DK,w=.008,v=26); B((x,-.088,h*.45),(.10,.01,.09),WH,bev=0,w=.003)
    for i,c in enumerate(('#3a9aff','#ff5a5a','#ffc42e','#5ab86a')): B((-.17+.085*i,0,.17),(.07,.20,.34-.03*(i%2)),c,bev=.008,w=.008)
    export('jars')
@A
def cact(): # desert cactus
    for P_ in([(0,0,0,.17),(0,0,.9,.18),(0,0,1.9,.15),(0,0,2.05,.10)],[(0,0,.9,.10),(.38,0,.95,.11),(.46,0,1.15,.11),(.46,0,1.55,.09)],[(0,0,1.15,.09),(-.34,0,1.2,.10),(-.40,0,1.4,.10),(-.40,0,1.75,.08)]): melt(chs(P_,.05),.03,5,lambda p:'#4fa45a',.016)
    export('cact')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n](); print('made',n)
