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
def gdog(): # guard dog sitting, facing -y, feet z=0; neck joint at (0,-.10,.80)
    C1,C2='#5a4a52','#c88a50'
    O=[blob((0,.16,.22),(.24,.27,.21)),blob((0,.06,.42),(.20,.20,.23)),blob((0,-.02,.62),(.175,.16,.18)),blob((0,-.06,.76),(.125,.12,.13))]
    for s in(-1,1): O+=chs([(s*.10,-.08,.52,.095),(s*.105,-.17,.28,.062),(s*.105,-.18,.06,.056)],.02)+[blob((s*.105,-.225,.042),(.066,.095,.046)),blob((s*.22,.07,.16),(.11,.19,.15)),blob((s*.24,-.10,.045),(.062,.12,.046))]
    O+=chs([(.04,.38,.10,.06),(.24,.44,.06,.050),(.40,.34,.06,.040),(.46,.20,.07,.022)],.02)
    cf=lambda p:min(spv(p,(0,-.19,.58),(.12,.10,.17)),spv(p,(.105,-.24,.04),(.09,.12,.11)),spv(p,(-.105,-.24,.04),(.09,.12,.11)),spv(p,(.24,-.17,.03),(.09,.09,.09)),spv(p,(-.24,-.17,.03),(.09,.09,.09)))
    melt(O,.0115,7,lambda p:C2 if cf(p)<0 else C1,.012,cf)
    for s in(-1,1):
        for k in(-1,0,1): rod((s*.105+k*.022,-.305,.030),(s*.105+k*.022,-.322,.045),.006,'#2a1a20',w=0)
    tor((0,-.065,.735),.135,.030,'#c82836',(.30,0,0),w=.008)
    for k in range(9):
        a=-pi/2+(k-4)*.42; d=Vector((cos(a),sin(a),-.10)); P=Vector((0,-.065,.735))+d*.150; cyl(tuple(P+d*.035),.020,.075,'#e8edf6',r2=.001,rot=tuple(d.to_track_quat('Z','Y').to_euler()),w=.005,v=14) if 1 else 0
    export('gdog')
@A
def gdhd(): # its head, facing -y, joint at the origin
    C1,C2='#5a4a52','#c88a50'; H=Vector((0,-.03,.17)); b=lambda l,s:blob((H.x+l[0],H.y+l[1],H.z+l[2]),s)
    hf=lambda p:min(spv(p,(0,H.y-.25,H.z-.055),(.125,.17,.085)),spv(p,(.075,H.y-.155,H.z+.115),(.030,.05,.022)),spv(p,(-.075,H.y-.155,H.z+.115),(.030,.05,.022)))
    melt([b((0,.02,-.12),(.115,.11,.10)),b((0,0,.01),(.175,.165,.155)),b((0,-.15,-.045),(.105,.14,.080)),b((0,-.24,-.04),(.082,.07,.065)),b((.075,-.13,-.085),(.055,.09,.055)),b((-.075,-.13,-.085),(.055,.09,.055))],.0100,5,lambda p:C2 if hf(p)<0 else C1,.011,hf)
    q=ico((0,H.y-.308,H.z-.005),1,'#1a1218',4,1,.005,0); q.scale=(.044,.030,.032); ico((-.014,H.y-.334,H.z+.008),.007,'#ffffff',3,1,0,0)
    for s in(-1,1):
        C=H+Vector((s*.078,-.128,.055)); setm(ico(C,.050,'#ffffff',4,1,.007,0),mat('#ffffff',.18)); q=ico(C+Vector((-s*.008,-.040,-.004)),1,'#1a1218',4,1,0,0); q.scale=(.022,.014,.026); ico(C+Vector((-s*.008+.008,-.053,.010)),.007,'#ffffff',3,1,0,0)
        tube([(s*.105,H.y+.02,H.z+.09,.070),(s*.145,H.y+.02,H.z+.185,.050),(s*.165,H.y+.01,H.z+.285,.006)],C1,.011,18); q=ico((s*.142,H.y-.028,H.z+.170),1,'#d89a90',3,1,0,0); q.scale=(.024,.016,.060); q.rotation_euler=(0,s*.3,0)
        P_=[(0,-.302,-.062),(s*.030,-.292,-.085),(s*.070,-.255,-.085)]; [rod(H+Vector(a),H+Vector(c),.0055,'#2a1a20',w=0) for a,c in zip(P_,P_[1:])]
    export('gdhd')
@A
def manq(): # tailor's dress form on a stand, 1.65 high
    V=[(.0,.86),(.17,.87),(.215,.95),(.185,1.10),(.150,1.20),(.185,1.34),(.215,1.46),(.170,1.58),(.075,1.64),(.060,1.72),(.0,1.73)]; n=32
    import bisect
    pr=[]; 
    for i in range(41):
        t=i/40; p=spline([(a,0,z) for a,z in V],t); pr.append((max(.0005,p[0]),p[2]))
    vs=[(r*cos(k*2*pi/n)*1.0,r*sin(k*2*pi/n)*.72,z) for r,z in pr for k in range(n)]; fixn(mesh('mq',vs,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(40) for k in range(n)],mat('#e6c9a0',.8),.013,None,True))
    ico((0,0,1.77),.045,'#8a5a34',4,1,.008,0); cyl((0,0,.46),.030,.84,'#8a5a34',w=.008,v=16)
    for a in(.5,2.6,4.7): rod((0,0,.22),(cos(a)*.30,sin(a)*.30,.03),.026,'#8a5a34',w=.008); ico((cos(a)*.30,sin(a)*.30,.035),.035,'#8a5a34',3,1,.006,0)
    export('manq')
@A
def gold(): # big pile of treasure, about 2.4 wide
    random.seed(4)
    import inspect
    g=globals(); g['SV']=['#ffc42e','#f4b020','#ffd250','#ffc42e']; src=open(__file__.rsplit('/',1)[0]+'/exp4.py').read(); src=src[src.index('def heapc'):]; src=src[:src.index('\n@A')]; src=src.split('\ndef ',1)[0]; exec(src.replace('#aab2c4','#d8981c').replace('#a4adc0','#d8981c'),g); g['heapc'](1.15,.78,900,.085)
    for k in range(9): setm(B((R(-.75,.75),R(-.85,-.2),R(.30,.52)),(.34,.10,.08),GO,rot=(R(-.3,.3),R(-.3,.3),R(0,3)),bev=.015,w=.008),mat(GO,.22,.5))
    for x,y,z,c,r in((.42,-.72,.40,'#3a8ae8',.10),(-.55,-.62,.46,'#e83a5a',.11),(.05,-.55,.66,'#46c86a',.085),(-.12,-.95,.24,'#b85ae8',.08)): setm(ico((x,y,z),r,c,1,0,.009,0),mat(c,.08,.1))
    export('gold')
@A
def gls(): # the king's huge glasses, 3D, front -y, about .62 wide
    for s in(-1,1): tor((s*.165,0,0),.135,.022,'#ffc42e',(H,0,0),w=.007); rod((s*.30,0,.03),(s*.315,.34,.05),.011,'#ffc42e',w=.005)
    rod((-.035,-.005,.03),(.035,-.005,.03),.014,'#ffc42e',w=.005); export('gls')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
