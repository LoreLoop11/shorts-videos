import bpy,math,random,sys
from mathutils import Vector,Matrix
D='/tmp/claude-0/s/444843484569/scratchpad/v3/'; random.seed(4)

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
        g=n.nodes.new('ShaderNodeTexCoord'); c=lin(h); prev=None
        for sc,lo,hi in((noise,.62,1.22),(noise*9,.8,1.16)):
            t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=7; n.links.new(g.outputs['Object'],t.inputs[0])
            r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.66
            base=c if prev is None else [1,1,1,1]
            for q,f in((0,lo),(1,hi)): r.color_ramp.elements[q].color=[x*f for x in base[:3]]+[1]
            n.links.new(t.outputs[0],r.inputs[0])
            if prev is None: prev=r.outputs[0]
            else:
                x=n.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; n.links.new(prev,x.inputs[0]); n.links.new(r.outputs[0],x.inputs[1]); n.links.new(x.outputs[0],b.inputs['Base Color'])
                bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.45; bu.inputs['Distance'].default_value=.05; n.links.new(t.outputs[0],bu.inputs['Height']); n.links.new(bu.outputs[0],b.inputs['Normal'])
    M[k]=m; return m
ink=bpy.data.materials.new('ink'); ink.use_nodes=True; n=ink.node_tree; n.nodes.clear()
o=n.nodes.new('ShaderNodeOutputMaterial'); mx=n.nodes.new('ShaderNodeMixShader'); g=n.nodes.new('ShaderNodeNewGeometry'); e=n.nodes.new('ShaderNodeEmission'); tr=n.nodes.new('ShaderNodeBsdfTransparent')
lp=n.nodes.new('ShaderNodeLightPath'); mth=n.nodes.new('ShaderNodeMath'); mth.operation='SUBTRACT'; mth.use_clamp=True
e.inputs[0].default_value=lin('#1e1219'); n.links.new(lp.outputs['Is Camera Ray'],mth.inputs[0]); n.links.new(g.outputs['Backfacing'],mth.inputs[1])
n.links.new(mth.outputs[0],mx.inputs[0]); n.links.new(tr.outputs[0],mx.inputs[1]); n.links.new(e.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs[0])
solidink=bpy.data.materials.new('si'); solidink.use_nodes=True; solidink.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#1e1219')
car=bpy.data.objects.new('car',None); S.collection.objects.link(car)
def fin(ob,m,w=.013,parent=None,smooth=False,bev=0):
    ob.data.materials.clear(); ob.data.materials.append(m)
    if smooth:
        for p in ob.data.polygons: p.use_smooth=True
    if bev: b=ob.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    if w:
        ob.data.materials.append(ink); s=ob.modifiers.new('o','SOLIDIFY'); s.thickness=w; s.offset=1; s.use_flip_normals=True; s.material_offset=1; s.use_rim=False
    if parent: ob.parent=parent
    return ob
def box(l,s,c,parent=None,rot=(0,0,0),bev=.03,w=.013,**k):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot); ob=bpy.context.object; ob.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return fin(ob,mat(c,**k),w,parent,bev=bev)
def cyl(l,r,d,c,rot=(0,0,0),parent=None,w=.013,bev=0,r2=None,v=40,**k):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=d,location=l,rotation=rot)
    return fin(bpy.context.object,mat(c,**k),w,parent,bev=bev)
def tor(l,R,r,c,rot=(0,0,0),parent=None,w=.012,**k):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=56,minor_segments=14,location=l,rotation=rot)
    return fin(bpy.context.object,mat(c,**k),w,parent,True)
def rod(a,b,r,c,parent=None,w=.009,**k):
    a,b=Vector(a),Vector(b); d=b-a
    ob=cyl((a+b)/2,r,d.length,c,d.to_track_quat('Z','Y').to_euler(),parent,w,v=14,**k); return ob
def mesh(name,v,f,m,w=0,parent=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); ob=bpy.data.objects.new(name,me); S.collection.objects.link(ob); return fin(ob,m,w,parent,smooth)
RED,BR='#dd1f2b','#f7bd2a'; H=math.pi/2
def ico(l,r,c,sub=2,sq=.8,w=.012,jit=.12,**k):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=l); ob=bpy.context.object
    for q in ob.data.vertices: q.co*=1+random.uniform(-jit,jit); q.co.z*=sq
    return fin(ob,mat(c,**k),w)
