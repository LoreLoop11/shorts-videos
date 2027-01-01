# models for the balloon wedding video
import os
_e7=__file__; _x7=open(_e7.rsplit('/',1)[0]+'/exp6.py').read().split("@A\ndef cab2")[0]
exec(_x7); J={}
def A(f): J[f.__name__]=f
_ico=ico
def ico(*a,**k):
    o=_ico(*a,**k); [setattr(q,'use_smooth',True) for q in o.data.polygons]; return o
_cyl=cyl
def cyl(l,r,d,c,rot=(0,0,0),parent=None,w=.013,bev=0,r2=None,v=20,**k):
    v=max(v,24) if v>=12 and r<.6 else v; o=_cyl(l,r,d,c,rot,parent,w,bev,r2,v,**k)
    if v>=8:
        for q in o.data.polygons: q.use_smooth=len(q.vertices)==4
    return o
OUT=_e7.rsplit('/',1)[0]+'/../w3/a/'
WK=('#c98f4e','#b87d3e','#d8a262','#a96f34')
WK=('#dcae68','#d3a25a','#e4ba78','#c99650')
def weave(x0,x1,y,z0,z1,n,ho=None,ax='x'):
    h=.056; bw=.15; j=0; z=z0
    def P3(x,yy,zz): return (x,yy,zz) if ax=='x' else (yy,x,zz)
    k=int((x1-x0)/bw)
    for i in range(k+1):
        x=x0+(x1-x0)*i/k
        if ho and ho[0]-.02<x<ho[1]+.02: rod(P3(x,y+n*.004,z0),P3(x,y+n*.004,ho[2]),.020,'#9a6a34',w=0); rod(P3(x,y+n*.004,ho[3]),P3(x,y+n*.004,z1),.020,'#9a6a34',w=0)
        else: rod(P3(x,y+n*.004,z0),P3(x,y+n*.004,z1),.020,'#9a6a34',w=0)
    bw=(x1-x0)/k
    while z<z1-.01:
        for i in range(k+1):
            if (i+j)%2: continue
            x=x0+bw*i; a_,b_=x-bw*.98,x+bw*.98; 
            if a_<x0-.05: a_=x0
            if b_>x1+.05: b_=x1
            if ho and b_>ho[0]+.04 and a_<ho[1]-.04 and z+h>ho[2] and z<ho[3]: continue
            o=ico(P3((a_+b_)/2,y+n*.012,z+h/2),1,WK[(i*7+j*5)%4],2,1,.004,0); s=((b_-a_)/2,.034,h*.52); o.scale=s if ax=='x' else (s[1],s[0],s[2])
        z+=h; j+=1
@A
def bask():
    X,Y,Hh=1.42,.86,1.12
    B((0,0,.07),(2*X,2*Y,.10),'#7a4a24',w=.014); B((0,0,.125),(2*X-.1,2*Y-.1,.02),'#a8743c',w=0)
    HO=(-1.06,-.70,.36,.58)
    for s in(-1,1): B((0,s*(Y-.03),.6),(2*X-.02,.05,1.0),'#8a5a2a',w=0,bev=0) if s>0 else [B(l,d,'#8a5a2a',w=0,bev=0) for l,d in(((.36,-Y+.03,.6),(2.1,.05,1.0)),((-1.23,-Y+.03,.6),(.34,.05,1.0)),((-.88,-Y+.03,.24),(.36,.05,.26)),((-.88,-Y+.03,.84),(.36,.05,.52)))]
    [B((s*(X-.03),0,.6),(.05,2*Y-.02,1.0),'#8a5a2a',w=0,bev=0) for s in(-1,1)]
    weave(-X,X,-Y,.12,1.09,-1,HO); weave(-X,X,Y,.12,1.09,1); weave(-Y,Y,-X,.12,1.09,-1,None,'y'); weave(-Y,Y,X,.12,1.09,1,None,'y')
    B((-.88,-Y+.14,.47),(.42,.18,.28),'#3a2412',w=0); [B((-.88,-Y-.03,z),(.44,.07,.05),'#5a3418',bev=.02,w=.006) for z in(.335,.605)]; [B((x,-Y-.03,.47),(.05,.07,.28),'#5a3418',bev=.02,w=.006) for x in(-1.08,-.68)]
    for a,b in(((-X,-Y),(X,-Y)),((-X,Y),(X,Y)),((-X,-Y),(-X,Y)),((X,-Y),(X,Y))): rod((a[0],a[1],Hh),(b[0],b[1],Hh),.072,'#7a3f1c',w=.014); rod((a[0],a[1],.09),(b[0],b[1],.09),.06,'#6a3618',w=.012)
    for sx in(-1,1):
        for sy in(-1,1):
            ico((sx*X,sy*Y,Hh),.085,'#7a3f1c',3,1,.012,0); rod((sx*(X-.07),sy*(Y-.07),1.1),(sx*.72,sy*.5,2.86),.032,'#c8ccd8',w=.009); rod((sx*(X-.07),sy*(Y-.07),1.1),(sx*(X-.13),sy*(Y-.11),1.42),.055,'#8a4a24',w=.009)
    for a,b in(((-.72,-.5),(.72,-.5)),((-.72,.5),(.72,.5)),((-.72,-.5),(-.72,.5)),((.72,-.5),(.72,.5)),((-.24,-.5),(-.24,.5)),((.24,-.5),(.24,.5))): rod((*a,2.88),(*b,2.88),.035,'#aab2c4',w=.009)
    for x in(-.38,.38):
        setm(cyl((x,0,2.98),.15,.22,'#d8dce6',w=.010),mat('#d8dce6',.25,.6)); [tor((x,0,3.12+k*.055),.17-.006*k,.022,'#c8884a',w=.005) for k in range(5)]; cyl((x,0,2.84),.05,.14,'#c8303a',w=.007)
    for sy in(-1,1): # banner
        if sy<0:
            B((.48,-Y-.085,.70),(1.42,.03,.52),'#fffaf0',bev=.01,w=.012); text('ALMOST',(.48,-Y-.106,.81),.23,'#d8304a'); text('MARRIED',(.48,-Y-.106,.59),.23,'#d8304a'); [rod((.48+q*.66,-Y-.08,.95),(.48+q*.66,-Y-.02,1.10),.012,'#f4efe4',w=.003) for q in(-1,1)]
    for i in range(15): # bunting of flowers on the rim
        x=-1.32+i*.188
        if x<-.25 or x>1.33: continue
        c=('#ffffff','#ff9ab8','#ffe08a')[i%3]; z_=1.18+.02*(i%2); [ico((x+.045*math.cos(q*1.257+i),-Y-.065,z_+.045*math.sin(q*1.257+i)),.036,c,3,1,.005,0) for q in range(5)]; ico((x,-Y-.092,z_),.026,'#e8a020' if i%3!=2 else '#c8563a',3,1,.004,0); [ico((x+.095,-Y-.05,z_-.03+q*.03),.034,'#4f9a4a',3,.55,.004,0) for q in(0,1)]
    [cyl((1.0,Y+.16,z),.0,.0,'#000000') for z in()]
    export('bask')
