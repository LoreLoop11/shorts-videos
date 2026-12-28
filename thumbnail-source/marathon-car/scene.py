import bpy,math,random,sys
from mathutils import Vector,Matrix
D=__file__.rsplit('/',1)[0]+'/'; random.seed(4)
pct=int(sys.argv[1]); out=sys.argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return [((x+.055)/1.055)**2.4 if x>.04 else x/12.92 for x in c]+[1]
M={}
def mat(h,rough=.6,metal=0,noise=0):
    k=(h,rough,metal,noise)
    if k in M: return M[k]
    m=bpy.data.materials.new(h); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if noise:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise; t.inputs['Detail'].default_value=3
        g=n.nodes.new('ShaderNodeTexCoord'); n.links.new(g.outputs['Object'],t.inputs[0])
        r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; c=lin(h)
        r.color_ramp.elements[0].color=[x*.78 for x in c[:3]]+[1]; r.color_ramp.elements[1].position=.47; r.color_ramp.elements[1].color=c
        e=r.color_ramp.elements.new(.6); e.color=[min(1,x*1.18) for x in c[:3]]+[1]
        n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    M[k]=m; return m
ink=bpy.data.materials.new('ink'); ink.use_nodes=True; n=ink.node_tree; n.nodes.clear()
o=n.nodes.new('ShaderNodeOutputMaterial'); mx=n.nodes.new('ShaderNodeMixShader'); g=n.nodes.new('ShaderNodeNewGeometry'); e=n.nodes.new('ShaderNodeEmission'); tr=n.nodes.new('ShaderNodeBsdfTransparent')
lp=n.nodes.new('ShaderNodeLightPath'); mth=n.nodes.new('ShaderNodeMath'); mth.operation='SUBTRACT'; mth.use_clamp=True
e.inputs[0].default_value=lin('#1e1219'); n.links.new(lp.outputs['Is Camera Ray'],mth.inputs[0]); n.links.new(g.outputs['Backfacing'],mth.inputs[1])
n.links.new(mth.outputs[0],mx.inputs[0]); n.links.new(tr.outputs[0],mx.inputs[1]); n.links.new(e.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs[0])
solidink=bpy.data.materials.new('si'); solidink.use_nodes=True; solidink.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#1e1219')
car=bpy.data.objects.new('car',None); S.collection.objects.link(car)
def fin(ob,m,w=.022,parent=None,smooth=False,bev=0):
    ob.data.materials.clear(); ob.data.materials.append(m)
    if smooth:
        for p in ob.data.polygons: p.use_smooth=True
    if bev: b=ob.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    if w:
        ob.data.materials.append(ink); s=ob.modifiers.new('o','SOLIDIFY'); s.thickness=w; s.offset=1; s.use_flip_normals=True; s.material_offset=1; s.use_rim=False
    if parent: ob.parent=parent
    return ob
def box(l,s,c,parent=car,rot=(0,0,0),bev=.03,w=.022,**k):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot); ob=bpy.context.object; ob.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return fin(ob,mat(c,**k),w,parent,bev=bev)
def cyl(l,r,d,c,rot=(0,0,0),parent=car,w=.022,bev=0,r2=None,v=40,**k):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=d,location=l,rotation=rot)
    return fin(bpy.context.object,mat(c,**k),w,parent,bev=bev)
def tor(l,R,r,c,rot=(0,0,0),parent=car,w=.02,**k):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=56,minor_segments=14,location=l,rotation=rot)
    return fin(bpy.context.object,mat(c,**k),w,parent,True)
def rod(a,b,r,c,parent=car,w=.015,**k):
    a,b=Vector(a),Vector(b); d=b-a
    ob=cyl((a+b)/2,r,d.length,c,d.to_track_quat('Z','Y').to_euler(),parent,w,v=14,**k); return ob
