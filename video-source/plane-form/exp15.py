# plane video: army transport with an open side door, propeller, cabin, clipboard, helmet, sick bag, armchair, TV, toaster, desk, tent, EXIT sign
import os
_ee=__file__; _xe=open(_ee.rsplit('/',1)[0]+'/exp14.py').read().split("clear()\nfor n in (os.environ")[0].replace('__file__','_ee')
exec(_xe); J={}
from math import radians
def bigt(s,c,sz,d=.10,w=.018):
    o=text(s,(0,0,0),sz,c,(H,0,0),d/2); o.data.bevel_depth=.018; o.data.bevel_resolution=2; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q=bpy.data.objects.new('bt',me); S.collection.objects.link(q); q.rotation_euler=(H,0,0); bpy.data.objects.remove(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(mat(c,.35)); m0=q.modifiers.new('r','REMESH'); m0.mode='VOXEL'; m0.voxel_size=.011; m0.use_smooth_shade=True; m1=q.modifiers.new('m','SMOOTH'); m1.iterations=6; m2=q.modifiers.new('d','DECIMATE'); m2.ratio=.22; md=q.modifiers.new('s','SOLIDIFY'); md.thickness=w; md.offset=1; md.use_flip_normals=False; return q
OL,OL2,OL3='#7d8f4e','#5f7038','#98aa62'; YE='#ffc42e'; OR_='#ff7a2a'; DK='#2e2a34'; STL='#c6ccd8'; STD='#5a6278'; WH='#fff6e0'; RED='#e4303c'
def grid(nm,V,nu,nv,skip,m,w,close=1,flip=0): # V[j*nu+i]
    F_=[]
    for j in range(nv-1):
        for i in range(nu if close else nu-1):
            if skip(i,j): continue
            a,b,c,d=j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i; F_.append((a,d,c,b) if flip else (a,b,c,d))
    o=mesh(nm,V,F_,m,w); [setattr(q,'use_smooth',True) for q in o.data.polygons]; return o
# fuselage profile: x, radius, centre height. nose +x
PR=[(-10.2,.34,.95),(-9.4,.60,.80),(-8.2,.98,.54),(-7.0,1.32,.28),(-5.9,1.60,.10),(-4.9,1.72,.02),(-4.2,1.75,0),(-3.0,1.75,0),(-1.6,1.75,0),(0,1.75,0),(1.6,1.75,0),(3.0,1.75,0),(4.2,1.72,0),(5.0,1.66,-.02),(5.6,1.56,-.06),(6.2,1.46,-.12),(6.8,1.34,-.20),(7.3,1.18,-.27),(7.7,.96,-.33),(8.05,.66,-.38),(8.25,.34,-.40),(8.32,.02,-.41)]
def rz(x):
    for a,b in zip(PR,PR[1:]):
        if a[0]<=x<=b[0]: u=(x-a[0])/(b[0]-a[0]); return a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u
DX=(-4.9,-3.0) # door, on the -y side
@A
def tpl():
    NU=72; xs=[]
    for a,b in zip(PR,PR[1:]):
        n=3 if b[0]-a[0]>.7 else 2
        xs+=[a[0]+(b[0]-a[0])*k/n for k in range(n)]
    xs.append(PR[-1][0]); xs=sorted(set(round(x,4) for x in xs)|{-4.9,-3.0,5.0,6.8})
    for k,(dr,col) in enumerate(((0,OL),(-.10,'#b9c28e'))):
        V=[]; X_=xs if k==0 else [x for x in xs if -9<x<7.4]
        for x in X_:
            r,zc=rz(x); r=max(.01,r+dr)
            for i in range(NU): a=2*pi*i/NU; V.append((x,cos(a)*r,zc+sin(a)*r))
        def sk(i,j):
            x=(X_[j]+X_[j+1])/2; a=(i+.5)/NU*360
            if DX[0]<x<DX[1] and 145<a<215: return 1
            if 5.0<x<6.8 and 25<a<155 and not(86<a<94) : return 1
            return 0
        grid('fus',V,NU,len(X_),sk,mat(col,.55),.030 if k==0 else 0,1,1 if k else 0)
    def ring(x,r0,c,w=.01,a0=0,a1=360,th=.03):
        r,zc=rz(x); n=int((a1-a0)/6)+1; n*=2; V=[]
        for i in range(n+1):
            a=radians(a0+(a1-a0)*i/n)
            for k in range(12): q=k*pi/6; R_=r+r0+th*cos(q); V.append((x-th*sin(q),cos(a)*R_,zc+sin(a)*R_))
        grid('rg',V,12,n+1,lambda i,j:0,mat(c,.5),w)
    # door frame, cockpit frame
    for x in DX: ring(x,0,YE,.012,145,215,.065)
    for a in(145,215):
        P_=[]
        for i in range(9):
            x=DX[0]+(DX[1]-DX[0])*i/8; r,zc=rz(x); P_.append((x,cos(radians(a))*r,zc+sin(radians(a))*r,.065))
        tube(P_,YE,.012,24,10)
    for x in(5.0,6.8): ring(x,0,OL2,.012,25,155,.055)
    for a in(25,90,155):
        P_=[]
        for i in range(9):
            x=5.0+1.8*i/8; r,zc=rz(x); P_.append((x,cos(radians(a))*r,zc+sin(radians(a))*r,.05))
        tube(P_,OL2,.010,24,10)
    for a in(58,122):
        P_=[]
        for i in range(9):
            x=5.0+1.8*i/8; r,zc=rz(x); P_.append((x,cos(radians(a))*r,zc+sin(radians(a))*r,.03))
        tube(P_,OL2,.008,24,10)
    for x in DX:
        for a in(145,215): r,zc=rz(x); ico((x,cos(radians(a))*r,zc+sin(radians(a))*r),.085,YE,3,1,.012,0)
    for x in(5.0,6.8):
        for a in(25,58,90,122,155): r,zc=rz(x); ico((x,cos(radians(a))*r,zc+sin(radians(a))*r),.072,OL2,3,1,.010,0)
    # inside floor and ribs seen through the door
    B((-1.0,0,-1.16),(13.5,2.5,.10),'#8a8f78',bev=0,w=0)
    for x in(-5.6,-4.7,-3.95,-3.2,-2.3): 
        r,zc=rz(x); tube([(x,cos(radians(a))*(r-.16),zc+sin(radians(a))*(r-.16),.045) for a in range(-50,96,8)],OL2,.008,30,8)
    for x in(-4.55,-3.55): cyl((x,1.57,.35),.22,.04,YE,(H,0,0),w=.008,v=30); q=cyl((x,1.545,.35),.17,.03,'#bfe6ff',(H,0,0),w=0,v=30); setm(q,mat('#bfe6ff',.4,1.2))
    B((-4.0,1.15,-.62),(3.2,.5,.08),'#c8402e',bev=.02,w=.010)
    # stripes, belly, panel lines, rivets
    for x,c,d in((-6.6,YE,.18),(-6.95,WH,.12),(7.02,YE,.10)): 
        r,zc=rz(x); o=cyl((x,0,zc),r+.012,d,c,(0,H,0),w=0,v=72,r2=rz(x+d/2)[0]+.012)
    for x in(-2.2,-.9,.5,1.9,3.5,4.4): ring(x,.004,OL2,0,-78,258,.010)
    for s in(-1,1):
        for z in(.95,-.62): 
            a=math.asin(z/1.75); tube([(x,s*1.755*cos(a),z,.008) for x in(-2.8,-1,1,3,4.2)],OL2,0,20,6)
        for x in(-1.9,-.75,.4,1.55,2.7): # round windows
            y=s*1.685; cyl((x,y,.42),.235,.16,YE,(H,0,0),w=.012,v=40); cyl((x,y+s*.06,.42),.175,.09,'#2c4a6e',(H,0,0),w=.006,v=36); q=cyl((x+.05,y+s*.107,.49),.055,.01,'#cfeaff',(H,0,0),w=0,v=20)
        for x in [q*.16-2.7 for q in range(44)]: ico((x,s*1.752*cos(-.62/1.75*1.0),-.70),.014,OL3,1,1,0,0)
    text('ARMY',(-.1,-1.70,-.28),.62,WH,(H+.16,0,0),.02)
    # wings (one smooth section each side), nacelles, tail
    def wing(rx,rc,tx,tc,y0,y1,z0,z1,t,c,w=.022):
        pf=[(1,0),(.93,.30),(.80,.5),(.55,.52),(.3,.35),(0,0),(.3,-.22),(.55,-.34),(.8,-.34),(.93,-.22)]; V=[]; n=len(pf); N_=14
        for j in range(N_+1):
            u=j/N_; k=1 if u<.9 else math.sqrt(max(.02,1-((u-.9)/.1)**2)); ch=(rc+(tc-rc)*u); x0=rx+(tx-rx)*u+ch*(1-k)*.5; ch*=k
            for a,b in pf: V.append((x0+a*ch,y0+(y1-y0)*u,z0+(z1-z0)*u+b*t*(1-.5*u)*k))
        o=grid('wg',V,n,N_+1,lambda i,j:0,mat(c,.55),w); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.holes_fill(bm,edges=bm.edges); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
    for s in(-1,1):
        wing(-.6,3.4,.3,1.5,s*1.2,s*11.0,-.95,-.10,.42,OL)
        B((.62,s*8.2,-.30),(1.9,.36,.30),YE,bev=.05,w=0) if 0 else None
        wing(-.05,.50,.35,.26,s*5.2,s*10.3,-.66,-.16,.22,OL2,.012)
        # engine nacelle
        Y=s*3.7; np=[(-.9,.16),(-.2,.42),(.8,.66),(2.2,.74),(3.0,.74),(3.35,.66)]; V=[]
        for x,r in np:
            for i in range(40): a=2*pi*i/40; V.append((x,Y+cos(a)*r,-.62+sin(a)*r))
        grid('nac',V,40,len(np),lambda i,j:0,mat(OL,.5),.022); tor((3.34,Y,-.62),.655,.075,YE,(0,H,0),w=.012); cyl((3.20,Y,-.62),.63,.05,DK,(0,H,0),w=0,v=40)
        for k in range(9): a=k*2*pi/9; cyl((3.26,Y+cos(a)*.40,-.62+sin(a)*.40),.105,.16,STD,(0,H,0),w=.006,v=18); cyl((3.35,Y+cos(a)*.40,-.62+sin(a)*.40),.05,.04,STL,(0,H,0),w=.003,v=14)
        cyl((3.36,Y,-.62),.20,.30,STL,(0,H,0),w=.010,v=28); rod((1.5,Y+s*.70,-.95),(.2,Y+s*.62,-1.05),.09,STD,w=.010)
        for k in range(7): a=k*pi/6-pi/2+.0; o=B((2.55,Y+cos(a)*.745,-.62+sin(a)*.745),(.34,.05,.16),OL2,bev=.01,w=.005); o.rotation_euler[0]=a
        wing(-9.9,1.9,-9.3,.9,s*.25,s*3.9,1.02,1.20,.20,OL); cyl((-.2,s*11.0,-.06),.07,.10,RED if s<0 else '#2cc868',w=.006,v=16)
    # fin
    V=[]; pf=[(1,0),(.85,.5),(.5,.7),(0,0),(.5,-.7),(.85,-.5)]
    for j in range(13):
        u=j/12; k=1 if u<.82 else math.sqrt(max(.03,1-((u-.82)/.18)**2)); ch=(3.0-1.45*u); x0=-10.5+.35*u+ch*(1-k)*.5; ch*=k
        for a,b in pf: V.append((x0+a*ch,b*.13*(1-.5*u)*k,1.0+2.9*u))
    o=grid('fin',V,6,13,lambda i,j:0,mat(OL,.55),.022); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.holes_fill(bm,edges=bm.edges); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    for z,c in((2.35,YE),(2.75,WH),(3.15,RED)): B((-9.42,0,z),(1.9-.28*(z-2.3),.235-.03*(z-2.3),.24),c,bev=.01,w=0)
    rod((4.6,0,1.68),(4.45,0,2.35),.025,STD,w=.005); rod((4.45,0,2.33),(-9.1,0,3.85),.008,DK,w=0)
    export('tpl')
@A
def prp(): # propeller, axis x, hub at the origin
    o=ico((.10,0,0),1,YE,4,1,.010,0); o.scale=(.34,.19,.19); cyl((-.05,0,0),.17,.16,STL,(0,H,0),w=.008,v=30)
    for k in range(3):
        V=[];n=20
        for j in range(n+1):
            u=j/n; r=.12+1.38*u; w=(.075+.115*math.sin(min(1,u*1.5)*pi/2))*(1 if u<.80 else math.sqrt(max(.02,1-((u-.80)/.20)**2))); tw=.9-.65*u
            for i in range(12): a=i*pi/6; q,bb=cos(a)*w,sin(a)*.030*(1.3-u); V.append((bb*cos(tw)+sin(tw)*q,q*cos(tw)-bb*sin(tw),r))
        for A_,Z_,c in((0,17,'#3a3a46'),(16,21,YE)):
            o=grid('bl',V[A_*12:Z_*12],12,Z_-A_,lambda i,j:0,mat(c,.45),.010); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.holes_fill(bm,edges=bm.edges); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.rotation_euler[0]=k*2*pi/3
    export('prp')
@A
def gear(): # landing gear down: wheels touch z=-3.3
    for x,y,r,top in((1.9,-3.7,.62,-1.2),(1.9,3.7,.62,-1.2),(6.2,0,.42,-1.5)):
        zc=-3.3+r; tor((x,y,zc),r*.72,r*.28,DK,(H,0,0),w=.014); cyl((x,y,zc),r*.52,.22,YE,(H,0,0),w=.010,v=36); cyl((x,y,zc),r*.18,.30,STL,(H,0,0),w=.006,v=20)
        for s in(-1,1): rod((x,y+s*.27,zc),(x,y+s*.27,zc+r+.15),.045,STL,w=.008)
        rod((x,y-.27,zc+r+.15),(x,y+.27,zc+r+.15),.05,STL,w=.008); rod((x,y,zc+r+.15),(x-.08,y,top),.08,STL,w=.010); rod((x,y,zc+r+.2),(x-.8,y,top),.04,STD,w=.007)
    export('gear')
CP=[(-1.66,0),(-1.76,.55),(-1.78,1.1),(-1.68,1.68),(-1.36,2.20),(-.86,2.55),(-.30,2.72)]; CP=CP+[(-y,z) for y,z in CP[::-1]]
@A
def cabn(): # cabin interior, aisle along x, floor z=0, 13 long, bulkhead with a door at +x
    L0,L1=-6.5,6.5; B((0,0,-.05),(13,3.5,.10),'#9aa07e',bev=0,w=0)
    for i in range(13):
        for s in(-1,0,1): B((-6+i,s*.72,.004),(.94,.66,.010),('#8a9070','#929878')[(i+s)%2],bev=0,w=0)
    for s in(-1,1):
        B((0,s*.36,.012),(13,.05,.012),YE,bev=0,w=0)
    n=len(CP); V=[(x,y,z) for x in(L0,L1) for y,z in CP]; F_=[(i,i+1,n+i+1,n+i) for i in range(n-1)]
    o=mesh('wal',V,F_,mat('#c3cc98',.8),0); 
    for i in range(12): # ribs
        x=-6+i*1.1; tube([(x,y*.975,z*.985+.01,.060) for y,z in CP],OL2,.011,60,10)
    for s in(-1,1):
        for z,y in((1.12,1.74),(2.28,1.24)): rod((L0,s*y,z),(L1,s*y,z),.030,OL2,w=.006)
        rod((L0,s*.62,2.50),(L1,s*.62,2.50),.022,STL,w=.005); rod((L0,s*1.02,2.34),(L1,s*1.02,2.34),.035,'#d8643a',w=.006)
        for i in range(11): # window rims, one in every bay
            x=-5.45+i*1.1; tor((x,s*1.70,1.50),.235,.050,YE,(H-s*.10,0,0),w=.011)
            for k in range(8): a=k*pi/4; ico((x+cos(a)*.235,s*1.655,1.50+sin(a)*.235),.014,STL,1,1,.003,0)
        # bench: tube frame, red webbing seat and back straps
        for y,z in((.98,.34),(1.60,.34),(1.64,.90)): rod((-6.2,s*y,z),(6.2,s*y,z),.028,STL,w=.007)
        B((0,s*1.29,.355),(12.4,.60,.045),'#d8402e',bev=.015,w=.010)
        for i in range(23):
            x=-6.05+i*.55; B((x,s*1.29,.385),(.10,.61,.012),'#f0694a',bev=0,w=0)
            o=B((x,s*1.645,.64),(.12,.020,.50),'#d8402e',bev=0,w=.006)
        for i in range(7): x=-6+i*2; rod((x,s*1.0,.34),(x,s*1.0,0),.024,STL,w=.006); rod((x,s*1.0,.08),(x,s*1.55,.34),.016,STL,w=.004)
    for i in range(6): # ceiling lamps in cages
        x=-5+i*2.2; cyl((x,0,2.66),.16,.07,STD,w=.008,v=28); q=cyl((x,0,2.60),.125,.07,'#fff2c8',w=0,v=28); setm(q,mat('#fff2c8',.4,2.0)); [tor((x,0,2.60-k*.03),.135,.010,STD,w=.003) for k in(0,1)]
    # bulkhead
    V=[(L1,y,z) for y,z in CP]+[(L1,0,1.2)]; F_=[(i,i+1,n) for i in range(n-1)]+[(n-1,0,n)]; mesh('bk',V,F_,mat('#aab583',.8),0)
    B((L1-.05,0,1.05),(.08,1.0,2.1),OL2,bev=.03,w=.014); B((L1-.10,0,1.05),(.05,.86,1.94),'#d9dcc0',bev=.03,w=.010); B((L1-.14,0,1.52),(.03,.46,.40),'#8fd0f4',bev=.02,w=.010); cyl((L1-.16,-.33,1.0),.045,.06,YE,(0,H,0),w=.006,v=20)
    o=B((L1-.07,1.02,1.75),(.06,.34,.44),STD,bev=.02,w=.010); cyl((L1-.11,1.02,1.86),.075,.04,RED,(0,H,0),w=.006,v=24); cyl((L1-.11,1.02,1.65),.075,.04,'#2cc868',(0,H,0),w=.006,v=24)
    B((L1-.07,-1.05,1.55),(.05,.40,.50),WH,bev=.01,w=.008)
    for k in range(4): B((L1-.10,-1.05,1.70-k*.09),(.01,.30,.022),STD,bev=0,w=0)
    export('cabn')
@A
def hmt(): # steel helmet, opening down, base z=0, r .33
    V=[];nu,nv=48,14
    for j in range(nv+1):
        t=j/nv*pi/2
        for i in range(nu): a=2*pi*i/nu; r=.345*cos(t)**.75+(.035 if j==0 else 0); V.append((cos(a)*r,sin(a)*r*1.06,.30*sin(t)-(.02 if j==0 else 0)))
    grid('h',V,nu,nv+1,lambda i,j:0,mat(OL2,.45),.014); V=[(x*.93,y*.93,z*.92-.0) for x,y,z in V]; grid('h2',V,nu,nv+1,lambda i,j:0,mat('#3a3c2a',.9),0,1,1); tor((0,0,-.01),.365,.016,OL3,w=.006); tor((0,0,.06),.352,.012,DK,w=0)
    tube([(-.30,0,0,.012),(-.20,-.02,-.20,.012),(0,-.03,-.27,.012),(.20,-.02,-.20,.012),(.30,0,0,.012)],'#a07a48',.004,24,8); export('hmt')
@A
def clpb(): # clipboard in the x-z plane, paper facing -y, .40 x .54, middle at the origin
    B((0,.012,0),(.42,.022,.56),'#b8743a',bev=.012,w=.010); B((0,-.004,-.02),(.37,.010,.49),'#fffdf4',bev=.002,w=.004); B((0,-.018,.245),(.19,.030,.055),STL,bev=.01,w=.006); cyl((0,-.030,.262),.022,.20,STD,(0,H,0),w=.004,v=18); B((0,-.030,.290),(.12,.018,.05),STL,bev=.008,w=.005); export('clpb')
@A
def penn(): # pen along z, tip at the origin
    cyl((0,0,.135),.014,.19,'#2c6ad8',w=.004,v=16); cyl((0,0,.020),.004,.04,'#fff6e0',w=.003,v=14,r2=.014); cyl((0,0,.245),.016,.04,DK,w=.003,v=16); B((.018,0,.215),(.006,.010,.08),STL,bev=0,w=.002); export('penn')
@A
def bagg(): # paper sick bag, front -y, .30 x .46, pleated sides, folded zigzag top, middle at the origin
    B((0,0,-.01),(.32,.10,.46),'#fff3da',bev=.012,w=.010); [B((s*.162,0,-.01),(.006,.05,.44),'#e6d4ac',bev=0,w=0) for s in(-1,1)]
    for k in range(13): o=B((-.145+k*.0242,-.0,.222),(.0171,.10,.0171),'#fff3da',bev=0,w=0); o.rotation_euler[1]=pi/4
    B((0,-.052,.19),(.30,.006,.022),'#e4303c',bev=0,w=0); B((0,-.052,-.205),(.30,.006,.022),'#e4303c',bev=0,w=0); export('bagg')
@A
def armc(): # fat armchair facing -y, seat z .48
    C='#2f9a8f';C2='#247a72'
    B((0,.02,.26),(1.0,.92,.26),C2,bev=.06,w=.014); B((0,-.06,.44),(.74,.78,.20),'#3db3a6',bev=.08,w=.012); o=B((0,.40,.86),(.98,.26,1.05),C,bev=.12,w=.014); o.rotation_euler[0]=-.10; B((0,.28,.82),(.68,.14,.64),'#3db3a6',bev=.07,w=.010)
    for s in(-1,1): B((s*.50,-.02,.50),(.24,.92,.50),C,bev=.10,w=.014); cyl((s*.50,-.03,.74),.145,.90,C,(H,0,0),w=.012,v=32); cyl((s*.50,-.485,.74),.105,.02,'#3db3a6',(H,0,0),w=.006,v=28); [cyl((s*.42,y,.07),.04,.14,'#7a4a28',w=.008,v=14) for y in(-.34,.38)]
    for x in(-.18,.18):
        for z in(.72,.98): ico((x,.205,z),.024,C2,2,1,.004,0)
    export('armc')
@A
def tvst(): # old TV on a stand, screen toward +y, middle of screen at z 1.0
    B((0,0,.98),(1.16,.62,.86),'#9a5a2c',bev=.05,w=.016); B((-.12,.315,1.0),(.80,.03,.68),'#3a2a24',bev=.06,w=.010); B((.42,.32,.98),(.20,.02,.66),'#e8c890',bev=.01,w=.006)
    for z in(1.20,1.04): cyl((.42,.34,z),.055,.04,STL,(H,0,0),w=.006,v=24)
    for k in range(5): B((.42,.335,.70+k*.04),(.14,.01,.014),'#8a5a30',bev=0,w=0)
    for s in(-1,1): rod((s*.05,0,1.40),(s*.42,0,1.98),.012,STL,w=.005); ico((s*.42,0,1.98),.028,RED,2,1,.005,0)
    cyl((0,0,1.43),.10,.06,DK,w=.008,v=24); B((0,0,.50),(1.0,.56,.08),'#7a4420',bev=.02,w=.012); [rod((x,y,.48),(x*1.08,y*1.1,0),.03,'#7a4420',w=.008) for x in(-.44,.44) for y in(-.22,.22)]; export('tvst')
@A
def tstr(): # toaster, slots along x, base z=0, .42 wide
    B((0,0,.155),(.44,.26,.26),'#e84a4a',bev=.07,w=.012); B((0,0,.03),(.46,.28,.05),DK,bev=.02,w=.008); [B((0,y,.283),(.30,.040,.012),'#1e1a22',bev=0,w=.004) for y in(-.055,.055)]; B((.235,0,.20),(.05,.06,.03),DK,bev=.01,w=.006); cyl((-.12,-.135,.12),.032,.02,STL,(H,0,0),w=.005,v=20); B((.06,-.134,.15),(.14,.006,.05),STL,bev=0,w=.003); export('tstr')
@A
def tost(): # slice of toast in the x-z plane
    melt([blob((0,0,0),(.115,.020,.11)),blob((-.06,0,.085),(.07,.020,.055)),blob((.06,0,.085),(.07,.020,.055)),blob((-.07,0,-.07),(.055,.020,.055)),blob((.07,0,-.07),(.055,.020,.055))],.006,3,lambda p:'#f2c072' if abs(p[1])>.011 and p[0]**2+(p[2]-.01)**2<.0125 else '#b06a2c',.008); export('tost')
@A
def dskk(): # field desk facing -y side for the sitter at +y, top z .78, with stool behind
    B((0,0,.765),(1.0,.58,.05),'#c8925a',bev=.012,w=.012); B((0,-.27,.66),(.92,.03,.16),OL2,bev=.01,w=.009)
    for s in(-1,1): rod((s*.42,-.24,.74),(s*.42,.24,0),.024,OL2,w=.008); rod((s*.42,.24,.74),(s*.42,-.24,0),.024,OL2,w=.008)
    rod((-.42,0,.37),(.42,0,.37),.018,OL2,w=.006); cyl((0,.62,.44),.22,.06,OL2,w=.011,v=30); [rod((cos(a)*.15,.62+sin(a)*.15,.42),(cos(a)*.22,.62+sin(a)*.22,0),.020,OL2,w=.006) for a in(.8,2.4,3.9,5.5)]; export('dskk')
@A
def tntt(): # open army tent, 5 wide, front toward -y
    c,c2='#8a9a56','#73834a'; W_=2.6;D=2.2
    V=[(-W_,-D,1.9),(0,-D,3.3),(W_,-D,1.9),(-W_,D,1.9),(0,D,3.3),(W_,D,1.9)]; mesh('rf',V,[(0,1,4,3),(1,2,5,4)],mat(c,.9),.020); V=[(x,y,z-.03) for x,y,z in V]; mesh('rf2',V,[(3,4,1,0),(4,5,2,1)],mat(c2,.9),0)
    V=[(-W_,D,1.9),(0,D,3.3),(W_,D,1.9),(W_,D,0),(-W_,D,0)]; mesh('bw',V,[(0,1,2,3,4)],mat(c2,.9),.014)
    for s in(-1,1): mesh('sw',[(s*W_,-D*.2,1.9),(s*W_,D,1.9),(s*W_,D,0),(s*W_,-D*.2,0)],[(0,1,2,3)],mat(c2,.9),.014)
    for x,z in((-W_,1.9),(0,3.3),(W_,1.9)): rod((x,-D,z+.05),(x,-D,0),.045,'#a8703a',w=.010)
    for s in(-1,1): rod((s*W_,-D,1.95),(s*(W_+1.1),-D-.5,0),.012,WH,w=.004); [mesh('fl',[(s*W_*(i/8),-D-.01,3.3-1.4*(i/8)),(s*W_*((i+1)/8),-D-.01,3.3-1.4*((i+1)/8)),(s*W_*((i+.5)/8),-D-.01,3.3-1.4*((i+.5)/8)-.30)],[(0,1,2)],mat((YE,WH)[i%2],.9),.008) for i in range(8)]
    export('tntt')
@A
def exts(): # lit EXIT sign, .9 wide, middle at the origin, front -y
    B((0,0,0),(1.00,.14,.44),'#3a1420',bev=.03,w=.016); o=B((0,-.066,0),(.92,.03,.36),'#ff2a34',bev=.02,w=.004); setm(o,mat('#ff2a34',.4,1.0)); text('EXIT',(0,-.088,0),.30,'#ffffff',(H,0,0),.008); [rod((s*.34,0,.22),(s*.34,0,.40),.014,STD,w=.005) for s in(-1,1)]; export('exts')
for nm,s,c in(('ltA','A','#3a9aff'),('ltB','B','#ff5a7a'),('ltC','C','#2cc868'),('lt2','2','#ffc42e'),('ltp','+','#b07af0')):
    def f(s=s,c=c,nm=nm): bigt(s,c,.42); export(nm)
    J[nm]=f
@A
def tckk(): # fat green tick, x-z plane
    for a,b in(((-.20,0,.02),(-.05,0,-.16)),((-.05,0,-.16),(.24,0,.20))): rod(a,b,.055,'#2cc868',w=.014)
    [ico(p,.055,'#2cc868',3,1,.014,0) for p in((-.20,0,.02),(-.05,0,-.16),(.24,0,.20))]; export('tckk')
@A
def bookk(): # schoolbook
    B((0,0,0),(.34,.10,.44),'#3a9aff',bev=.01,w=.010); B((.012,0,0),(.335,.075,.42),WH,bev=0,w=0); B((0,-.053,.08),(.22,.006,.09),WH,bev=0,w=.003); export('bookk')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n](); print('made',n)
