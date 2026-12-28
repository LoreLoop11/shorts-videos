import sys; PC=100; WANT=sys.argv[1:]; sys.argv=['x','room','100']
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
TEAL,CREAM='#2f9c96','#f3e6c4'; W=.007
def nodes(h1,h2,sc,rough=.2,brickrow=None):
    m=bpy.data.materials.new('n'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough
    g=n.nodes.new('ShaderNodeNewGeometry')
    if brickrow is None:
        t=n.nodes.new('ShaderNodeTexChecker'); t.inputs['Scale'].default_value=sc; t.inputs['Color1'].default_value=lin(h1); t.inputs['Color2'].default_value=lin(h2); mp=n.nodes.new('ShaderNodeVectorMath'); mp.operation='ADD'; mp.inputs[1].default_value=(.013,.017,.5/sc); n.links.new(g.outputs['Position'],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs[0])
    else:
        sx=n.nodes.new('ShaderNodeSeparateXYZ'); ad=n.nodes.new('ShaderNodeMath'); cb=n.nodes.new('ShaderNodeCombineXYZ'); t=n.nodes.new('ShaderNodeTexBrick'); n.links.new(g.outputs['Position'],sx.inputs[0]); n.links.new(sx.outputs[0],ad.inputs[0]); n.links.new(sx.outputs[1],ad.inputs[1]); n.links.new(ad.outputs[0],cb.inputs[0]); n.links.new(sx.outputs[2],cb.inputs[1]); n.links.new(cb.outputs[0],t.inputs[0])
        t.offset=brickrow; t.inputs['Color1'].default_value=lin(h1); t.inputs['Color2'].default_value=[x*.84 for x in lin(h1)[:3]]+[1]; t.inputs['Mortar'].default_value=lin(h2); t.inputs['Scale'].default_value=sc; t.inputs['Mortar Size'].default_value=.022; t.inputs['Brick Width'].default_value=.5; t.inputs['Row Height'].default_value=.25
        bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.01; bu.invert=True; n.links.new(t.outputs['Fac'],bu.inputs['Height']); n.links.new(bu.outputs[0],b.inputs['Normal'])
    no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=8; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.8,.8,.82,1); r.color_ramp.elements[1].color=(1.08,1.07,1.04,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65
    x=n.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; n.links.new(g.outputs['Position'],no.inputs[0]); n.links.new(no.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],x.inputs[0]); n.links.new(t.outputs[0],x.inputs[1]); n.links.new(x.outputs[0],b.inputs['Base Color']); return m
def P(l,s,c,**k): k.setdefault('w',W*.6); k.setdefault('bev',.006); return box(l,s,c,**k)
def panel(l,s,m): return setm(box(l,s,'#ffffff',bev=0,w=0),m)
tileM=nodes('#3aa79f','#cfe6dc',3.2,.18,.5); floorM=nodes('#f1ebda','#2b8f8d',2.6,.13); paint=mat('#f6dfa6',.8)
def flask(x,y,z,c,k=1):
    cyl((x,y,z+.07*k),.085*k,.14*k,c,r2=.03*k,w=.005,rough=.08); cyl((x,y,z+.17*k),.028*k,.08*k,'#dff2f2',w=.004,rough=.05); tor((x,y,z+.21*k),.03*k,.008*k,'#ffffff',w=.003)
def jar(x,y,z,c,k=1,lid='#7a3b2a'): cyl((x,y,z+.09*k),.055*k,.18*k,c,w=.005,rough=.1); cyl((x,y,z+.2*k),.06*k,.045*k,lid,w=.005); P((x,y-.055*k,z+.09*k),(.07*k,.01,.08*k),'#fff8e6',w=.003); 
def beaker(x,y,z,c,k=1): cyl((x,y,z+.08*k),.062*k,.16*k,'#e4f4f2',w=.005,rough=.05); cyl((x,y,z+.05*k),.0635*k,.095*k,c,w=0,rough=.08); [P((x,y-.063*k,z+q*k),(.03*k,.004,.005),'#2a1b22',w=0) for q in(.06,.09,.12)]
def petri(x,y,z,n,cs): [ (cyl((x,y,z+.012+i*.026),.065,.02,'#eef6f0',w=.004,rough=.08),cyl((x,y,z+.02+i*.026),.055,.008,cs[i%len(cs)],w=0)) for i in range(n)]
def rack(x,y,z,s=1):
    P((x,y,z+.03),(.09,.42,.03),'#c08a4a'); P((x,y,z+.13),(.09,.42,.02),'#c08a4a'); [P((x,y+q,z+.08),(.08,.02,.15),'#a8713d') for q in(-.2,.2)]
    for i,c in enumerate(('#7ed23a','#e0483a','#f0b830','#4f8fe0','#c060b8','#7ed23a')): cyl((x,y-.155+i*.062,z+.13),.017,.2,'#e4f4f2',w=.003,rough=.05); cyl((x,y-.155+i*.062,z+.1),.0175,.12,c,w=0,rough=.1)
C6=['#7ed23a','#e0483a','#f0b830','#4f8fe0','#c060b8','#ef8a30']

def area(l,t,e,sz,c):
    p=bpy.data.objects.new('a',bpy.data.lights.new('a','AREA')); S.collection.objects.link(p); p.location=l; p.data.energy=e; p.data.size=sz; p.data.color=c; p.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); return p
def sundir(d,e,c,a=.012):
    o=bpy.data.objects.new('sn',bpy.data.lights.new('sn','SUN')); S.collection.objects.link(o); o.data.energy=e; o.data.color=c; o.data.angle=a; o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
def shotc(name,frm,to,lens,W=900,sm=10):
    if WANT and name not in WANT: return
    cam.data.sensor_height=36; look(frm,to,lens); cam.data.shift_y=0; S.render.engine='CYCLES'
    for o in S.objects: o.hide_render=False
    c=S.cycles; c.samples=sm; c.use_denoising=True; c.max_bounces=3; c.use_adaptive_sampling=True; c.adaptive_threshold=.05
    r=S.render; r.image_settings.color_mode='RGB'; r.resolution_x=W; r.resolution_y=int(W*16/9); r.resolution_percentage=100; S.view_settings.view_transform='Standard'; r.filepath=D+'p/'+name+'.png'; bpy.ops.render.render(write_still=True); print('DONE',name,flush=True)