def mesh(name,v,f,m,w=0,parent=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); ob=bpy.data.objects.new(name,me); S.collection.objects.link(ob); return fin(ob,m,w,parent,smooth)
RED,BR='#dd1f2b','#f7bd2a'; H=math.pi/2
# --- car (front = -y)
for x in(-.78,.78):
  for y in(-1.08,1.08):
    tor((x,y,.5),.43,.075,'#3a3540',(0,H,0)); tor((x,y,.5),.355,.035,'#ffe9b8',(0,H,0),w=.012)
    cyl((x,y,.5),.1,.2,BR,(0,H,0),bev=.02,rough=.3)
    for i in range(10):
        a=i*math.tau/10; rod((x,y,.5),(x,y+.35*math.cos(a),.5+.35*math.sin(a)),.021,'#ffe9b8',w=.012)
  # fenders
  for y in(-1.08,1.08):
    v=[];f=[]; sgn=1 if x>0 else -1
    A=[math.radians(t) for t in range(15,166,10)]
    for a in A:
        for (rr,dx) in((.6,-.17),(.6,.17),(.65,.17),(.65,-.17)): v.append((x+dx,y+rr*math.cos(a),.5+rr*math.sin(a)))
    for i in range(len(A)-1):
        for j in range(4): f.append((4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j))
    f+= [(3,2,1,0),tuple(4*(len(A)-1)+j for j in range(4))]
    ob=mesh('f',v,f,mat('#2c3a8c',rough=.35),.022,car)
    bpy.context.view_layer.objects.active=ob; ob.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); ob.select_set(False)
  box((x,0,.42),(.3,.95,.05),'#2c3a8c')
  cyl((x*.62,-1.5,1.12),.15,.2,BR,(H,0,0),bev=.03,rough=.25); cyl((x*.62,-1.61,1.12),.105,.03,'#fff7cf',(H,0,0),w=.012); cyl((x*.62,-1.48,1.3),.05,.1,BR,w=.012)
  box((x*.82,.2,1.15),(.12,.85,.62),RED,bev=.05,rough=.35)
rod((-.8,-1.08,.5),(.8,-1.08,.5),.045,'#3a3540'); rod((-.8,1.08,.5),(.8,1.08,.5),.045,'#3a3540')
box((0,.1,.68),(1.2,2.7,.16),'#8c1420'); box((0,-.95,1.0),(.86,.85,.6),RED,bev=.07,rough=.35)
box((0,-1.4,1.0),(.92,.1,.68),BR,bev=.04,rough=.3); box((0,-1.455,.99),(.7,.03,.48),'#4a3a2a',bev=.01,w=0)
for i in range(7): box((-.28+i*.0933,-1.475,.99),(.025,.02,.47),BR,bev=0,w=0)
cyl((0,-1.4,1.39),.07,.1,BR,bev=.02)
for i in range(5): 
    for s in(-1,1): box((s*.44,-1.15+i*.11,1.0),(.02,.035,.36),'#8c1420',bev=0,w=0)
box((0,-.5,1.12),(1.26,.08,.62),RED,bev=.03,rough=.35)
box((0,.25,1.0),(1.24,.75,.3),'#6b3a1e',bev=.07); box((0,.72,1.5),(1.34,.2,.95),'#6b3a1e',bev=.08); box((0,.85,1.45),(1.42,.1,1.02),RED,bev=.05)
box((0,1.25,1.0),(1.1,.75,.5),RED,bev=.06,rough=.35)
rod((-.36,-.45,1.25),(-.36,-.2,1.52),.03,BR); tor((-.36,-.2,1.52),.2,.03,'#3a2418',(math.radians(-48),0,0))
box((0,-1.72,.62),(.5,.03,.17),'#fff5dc',bev=.01)
car.rotation_euler=(0,0,math.radians(-24)); car.location=(.0,.25,0)
bpy.context.view_layer.update()
# --- terrain
def hz(y): t=min(max((y-1.6)/10,0),1); return 2.7*(t*t*(3-2*t))
def rx(y): return 1.25*math.tanh(y/3.4)
def grid(xs,ys,fx,dz,m,w=0):
    v=[(fx(x,y),y,hz(y)+dz(x,y)) for y in ys for x in xs]; nx=len(xs)
    return mesh('g',v,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(len(ys)-1) for i in range(nx-1)],m,w,smooth=True)
