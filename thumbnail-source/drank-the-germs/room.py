import sys; PC=int(sys.argv[1]); sys.argv=['x','room',str(PC)]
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
X=1.75; Y1=6.5; Hh=3.35
panel((0,3,-.05),(5,9,.1),floorM)
panel((0,Y1+.05,.75),(2*X,.1,1.5),tileM); panel((0,Y1+.05,2.45),(2*X,.1,1.9),paint)
panel((X+.05,3,.75),(.1,9,1.5),tileM); panel((X+.05,3,2.45),(.1,9,1.9),paint)
# left wall with tall windows the sun comes through
for a,b in((-1.5,.9),(2.2,3.0),(4.3,6.6)): panel((-X-.05,(a+b)/2,1.7),(.1,b-a,3.4),paint)
for a,b in((.9,2.2),(3.0,4.3)):
    panel((-X-.05,(a+b)/2,.55),(.1,b-a,1.1),tileM); panel((-X-.05,(a+b)/2,3.05),(.1,b-a,.7),paint)
    P((-X-.05,(a+b)/2,1.12),(.2,b-a+.1,.06),'#fbf4e2'); P((-X-.05,(a+b)/2,2.7),(.16,b-a+.1,.07),'#fbf4e2'); [P((-X-.05,y,1.9),(.1,.05,1.6),'#fbf4e2') for y in(a,(a+b)/2,b)]; P((-X-.05,(a+b)/2,1.95),(.08,b-a,.04),'#fbf4e2')
P((0,Y1-.02,1.52),(2*X,.06,.07),'#fbf4e2'); P((X-.02,3,1.52),(.06,9,.07),'#fbf4e2'); P((0,Y1-.02,.07),(2*X,.06,.14),'#1f5f66'); P((0,Y1-.03,Hh-.08),(2*X,.1,.14),'#fbf4e2'); P((X-.03,3,Hh-.08),(.1,9,.14),'#fbf4e2')
panel((0,3,Hh+.05),(5,9,.1),mat('#e9e4d6',.9))
for y in[i*.6 for i in range(-1,12)]: P((0,y,Hh-.01),(2*X,.03,.03),'#c9c2b0',w=.003)
for x in(-1.2,-.6,0,.6,1.2): P((x,3,Hh-.01),(.03,9,.03),'#c9c2b0',w=.003)
for y in(1.5,3.3,5.1): P((0,y,Hh-.05),(.95,.42,.1),'#8f98a0'); setm(P((0,y,Hh-.105),(.86,.34,.02),'#ffffff',w=0),glow('#fff6df',5.5))
# ceiling pipe
rod((1.35,-1,3.1),(1.35,6.5,3.1),.05,'#c0503a',w=.006); rod((1.55,-1,3.02),(1.55,6.5,3.02),.035,'#d9a531',w=.005); [tor((1.35,y,3.1),.055,.018,'#8f98a0',(H,0,0),w=.004) for y in(1.2,2.7,4.2,5.7)]
# counters
def counter(s,y0,y1,c):
    x=s*(X-.31); n=int((y1-y0)/.52); d=(y1-y0)/n
    P((x,(y0+y1)/2,.45),(.58,y1-y0,.8),c); P((x-s*.02,(y0+y1)/2,.89),(.68,y1-y0+.04,.06),'#f6efdc',bev=.012,w=W); P((x+s*.03,(y0+y1)/2,.04),(.5,y1-y0,.08),'#2a2430')
    for i in range(n):
        y=y0+d*(i+.5); f=x-s*.3; P((f,y,.74),(.03,d*.88,.16),'#e8b93c' if c=='#e8b93c' else '#4fb3a9'); P((f,y,.37),(.03,d*.88,.5),'#4fb3a9'); P((f-s*.012,y,.37),(.02,d*.66,.34),'#3d9c94'); cyl((f-s*.035,y,.74),.02,.04,'#f0c75a',(0,H,0),w=.004,rough=.25,metal=.6); cyl((f-s*.035,y+d*.32,.5),.02,.04,'#f0c75a',(0,H,0),w=.004,rough=.25,metal=.6)
counter(-1,.6,6.4,'#3d9c94'); counter(1,4.75,6.4,'#3d9c94')
def flask(x,y,z,c,k=1):
    cyl((x,y,z+.07*k),.085*k,.14*k,c,r2=.03*k,w=.005,rough=.08); cyl((x,y,z+.17*k),.028*k,.08*k,'#dff2f2',w=.004,rough=.05); tor((x,y,z+.21*k),.03*k,.008*k,'#ffffff',w=.003)