def leaf(x,y,z,r): ico((x,y,z),r,random.choice(('#4f9a4a','#68b05a')),2,.8,.006,.18)
def rose(x,y,z,r,c=None): c=c or random.choice(('#ffffff','#ff9ab8','#ffd0dc','#ffe08a')); ico((x,y,z),r,c,2,.9,.007,.14); tor((x,y-r*.5,z+r*.35),r*.42,r*.14,shade(c,.86),(H*.6,0,0),w=0)
@A
def cake(): # round table with a cloth, and a tall cake
    cyl((0,0,.72),.84,.05,'#fdfcf8',w=.014,v=40)
    for i in range(30):
        a=i*.2094; cyl((.80*math.cos(a),.80*math.sin(a),.38),.11,.70,('#fbf8f2','#ece6dc')[i%2],r2=.085,v=10,w=.006)
    cyl((0,0,.765),.60,.05,'#d8dce6',w=.010,v=36); z=.79
    for r,h,c in((.52,.34,'#fff6ee'),(.38,.32,'#ffe4ea'),(.25,.28,'#fff6ee')):
        setm(cyl((0,0,z+h/2),r,h,c,w=.014,v=44),mat(c,.35)); n=int(r*40)
        for i in range(n): a=i*6.283/n; ico((r*math.cos(a),r*math.sin(a),z+.03),.040,'#ffffff',2,1,.005,.05); ico((r*.96*math.cos(a+.1),r*.96*math.sin(a+.1),z+h),.036,'#ff8fae',2,1,.005,.05)
        for i in range(n//2): a=i*6.283/(n//2); tor((r*1.0*math.cos(a),r*1.0*math.sin(a),z+h*.62),.065,.014,'#ffb2c4',(H,0,a+H),w=.003)
        z+=h
    [rose(.30*math.cos(a)+.06,.30*math.sin(a)-.10,1.47+.02*i%2,.07) for i,a in enumerate((-2.2,-1.8,-1.4,-1.0))]; [rose(.44*math.cos(a),.44*math.sin(a),1.15,.075) for a in(-1.1,-.8,-.5,-2.6)]
    for x,c in((-.07,'#2a2f45'),(.08,'#ffffff')): cyl((x,0,z+.09),.050,.18,c,r2=.03 if c=='#2a2f45' else .025,w=.007); ico((x,0,z+.225),.062,'#ffffff',3,1,.008,0)
    for i in range(3): a=i*2.09; rod((.3*math.cos(a),.3*math.sin(a),.04),(.1*math.cos(a),.1*math.sin(a),.4),.03,'#8a6242',w=0)
    export('cake')
@A
def cup(): # cupcake on a small table
    cyl((0,0,.80),.42,.05,'#ffffff',w=.012,v=36); [cyl((.38*math.cos(i*.3142),.38*math.sin(i*.3142),.63),.07,.32,('#ffb2c4','#ff9ab2')[i%2],r2=.055,v=8,w=.005) for i in range(20)]; rod((0,0,0),(0,0,.8),.05,'#8a6242',w=.01); cyl((0,0,.03),.24,.05,'#8a6242',w=.01)
    cyl((0,0,.835),.17,.02,'#dfe4ee',w=.006,v=30); export('cup')
@A
def muf():
    [cyl((.072*math.cos(i*.349),.072*math.sin(i*.349),.06),.018,.12,('#3fb0c8','#2f94ac')[i%2],r2=.022,v=6,w=.003) for i in range(18)]; cyl((0,0,.06),.07,.12,'#2f94ac',r2=.088,w=0)
    for k,(r,z) in enumerate(((.098,.135),(.080,.175),(.056,.212),(.030,.243))): setm(cyl((0,0,z),r,.055,'#ffb2c8',r2=r*.82,w=.006,v=20),mat('#ffb2c8',.4)); tor((0,0,z-.005),r*.93,.022,'#ff9ab8',w=.004)
    ico((0,0,.285),.032,'#e02040',3,1,.006,0); [B((.07*math.cos(a),.07*math.sin(a),.165+.03*(i%3)),(.022,.007,.007),('#4a9aff','#ffe040','#4fc060')[i%3],rot=(a,a,a),bev=0,w=.002) for i,a in enumerate((0,.9,1.8,2.7,3.6,4.5,5.4))]; export('muf')
@A
def anch(): # Doug's blow-up anchor: one puffy skin per colour, seams, valve, patch, rope, tally of weddings. x-z plane, origin at its middle
    Yc,Ys,Bc,Bs='#ffc42e','#d9951a','#2f9ad8','#1c6fa6'
    from math import sin,cos
    arc=[(.50*sin(a),0,-.02-.50*cos(a),.100) for a in[-1.25+i*2.5/14 for i in range(15)]]
    o=melt(chain([(0,0,.46,.100),(0,0,.10,.106),(0,0,-.30,.110),(0,0,-.50,.122)])+chain(arc),.014,6,lambda p:Yc,.016); setm(o,mat(Yc,.16))
    o=melt(chain([(-.34,0,.30,.078),(-.20,0,.30,.092),(0,0,.30,.120),(.20,0,.30,.092),(.34,0,.30,.078)]),.013,5,lambda p:Bc,.016); setm(o,mat(Bc,.16))
    for q in(-1,1): cyl((q*.405,0,.30),.050,.05,Bs,(0,H,0),w=.008,v=32)
    setm(tor((0,0,.665),.130,.060,Bc,(H,0,0),w=.015),mat(Bc,.16))
    for s_ in(-1,1): # puffy arrow tips
        a=s_*1.25; c=(.50*sin(a),-.02-.50*cos(a)); d=Vector((cos(a)*s_,0,sin(a)*s_)); n=Vector((d.z,0,-d.x)); P=lambda u,v,r:(c[0]+d.x*u+n.x*v,0,c[1]+d.z*u+n.z*v,r)
        o=melt(chain([P(.02,-.175,.060),P(.06,0,.088),P(.02,.175,.060)])+chain([P(.02,-.175,.055),P(.16,-.07,.062),P(.30,0,.040)])+chain([P(.02,.175,.055),P(.16,.07,.062),P(.30,0,.040)])+chain([P(.05,0,.085),P(.16,0,.080),P(.28,0,.045)]),.013,6,lambda p:Bc,.016); setm(o,mat(Bc,.16))
    def line(P_,r,c,w=0): [rod(a,b,r,c,w=w) for a,b in zip(P_,P_[1:])]
    for k in(-1,1): # welded seams along the front
        line([(k*.060,-.084,z) for z in(.16,.0,-.15,-.30)],.0055,Ys)
        line([((.50+k*.055)*sin(a),-.083,-.02-(.50+k*.055)*cos(a)) for a in[-1.08+i*.90/8 for i in range(9)]],.0055,Ys); line([((.50+k*.055)*sin(a),-.083,-.02-(.50+k*.055)*cos(a)) for a in[.18+i*.90/8 for i in range(9)]],.0055,Ys)
    for i in range(9): # little puckers where the air pulls at the seam
        for s_ in(-1,1): a=s_*(.24+i*.095); rod((.437*sin(a),-.078,-.02-.437*cos(a)),(.462*sin(a),-.090,-.02-.462*cos(a)),.0045,Ys,w=0)
    for i,ch in enumerate('DOUG'): text(ch,(0,-.118,.125-i*.118),.118,'#ffffff')
    # valve with its cap hanging open on a strap
    cyl((.335,-.092,-.33),.036,.022,'#ffffff',(H,0,0),w=.007,v=28); cyl((.335,-.118,-.33),.018,.045,'#f4f4f4',(H,0,0),w=.005,v=24); cyl((.395,-.098,-.255),.020,.022,'#e0304a',(H,0,0),w=.005,v=24); line([(.352,-.112,-.315),(.380,-.116,-.290),(.393,-.108,-.268)],.005,'#ffffff')
    # bike-tyre patch with stitches
    o=B((-.335,-.098,-.345),(.150,.014,.105),'#f2a0b4',bev=.02,w=.006); o.rotation_euler=(0,-.72,0)
    for q in(-1,1):
        for k in(-1,0,1):
            u,v=q*.060,k*.030; ca,sa=cos(.72),sin(.72); x,z=-.335+u*ca-v*sa,-.345+u*sa*-1*-1*-1+v*ca; rod((x-.010,-.109,z),(x+.010,-.109,z),.0042,'#7a2a40',w=0)
    # six weddings, tallied in marker on the crossbar
    for k in range(4): rod((-.315+k*.028,-.086-.004*k,.265),(-.312+k*.028,-.086-.004*k,.330),.0055,'#ffffff',w=0)
    rod((-.330,-.090,.275),(-.215,-.104,.322),.0055,'#ffffff',w=0); rod((.215,-.096,.265),(.217,-.096,.330),.0055,'#ffffff',w=0)
    # a real rope through the ring, knotted, one end hanging
    RC,RD='#d9b27a','#a97c44'; ro=[(.0+.085*cos(t),-.085*sin(t),.735+.045*cos(2*t)) for t in[i*6.283/18 for i in range(19)]]; line(ro,.021,RC,.006)
    ico((.075,-.085,.715),.045,RC,3,1,.008,0); tl=[(.085,-.105,.70),(.125,-.118,.63),(.150,-.118,.55),(.160,-.120,.46),(.185,-.122,.40)]; line(tl,.019,RC,.006); [lock((.185,-.122,.40),(.2*k,0,-1),.075,.020,RD) for k in(-1,0,1)]
    for p,q in zip(tl,tl[1:]):
        for u in(.25,.75): c=[p[i]+(q[i]-p[i])*u for i in range(3)]; rod((c[0]-.014,c[1]-.016,c[2]-.010),(c[0]+.014,c[1]-.016,c[2]+.010),.0035,RD,w=0)
    # shiny highlights
    for a_,b_ in(((-.062,-.092,.36),(-.062,-.092,.20)),): rod(a_,b_,.0085,'#fff3c0',w=0)
    for s_ in(-1,1): line([((.555)*sin(a),-.062,-.02-(.555)*cos(a)+.10) for a in[s_*.62,s_*.70,s_*.78]],.008,'#fff3c0')
    export('anch')
FU=('#f6ecdc','#efe2cc','#fbf4e8')
CR_,BN,PK='#f6ecdc','#b5713c','#f0a0a0'
import mathutils,bmesh
def blob(l,s,rot=(0,0,0)): # raw ellipsoid for melting together
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1,location=l,rotation=rot); o=bpy.context.object; o.scale=s; return o
def chain(P_): # tapered tube of blobs: (x,y,z,r)
    O=[]
    for a,b in zip(P_,P_[1:]):
        n=max(2,int((Vector(a[:3])-Vector(b[:3])).length/.02))
        for i in range(n+1): t=i/n; r=a[3]+(b[3]-a[3])*t; O.append(blob([a[j]+(b[j]-a[j])*t for j in range(3)],(r,r,r)))
    return O
