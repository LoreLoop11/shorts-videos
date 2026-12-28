import sys; PC=int(sys.argv[2]); W_=sys.argv[1]; sys.argv=['x','isl',str(PC)]
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read()); PCT=PC
exec(open(__file__.rsplit('/',1)[0]+'/trop.py').read())
P=lambda l,s,c,**k: box(l,s,c,**{**dict(bev=.03,w=.014),**k})
def crate(x,y,z,s,r=0,c='#b98a52'):
    P((x,y,z+s/2),(s,s,s),c,rot=(0,0,r),noise=4)
    for q in(-1,1):
        for zz in(.08,.92): 
            o=Vector((0,q*s*.51,0)); o.rotate(Matrix.Rotation(r,3,'Z')); P((x+o.x,y+o.y,z+s*zz),(s*1.04,.05,s*.14),'#8f6238',rot=(0,0,r),noise=4)
def rope(x,y,z): [tor((x,y,z+.06+.09*i),.34-.02*(i%2),.055,'#d9b878') for i in range(4)]
def bucket(x,y,z,c): cyl((x,y,z+.2),.2,.4,'#b8c0cf',r2=.24); cyl((x,y,z+.41),.2,.02,c,w=0); ico((x+.2,y-.12,z+.3),.07,c,2,1.5,.006,.05)
def pot(x,y,z,h,s): cyl((x,y,z+.25),.3*s,.5*s,'#c4683c',r2=.4*s); palm((x,y,z+.4*s),h,(.15,0),s,9,False)
DK={'deck':0,'bare':1,'nite':2,'brown':3}.get(W_,-1)
if DK==3: GR[:]=['#a8783a','#c0904a','#8a5c30','#b08038']
if DK>=0:
    (world('#070d38','#3a55b0',.75),sun(1.7,(52,0,152),(.62,.74,1))) if DK==2 else (world('#1668d8','#a6e0ff',1.05),sun(5.2,(52,0,152),(1,.93,.8))); lamp((-1.5,-3.5,4),260,(1,.92,.82),1.5)
    hw=lambda y: 2.75*max(0,1-(max(0,y+1)/13.4)**2.3)**.75
    # deck planks, cut to the shape of the bow
    x=-2.75; cs=['#e3a566','#d39457','#ecb374','#dc9d5e']; R.seed(2)
    while x<2.75:
        m_=max(abs(x),abs(x+.27)); y1=-1+13.4*max(0,1-(m_/2.75)**1.334)**(1/2.3); y=-5.5
        while y<y1: L_=min(R.uniform(2.6,4.4),y1-y); P((x+.135,y+L_/2,-.05),(.262,L_-.012,.1),R.choice(cs),bev=.006,w=.011,noise=2.2); y+=L_
        x+=.27
    # steel bulwark with rail cap and ribs
    ys=[-5.5+17.8*i/30 for i in range(31)]
    for s in(-1,1):
        V=[];F=[]
        for y in ys: b=hw(y)+.06; z=1.0+.55*(max(0,y)/12)**2; V+=[(s*b,y,-.3),(s*b,y,z),(s*(b+.14),y,z),(s*(b+.14),y,-.3)]
        for i in range(30):
            for q in range(4): F.append((i*4+q,i*4+(q+1)%4,i*4+4+(q+1)%4,i*4+4+q))
        o=mesh('bw',V,F,camo(),.016); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
        for i in range(30): y,y2=ys[i],ys[i+1]; f=lambda q:1.03+.55*(max(0,q)/12)**2; rod((s*(hw(y)+.12),y,f(y)),(s*(hw(y2)+.12),y2,f(y2)),.09,'#d8dde8',w=.012)
        for y in(-1.5,.4,2.3,4.2,6.1,8,9.8): rod((s*hw(y),y,0),(s*hw(y),y,1.0),.045,'#6f7a8c',w=.01)
    # gun under a leafy blanket, right of centre
    G='#8b95a6'; gx,gy=.75,5.2
    cyl((gx,gy,.2),1.0,.4,'#6f7a8c',w=.018); P((gx,gy,1.0),(1.55,1.5,1.25),G,noise=2); rod((gx-.4,gy+.2,1.45),(gx-2.5,gy+.9,3.5),.2,'#a3aec0',w=.024); rod((gx-2.3,gy+.83,3.3),(gx-2.65,gy+.95,3.65),.27,'#5a6474',w=.024); rod((gx-2.65,gy+.95,3.65),(gx-2.66,gy+.953,3.66),.17,'#15101c',w=0)
    P((gx,gy-.77,.95),(.62,.06,.8),'#7a8496'); tor((gx,gy-.84,1.0),.13,.03,'#e2c46a',(H,0,0)); 
    R.seed(4)
    if DK!=1:
     for l,r in(((gx-.75,gy-.55,1.45),.42),((gx+.65,gy-.5,1.5),.46),((gx,gy-.2,1.6),.4),((gx+1.0,gy-.8,.1),.45),((gx-1.05,gy-.6,.05),.42)): bush(l,r,8)
    # jungle tied along both rails
    for s in(-1,1) if DK!=1 else ():
        for k in range(9): y=.6+k*1.25; bush((s*(hw(y)-.1),y,.55+.4*(k%2)),R.uniform(.38,.55),8)
    for x,y,h,le,s in() if DK==1 else ((-2.15,3.0,3.3,(-.5,.1),1.15),(2.35,3.4,3.9,(.35,.1),1.25),(-1.75,7.2,3.6,(-.6,0),1.2),(1.55,8.6,3.3,(.5,0),1.15),(-.3,10.6,3.0,(-.3,.2),1.1)): palm((x,y,0),h,le,s)
    rope(-2.0,-.3,0); crate(2.05,-.35,0,.62,.25); crate(2.1,.45,0,.5,-.2,'#a87846'); DK!=1 and bush((2.05,-.35,.62),.26,7)
    w_=sea(-46,46,6,150,sc=.5,pw=1.7); w_.location.z=-1.7; 
    for o_ in((-13,40,5,3,2),(12,34,4,3,5),(3,66,6,3,9)):
        a_=snap(); isle(*o_); 
        for q in set(S.objects)-a_: q.location.z-=1.7 if q.location.z>-400 else 0
    cloud(-13,85,23,5,1); cloud(13,88,31,5.5,2); cloud(2,96,14,3.6,4)
    look((0,-4.6,2.25),(0,3.4,1.0),33); shoot(W_)
