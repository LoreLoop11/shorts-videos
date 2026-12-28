from mathutils import noise as NZ
R=random
def frond_mesh(L=1.5,w=.24,droop=.75,n=15,c='#3f9a3a',lift=.35):
    k=('fr',L,w,droop,c,lift)
    if k in M: return M[k]
    V=[];F=[]
    for i in range(n+1):
        t=i/n; a=lift+ -droop*1.9*t; x=0;z=0
        for j in range(i): q=j/n; aa=lift-droop*1.9*q; x+=math.cos(aa)*L/n; z+=math.sin(aa)*L/n
        ww=w*(math.sin(math.pi*min(1,t*.86+.12))**.6)*(1.12 if i%2 else .5); ww=max(ww,.012)
        V+=[(x,0,z+.035),(x+.12*ww*(i%2),ww,z-ww*.45),(x,0,z-.03),(x+.12*ww*(i%2),-ww,z-ww*.45)]
    for i in range(n):
        a=i*4
        for q in range(4): F.append((a+q,a+(q+1)%4,a+4+(q+1)%4,a+4+q))
    F+=[(3,2,1,0),(n*4,n*4+1,n*4+2,n*4+3)]
    ob=mesh('fr',V,F,mat(c,.55),.011); import bmesh
    bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(ob.data); bm.free(); ob.location=(0,0,-500); M[k]=ob; return ob
def inst(o,l,rot,s): q=o.copy(); S.collection.objects.link(q); q.location=l; q.rotation_euler=rot; q.scale=(s,s,s); return q
GR=['#3f9a3a','#57b045','#2f7f38','#74bf4a']
def palm(l,h=2.6,lean=(.3,0),s=1,nf=10,coco=True):
    p=[]; 
    for i in range(9): t=i/8; p.append(Vector((l[0]+lean[0]*t*t,l[1]+lean[1]*t*t,l[2]+h*t)))
    for i in range(8): 
        a,b=p[i],p[i+1]; d=b-a; cyl((a+b)/2,.115*s*(1.15-.45*i/8),d.length*1.04,'#a87c50' if i%2 else '#8f6640',d.to_track_quat('Z','Y').to_euler(),w=.012,r2=.135*s*(1.15-.45*i/8),v=14,noise=4)
    top=p[-1]
    for i in range(nf):
        a=6.283*i/nf+R.uniform(-.15,.15); inst(frond_mesh(c=GR[i%4],droop=.85 if i%2 else .62,lift=.55 if i%2 else .25),top+Vector((0,0,.04)),(R.uniform(-.2,.2),0,a),s*R.uniform(.9,1.1))
    if coco:
        for i in range(3): ico(top+Vector((.15*s*math.cos(i*2.1),.15*s*math.sin(i*2.1),-.13*s)),.11*s,'#7a4a2a',3,1,.01,.02)
def bush(l,r=.5,blades=9,sq=.85):
    for i in range(4): 
        a=i*1.6+R.random(); ico((l[0]+r*.42*math.cos(a),l[1]+r*.42*math.sin(a),l[2]+r*(.25+.3*(i%2))),r*R.uniform(.55,.75),R.choice(GR),3,sq,.013,.09,noise=5)
    for i in range(blades):
        a=6.283*i/blades+R.uniform(-.3,.3); inst(frond_mesh(c=GR[i%4],droop=.6,lift=.95),(l[0],l[1],l[2]+r*.45),(0,0,a),r*R.uniform(.75,1.05))