def melt(O,vox,sm,col,w=.014,fld=None): # fuse parts into one smooth skin, then paint it by position
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in O]; bpy.context.view_layer.objects.active=O[0]; bpy.ops.object.join(); o=bpy.context.object
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox; q=o.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=sm
    dg=bpy.context.evaluated_depsgraph_get(); me=o.evaluated_get(dg).to_mesh(); V=[tuple(v.co) for v in me.vertices]; me_n=[v.normal.copy() for v in me.vertices]; F_=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o)
    cs=[]; idx=[]
    if fld: # slide the points along a colour edge so the edge is a clean curve
        side=[fld([sum(V[i][k] for i in f)/len(f) for k in range(3)])<0 for f in F_]; A_={}; B_=set(); cen=[[sum(V[i][k] for i in f)/len(f) for k in range(3)] for f in F_]
        for f,q in zip(F_,side):
            for i in f:
                if i in A_ and A_[i]!=q: B_.add(i)
                A_.setdefault(i,q)
        for i in B_:
            p=Vector(V[i]); n_=me_n[i]
            for _ in range(3):
                e=.002; f0=fld(p); g=Vector([(fld(p+Vector([e*(a==k) for a in range(3)]))-f0)/e for k in range(3)]); g-=n_*g.dot(n_); m2=g.length_squared
                if m2<1e-6: break
                d=g*(-f0/m2); d=d*min(1,.006/max(1e-9,d.length)); p+=d
            V[i]=tuple(p)
        fc=[CR_,BN]
    else: cen=None
    for fi,f in enumerate(F_):
        c=col(cen[fi] if cen else [sum(V[i][k] for i in f)/len(f) for k in range(3)])
        if c not in cs: cs.append(c)
        idx.append(cs.index(c))
    o=mesh('m',V,F_,mat(cs[0],.8),w,None,True); [o.data.materials.append(mat(c,.8)) for c in cs[1:]]
    for p,i in zip(o.data.polygons,idx): p.material_index=i+(1 if i and w else 0); p.use_smooth=True
    return o