ys=[-7+i*.25 for i in range(90)]
grid([-14+i*.5 for i in range(66)],ys,lambda x,y:x,lambda x,y:-.03,mat('#4fb52c',.9,0,1.1))
wob=lambda y,s:.09*math.sin(y*2.3+s)+.05*math.sin(y*5.1+s*2)
E=1.75
grid([-1,1],ys,lambda x,y:rx(y)+x*(E+.03)+wob(y,x),lambda x,y:.0,solidink)
grid([-1,-.5,0,.5,1],ys,lambda x,y:rx(y)+x*E+wob(y,x)*abs(x),lambda x,y:.02,mat('#dca868',.95,0,1.6))
for s in(-.78,.78): grid([-1,1],ys,lambda x,y:rx(y)+s+x*.1+.02*math.sin(y*4),lambda x,y:.03,mat('#b57c45',.95))
for i in range(26):   # ink cracks
    y=random.uniform(-3.6,9); x=rx(y)+random.uniform(-1.5,1.5); l=random.uniform(.15,.5)
    p=[(x+l*t+random.uniform(-.02,.02),y+random.uniform(-.05,.05)) for t in(0,.35,.7,1)]
    v=[];
    for k,(a,b) in enumerate(p): t=.014 if 0<k<3 else .003; v+=[(a,b-t,hz(b)+.04),(a,b+t,hz(b)+.04)]
    mesh('k',v,[(2*q,2*q+2,2*q+3,2*q+1) for q in range(3)],solidink)
def ico(l,r,c,sub=2,sq=.8,w=.02,jit=.12,**k):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=l); ob=bpy.context.object
    for q in ob.data.vertices: q.co*=1+random.uniform(-jit,jit); q.co.z*=sq
    return fin(ob,mat(c,**k),w)
for i in range(34):
    y=random.uniform(-4.2,8); s=random.choice((-1,1)); x=rx(y)+s*random.uniform(1.0,2.1); ico((x,y,hz(y)+.03),random.uniform(.03,.1),random.choice(('#c9b8a4','#a8988c')),1,.7,.014)
# grass tufts
v=[];f=[]
for i in range(1500):
    y=random.uniform(-4.5,11); s=random.choice((-1,1)); x=rx(y)+s*(E+.1+abs(random.gauss(0,1.6)))
    for b in range(4):
        a=random.uniform(0,6.28); h=random.uniform(.12,.3); bx=x+random.uniform(-.08,.08); q=len(v); z=hz(y)-.03
        v+=[(bx-.022,y,z),(bx+.022,y,z),(bx+.1*math.cos(a),y+.05*math.sin(a),z+h)]; f.append((q,q+1,q+2))
mesh('gr',v,f,mat('#76dc38',.9))
def tree(x,y,s):
    z=hz(y); cyl((x,y,z+.8*s),.17*s,1.9*s,'#8a5a34',parent=None,r2=.11*s,w=.03)
    for dx,dy,dz,r,c in((0,0,2.3,.85,'#2f9a2c'),(-.6,-.1,1.85,.62,'#288a2a'),(.62,-.1,1.9,.62,'#37a832'),(.1,-.35,2.75,.55,'#49bf38'),(-.3,-.5,2.2,.4,'#49bf38')):
        ico((x+dx*s,y+dy*s,z+dz*s),r*s,c,3,.9,.035,.035,noise=3).data.shade_smooth()
for t in((-3.9,8.2,1.0),(-3.1,13,1.1),(6.6,8.6,1.2),(4.9,5.2,1.0),(-1.4,11,.9),(7.5,12,1.3)): tree(*t)
# clouds: flat faceted white
for cx,cz,s in((-2.6,10.2,1.0),(4.2,11.6,1.2),(8.6,8.4,.9)):
    for dx,dz,r in((0,0,.8),(.9,-.1,.6),(-.85,-.12,.55),(.35,.4,.6)): 
        ob=ico((cx+dx*s,22,cz+dz*s),r*s,'#ffffff',2,.62,0,.1); ob.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,1,1,1); ob.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35