def jar(x,y,z,c,k=1,lid='#7a3b2a'): cyl((x,y,z+.09*k),.055*k,.18*k,c,w=.005,rough=.1); cyl((x,y,z+.2*k),.06*k,.045*k,lid,w=.005); P((x,y-.055*k,z+.09*k),(.07*k,.01,.08*k),'#fff8e6',w=.003); 
def beaker(x,y,z,c,k=1): cyl((x,y,z+.08*k),.062*k,.16*k,'#e4f4f2',w=.005,rough=.05); cyl((x,y,z+.05*k),.0635*k,.095*k,c,w=0,rough=.08); [P((x,y-.063*k,z+q*k),(.03*k,.004,.005),'#2a1b22',w=0) for q in(.06,.09,.12)]
def petri(x,y,z,n,cs): [ (cyl((x,y,z+.012+i*.026),.065,.02,'#eef6f0',w=.004,rough=.08),cyl((x,y,z+.02+i*.026),.055,.008,cs[i%len(cs)],w=0)) for i in range(n)]
def rack(x,y,z,s=1):
    P((x,y,z+.03),(.09,.42,.03),'#c08a4a'); P((x,y,z+.13),(.09,.42,.02),'#c08a4a'); [P((x,y+q,z+.08),(.08,.02,.15),'#a8713d') for q in(-.2,.2)]
    for i,c in enumerate(('#7ed23a','#e0483a','#f0b830','#4f8fe0','#c060b8','#7ed23a')): cyl((x,y-.155+i*.062,z+.13),.017,.2,'#e4f4f2',w=.003,rough=.05); cyl((x,y-.155+i*.062,z+.1),.0175,.12,c,w=0,rough=.1)
C6=['#7ed23a','#e0483a','#f0b830','#4f8fe0','#c060b8','#ef8a30']
z=.92
# left counter top (seen in depth)
rack(-1.38,3.55,z); flask(-1.35,2.95,z,'#e0483a',1.4); flask(-1.55,3.1,z,'#4f8fe0',1.2); beaker(-1.3,4.05,z,'#f0b830',1.3); jar(-1.5,4.3,z,'#c060b8',1.2); petri(-1.33,4.45,z,5,['#f0d060','#e58c9b']); flask(-1.4,4.8,z,'#7ed23a',1.5); jar(-1.35,5.2,z,'#e0483a',1.2,'#d9a531')
# back shelves
for zz in(1.95,2.45):
    P((-.55,Y1-.14,zz),(1.5,.26,.04),'#b5733a',noise=6); [P((x,Y1-.1,zz-.08),(.04,.16,.12),'#8a5428') for x in(-1.15,.05)]
    for i in range(9):
        x=-1.2+i*.16; c=C6[(i*5+int(zz*4))%6]; (flask,jar,beaker)[(i+int(zz*2))%3](x,Y1-.15,zz+.02,c,1.0+.25*((i*7)%3)/2)