def lock(p,d,L,r,c,bend=(0,0,0),w=.0028): # one soft curved lock of hair
    p=Vector(p); d=Vector(d).normalized(); bd=Vector(bend); n=9; m=12; u=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))).normalized(); v=d.cross(u); V=[];F_=[]
    for i in range(n):
        t=i/(n-1); q=p+d*L*t+bd*L*t*t; R_=r*(1-t**2.2)*(1 if t>0 else .8)+.0012
        V+=[tuple(q+u*R_*math.cos(j*6.283/m)+v*R_*.62*math.sin(j*6.283/m)) for j in range(m)]
    F_=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]
    o=mesh('l',V,F_,mat(c,.85),w,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); [setattr(q,'use_smooth',True) for q in o.data.polygons]; return o
def spv(p,c,r): return sum(((p[i]-c[i])/r[i])**2 for i in range(3))+.10*math.sin(9*p[0]+4*p[2])-1
def spot(p,c,r): return spv(p,c,r)<0
@A
def gbod(): # goat body facing +x, origin at the middle of the back line
    O=[blob((-.40,0,-.01),(.27,.215,.255)),blob((-.10,0,-.05),(.34,.245,.275)),blob((.24,0,-.03),(.28,.205,.265)),blob((.44,0,.02),(.20,.155,.22)),blob((-.55,0,.06),(.12,.11,.13)),blob((-.40,.12,-.10),(.15,.09,.19)),blob((-.40,-.12,-.10),(.15,.09,.19)),blob((.38,.11,-.08),(.12,.07,.17)),blob((.38,-.11,-.08),(.12,.07,.17)),blob((.56,0,.12),(.13,.115,.15))]
    SP=(((-.36,-.24,.10),(.17,.14,.13)),((.10,-.24,.07),(.11,.12,.09)),((-.20,.24,.06),(.18,.14,.14)),((.28,.22,.08),(.10,.12,.10)),((-.60,0,.14),(.12,.14,.12)),((-.02,0,.25),(.16,.10,.10)))
    fl=lambda p:min(spv(p,c,r) for c,r in SP)
    melt(O,.013,7,lambda p:BN if fl(p)<0 else CR_,.014,fl)
    random.seed(4)
    for s in(-1,1):
        for row,(z,ry,L0) in enumerate(((-.235,.155,.15),(-.17,.205,.13))):
            for i in range(13):
                x=-.50+i*.078+.03*row; k=1-.35*((x+.02)/.5)**2; lock((x,s*ry*k**.5,z+.05*(1-k)),(R(-.12,.12),s*.10,-1),L0*R(.85,1.1),.060,random.choice(FU),(-.10,-s*.10,0))
    for i in range(9): lock((.60+.01*(i%2),(i-4)*.028,-.02-.02*(i%3)),(.25,(i-4)*.04,-1),R(.13,.18),.052,random.choice(FU),(-.25,0,0)) # chest ruff
    lock((-.64,0,.14),(-.55,0,.8),.15,.050,CR_,(-.25,0,0)); lock((-.63,.03,.13),(-.7,.1,.7),.13,.040,FU[1],(-.3,0,0)); lock((-.63,-.03,.13),(-.7,-.1,.7),.13,.040,BN,(-.3,0,0))
    export('gbod')