def imat(p):
    m=bpy.data.materials.new(p); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+p); e=n.nodes.new('ShaderNodeEmission'); x=n.nodes.new('ShaderNodeBsdfTransparent'); mx=n.nodes.new('ShaderNodeMixShader')
    for a,b in((t.outputs[0],e.inputs[0]),(t.outputs[1],mx.inputs[0]),(x.outputs[0],mx.inputs[1]),(e.outputs[0],mx.inputs[2]),(mx.outputs[0],o.inputs[0])): n.links.new(a,b)
    return m
# banner
by=9.5; bz=hz(by); bx=.62
for s in(-1,1): cyl((bx+s*2.25,by,bz+1.6),.09,3.4,'#fff5dc',parent=None,w=.035); ico((bx+s*2.25,by,bz+3.4),.17,BR,3,1,.035,0)
b=mesh('bn',[(bx-2.15,by-.1,bz+2.25),(bx+2.15,by-.1,bz+2.25),(bx+2.15,by-.1,bz+3.26),(bx-2.15,by-.1,bz+3.26)],[(0,1,2,3)],imat('banner.png')); uv=b.data.uv_layers.new()
for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c
mesh('bk',[(bx-2.21,by,bz+2.19),(bx+2.21,by,bz+2.19),(bx+2.21,by,bz+3.32),(bx-2.21,by,bz+3.32)],[(0,1,2,3)],solidink)
# camera
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam
cam.location=(-.15,-7.6,2.35); cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36; cam.data.lens=50
cam.rotation_euler=(Vector((.12,0,1.72))-cam.location).to_track_quat('-Z','Y').to_euler(); cam.rotation_euler.rotate_axis('Z',math.radians(-3))
bpy.context.view_layer.update()
def bill(p,l,s,rot=0,base=375):  # l = point at pixel row (1300-base)
    w,h=s,s*1.3; dn=base/1000*s
    ob=mesh(p,[(-w/2,-dn,0),(w/2,-dn,0),(w/2,h-dn,0),(-w/2,h-dn,0)],[(0,1,2,3)],imat(p)); uv=ob.data.uv_layers.new()
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c
    ob.matrix_world=Matrix.Translation(l)@cam.matrix_world.to_3x3().to_4x4()@Matrix.Rotation(math.radians(rot),4,'Z'); return ob
W=car.matrix_world
bill('driver.png',W@Vector((-.34,.12,1.12)),1.62,4)
bill('hero.png',W@Vector((.36,-.02,1.14)),1.85,-5)
def run(p,x,y,s,r): bill(p,(rx(y)+x,y,hz(y)+.05),s,r,60)
run('r1.png',.68,3.7,2.0,-6); run('r2.png',-2.35,4.4,2.05,8); run('r3.png',-.3,7.2,2.2,3)
# dust
for l,r in(((1.5,1.9,.14),.17),((1.75,2.0,.2),.22),((2.0,2.2,.16),.17),((1.72,2.3,.42),.13)): ico(l,r,'#ffeccb',3,.85,.025,.03).data.shade_smooth()
for k,m in M.items():
    if k[0]=='#ffeccb': b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=lin('#ffeccb'); b.inputs['Emission Strength'].default_value=.4
# light
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree; bg=n.nodes['Background']; tc=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB')
n.links.new(tc.outputs['Generated'],sx.inputs[0]); n.links.new(sx.outputs[2],r.inputs[0]); n.links.new(r.outputs[0],bg.inputs[0]); r.color_ramp.elements[0].color=lin('#5fb4ff'); r.color_ramp.elements[1].color=lin('#0638b8'); r.color_ramp.elements[1].position=.36; bg.inputs[1].default_value=1.25
su=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); S.collection.objects.link(su); su.data.energy=3.9; su.data.angle=.01; su.data.color=(1,.95,.85); su.rotation_euler=(math.radians(48),math.radians(-8),math.radians(-38))
S.render.engine='CYCLES'; S.cycles.samples=96 if pct==100 else 24; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=24; S.cycles.max_bounces=4
S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=pct; S.view_settings.view_transform='Standard'
S.render.threads_mode='AUTO'; S.render.filepath=out; bpy.ops.render.render(write_still=True)
