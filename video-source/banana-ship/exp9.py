# models for the banana ship video
import os
_e9=__file__; _x9=open(_e9.rsplit('/',1)[0]+'/exp8.py').read().split("clear()\nfor n in (os.environ")[0].replace('__file__','_e9')
exec(_x9); J={}
WT=('#ffffff','#eeeeee','#dedede')
def ban(P,rot,L=.30,r=.036,c='#ffffff',w=.005,n=8,m=8,stem='#b8b8a8'): # one banana, curve in x-z, hanging from its stem end at the origin, body toward -z
    V=[];F_=[];R0=L*.72; E_=Euler(rot).to_matrix(); O=Vector(P)
    for i in range(n):
        u=i/(n-1); a=u*1.55; x=R0*(1-cos(a)); z=-R0*sin(a); rr=r*(1-abs(2*u-1)**4*.60); tx,tz=sin(a),-cos(a)
        for k in range(m):
            q=Vector((x+tz*rr*cos(k*2*pi/m),rr*sin(k*2*pi/m),z-tx*rr*cos(k*2*pi/m))); V.append(tuple(O+E_@q))
    F_=[(i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k) for i in range(n-1) for k in range(m)]+[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]
    o=mesh('b',V,F_,mat(c,.45),w,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    for q in o.data.polygons: q.use_smooth=len(q.vertices)==4
    e=V[(n-1)*m:]; tip=sum((Vector(v) for v in e),Vector())/m; ico(tuple(tip),r*.36,'#5a5040',1,1,0,0); return o
from mathutils import Euler
def hang(rows,cnt,top=0): # a hanging stalk of hands
    rod((0,0,.06),(0,0,-.17*rows-.02),.036,'#9aa070',w=.006)
    for j in range(rows):
        for i in range(cnt):
            a=i*2*pi/cnt+j*.35+R(-.05,.05); k=1-.10*abs(j-rows/2+.5)/(rows/2)
            ban((.045*cos(a),.045*sin(a),-.05-j*.165),(0,R(-.06,.06)-2.05,a),.33*k,.040,random.choice(WT),.0055)
@A
def bnl(): hang(6,10); export('bnl')
@A
def sgl(): # one plain banana, middle at the origin, lying along x, ends up
    ban((-.13,0,.05),(0,-.80,0),.42,.050,'#ffffff',.008,14,12); export('sgl')
@A
def hb(): # big banana for the close-up, stem at the origin, hangs down, belly toward -y
    ban((0,0,-.10),(0,0,-H),1.15,.150,'#ffffff',.016,28,24); o=melt(chain([(0,0,.10,.050),(0,0,-.02,.058),(0,0,-.14,.088)]),.014,4,lambda p:'#c8c8b0',.012); export('hb')
@A
def crown(): # the branch they hang from
    melt(chain([(-2.3,.05,.20,.13),(-1.2,.02,.16,.16),(0,0,.17,.17),(1.2,.02,.16,.16),(2.3,.05,.20,.13)]),.03,5,lambda p:'#7a8a3a' if p[2]<.20 else '#8a9a46',.016); export('crown')
@A
def ncap(): # little night cap, brim at the origin
    setm(tor((0,0,0),.125,.045,'#ffffff',(0,0,0),w=.010),mat('#ffffff',.9)); melt(chain([(0,0,.02,.125),(.01,0,.12,.095),(.05,0,.21,.065),(.12,0,.25,.045),(.18,0,.22,.032)]),.012,4,lambda p:'#4a7ad8' if int((p[2]+p[0]*.5)*18)%2 else '#f4f6fa',.010); ico((.20,0,.17),.050,'#ffffff',3,1,.008,0); export('ncap')
@A
def heap(): # a mound of loose bananas, r 1.15, .75 high
    setm(ico((0,0,-.10),1,'#8a8a80',3,1,0,0),mat('#9a9a88')).scale=(1.0,.85,.66)
    for i in range(230):
        a=i*2.39996; u=((i+.5)/230)**.5; r_=u*1.05; h=.66*(1-u**2.2)
        ban((r_*cos(a),.9*r_*sin(a),h+R(.02,.08)),(H+R(-.5,.5)+.5*u*sin(a),R(-.5,.5),R(0,6.28)),.32,.042,random.choice(WT),.006,7,8)
    export('heap')
@A
def flash(): # flashlight along +x, hand at the origin
    setm(rod((-.14,0,0),(.12,0,0),.036,'#e0303a',w=.008),mat('#e0303a',.35)); [rod((x,0,0),(x+.018,0,0),.040,'#2c3446',w=.004) for x in(-.13,-.02,.08)]; setm(rod((.12,0,0),(.20,0,0),.055,'#d4dae6',w=.009),mat('#d4dae6',.3,.5)); setm(cyl((.203,0,0),.046,.01,'#ffffff',(0,H,0),w=0),glow('#fff0b0',3.0)); B((0,0,.040),(.05,.025,.014),'#ffc42e',w=.003); export('flash')
@A
def bowl(): # noodles, base z=0
    melt([blob((0,0,.085),(.155,.155,.085))],.010,2,lambda p:'#e0303a' if p[2]<.10 else '#f4f6fa',.009); setm(tor((0,0,.155),.140,.016,'#f4f6fa',(0,0,0),w=.006),mat('#f4f6fa',.3)); cyl((0,0,.158),.130,.012,'#c8803a',w=0,v=32); cyl((0,0,.012),.075,.03,'#c02430',w=.005)
    for i in range(26):
        a=R(0,6.28); r_=R(0,.07); tor((r_*cos(a),r_*sin(a),.172+R(0,.022)),R(.03,.06),.009,random.choice(('#ffe29a','#f8d27a','#ffeeb8')),(R(-.5,.5),R(-.5,.5),0),w=.002)
    ico((.06,-.05,.200),.036,'#ffffff',3,.8,.004,0); ico((.06,-.056,.222),.020,'#ffb020',2,.6,0,0); [cyl((-.07+.04*k,.05,.198),.024,.01,'#6fae2e',(.3,.2,0),w=.003) for k in range(3)]
    for s in(-.012,.012): rod((.02+s,.02,.19),(.20+s,.10,.34),.007,'#a8602c',w=.003)
    export('bowl')
@A
def lid(): # round steel hatch, r 1.10, face toward -y, with a hand wheel
    G_,G2='#8fa4b8','#a8bccc'; setm(cyl((0,0,0),1.10,.12,G_,(H,0,0),w=.018,v=64),mat(G_,.45,.3)); setm(tor((0,-.07,0),.98,.045,G2,(H,0,0),w=.008),mat(G2,.4,.3)); [B((.52*cos(a),-.08,.52*sin(a)),(.80,.05,.07),G2,bev=.015,w=.007).__setattr__('rotation_euler',(0,-a,0)) for a in[pi/4+k*H for k in range(4)]]
    setm(tor((0,-.26,0),.36,.040,'#e0452e',(H,0,0),w=.011),mat('#e0452e',.35)); [rod((0,-.26,0),(.36*cos(a),-.26,.36*sin(a)),.026,'#e0452e',w=.007) for a in[k*2*pi/5+.3 for k in range(5)]]; rod((0,0,0),(0,-.30,0),.070,'#d4dae6',w=.010); [cyl((1.02*cos(a),-.07,1.02*sin(a)),.035,.05,'#d4dae6',(H,0,0),w=.005,v=6) for a in[k*pi/6 for k in range(12)]]; export('lid')
@A
def rship(): # white banana ship, bow +x, waterline z=0, 26 long
    Lx,n=13.0,44; WH,GR,RD_='#f8fafc','#2f9a58','#b83a30'
    def half(u): return 2.05*(1-max(0,(u-.62)/.38)**2.0)*(1-.16*max(0,(.12-u)/.12)**2)
    def ztop(u): return 2.25+.95*max(0,(u-.72)/.28)**1.5+.10*max(0,(.15-u)/.15)
    LV=((-1.0,.72,RD_),(0.0,.90,RD_),(.22,.93,GR),(.62,.955,GR),(1.0,.975,WH),(2.0,1.0,WH))
    V=[];F_=[];mi=[];cols=[RD_,GR,WH]
    for i in range(n+1):
        u=i/n; h=half(u); top=ztop(u)
        for s in(-1,1):
            for z,k,_ in LV: f=(z+1)/3; rk=.95*max(0,(u-.72)/.28)**1.4; x=-Lx+2*Lx*u*.955+rk*f*1.6; zz=z if z<1.5 else top; V.append((x,s*max(.02,h*(k if u<.98 else k)),zz))
    m=len(LV)
    for i in range(n):
        for si in(0,1):
            for j in range(m-1):
                a=i*2*m+si*m+j; b=a+1; c=a+2*m+1; d=a+2*m; F_.append((a,b,c,d) if si==0 else (d,c,b,a)); mi.append(0 if j==0 else 1 if j in(1,2) else 2)
        a=i*2*m+m-1; F_.append((a,a+2*m,a+3*m,a+m)[::-1]); mi.append(2)
    F_.append(tuple(list(range(m))+list(range(m,2*m))[::-1])); mi.append(2)
    o=mesh('hull',V,F_,mat(WH,.35),.045,None,False); n0=len(o.data.materials); o.data.materials.append(mat(RD_,.5)); o.data.materials.append(mat(GR,.45))
    for p,k in zip(o.data.polygons,mi): p.material_index={0:n0,1:n0+1,2:0}[k]; p.use_smooth=False
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    B((-.6,0,2.26),(21.5,3.5,.06),'#4f9a6a',w=0)
    for i in range(4): # hatches and cranes
        x=-4.2+i*3.6; B((x,0,2.52),(2.3,2.3,.5),'#e8eef2',bev=.06,w=.022); [B((x-.8+k*.53,0,2.80),(.44,2.2,.08),'#c2ced8',bev=.02,w=.010) for k in range(4)]
        if i<3: xx=x+1.8; cyl((xx,0,3.2),.24,1.9,'#ffc42e',w=.018); B((xx,0,4.35),(.62,.62,.55),'#ffc42e',bev=.06,w=.018); B((xx,-.32,4.40),(.36,.03,.26),'#2c3c50',w=.004); rod((xx,0,4.55),(xx+2.3,0,5.5),.11,'#ffc42e',w=.016); rod((xx,0,4.9),(xx+2.2,0,5.5),.025,'#2c3446',w=0); rod((xx+2.25,0,5.46),(xx+2.25,0,4.1),.022,'#2c3446',w=0); B((xx+2.25,0,4.05),(.12,.12,.2),'#2c3446',w=.006)
    B((-9.6,0,3.3),(4.2,3.7,2.0),WH,bev=.08,w=.030); B((-9.5,0,4.9),(3.3,3.5,1.3),WH,bev=.08,w=.026); B((-9.2,0,6.05),(2.5,4.3,1.0),WH,bev=.08,w=.026)
    [B((-7.93,-1.75+k*.5,6.15),(.05,.40,.52),'#2c4460',bev=.02,w=.006) for k in range(8)]
    for s in(-1,1):
        [B((-10.1+k*.45,s*2.16,6.15),(.34,.05,.50),'#2c4460',bev=.02,w=.006) for k in range(5)]; [B((-11.2+k*.62,s*1.86,3.5),(.34,.04,.40),'#2c4460',bev=.02,w=.006) for k in range(6)]; [B((-10.8+k*.62,s*1.77,5.0),(.34,.04,.40),'#2c4460',bev=.02,w=.006) for k in range(5)]
        o=ico((-9.6,s*2.15,4.40),.34,'#ff7a2e',3,1,.014,0); o.scale=(2.1,.85,.85)
        [setm(tor((-6.5+k*1.25,s*(2.0),1.42),.20,.045,'#aab2c4',(H,0,0),w=.008),mat('#aab2c4',.4,.4)) for k in range(11) if -6.5+k*1.25<3.6]; [cyl((-6.5+k*1.25,s*(2.0),1.42),.18,.05,'#2c4460',(H,0,0),w=0) for k in range(11) if -6.5+k*1.25<3.6]
        text('SS BANANA',(-1.6,s*2.06,.97),.50,'#1f6a3c',rot=(H,0,0) if s<0 else (H,0,pi))
    setm(cyl((-10.6,0,7.4),.62,1.9,GR,r2=.55,w=.022),mat(GR,.45)); cyl((-10.6,0,8.3),.56,.22,'#1c1822',r2=.54,w=.012); [ban((-10.42,s*.66,7.72),(0,.35,0 if s<0 else 0),.62,.085,'#ffd21e',.008,12,12) for s in(-1,1)]
    rod((-8.6,0,6.5),(-8.6,0,8.2),.05,'#d4dae6',w=.010); rod((-9.0,0,7.7),(-8.2,0,7.7),.04,'#d4dae6',w=.008); ico((-8.6,0,8.25),.09,'#ff4a3a',2,1,.006,0)
    for s in(-1,1): [rod((-7+k*.9,s*1.92,2.3),(-7+k*.9,s*1.92,2.75),.018,'#ffffff',w=0) for k in range(17)]; rod((-7,s*1.92,2.75),(7.4,s*1.92,2.75),.022,'#ffffff',w=0)
    export('rship')
@A
def bunk(): # bunk bed along x, 2.3 long, mattress top z=.62, and the one above
    W1='#a8683a'
    for x in(-1.2,1.2):
        for y in(-.45,.45): B((x,y,1.15),(.11,.11,2.3),W1,bev=.02,w=.012)
    for z in(.42,1.62): B((0,-.45,z),(2.35,.06,.20),W1,bev=.02,w=.010); B((0,.45,z),(2.35,.06,.20),W1,bev=.02,w=.010); B((0,0,z+.06),(2.3,.84,.18),'#f4f0e6',bev=.06,w=.010)
    for s in(-1.2,1.2): B((s,0,.85),(.07,.84,.30),W1,bev=.02,w=.009)
    o=B((-.90,0,1.80),(.46,.66,.16),'#ffffff',bev=.07,w=.010); B((.30,0,1.76),(1.7,.90,.12),'#3f7fd0',bev=.05,w=.010)
    o=B((-.92,0,.62),(.46,.66,.16),'#ffffff',bev=.07,w=.010); export('bunk')
@A
def quilt(): # blanket for the lower bunk, puffed in the middle
    melt([blob((.25+.28*i,0,.02),(.34,.50,.20+.03*sin(i*2))) for i in range(4)]+[blob((1.0,0,.10),(.20,.30,.20))],.022,6,lambda p:'#e0303a' if int((p[0]+4)*5)%2 else '#f4f0e6',.014); export('quilt')
@A
def tabl(): # mess table + two stools, top z=.92
    B((0,0,.90),(1.5,.80,.07),'#d0a060',bev=.03,w=.014); cyl((0,0,.45),.07,.86,'#8fa4b8',w=.012); cyl((0,0,.03),.30,.05,'#8fa4b8',w=.010); B((0,-.39,.95),(1.5,.03,.05),'#a8743c',bev=.01,w=.005); B((0,.39,.95),(1.5,.03,.05),'#a8743c',bev=.01,w=.005); export('tabl')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