@A
def ghed(): # head and neck facing +x, origin at the neck joint
    O=chain([(-.06,0,-.10,.145),(.04,0,.06,.118),(.13,0,.24,.100),(.18,0,.33,.110)])+[blob((.17,0,.37),(.150,.138,.135)),blob((.24,0,.34),(.13,.112,.115)),blob((.20,.075,.43),(.07,.05,.055)),blob((.20,-.075,.43),(.07,.05,.055))]+chain([(.26,0,.34,.098),(.40,0,.27,.076),(.50,0,.235,.078)])+[blob((.505,0,.225),(.072,.082,.062)),blob((.46,0,.205),(.08,.066,.05))]
    fl=lambda p:min(spv(p,(.16,-.10,.47),(.13,.10,.12)),spv(p,(.12,.13,.42),(.11,.07,.13)))
    melt(O,.0095,5,lambda p:BN if fl(p)<0 else CR_,.013,fl)
    o=melt([blob((.566,0,.262),(.026,.046,.026)),blob((.562,0,.238),(.020,.022,.026))],.006,3,lambda p:'#ee8c98',.007); [ico((.588,s*.021,.262),.0085,'#6a2434',3,1,0,0) for s in(-1,1)]
    for s in(-1,1): # smile line, eyes with heavy lids, ears, horns
        P_=[(.573,s*.004,.205),(.566,s*.030,.190),(.535,s*.062,.190),(.490,s*.078,.200),(.455,s*.080,.222)]; [rod(a,b,.0055,'#4a2430',w=0) for a,b in zip(P_,P_[1:])]; [ico(a,.0055,'#4a2430',2,1,0,0) for a in P_]
        C=Vector((.278,s*.092,.425)); q=ico(C,.064,'#fffdf6',4,1,.008,0); setm(q,mat('#fffdf6',.18))
        D=Vector((.80,s*.52,.10)).normalized(); q=ico(C+D*.049,1,'#1a1218',4,1,0,0); q.scale=(.019,.027,.024); q.rotation_euler=D.to_track_quat('X','Z').to_euler(); setm(q,mat('#1a1218',.15)); ico(C+D*.066+Vector((0,0,.012)),.0062,'#ffffff',3,1,0,0)
        E_=[(.11,s*.13,.42),(.085,s*.20,.415),(.065,s*.27,.375),(.06,s*.325,.315)]; W_=(.030,.052,.056,.018)
        V=[];F_=[];n=16;K=18
        for i in range(K):
            t=i/(K-1)*3; j=min(2,int(t)); f=t-j; f=f*f*(3-2*f); g=(t-j); p=Vector(E_[j]).lerp(Vector(E_[j+1]),g); r=W_[j]+(W_[j+1]-W_[j])*f; d=(Vector(E_[j+1])-Vector(E_[j])).normalized(); u=d.cross(Vector((1,0,0))).normalized(); u2=Vector((1,0,0))
            V+=[tuple(p+u2*r*math.cos(k*6.283/n)*1.05+u*r*.30*math.sin(k*6.283/n)) for k in range(n)]
        F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(K-1) for k in range(n)]+[tuple((K-1)*n+k for k in range(n))]
        def fixn(o): bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); [setattr(q,'use_smooth',True) for q in o.data.polygons]
        fixn(mesh('ear',V,F_,mat('#e6d2b4' if s>0 else BN,.8),.010,None,True))
        q=ico((.108,s*.222,.388),1,PK,4,1,0,0); q.scale=(.030,.075,.020); q.rotation_euler=(s*-.42,0,s*-.22)
        HN=[(.135,s*.055,.47),(.115,s*.085,.60),(.045,s*.120,.705),(-.055,s*.155,.765),(-.165,s*.190,.765),(-.255,s*.220,.705)]; V=[];F_=[];K=64;n=20
        def at(t): # smooth curve through the horn points
            t=min(t,.99999)*(len(HN)-1); i=int(t); f=t-i; g=lambda j:Vector(HN[max(0,min(len(HN)-1,j))]); a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
        for i in range(K):
            t=i/(K-1); p=at(t); d=(at(min(1,t+.01))-at(max(0,t-.01))).normalized(); u=d.cross(Vector((0,1,0))).normalized(); v=d.cross(u); r=(.050*(1-t)**.75+.004)*(1+.055*math.sin(t*62)*(1-t))
            V+=[tuple(p+u*r*math.cos(k*6.283/n)+v*r*.86*math.sin(k*6.283/n)) for k in range(n)]
        F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(K-1) for k in range(n)]+[tuple((K-1)*n+k for k in range(n))]; fixn(mesh('horn',V,F_,mat('#8a7660',.5),.010,None,True))
    random.seed(3)
    for i in range(7): lock((.215-.01*(i%2),(i-3)*.020,.495),(.75,(i-3)*.10,.35),R(.09,.12),.028,(BN,'#c98a52',CR_)[i%3],(.05,0,-.75)) # forelock
    for i in range(12): a=-1.9+i*.345; lock((.00+.115*math.cos(a)+.02,.112*math.sin(a),.05),(.25*math.cos(a),.25*math.sin(a),-1),R(.11,.15),.046,random.choice(FU),(0,0,0)) # neck ruff
    q=tor((.082,0,.135),.114,.019,'#d8303c',(0,.42,0),w=.008); setm(q,mat('#d8303c',.4)); q=ico((.212,0,.055),.036,'#ffc42e',4,1,.008,0); setm(q,mat('#ffc42e',.2,.3)); ico((.226,0,.030),.010,'#4a3010',3,1,0,0); tor((.212,0,.055),.036,.004,'#c88a10',(0,.3,0),w=0)
    export('ghed')
