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

# cross-section: acid above, stomach wall below
import itertools
wall=fleshm('#ee8296','#ffb3bd',2.2,.2)
layers=[('#f58ea0',0,-.55),('#d9566e',-.55,-1.2),('#b23a56',-1.2,-1.75),('#f0c070',-1.75,-2.2),('#8f2440',-2.2,-4.5)]
for c,a,b in layers: P((0,1.2,(a+b)/2),(9,2.4,a-b),c,w=.02,bev=.02)
for i in range(16):
    for j in range(7):
        o=ico((-3.6+i*.48+(j%2)*.24,.1+j*.42,-.02),.3,'#ff9fb0',sub=4,jit=.02,sq=.85,w=.014); setm(o,wall)
        for p in o.data.polygons: p.use_smooth=True
for i in range(60): c,z=random.choice([('#ffb3bd',-.85),('#e0708a',-1.45),('#fff0b0',-1.97)]); ico((random.uniform(-3.4,3.4),-.01,z+random.uniform(-.16,.16)),random.uniform(.03,.08),c,jit=.05,w=.006,sq=.8)
for i in range(7): x=-3+i*1.0+random.uniform(-.2,.2); rod((x,-.02,-1.05),(x+.45,-.02,-1.3),.05,'#e02a3c'); rod((x+.45,-.02,-1.3),(x+.95,-.02,-1.08),.05,'#e02a3c')
panel((0,7,2),(16,.1,14),glow('#a4dc2c',.75)); 
for i in range(60): x,y,z=random.uniform(-3.4,3.4),random.uniform(1.5,5.5),random.uniform(.6,5); o=ico((x,y,z),random.uniform(.05,.22),'#d8f97a',sub=3,jit=0,sq=1,w=.012,rough=.05); [setattr(p,'use_smooth',True) for p in o.data.polygons]
world('#c8f55a','#a8e02c',.7); sundir((.3,.6,-.8),2.6,(1,1,.85),.1); area((-2,-5,3),(0,0,-.5),260,3,(1,.95,.85))
shotc('wall',(0,-5.2,.45),(0,1,.25),24)