MU=W_=='museum'
if MU: bush=lambda *a,**k:None; _p=palm; palm=lambda *a,**k:None
if MU or W_=='dock':
    (world('#1668d8','#a6e0ff',1.05),sun(4.6,(50,0,205),(1,.94,.84))) if MU else (world('#5a3fd0','#ffb0c8',1.0),sun(3.2,(62,0,205),(1,.62,.42))); lamp((-1.2,-3.8,3.6),330,(1,.8,.66),1.2)
    R.seed(3); planks(-3.1,2.0,-5.5,13,-.04,'#a8744a',.31,'y'); P((2.02,3.7,-.12),(.16,18.6,.3),'#6a4430',noise=4); P((-3.1,3.7,-.12),(.16,18.6,.3),'#6a4430',noise=4)
    for y in(-.6,3.4,7.4,11.4):
        for x in(-3.1,2.02): cyl((x,y,.1),.17,1.3,'#5a3a2a',w=.014); cyl((x,y,.78),.2,.08,'#d9b878',bev=.02)
    o=snap(); warship(gun=.3); p=bpy.data.objects.new('grp',None); S.collection.objects.link(p)
    for q in set(S.objects)-o-{p}:
        if q.parent is None and q.location.z>-400: q.parent=p
    p.location=(3.95,12,-.35); p.rotation_euler=(0,0,-.12)
    # ladder, supplies, lamp
    crate(-2.5,2.2,0,.75,.2); crate(-2.45,3.2,0,.6,-.15,'#a87846'); MU or [pot(-2.5,2.2,.75,1.1,.62),pot(-2.45,5.0,0,1.9,.85),pot(-2.5,7.2,0,1.6,.8)]; bush((-2.5,3.25,.6),.34,8); bucket(.95,1.2,0,'#57b045'); bucket(1.35,1.65,0,'#e2a84a'); rope(1.35,-.35,0)
    cyl((-2.85,4.1,1.7),.055,3.4,'#2a2440',w=.01); rod((-2.85,4.1,3.35),(-2.35,4.1,3.45),.04,'#2a2440'); setm(cyl((-2.35,4.1,3.2),.17,.3,'#ffffff',r2=.1),glow('#ffd477',8)); lamp((-2.3,3.9,2.9),130,(1,.7,.32),.2)
    w_=sea(-46,46,-5,150,cols=('#0f6fa8','#1590bd','#25b5cf','#5fdbe0','#e6fff8') if MU else ('#3a2f8a','#5a42a8','#9a5ab8','#f08a9a','#ffe0b0'),sc=.5,pw=1.7); w_.location.z=-.5
    for o_ in((-12,40,5,3,2),(-22,60,6,3,5)): isle(*o_)
    cloud(-12,85,22,5,1); cloud(4,92,33,5,2); cloud(-20,96,12,3.4,4)
    look((-.35,-4.7,1.95),(.05,3.4,1.02),33); 
    if MU:
        for y in(-.2,1.6,3.4,5.2,7.0): cyl((1.45,y,.5),.05,1.0,'#e2b23a',w=.01); cyl((1.45,y,.03),.2,.06,'#e2b23a'); ico((1.45,y,1.05),.09,'#e2b23a',3,1,.01,0)
        for y in(-.2,1.6,3.4,5.2):
            for k in range(8): q=lambda t:.95-.32*4*t*(1-t); rod((1.45,y+1.8*k/8,q(k/8)),(1.45,y+1.8*(k+1)/8,q((k+1)/8)),.045,'#d3343f',w=.01)
    shoot(W_)
print('DONE',W_)