@A
def glid():
    for s in(-1,1):
        C=Vector((.278,s*.092,.425))
        n=26; m=10; L_=.0685; Z_=Vector((.10,0,1)).normalized(); rx=mathutils.Matrix.Rotation(s*-.16,3,'X')@mathutils.Matrix.Rotation(.16,3,'Y') # upper lid: a cap over the eyeball
        V=[tuple(C+rx@Vector((L_*math.sin(a)*math.cos(b),L_*math.sin(a)*math.sin(b),L_*math.cos(a)))) for a in[1.12*i/(m-1) for i in range(m)] for b in[j*6.283/n for j in range(n)]]; F_=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m-1) for j in range(n)]; mesh('lid',V,F_,mat(BN if s<0 else '#ecdcc2',.7),.006,None,True)
    export('glid')
@A
def gjaw(): # lower jaw with a beard, origin at the jaw hinge
    melt(chain([(.03,0,.015,.028),(.12,0,-.010,.040),(.205,0,-.018,.043)]),.008,4,lambda p:'#fffaf0',.011); random.seed(2)
    for i,(x,y,l,r) in enumerate(((.10,.022,.15,.034),(.10,-.022,.15,.034),(.135,.020,.21,.038),(.135,-.020,.21,.038),(.165,0,.25,.042),(.20,.010,.17,.032),(.19,-.012,.19,.032))): lock((x,y,-.055),(R(-.1,.1),y*2,-1),l,r,FU[i%3],(-.22,0,0))
    export('gjaw')
def hoofy(z,c='#4a3a3c'):
    for s in(-1,1): q=ico((.018,s*.024,z+.034),1,c,4,1,.008,0); q.scale=(.052,.030,.040)
    B((.014,0,z+.006),(.085,.085,.012),c,bev=.006,w=0)