def brick(h,mh='#3a2622',sc=2.6):
    m=bpy.data.materials.new('br'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.9
    g=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); ad=n.nodes.new('ShaderNodeMath'); cb=n.nodes.new('ShaderNodeCombineXYZ'); t=n.nodes.new('ShaderNodeTexBrick'); gg=n.nodes.new('ShaderNodeNewGeometry')
    n.links.new(gg.outputs['Position'],sx.inputs[0]); n.links.new(sx.outputs[0],ad.inputs[0]); n.links.new(sx.outputs[1],ad.inputs[1]); n.links.new(ad.outputs[0],cb.inputs[0]); n.links.new(sx.outputs[2],cb.inputs[1]); n.links.new(cb.outputs[0],t.inputs[0])
    c=lin(h); t.inputs['Color1'].default_value=c; t.inputs['Color2'].default_value=[x*.68 for x in c[:3]]+[1]; t.inputs['Mortar'].default_value=lin(mh); t.inputs['Scale'].default_value=sc; t.inputs['Mortar Size'].default_value=.018
    no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.3; no.inputs['Detail'].default_value=6; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.6,.6,.62,1); r.color_ramp.elements[1].color=(1.25,1.2,1.15,1); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
    x=n.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; n.links.new(gg.outputs['Position'],no.inputs[0]); n.links.new(no.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],x.inputs[0]); n.links.new(t.outputs[0],x.inputs[1]); n.links.new(x.outputs[0],b.inputs['Base Color']); return m
def setm(ob,m): ob.data.materials[0]=m; return ob
def glow(h,e):
    m=bpy.data.materials.new('gl'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(h); b.inputs['Emission Color'].default_value=lin(h); b.inputs['Emission Strength'].default_value=e; return m
def planks(x0,x1,y0,y1,z,c,w=.32,along='y'):
    cs=[c,c]; q=x0 if along=='y' else y0; e=x1 if along=='y' else y1
    while q<e:
        k=random.uniform(.86,1.1); h='#'+''.join('%02x'%min(255,int(int(c[i:i+2],16)*round(k*8)/8)) for i in(1,3,5))
        if along=='y': box((q+w/2,(y0+y1)/2,z),(w*.985,y1-y0,.08),h,bev=.008,w=.008,noise=2.5)
        else: box(((x0+x1)/2,q+w/2,z),(x1-x0,w*.985,.08),h,bev=.008,w=.008,noise=2.5)
        q+=w
def text(s,l,size,h,rot=(math.pi/2,0,0),ex=.01):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ex; c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf') if not bpy.data.fonts.get('Inter-Bold') else bpy.data.fonts['Inter-Bold']
    o=bpy.data.objects.new('t',c); S.collection.objects.link(o); o.location=l; o.rotation_euler=rot; c.materials.append(mat(h)); return o
OV=1.3
def world(top='#0638b8',bot='#5fb4ff',st=1.35):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree; bg=n.nodes['Background']; tc=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB'); n.links.new(tc.outputs['Generated'],sx.inputs[0]); n.links.new(sx.outputs[2],r.inputs[0]); n.links.new(r.outputs[0],bg.inputs[0]); r.color_ramp.elements[0].color=lin(bot); r.color_ramp.elements[1].color=lin(top); r.color_ramp.elements[1].position=.45; bg.inputs[1].default_value=st
def sun(e=3.6,r=(48,-8,-38),c=(1,.94,.84)):
    su=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); S.collection.objects.link(su); su.data.energy=e; su.data.angle=.015; su.data.color=c; su.rotation_euler=[math.radians(q) for q in r]
def lamp(l,e,c=(1,.75,.4),r=.3):
    p=bpy.data.objects.new('p',bpy.data.lights.new('p','POINT')); S.collection.objects.link(p); p.location=l; p.data.energy=e; p.data.color=c; p.data.shadow_soft_size=r
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36*OV
def look(l,t,lens): cam.location=l; cam.data.lens=lens; cam.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
def shoot(name,alpha=False,hide=(),pct=100):
    for o in S.objects: o.hide_render=o in hide
    S.render.engine='CYCLES'; S.cycles.samples=12; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=16; S.cycles.max_bounces=3; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.05
    S.render.film_transparent=alpha; S.render.image_settings.color_mode='RGBA' if alpha else 'RGB'; S.render.resolution_x=int(1080*OV); S.render.resolution_y=int(1920*OV); S.render.resolution_percentage=PCT; S.view_settings.view_transform='Standard'; S.render.filepath=D+'p/'+name+'.png'; bpy.ops.render.render(write_still=True)
PCT=min(int(sys.argv[2]),{'hall':100,'mech':85,'down':60}.get(sys.argv[1],78))
def snap(): return set(S.objects)
