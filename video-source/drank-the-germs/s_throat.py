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

def fn(a,t):
    y=-1+t*22; r=1.5+.24*abs(math.sin(y*1.7))**.6+.07*math.sin(a*7+y); s=.25*math.sin(y*.5); return (r*math.cos(a)+s,y,r*math.sin(a)*1.1+1.2-.004*y*y)
tube(0,0,150,330,fn,fleshm('#c8405a','#f08a98',1.4)); world('#ff8a9a','#ff6a7a',.1); pt((0,0,1.5),90,(1,.95,.85)); pt((.1,6,1.3),45,(1,.7,.6)); pt((.2,13,.6),20,(1,.5,.45))
shotc('throat',(0,0,1.2),(0,6,1.15),17)