@A
def gupf(): melt(chain([(0,0,.03,.085),(.005,0,-.12,.066),(0,0,-.29,.052)]),.0095,5,lambda p:CR_,.012); export('gupf')
@A
def guph(): melt(chain([(-.01,0,.02,.120),(.02,0,-.10,.092),(0,0,-.29,.052)]),.0095,5,lambda p:CR_,.012); random.seed(6); [lock((-.05,s*.03,-.12-.03*i),(-.45,0,-1),.11,.030,random.choice(FU),(.1,0,0)) for i in range(2) for s in(-1,1)]; export('guph')
@A
def glow_():
    melt(chain([(0,0,0,.053),(.006,0,-.10,.040),(0,0,-.19,.038),(.010,0,-.222,.047)]),.008,4,lambda p:'#fffaf0' if p[2]<-.14 else CR_,.011); hoofy(-.270); export('glow_')
def bulb(x,y,z): setm(ico((x,y,z),.055,'#ffe2a0',2,1,.004,0),glow('#ffd88a',5))
@A
def tentw(): # open white party tent, lights, with long tables
    X,Y=4.2,2.6
    for sx in(-1,0,1):
        for sy in(-1,1): rod((sx*X,sy*Y,0),(sx*X,sy*Y,2.7),.055,'#f4efe4',w=.012); [tor((sx*X,sy*Y,.25+k*.35),.075,.022,'#68b05a',(.3,0,0),w=.004) for k in range(7)]
    V=[(-X-.3,-Y-.3,2.7),(X+.3,-Y-.3,2.7),(X+.3,Y+.3,2.7),(-X-.3,Y+.3,2.7),(-X*.5,0,4.6),(X*.5,0,4.6)]
    mesh('r',V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],mat('#fdfaf4',.7),.03); mesh('r2',[(a,b,c-.05) for a,b,c in V],[(4,5,1,0),(5,4,3,2),(5,2,1),(4,0,3)],mat('#e8dccc',.7),0)
    for s in(-1,1):
        for i in range(18): x=-X-.05+i*(2*X+.1)/17; cyl((x,s*(Y+.3),2.62),.245,.05,('#ff9ab8','#fdfaf4')[i%2],(H,0,0),w=.008,v=20)
        for i in range(11): y=-Y-.05+i*(2*Y+.1)/10; cyl((s*(X+.3),y,2.62),.245,.05,('#ff9ab8','#fdfaf4')[i%2],(H,0,H),w=.008,v=20)
    for i in range(23): x=-X+i*2*X/22; bulb(x,-Y-.36,2.42-.22*abs(math.sin(i*.43)))
    for y in(-.9,1.1):
        B((0,y,.74),(6.6,.9,.06),'#fdfcf8',bev=.02,w=.012); B((0,y-.44,.42),(6.5,.04,.62),'#f0eae0',w=.006)
        for i in range(9): x=-3+i*.75; cyl((x,y-.18,.79),.13,.02,'#dfe4ee',w=.005,v=18); cyl((x+.2,y+.0,.86),.035,.16,'#ffe9a8',r2=.05,w=.004,v=10)
        for i in range(4): x=-2.6+i*1.7; [rose(x+.1*math.cos(a),y+.1*math.sin(a)+.1,.92,.07) for a in(0,1.6,3.1,4.7)]; cyl((x,y+.1,.82),.07,.14,'#4f9ad0',w=.006)
    export('tentw')
@A
def archw(): # flower arch and white chairs
    import random as q
    for s in(-1,1): rod((s*1.15,0,0),(s*1.15,0,2.1),.05,'#f4efe4',w=.010)
    P_=[(1.15*math.cos(a),0,2.1+1.0*math.sin(a)) for a in[i*math.pi/12 for i in range(13)]]; [rod(a,b,.05,'#f4efe4',w=.010) for a,b in zip(P_,P_[1:])]
    L=[(s*1.15,z) for s in(-1,1) for z in[.3+k*.17 for k in range(11)]]+[(1.15*math.cos(a),2.1+1.0*math.sin(a)) for a in[i*math.pi/22 for i in range(23)]]
    for x,z in L: leaf(x+R(-.08,.08),R(-.08,.08),z+R(-.05,.05),R(.10,.15)); rose(x+R(-.10,.10),-.12+R(-.05,.05),z+R(-.06,.06),R(.06,.11))
    export('archw')
@A
def chw():
    B((0,0,.46),(.42,.42,.05),'#fdfcf8',bev=.02,w=.010); [rod((sx*.17,sy*.17,0),(sx*.17,sy*.17,.45),.022,'#f4efe4',w=.007) for sx in(-1,1) for sy in(-1,1)]; [rod((sx*.18,-.19,.46),(sx*.19,-.25,.98),.022,'#f4efe4',w=.007) for sx in(-1,1)]; [B((0,-.22-.012*k,.62+.14*k),(.36,.025,.07),'#fdfcf8',bev=.01,w=.006) for k in range(3)]; export('chw')