HULL=['#8b95a6','#6f8a5a','#9a8560']
def camo():
    m=bpy.data.materials.new('camo'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.6
    g=n.nodes.new('ShaderNodeNewGeometry'); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=.75; t.inputs['Detail'].default_value=1; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'
    r.color_ramp.elements[0].color=lin(HULL[1]); r.color_ramp.elements[1].color=lin(HULL[2]); r.color_ramp.elements[1].position=.6; e=r.color_ramp.elements.new(.44); e.color=lin(HULL[0])
    n.links.new(g.outputs['Position'],t.inputs[0]); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color']); return m
def bd(t): return 1.75*min(1,(t/.38+.001))**.62*(1-.25*max(0,(t-.7)/.3)**2)
def dz(t): return 1.45+1.0*(1-t)**2.4
def hull():
    N=46; V=[];F=[]; prof=[(1,None),(.95,.95),(.9,.45),(.86,.16),(.855,.0),(.82,-.5),(.72,-1.1),(.45,-1.75),(.06,-2.05)]
    for i in range(N+1):
        t=i/N; y0=-6.8+13.6*t; b=bd(t); d=dz(t); row=[]
        for f,z in prof:
            z=d if z is None else z*(d/1.45 if z>0 else 1); fl=f if z>=0 else f; pinch=(1-t)**5
            row.append((b*(fl*(1-pinch*.75*(d-z)/(d+2))),y0+(d-z)*.42*(1-t)**5,z))
        V+=row+[(-x,y,z) for x,y,z in row[::-1]]
    K_=len(prof)*2
    for i in range(N):
        for q in range(K_): F.append((i*K_+q,i*K_+(q+1)%K_,(i+1)*K_+(q+1)%K_,(i+1)*K_+q))
    F+=[tuple(range(K_))[::-1],tuple(N*K_+q for q in range(K_))]
    ob=mesh('hull',V,F,camo(),.03); import bmesh
    bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(ob.data); bm.free()
    for m in(mat('#e23b45',.6,0,.8),ink,mat('#f3ead6',.6),ink,mat('#a87a50',.7,0,3),ink): ob.data.materials.append(m)
    for p in ob.data.polygons:
        z=p.center.z; p.material_index=2 if z<0 else 4 if z<.2 else 6 if p.normal.z>.8 else 0
    return ob
def warship(palms=True,dens=1,gun=.25):
    hull(); G='#8b95a6'
    # anchors, portholes, rubbing strake
    for s in(-1,1):
        x=s*(bd(.13)*.97); y=-5.0; tor((x+s*.05,y,1.45),.13,.05,'#4a4a5a',(0,H,0)); rod((x+s*.09,y,1.42),(x+s*.03,y,.75),.055,'#3a3a4a'); 
        for q in(-1,1): rod((x+s*.03,y,.72),(x+s*.06,y+q*.27,.95),.05,'#3a3a4a')
        for k in range(8): t=.34+k*.075; X=s*bd(t)*.957; tor((X,-6.8+13.6*t,.98),.12,.035,'#e2c46a',(0,H,0)); setm(cyl((X,-6.8+13.6*t,.98),.11,.05,'#ffffff',(0,H,0),w=0),mat('#26406a',.1))
        for k in range(24): t=.03+k*.04; t2=t+.04; X,X2=s*bd(t)*.97,s*bd(min(1,t2))*.97; Y,Y2=-6.8+13.6*t,-6.8+13.6*t2; rod((X,Y,dz(t)),(X,Y,dz(t)+.42),.025,'#e8edf5',w=.006); rod((X,Y,dz(t)+.42),(X2,Y2,dz(t2)+.42),.022,'#e8edf5',w=.006)
    # bridge
    P=lambda l,s,c,**k: box(l,s,c,bev=.05,w=.018,**k)
    P((0,.6,2.35),(2.3,3.0,1.9),G,noise=2); P((0,.15,3.75),(1.9,1.7,1.0),'#9fa9b8',noise=2); P((0,.15,4.32),(2.2,2.0,.14),'#6f7a8c')
    for x in(-.62,0,.62): setm(P((x,-.72,3.85),(.48,.06,.44),'#ffffff'),mat('#2c4a78',.08))
    for s in(-1,1):
        for y in(-.25,.45): setm(P((s*.96,y,3.85),(.06,.5,.44),'#ffffff'),mat('#2c4a78',.08))
    cyl((0,2.9,3.0),.55,2.6,'#9fa9b8',w=.02); cyl((0,2.9,4.1),.57,.4,'#c2343c',w=.02); cyl((0,2.9,4.32),.48,.1,'#2a2430',w=.01)
    rod((0,1.5,4.3),(0,1.5,7.0),.07,'#6f7a8c'); rod((-.7,1.5,6.2),(.7,1.5,6.2),.045,'#6f7a8c')
    # gun
    z=dz(.2); cyl((0,-3.7,z+.15),.75,.4,'#6f7a8c',w=.02); P((0,-3.6,z+.75),(1.15,1.2,.9),G,noise=2); a=gun; b0=Vector((0,-4.1,z+.8)); b1=b0+Vector((0,-math.cos(a),math.sin(a)))*2.1; rod(b0,b1,.15,'#7d8798',w=.018); rod(b1-(b1-b0)*.13,b1,.2,'#5a6474',w=.018); rod(b1,b1+(b1-b0)*.01,.13,'#15101c',w=0)
    # leaves everywhere
    R.seed(6)
    for s in(-1,1):
        for k in range(int(11*dens)): t=.12+k*.8/int(11*dens); bush((s*bd(t)*.92,-6.8+13.6*t,dz(t)+.02),R.uniform(.42,.66))
    for l,r in(((-.75,-.75,3.25),.5),((.8,-.8,3.2),.42),((0,.1,4.35),.62),((-.85,.7,4.3),.5),((.85,.9,4.3),.5),((0,3.0,4.3),.5),((-1.1,1.8,3.2),.6),((1.1,1.8,3.2),.6),((.5,-3.1,z+1.2),.42),((-.5,-3.2,z+1.2),.42)): bush(l,r)
    if palms:
        for l,h,le,s in(((-1.0,-2.3,1.8),3.0,(-.55,-.2),1.15),((1.05,-1.9,1.8),3.7,(.6,-.1),1.2),((-.55,.6,4.3),2.3,(-.4,0),1.15),((.6,.9,4.3),2.9,(.5,.1),1.25),((-1.0,3.8,1.5),4.2,(-.6,.2),1.3),((1.0,4.4,1.5),3.4,(.5,.3),1.2)): palm(l,h,le,s)
def isle(x,y,r,n=3,seed=1):
    R.seed(seed); ico((x,y,-.15*r),r,'#f0d592',4,.28,.02,.03,noise=2); ico((x,y+.1*r,.02*r),r*.72,'#5aa83e',4,.42,.02,.06,noise=3)
    for i in range(n+3): a=i*2.4; bush((x+r*.42*math.cos(a),y+r*.42*math.sin(a),.17*r),r*.23,6)
    for i in range(n): a=i*2.2+.4; palm((x+r*.35*math.cos(a),y+r*.3*math.sin(a),.2*r),r*R.uniform(.8,1.15),(r*.3*math.cos(a),0),r*.42,9,False)
def sea(x0,x1,y0,y1,cols=('#0f6fa8','#1590bd','#25b5cf','#5fdbe0','#e6fff8'),pos=(0,.38,.5,.62,.72),sc=1.0,str_=(1,.45),amp=.09,nx=170,ny=260,pw=1.6,hole=None):
    V=[];F=[]
    for j in range(ny):
        y=y0+(j/ny)**pw*(y1-y0)
        for i in range(nx): x=x0+(x1-x0)*i/(nx-1); V.append((x,y,amp*NZ.noise(Vector((x*.8,y*1.3,0)))+amp*.4*NZ.noise(Vector((x*2.5,y*3.6,3)))))
    for j in range(ny-1):
        for i in range(nx-1): k=j*nx+i; F.append((k,k+1,k+nx+1,k+nx))
    wm=bpy.data.materials.new('sea'); wm.use_nodes=True; n=wm.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.18
    g=n.nodes.new('ShaderNodeNewGeometry'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(str_[1],str_[0],1); n.links.new(g.outputs['Position'],mp.inputs[0])
    t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=1.8; t.inputs['Distortion'].default_value=.6; n.links.new(mp.outputs[0],t.inputs[0])
    r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; cr=r.color_ramp; cr.elements[0].color=lin(cols[0]); cr.elements[1].color=lin(cols[-1]); cr.elements[1].position=pos[-1]
    for c,p in zip(cols[1:-1],pos[1:-1]): e_=cr.elements.new(p); e_.color=lin(c)
    n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color']); n.links.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.15
    return mesh('water',V,F,wm,0,None,True)
def cloud(x,y,z,s,seed=0):
    R.seed(seed); m=glow('#eef4ff',.35)
    for i in range(9): u=i/8*2-1; setm(ico((x+u*2.2*s,y+R.uniform(-.4,.4)*s,z+(1-u*u)*.55*s*R.uniform(.5,1.2)),s*(.45+.55*(1-u*u)),'#ffffff',3,.8,0,.03),m)
    for o in S.objects: pass
def foamring(k=70):
    m=glow('#f4fffb',.25)
    for i in range(k):
        t=(i+.5)/k
        for s in(-1,1): 
            if R.random()<.8: setm(ico((s*(bd(t)*.86+R.uniform(.02,.16)),-6.4+13.2*t+.4*(1-t)**5,.02),R.uniform(.09,.2),'#ffffff',2,.45,.009,.06),m)