# fridge on the right
P((1.32,4.2,.95),(.8,.85,1.9),'#e9695a',bev=.06,w=W); P((.905,4.2,.62),(.05,.79,1.14),'#ef7a68',bev=.03); P((.905,4.2,1.55),(.05,.79,.6),'#ef7a68',bev=.03); rod((.85,3.9,1.02),(.85,3.9,.66),.018,'#f2f2f2',w=.004,metal=.7,rough=.2); rod((.85,3.9,1.42),(.85,3.9,1.68),.018,'#f2f2f2',w=.004,metal=.7,rough=.2)
P((1.32,3.768,1.35),(.34,.012,.42),'#ffd23a',w=.004); setm(P((1.32,3.768,1.0),(.2,.012,.24),'#ffffff',w=.004),mat('#fffdf4')); jar(1.2,4.1,1.9,'#4f8fe0',1.4); jar(1.42,4.0,1.9,'#e0483a',1.2,'#d9a531'); P((1.25,4.35,1.98),(.5,.3,.16),'#c89a5a',noise=5)
bpy.ops.mesh.primitive_cone_add(vertices=3,radius1=.13,radius2=.13,depth=.012,location=(1.32,3.76,1.36),rotation=(H,0,0)); fin(bpy.context.object,mat('#2a1b22'),0)
text('KEEP',(1.32,3.755,1.2),.07,'#2a1b22'); text('SHUT',(1.32,3.75,1.04),.06,'#c5303a'); text('!',(1.32,3.748,1.355),.14,'#ffd23a')
# right counter and back right
flask(1.3,5.2,z,'#f0b830',1.5); beaker(1.2,5.6,z,'#4f8fe0',1.5)
# door back right with frosted glass
P((.92,Y1-.03,1.08),(.98,.08,2.2),'#fbf4e2'); P((.92,Y1-.07,1.05),(.82,.06,2.08),'#c5793a'); setm(P((.92,Y1-.105,1.52),(.52,.02,.78),'#d8f0ee'),glow('#c9f0ea',.55)); text('LAB 3',(.92,Y1-.12,1.55),.17,'#1f5f66'); cyl((.6,Y1-.13,1.0),.035,.07,'#f0c75a',(H,0,0),w=.005,metal=.6,rough=.2)
# clock
cyl((.92,Y1-.05,2.72),.21,.06,'#c5303a',(H,0,0),w=W); cyl((.92,Y1-.085,2.72),.175,.02,'#fffdf4',(H,0,0),w=0); [P((.92+.145*math.sin(a),Y1-.1,2.72+.145*math.cos(a)),(.014,.008,.014),'#2a1b22',w=0) for a in[i*math.pi/6 for i in range(12)]]; rod((.92,Y1-.105,2.72),(.92,Y1-.105,2.85),.009,'#2a1b22',w=0); rod((.92,Y1-.105,2.72),(1.0,Y1-.105,2.68),.009,'#2a1b22',w=0)
# stool, bin, papers on the floor
cyl((-.72,4.5,.62),.17,.07,'#c5303a',w=W,bev=.02); rod((-.72,4.5,.1),(-.72,4.5,.6),.025,'#c9d0d8',w=.004,metal=.7,rough=.25); [rod((-.72,4.5,.12),(-.72+.2*math.cos(a),4.5+.2*math.sin(a),.02),.016,'#c9d0d8',w=.004,metal=.7,rough=.25) for a in(.3,1.87,3.44,5.0)]
for x,y,r in((.35,3.1,.4),(.62,2.75,1.1),(-.05,4.6,-.3)):
    P((x,y,.006),(.21,.29,.004),'#fffdf4',rot=(0,0,r),w=.003,bev=0); [P((x+math.sin(-r)*q*0+(-math.sin(r))*q,y+math.cos(r)*q,.0095),(.14,.008,.001),'#8f98a8',rot=(0,0,r),w=0,bev=0) for q in(-.09,-.05,-.01,.03,.07)]
# poster frame on the back wall (art is painted on later)
# shadow stand-ins for the characters: seen by light, not by the camera
def ghost(x,y,k):
    a=[cyl((x,y,k*z0),k*r,k*h,'#ffffff',w=0,v=20) for z0,r,h in((.88,.2,.62),)]+[cyl((x+s*.09*k,y,k*.36),k*.026,k*.72,'#ffffff',w=0) for s in(-1,1)]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.31*k,location=(x,y,1.5*k)); a.append(bpy.context.object)
    for o in a: o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False
ghost(-.2,1.75,1.0); ghost(.83,3.3,1.0)
world('#8fb6d8','#cfe6f0',.55); sun(6.5,(0,0,0),(1,.86,.62)); su=[o for o in S.objects if o.type=='LIGHT'][0]; su.rotation_euler=Vector((.78,.16,-.62)).to_track_quat('-Z','Y').to_euler(); su.data.angle=.01
def area(l,t,e,sz,c):
    p=bpy.data.objects.new('a',bpy.data.lights.new('a','AREA')); S.collection.objects.link(p); p.location=l; p.data.energy=e; p.data.size=sz; p.data.color=c; p.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((0,-.6,2.9),(0,4,1),38,1.6,(1,.95,.86)); area((0,3.4,3.1),(0,3.6,0),40,1.4,(1,.96,.88))
cam.data.sensor_height=36; look((0,0,1.1),(0,6,1.1),26); cam.data.shift_y=0
S.render.engine='CYCLES'
def go():
    for o in S.objects: o.hide_render=False
    S.cycles.samples=16 if PC<60 else 20; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.04
    S.render.image_settings.color_mode='RGB'; S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=PC; S.view_settings.view_transform='Standard'; S.render.filepath=D+'n5/room.png'; bpy.ops.render.render(write_still=True)
go()