@A
def shoe(): # shiny black wedding shoe with a red bottom, toe toward +x, sole at z=0
    K_,RD='#1c1c28','#e0142e'
    def slab(P_,z0,z1,c,w): # a flat shape: outline in x-y, z given per point for the curve of the sole
        n=len(P_); V=[(x,y,z0(x)) for x,y in P_]+[(x,y,z1(x)) for x,y in P_]; F_=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; return setm(mesh('s',V,F_,mat(c,.22),w,None,True),mat(c,.22))
    hw=lambda x:(.060+.014*math.sin((x+.17)/.36*3.0))*min(1,max(0,(x+.172)/.030)**.5)*min(1,max(0,(.188-x)/.075)**.5)
    X_=[-.170+i*.357/36 for i in range(37)]; out=[(x,-hw(x)) for x in X_]+[(x,hw(x)) for x in X_[::-1]]
    up=lambda x:.030*max(0,min(1,(.02-x)/.10))+.030*max(0,(x-.10)/.088)**2 # arch behind the ball of the foot, toe turned up a little
    slab(out,lambda x:.002+up(x),lambda x:.030+up(x),RD,.0055)
    slab([(x*1.01,y*1.05) for x,y in out],lambda x:.030+up(x),lambda x:.040+up(x),'#0e0e16',.004)
    hl=[(-.118+.056*math.cos(t)*1.0,.060*math.sin(t)) for t in[i*6.283/24 for i in range(24)]]; slab(hl,lambda x:.010,lambda x:.036,K_,.005); slab(hl,lambda x:.0,lambda x:.011,RD,.005)
    O=chain([(-.125,0,.088,.050),(-.06,0,.088,.054),(.02,0,.078,.050),(.09,0,.068,.044),(.145,0,.066,.032)])+[blob((.085,0,.066),(.092,.066,.036)),blob((-.02,0,.072),(.12,.060,.040)),blob((-.115,0,.092),(.056,.056,.062)),blob((-.100,0,.128),(.050,.048,.030))]
    o=melt(O,.0065,8,lambda p:K_,.008); setm(o,mat(K_,.10))
    tor((-.100,0,.152),.042,.012,K_,w=.004)
    q=ico((.030,0,.118),.040,'#2a2a3a',3,1,.003,0); q.scale=(1.35,.72,.42)
    for i in range(3): rod((-.008+.030*i,-.030,.134-.010*i),(.006+.030*i,.030,.134-.010*i),.0068,'#f4efe4',w=.002)
    for k in(-1,1): ico((-.012,k*.016,.140),.0085,'#f4efe4',2,1,.003,0)
    r=rod((.060,-.045,.094),(.120,-.040,.084),.004,'#8a8aa0',w=0)
    export('shoe')
@A
def anv(): # a real anvil with the weight painted on it. x-z plane, stands on z=0, front toward -y
    K1,K2,K3='#4b5063','#3c4052','#8d94aa'
    def prism(P_,y,c,bev): # front outline pushed back through y
        n=len(P_); V=[(x,-y,z) for x,z in P_]+[(x,y,z) for x,z in P_]; F_=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
        o=mesh('a',V,F_,mat(c,.34),.014); m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=4; m.limit_method='ANGLE'; o.modifiers.move(len(o.modifiers)-1,0); return o
    prism([(-.37,0),(.37,0),(.37,.07),(.30,.13),(.27,.17),(.27,.34),(-.27,.34),(-.27,.17),(-.30,.13),(-.37,.07)],.17,K2,.018)
    prism([(-.36,.33),(.30,.33),(.30,.63),(-.36,.63)],.185,K1,.020); prism([(-.55,.50),(-.34,.44),(-.34,.63),(-.55,.63)],.14,K1,.016)
    o=melt(chain([(.27,0,.530,.100),(.36,0,.540,.088),(.46,0,.555,.066),(.55,0,.570,.042),(.63,0,.582,.018)]),.011,6,lambda p:K1,.014); setm(o,mat(K1,.34))
    B((-.06,0,.634),(.56,.32,.012),K3,bev=.005,w=.004); B((-.46,0,.632),(.13,.05,.012),'#22242e',bev=.004,w=0)
    for x in(-.24,.24): cyl((x,-.158,.085),.022,.03,K3,(H,0,0),w=.005,v=24)
    text('200',(-.03,-.190,.480),.285,'#ffffff'); text('POUNDS',(0,-.176,.232),.122,'#ffd23a')
    for a,b in(((-.34,.345),(-.30,.36)),((.20,.345),(.26,.37)),((-.20,.07),(-.12,.05))): rod((a[0],-.188,a[1]),(b[0],-.188,b[1]),.004,K3,w=0)
    export('anv')
@A
def lsign(): # wooden LANDED sign on two stakes, z=0 is the grass
    for x in(-.42,.42): B((x,.02,.20),(.085,.07,1.0),'#9a6a3a',bev=.012,w=.010)
    for i,z in enumerate((.50,.68,.86)): B((0,-.03,z),(1.22,.055,.172),('#d8a566','#cf9a5a','#dcab6e')[i],bev=.014,w=.010)
    for x in(-.42,.42):
        for z in(.50,.86): cyl((x,-.064,z),.018,.02,'#5a5a68',(H,0,0),w=.004,v=18)
    random.seed(4); [rod((R(-.55,.2),-.060,z),(R(.25,.55),-.060,z+R(-.01,.01)),.0035,'#b07f45',w=0) for z in(.45,.55,.64,.72,.82,.91)]
    text('LANDED',(0,-.068,.685),.255,'#2a1c16'); export('lsign')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
