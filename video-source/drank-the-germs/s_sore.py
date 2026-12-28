exec(open(__file__.rsplit('/',1)[0]+'/base.py').read())

def fleshm(c1,c2,sc=1.6,rough=.22):
    m=bpy.data.materials.new('f'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough
    g=n.nodes.new('ShaderNodeNewGeometry'); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=5; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=lin(c1); r.color_ramp.elements[1].color=lin(c2); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.62
    n.links.new(g.outputs['Position'],t.inputs[0]); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    v=n.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc*5; bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.05; n.links.new(g.outputs['Position'],v.inputs[0]); n.links.new(v.outputs[0],bu.inputs['Height']); n.links.new(bu.outputs[0],b.inputs['Normal']); return m
def tube(R,L,nu,nv,fn,m,w=0):
    v=[];f=[]
    for j in range(nv+1):
        for i in range(nu): v.append(fn(i/nu*2*math.pi,j/nv))
    for j in range(nv):
        for i in range(nu): a=j*nu+i; b=j*nu+(i+1)%nu; f.append((a,b,b+nu,a+nu))
    return mesh('t',v,f,m,w,None,True)
def pt(l,e,c,r=.3):
    p=bpy.data.objects.new('p',bpy.data.lights.new('p','POINT')); S.collection.objects.link(p); p.location=l; p.data.energy=e; p.data.color=c; p.data.shadow_soft_size=r
NM='sore'

SICK=NM=='sore'
def fn(a,t):
    y=-3+t*13; close=1-max(0,(t-.72)/.28)**2*.84
    folds=.30*math.sin(a*9+1.2*math.sin(y*.9)+y*.35)+.12*math.sin(a*4-y*.8)+.10*math.sin(y*2.6+a*2)
    r=(2.75+folds*(1 if t<.95 else .4))*close
    return (r*math.cos(a)*.86,y,r*math.sin(a)*1.12+1.25+.9*max(0,t-.6))
tube(0,0,220,150,fn,fleshm('#c92a40','#ea5068',1.6,.4) if SICK else fleshm('#e27088','#ff9fae',1.6,.4))
# acid lake
v=[];f=[];n=70
for j in range(n+1):
    for i in range(n+1): x=-3+6*i/n; y=-3+11*j/n; v.append((x,y,-.38+.03*math.sin(x*5+y*3)+.025*math.sin(y*7-x*2)))
for j in range(n):
    for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
ac=bpy.data.materials.new('ac'); ac.use_nodes=True; b=ac.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin('#9fdc1e'); b.inputs['Roughness'].default_value=.06; b.inputs['Emission Color'].default_value=lin('#8fe01a'); b.inputs['Emission Strength'].default_value=.35
mesh('acid',v,f,ac,0,None,True)
for i in range(46):
    x,y=random.uniform(-1.9,1.9),random.uniform(-.3,6); r=random.uniform(.04,.16); o=ico((x,y,-.36),r,'#c8f55a',sub=3,jit=0,sq=.75,w=.008,rough=.05)
    for p in o.data.polygons: p.use_smooth=True
if False:
    for i in range(20):
        a=random.choice([random.uniform(-.35,.9),random.uniform(2.3,3.5)]); t=random.uniform(.32,.68); p=Vector(fn(a,t)); q=(Vector((0,p.y,1.2))-p).normalized(); r=random.uniform(.14,.34)
        for k,(c,d) in enumerate((('#8a1226',0),('#5a0a18',.05))):
            o=ico(p+q*(.02+d),r*(1-.4*k),c,sub=3,jit=.08,sq=1,w=.01 if k==0 else 0); o.rotation_euler=q.to_track_quat('Z','Y').to_euler(); o.scale=(1,1,.22)
world('#ff9a9a','#ff6a7a',.18); pt((0,-1.2,2.6),62,(1,.86,.8)); pt((0,4.2,2.6),60,(1,.62,.55) if SICK else (1,.8,.62)); pt((0,3,.1),20,(.7,1,.2)); pt((0,7.6,2.6),30,(1,.9,.7))
shotc(NM,(0,-2.2,1.25),(0,5,1.35),20)
