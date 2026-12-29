# detailed sets, second version: angled cameras, real waves, rigging, rock and log cabins
_f=__file__.rsplit('/',1)[0]+'/bw.py'; _s=open(_f).read(); exec(_s.split("W=W_\n")[0])
from mathutils import noise as nz
import bmesh
from mathutils import Euler
def _add(v,f,l,rot):
    me=bpy.data.meshes.new('m'); me.from_pydata(v,[],f); ob=bpy.data.objects.new('m',me); S.collection.objects.link(ob); ob.location=l; ob.rotation_euler=Euler(rot) if not isinstance(rot,Euler) else rot; return ob
def box(l,s,c,parent=None,rot=(0,0,0),bev=.03,w=.013,**k):
    a,b,d=[q/2 for q in s]; v=[(-a,-b,-d),(a,-b,-d),(a,b,-d),(-a,b,-d),(-a,-b,d),(a,-b,d),(a,b,d),(-a,b,d)]
    return fin(_add(v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],l,rot),mat(c,**k),w,parent,bev=min(bev,min(s)*.45))
def cyl(l,r,d,c,rot=(0,0,0),parent=None,w=.013,bev=0,r2=None,v=20,**k):
    r2=r if r2 is None else r2; V=[(q_*math.cos(i*2*math.pi/v+math.pi/4*(v==4)),q_*math.sin(i*2*math.pi/v+math.pi/4*(v==4)),z) for q_,z in((r,-d/2),(r2,d/2)) for i in range(v)]
    return fin(_add(V,[(i,(i+1)%v,v+(i+1)%v,v+i) for i in range(v)]+[tuple(range(v-1,-1,-1)),tuple(range(v,2*v))],l,rot),mat(c,**k),w,parent,bev=0)
def tor(l,R_,r,c,rot=(0,0,0),parent=None,w=.012,**k):
    n,m_=28,8; V=[((R_+r*math.cos(j*2*math.pi/m_))*math.cos(i*2*math.pi/n),(R_+r*math.cos(j*2*math.pi/m_))*math.sin(i*2*math.pi/n),r*math.sin(j*2*math.pi/m_)) for i in range(n) for j in range(m_)]
    return fin(_add(V,[(i*m_+j,((i+1)%n)*m_+j,((i+1)%n)*m_+(j+1)%m_,i*m_+(j+1)%m_) for i in range(n) for j in range(m_)],l,rot),mat(c,**k),w,parent,True)
_IC={}
def ico(l,r,c,sub=2,sq=.8,w=.012,jit=.12,**k):
    if sub not in _IC:
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); bm.verts.ensure_lookup_table(); _IC[sub]=([tuple(q.co) for q in bm.verts],[tuple(q.index for q in f.verts) for f in bm.faces]); bm.free()
    v,f=_IC[sub]; V=[]
    for q in v: j=r*(1+random.uniform(-jit,jit)); V.append((q[0]*j,q[1]*j,q[2]*j*sq))
    return fin(_add(V,f,l,(0,0,0)),mat(c,**k),w)
B=lambda l,s,c,**k: box(l,s,c,**{**dict(bev=.03,w=.014),**k})
W=W_; random.seed(7)
def nodes(m): return m.node_tree
def sky(top,mid,bot,cl='#ffffff',amt=.5,st=1.,p=.32,sc=2.2):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree; bg=n.nodes['Background']; tc=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB'); L=n.links.new
    L(tc.outputs['Generated'],sx.inputs[0]); L(sx.outputs[2],r.inputs[0]); e=r.color_ramp.elements; e[0].color=lin(bot); e[1].position=.75; e[1].color=lin(top); q=e.new(p); q.color=lin(mid)
    mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.4); no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=sc; no.inputs['Detail'].default_value=8; no.inputs['Distortion'].default_value=.6; cr=n.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.48; cr.color_ramp.elements[1].position=.66; cr.color_ramp.elements[0].color=(0,0,0,1); cr.color_ramp.elements[1].color=(amt,amt,amt,1)
    mx=n.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],no.inputs[0]); L(no.outputs[0],cr.inputs[0]); L(cr.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin(cl); L(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=st
def storm(a=-48): sky('#101a40','#3a4a80','#b4bedc','#7c88b0',.55,1.0,.2); sun(5.2,(52,0,a),(1,.86,.62))
def sun2(e,az,el,c): sun(e,(90-el,0,az),c)
def wmat(a='#0f5f9a',b='#2fb4d8',f='#eafcff'):
    m=bpy.data.materials.new('sea'); m.use_nodes=True; n=m.node_tree; L=n.links.new; p=n.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=.16
    g=n.nodes.new('ShaderNodeNewGeometry'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sx.inputs[0]); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.5; mr.inputs[2].default_value=.7; L(sx.outputs[2],mr.inputs[0])
    m1=n.nodes.new('ShaderNodeMix'); m1.data_type='RGBA'; m1.inputs[6].default_value=lin(a); m1.inputs[7].default_value=lin(b); L(mr.outputs[0],m1.inputs[0])
    at=n.nodes.new('ShaderNodeAttribute'); at.attribute_name='foam'; no=n.nodes.new('ShaderNodeTexVoronoi'); no.feature='DISTANCE_TO_EDGE'; no.inputs['Scale'].default_value=1.1; ns=n.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.9; ns.inputs['Detail'].default_value=5
    v=n.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; v.inputs[1].default_value=(.9,.9,.9); L(ns.outputs['Color'],v.inputs[0]); mpp=n.nodes.new('ShaderNodeVectorMath'); mpp.operation='MULTIPLY'; mpp.inputs[1].default_value=(1,.42,1); L(g.outputs['Position'],mpp.inputs[0]); L(mpp.outputs[0],v.inputs[2]); L(v.outputs[0],no.inputs[0]); L(mpp.outputs[0],ns.inputs[0])
    c=n.nodes.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].position=.02; c.color_ramp.elements[0].color=(1,1,1,1); c.color_ramp.elements[1].position=.055; c.color_ramp.elements[1].color=(0,0,0,1); L(no.outputs[0],c.inputs[0])
    cn=n.nodes.new('ShaderNodeValToRGB'); cn.color_ramp.elements[0].position=.47; cn.color_ramp.elements[1].position=.62; L(ns.outputs[0],cn.inputs[0]); mu=n.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L(c.outputs[0],mu.inputs[0]); L(cn.outputs[0],mu.inputs[1])
    ad=n.nodes.new('ShaderNodeMath'); ad.use_clamp=True; fr=n.nodes.new('ShaderNodeValToRGB'); fr.color_ramp.elements[0].position=.18; fr.color_ramp.elements[1].position=.5; L(at.outputs['Color'],fr.inputs[0]); L(fr.outputs[0],ad.inputs[0]); L(mu.outputs[0],ad.inputs[1])
    m2=n.nodes.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.inputs[7].default_value=lin(f); L(m1.outputs[2],m2.inputs[6]); L(ad.outputs[0],m2.inputs[0]); L(m2.outputs[2],p.inputs['Base Color']); return m
def ocean(loc=(0,0,0),size=1.,rep=(3,3),res=13,scale=1.1,chop=1.1,wind=9,t=2.,sd=3,m=None,spatial=36):
    bpy.ops.mesh.primitive_plane_add(size=2,location=loc); o=bpy.context.object; k=o.modifiers.new('oc','OCEAN'); k.geometry_mode='GENERATE'; k.repeat_x,k.repeat_y=rep; k.resolution=k.viewport_resolution=res; k.spatial_size=spatial; k.wave_scale=scale; k.choppiness=chop; k.wind_velocity=wind; k.time=t; k.random_seed=sd; k.size=size; k.use_normals=False; k.use_foam=True; k.foam_layer_name='foam'; k.foam_coverage=.05; k.wave_alignment=.3; k.wave_direction=.6
    o.data.materials.append(m or wmat()); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    for p in me.polygons: p.use_smooth=True
    e=[v.co for v in me.vertices]; cx=(min(q.x for q in e)+max(q.x for q in e))/2; cy=(min(q.y for q in e)+max(q.y for q in e))/2
    for v in me.vertices: v.co.x-=cx; v.co.y-=cy
    if not me.materials: me.materials.append(m or wmat())
    return o
def shade(c,k): return '#'+''.join('%02x'%max(0,min(255,int(int(c[i:i+2],16)*k))) for i in(1,3,5))
WD=lambda c:shade(c,random.choice((.8,.88,.95,1,1.06,1.14)))
def grp(f,loc=(0,0,0),rz=0,s=1,rx=0,ry=0):
    o=snap(); f(); e=bpy.data.objects.new('e',None); S.collection.objects.link(e); bpy.context.view_layer.update()
    for q in snap()-o:
        if q is not e and q.parent is None: q.parent=e
    e.location=loc; e.rotation_euler=(rx,ry,rz); e.scale=(s,s,s); bpy.context.view_layer.update(); return e
def barrel_(x,y,z=0,s=1,c='#a8683c'):
    def f():
        for i in range(12):
            a=i*math.pi/6; v=[]; 
            for q in range(7): k=q/6; r=.42+.1*math.sin(k*3.14); v+=[(math.cos(a-.25)*r,math.sin(a-.25)*r,k*1.15),(math.cos(a+.25)*r,math.sin(a+.25)*r,k*1.15)]
            mesh('st',v,[(j*2,j*2+1,j*2+3,j*2+2) for j in range(6)],mat(WD(c),.7,0,3),.012)
        cyl((0,0,1.1),.4,.04,shade(c,.8),noise=3); [tor((0,0,z0),r,.03,'#4a5068',w=.012,rough=.4) for z0,r in((.14,.455),(.42,.51),(.75,.51),(1.02,.455))]
    grp(f,(x,y,z),R(0,3),s)
def crate(x,y,z=0,s=1,c='#b87a44',rz=0):
    def f():
        for i in range(4):
            for d in(-1,1): B((d*.5,0,.13+i*.25),(.05,1,.235),WD(c),noise=3,w=.01); B((0,d*.5,.13+i*.25),(1,.05,.235),WD(c),noise=3,w=.01)
        for a in(-1,1):
            for b in(-1,1): B((a*.48,b*.48,.5),(.14,.14,1.06),shade(c,.75),noise=3)
        for i in range(4): B((-.375+i*.25,0,1.0),(.235,1.04,.05),WD(c),noise=3,w=.01)
        rod((-.45,-.54,.12),(.45,-.54,.9),.05,shade(c,.7))
    grp(f,(x,y,z),rz,s)
def coil(x,y,z=0,s=1): [tor((x,y,z+.06+i*.09),(.42-.03*i)*s,.055*s,'#d8c08a',w=.01,noise=4) for i in range(4)]
def lantern(x,y,z,s=1,e=14):
    cyl((x,y,z),.15*s,.05*s,'#3a3048'); setm(cyl((x,y,z+.18*s),.11*s,.3*s,'#ffd080'),glow('#ffc060',3)); [rod((x+.13*s*math.cos(a),y+.13*s*math.sin(a),z),(x+.13*s*math.cos(a),y+.13*s*math.sin(a),z+.36*s),.014*s,'#3a3048',w=.006) for a in(0,1.57,3.14,4.71)]; cyl((x,y,z+.42*s),.17*s,.16*s,'#3a3048',r2=.03*s); tor((x,y,z+.55*s),.05*s,.012*s,'#3a3048',(H,0,0)); lamp((x,y-.25,z+.2*s),e)
def gun(x,y,z=0,s=1,rz=0):
    def f():
        prof=[(-.95,.2),(-.9,.25),(-.3,.23),(-.28,.26),(-.18,.26),(-.16,.21),(.5,.18),(.52,.21),(.6,.21),(.62,.17),(1.05,.15),(1.07,.2),(1.18,.21),(1.2,.17)]; v=[];n=20
        for px,r in prof: v+=[(px,math.cos(i*6.283/n)*r,.62+math.sin(i*6.283/n)*r) for i in range(n)]
        mesh('gb',v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)],mat('#3c4258',.35,.5),.018); ico((-1.05,0,.62),.12,'#3c4258',3,1,.014,0,rough=.35); cyl((1.16,0,.62),.12,.1,'#0c0a14',(0,H,0),w=0)
        for q in(-.24,.24): B((-.15,q,.36),(1.3,.12,.3),'#a03038',noise=3); B((-.55,q,.55),(.5,.12,.2),'#a03038',noise=3)
        for a in(-.6,.35): rod((a,-.42,.16),(a,.42,.16),.05,'#3a3048'); [cyl((a,q,.16),.17,.1,'#7a4a2c',(H,0,0),noise=3) for q in(-.38,.38)]
    grp(f,(x,y,z),rz,s)
def shroud(a,b,top,n=5,rungs=15):
    a,b,top=map(Vector,(a,b,top)); L=[a.lerp(b,i/(n-1)) for i in range(n)]
    for i,p in enumerate(L): rod(p,top+Vector((0,(i-(n-1)/2)*.06,0)),.028,'#3a2c30',w=.008); ico(p+Vector((0,0,.12)),.09,'#6a4028',2,1,.01,0); ico(p+(top-p)*.05+Vector((0,0,.1)),.08,'#6a4028',2,1,.01,0)
    for j in range(2,rungs):
        k=j/(rungs+2); rod(L[0].lerp(top,k),L[-1].lerp(top,k),.018,'#c8b080',w=.007)
def bulw(p,q,h=1.15,c='#1f5f66',cap='#c8863c',inside=1):
    p,q=Vector(p),Vector(q); d=q-p; L=d.length; rz=math.atan2(d.y,d.x)
    def f():
        for i in range(3): B((L/2,0,.2+i*.33),(L,.12,.325),WD(c),noise=2,w=.012)
        n=int(L/1.15)
        for i in range(n+1): B((i*L/n,-.1*inside,h/2),(.16,.16,h),'#8a4c2c',noise=3)
        B((L/2,0,h+.06),(L+.2,.5,.13),cap,noise=2.2,w=.018); B((L/2,-.1*inside,.08),(L,.16,.16),'#6a3a24',noise=3)
        for i in range(int(L/.5)): cyl((.25+i*.5,-.12*inside,h+.15),.028,.24,'#e8d8b0',w=.008)
    grp(f,p,rz)
def deckf(x0,x1,y0,y1,c='#c08848'):
    q=x0
    while q<x1:
        y=y0-R(0,3)
        while y<y1:
            l=R(2.4,4.6); B((q+.15,min(y+l/2,y1),0-.04),(.292,l-.02,.08),WD(c),bev=.008,w=.009,noise=2.4)
            for e in(.1,l-.1):
                if y+e<y1: [cyl((q+.15+t,y+e,.004),.016,.012,'#4a2c1c',w=0,v=8) for t in(-.08,.08)]
            y+=l
        q+=.3
def sail(cx,cy,z0,z1,w,bulgeY=-.9,stripe='#4a3a5c',base='#f0e2c0',rz=0,n=8):
    def f():
        for s in range(n):
            v=[]
            for q in range(13):
                for u_ in(0,.5,1): u=(s+u_)/n*2-1; k=q/12; v.append((u*w/2*(1-.06*math.sin(k*3.14)),bulgeY*math.sin(k*3.14)*(1-.55*u*u),z1-(z1-z0)*k+.12*math.sin(k*9+s)*.1-(.35*(1-u*u) if q==12 else 0)*-1))
            mesh('sl',v,[(q*3+p,q*3+p+1,q*3+p+4,q*3+p+3) for q in range(12) for p in range(2)],mat((stripe if s%2 else base),.9,0,.8),0,None,True); m=S.objects[-1].modifiers.new('s','SOLIDIFY'); m.thickness=.03
        rod((-w/2-.35,.05,z1+.05),(w/2+.35,.05,z1+.05),.1,'#6a4028',noise=3); [tor((-w/2+.3+i*(w-.6)/7,.05,z1+.05),.12,.025,'#e8d8b0',(0,H,0),w=.006) for i in range(8)]
        for u in(-1,1): rod((u*w/2,0,z0+.3),(u*w*.42,1.5,z0-2.4),.022,'#3a2c30',w=.006)
        for k in(.3,.52): rod((-w*.47,bulgeY*.72,z1-(z1-z0)*k),(w*.47,bulgeY*.72,z1-(z1-z0)*k),.016,'#c8b080',w=0)
    grp(f,(cx,cy,0),rz)
def mast(x,y,h=12,r=.3):
    cyl((x,y,h/2),r,h,'#8a5a34',noise=2.2,w=.022,r2=r*.7); [tor((x,y,z),r*1.04,.045,'#3a3048',w=.01) for z in(.5,2.1,3.9,5.6,7.4)]; [tor((x,y,1.25+i*.085),r*1.08,.05,'#e0c890',w=.008,noise=4) for i in range(6)]; cyl((x,y,.12),r*1.7,.24,'#6a3a24',noise=3)
def bigship(loc,rz,s=1,c=('#7a2c30','#8a363a','#6a2428'),band='#e8dcc0',sails=1):
    def f():
        n=26; m_=11
        def P(i,j):
            u=i/n*2-1; k=j/(m_-1); hw=(1-abs(u)**(3.2 if u<0 else 2.1)*(.35 if u<0 else 1))*1.75; sheer=.9*u*u+(.5 if u<-.55 else 0); return (u*6+(.9*k if u>.6 else 0)*(u-.6)*2.5,hw*(.25+.75*k**.45),-.6+k*(3.1+sheer))
        for sd in(-1,1):
            for j in range(m_-1):
                v=[];
                for i in range(n+1): a=P(i,j); b=P(i,j+1); v+=[(a[0],a[1]*sd,a[2]),(b[0],b[1]*sd,b[2]-.02)]
                cc=band if j in(5,6) else ('#d8a03a' if j==9 else c[j%3]); fs=[(i*2,i*2+2,i*2+3,i*2+1) for i in range(n)]
                mesh('hp',v,[q[::-1] if sd>0 else q for q in fs],mat(cc,.65,0,1.6),.02)
            for i in range(6): a=P(5+i*3,6); B((a[0],a[1]*sd,a[2]-.02),(.5,.16,.46),'#2a1a24',w=.025); B((a[0],a[1]*sd+sd*.1,a[2]+.34),(.56,.1,.12),'#a83038',w=.014); cyl((a[0],a[1]*sd+sd*.32,a[2]-.02),.12,.6,'#3c4258',(H,0,0),rough=.35,metal=.4)
        v=[];
        for i in range(n+1): a=P(i,8); v+=[(a[0],a[1]*.98,a[2]),(a[0],-a[1]*.98,a[2])]
        mesh('dk',v,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(n)],mat('#c08848',.8,0,2),0)
        B((-4.7,0,3.6),(2.2,2.5,1.5),'#7a2c30',noise=2,w=.02); B((-4.7,0,4.4),(2.5,2.8,.16),'#d8a03a'); 
        for y in(-.75,0,.75): setm(B((-5.82,y,3.6),(.06,.45,.6),'#ffd080'),glow('#ffc868',2.2))
        for x in(-5.3,-4.5,-3.8): setm(B((x,-1.27,3.6),(.42,.06,.55),'#ffd080'),glow('#ffc868',1.6))
        lantern(-5.9,0,4.8,1.6,30)
        for x in range(-7,12): rod((x*.5,-1.6,2.5+.9*(x/12)**2),(x*.5,-1.6,3.15+.9*(x/12)**2),.04,'#d8a03a',w=.01)
        for q in(-1,1): rod((-3.6,1.62*q,3.2),(5.4,1.0*q,3.75),.06,'#d8a03a',w=.014)
        rod((5.3,0,3.4),(9.2,0,5.2),.16,'#8a5a34',w=.02)
        for x,h,w in((-3.6,9.4,3.4),(.2,12.4,4.8),(3.4,10.6,3.9)):
            cyl((x,0,h/2+1),.17,h,'#8a5a34',r2=.09,noise=2,w=.022)
            if sails:
                for z0,z1,k in((.30,.56,1.),(.60,.79,.78),(.82,.95,.55)): sail(x+.15,0,1.4+h*z0,1.4+h*z1,w*k,-.6,rz=.75,n=6)
            for q in(-1,1):
                for i in range(4): rod((x-.5+i*.33,1.6*q,2.7),(x,0,1.4+h*.6),.022,'#3a2c30',w=.006)
                for j in range(1,8): k=j/9; a=Vector((x-.5,1.6*q,2.7)).lerp(Vector((x,0,1.4+h*.6)),k); b=Vector((x+.5,1.6*q,2.7)).lerp(Vector((x,0,1.4+h*.6)),k); rod(a,b,.014,'#c8b080',w=0)
        for a,b in(((9.2,0,5.2),(3.4,0,10.8)),((3.4,0,11),(.2,0,12.6)),((.2,0,12.4),(-3.6,0,9.6)),((-3.6,0,9.6),(-6,0,4.6)),((7.4,0,4.4),(3.4,0,7.6))): rod(a,b,.025,'#3a2c30',w=.006)
        v=[(.2+q*.24,.18*math.sin(q*1.1),13.4+r_*1.1) for r_ in(0,1) for q in range(8)]; mesh('fl',v,[(q,q+1,q+9,q+8) for q in range(7)],mat('#1c1626',.9),0,None,True); S.objects[-1].modifiers.new('s','SOLIDIFY').thickness=.04
    return grp(f,loc,rz,s,0,.0)
def rocks(L,c=('#4a5070','#5a5a7c','#3f4664')): 
    for x,y,r,h in L:
        for i in range(5): o=ico((x+R(-.6,.6)*r,y+R(-.5,.5)*r,R(-.2,.2)),r*R(.5,1),random.choice(c),3,h*R(.6,1.1),.03,.09,noise=1.2)
def height(x,y,f=1.,o=6,sd=0): return nz.ridged_multi_fractal(Vector((x*f+sd,y*f+sd*.7,sd*1.3)),.9,2.1,o,1.0,2.0)
def snowmat(rock='#5a5f8c',thr=.62,sn='#f2f7ff'):
    m=bpy.data.materials.new('sr'); m.use_nodes=True; n=m.node_tree; L=n.links.new; p=n.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=.85
    g=n.nodes.new('ShaderNodeNewGeometry'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sx.inputs[0]); no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.7; no.inputs['Detail'].default_value=8; L(g.outputs['Position'],no.inputs[0])
    a=n.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; L(no.outputs[0],a.inputs[0]); L(sx.outputs[2],a.inputs[2]); r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=thr/1.6; r.color_ramp.elements[1].position=thr/1.6+.02; d=n.nodes.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=1.6; L(a.outputs[0],d.inputs[0]); L(d.outputs[0],r.inputs[0])
    rk=n.nodes.new('ShaderNodeValToRGB'); rk.color_ramp.elements[0].position=.36; rk.color_ramp.elements[1].position=.62; rk.color_ramp.elements[0].color=lin(shade(rock,.55)); rk.color_ramp.elements[1].color=lin(shade(rock,1.2)); n2=n.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.4; n2.inputs['Detail'].default_value=8; mp=n.nodes.new('ShaderNodeVectorMath'); mp.operation='MULTIPLY'; mp.inputs[1].default_value=(1,1,.35); L(g.outputs['Position'],mp.inputs[0]); L(mp.outputs[0],n2.inputs[0]); L(n2.outputs[0],rk.inputs[0])
    mx=n.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L(r.outputs[0],mx.inputs[0]); L(rk.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin(sn); L(mx.outputs[2],p.inputs['Base Color']); return m
def mount(cx,cy,r,h,sd,rock='#5a5f8c',thr=.62,n=110,pw=1.25,z=-.5,rough=.42,w=.05):
    v=[]
    for j in range(n):
        for i in range(n):
            u=i/(n-1)*2-1; k=j/(n-1)*2-1; d=min(1,math.sqrt(u*u+k*k)); b=(1-d)**pw; q=height(u,k,1.7,7,sd); v.append((cx+u*r,cy+k*r*.8,z+h*(b*(1-rough)+rough*b**.6*(q-.55)*1.15)))
    return mesh('mt',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],snowmat(rock,thr),w)
def sground(f=None,x0=-16,x1=16,y0=-7,y1=26,n=130):
    v=[]
    for j in range(n):
        for i in range(n):
            x=x0+(x1-x0)*i/(n-1); y=y0+(y1-y0)*j/(n-1); z=.28*nz.noise(Vector((x*.28,y*.28,3)))+.09*nz.noise(Vector((x*1.1,y*1.1,9)))+(f(x,y) if f else 0); v.append((x,y,z))
    m=bpy.data.materials.new('sg'); m.use_nodes=True; q=m.node_tree; p=q.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=lin('#eef3ff'); p.inputs['Roughness'].default_value=.8; t=q.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=5; t.inputs['Detail'].default_value=8; tc=q.nodes.new('ShaderNodeNewGeometry'); q.links.new(tc.outputs['Position'],t.inputs[0]); b=q.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.12; q.links.new(t.outputs[0],b.inputs['Height']); q.links.new(b.outputs[0],p.inputs['Normal'])
    return mesh('gd',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],m,0,None,True)
def foot(pts,s=1):
    for i in range(len(pts)-1):
        a,b=Vector(pts[i]),Vector(pts[i+1]); n=max(1,int((b-a).length/.55)); d=(b-a).normalized()
        for j in range(n): p=a.lerp(b,j/n); q=1 if j%2 else -1; o=cyl((p.x-d.y*.15*q,p.y+d.x*.15*q,.07),.11*s,.02,'#8fa4d8',w=0,v=14); o.scale=(.75,1.4,1); o.rotation_euler=(0,0,math.atan2(d.y,d.x)-H)
def pine2(x,y,s=1,sn=1):
    cyl((x,y,.45*s),.13*s,.9*s,'#5a3a2c',noise=4); T_=7; ph=R(0,3)
    for t in range(T_):
        k=t/T_; z=(.55+k*3.0)*s; r=(1.12-.95*k)*s; n=13; h=.75*s*(1-.35*k)
        def star(r,z,h,dr,c,w):
            v=[(x,y,z+h)]
            for i in range(n*2): a=ph+t*.4+i*math.pi/n; q=r*(1 if i%2==0 else .66)*R(.9,1.08); v.append((x+math.cos(a)*q,y+math.sin(a)*q,z-(dr if i%2==0 else 0)))
            v.append((x,y,z+.12*s)); N=n*2; mesh('pn',v,[(0,i+1,(i+1)%N+1) for i in range(N)]+[(N+1,(i+1)%N+1,i+1) for i in range(N)],mat(c,.9,0,3),w)
        star(r,z,h,.16*s,('#1f5a48','#276a52','#2f7a5a')[t%3],.014)
        if sn: star(r*.74,z+.13*s,h*.86,.07*s,'#eaf2ff',.01)
def cabin(loc,rz=0,s=1,c='#9a5c34',door='#a83038',L_=1,smoke=0,wd=4.2,dp=3.2):
    def f():
        hw,hd=wd/2,dp/2; n=8; d=.3
        for i in range(n):
            z=.35+i*d; cc=WD(c); 
            for y in(-hd,hd): rod((-hw-.3,y,z),(hw+.3,y,z),.16,cc,w=.014,noise=2.4); [cyl((q*(hw+.3),y,z),.12,.02,'#e0b078',(0,H,0),w=0) for q in(-1,1)]
            for x in(-hw,hw): rod((x,-hd-.3,z+.1),(x,hd+.3,z+.1),.155,WD(c),w=.014,noise=2.4); [cyl((x,q*(hd+.3),z+.1),.115,.02,'#e0b078',(H,0,0),w=0) for q in(-1,1)]
        zt=.35+n*d
        for x in(-hw,hw):
            for i in range(5): k=i/5; rod((x,-hd*(1-k),zt+.15+i*.3),(x,hd*(1-k),zt+.15+i*.3),.15,WD(c),w=.012,noise=2.4)
        for q in(-1,1):
            a=math.atan2(1.75,hd+.55); L=math.hypot(1.75,hd+.55)
            B((0,q*(hd+.55)/2,zt+.95),(wd+1.3,L+.1,.12),'#5a3a34',rot=(-q*a,0,0),noise=2); v=[];nx,ny=26,9
            for lay in(0,1):
                for j in range(ny):
                    for i in range(nx): u=i/(nx-1)*2-1; k=j/(ny-1); ed=(1-abs(u)**8)*(1-(1-k)**9*.55); t=.36*ed+.07*nz.noise(Vector((u*4,k*3,q+loc[0]))); v.append((u*(hw+.72),q*(hd+.68)*(1-k),zt+.02+1.85*k+(t+.12 if lay else .05)-.09*(j==0)*(1+math.sin(i*2.3))*(1-lay)))
            N=nx*ny; fs=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; fs=[tuple(N+w for w in x) for x in fs]+[(i,i+1,N+i+1,N+i) for i in range(nx-1)]+[(j*nx,N+j*nx,N+(j+1)*nx,(j+1)*nx) for j in range(ny-1)]+[(j*nx+nx-1,(j+1)*nx+nx-1,N+(j+1)*nx+nx-1,N+j*nx+nx-1) for j in range(ny-1)]
            mesh('rs',v,[x[::-1] for x in fs] if q>0 else fs,mat('#f2f7ff',.85),.02,None,True)
        for i in range(22): x=-hw-.5+i*(wd+1)/21; h=R(.12,.42); cyl((x,-hd-.66,zt-.0-h/2),.045,h,'#bfe4ff',(math.pi,0,0),r2=.003,w=.007,v=8,rough=.1)
        B((-.95,-hd-.12,1.15),(.98,.12,1.75),door,noise=2.5); [B((-.95+q*.3,-hd-.19,1.15),(.03,.02,1.6),shade(door,.6),w=0) for q in(-1,0,1)]; B((-.95,-hd-.15,2.1),(1.3,.18,.16),'#e8d8b8'); [B((-.95+q*.57,-hd-.15,1.15),(.14,.18,1.9),'#e8d8b8') for q in(-1,1)]; ico((-.62,-hd-.24,1.12),.055,'#ffc93a',2,1,.01,0)
        for x in(.95,): 
            setm(B((x,-hd-.1,1.45),(1.0,.1,.95),'#ffd080'),glow('#ffc060',2.6)); [B((x+q,-hd-.17,1.45),(.06,.05,.95),'#e8d8b8',w=.006) for q in(-.25,.25)]; B((x,-hd-.17,1.45),(1,.05,.06),'#e8d8b8',w=.006); [B((x+q*.78,-hd-.15,1.45),(.44,.08,1.05),'#2f6a5a',noise=2) for q in(-1,1)]; [B((x+q*.78,-hd-.2,1.1+i*.13),(.36,.03,.05),'#245446',w=0) for q in(-1,1) for i in range(6)]
            B((x,-hd-.2,.92),(1.3,.3,.1),'#e8d8b8'); B((x,-hd-.28,1.02),(1.2,.26,.14),'#f4f8ff',bev=.06); lamp((x,-hd-1.1,1.3),40,(1,.7,.35),.4)
        B((-.95,-hd-.7,.12),(1.7,1.1,.24),'#8a5a3a',noise=3); B((-.95,-hd-1.35,.05),(1.4,.4,.14),'#8a5a3a',noise=3)
        lantern(-1.75,-hd-.32,1.75,1.1,16)
        for i in range(5):
            for j in range(4-(i>2)): cyl((hw-.75+j*.24+(i%2)*.1,-hd-.42,.2+i*.2),.115,.5,WD('#a87850'),(H,0,0),noise=5,w=.01); cyl((hw-.75+j*.24+(i%2)*.1,-hd-.68,.2+i*.2),.085,.012,'#ecc890',(H,0,0),w=0)
        for i in range(9):
            for q in(-1,1): B((1.2+q*.2+R(-.02,.02),.5,zt+1.0+i*.2),(.4,.72,.19),random.choice(('#8a7a86','#9a8a92','#7a6a7a')),bev=.05,noise=3)
        B((1.2,.5,zt+2.86),(1.0,.92,.14),'#6a5a6a'); B((1.2,.5,zt+3.0),(.96,.9,.2),'#f4f8ff',bev=.09)
        if smoke: [setm(ico((1.2+.35*i,.5+.1*i,zt+3.5+i*.62),.3+.13*i,'#d8dcf0',3,.85,0,.08),glow('#b8bce0',.22)) for i in range(5)]
    grp(f,loc,rz,s)
def fence(pts,c='#a87850'):
    for a,b in zip(pts,pts[1:]):
        a,b=Vector(a),Vector(b); n=max(1,round((b-a).length/1.25))
        for j in range(n+1):
            p=a.lerp(b,j/n); B((p.x,p.y,.5),(.17,.17,1.3),WD(c),noise=4,rot=(R(-.05,.05),R(-.06,.06),0)); ico((p.x,p.y,1.18),.16,'#f4f8ff',3,.55,.012,.03)
        for z in(.42,.86):
            rod((a.x,a.y,z),(b.x,b.y,z+R(-.03,.03)),.065,WD(c),noise=4,w=.012); 
            for j in range(int((b-a).length/.3)): p=a.lerp(b,(j+.5)/int((b-a).length/.3)); ico((p.x,p.y,z+.075),.12,'#f4f8ff',2,.35,0,.05) if random.random()<.8 else 0
def dawn(): sky('#1c3a8c','#4a78c8','#ffc9a0','#ffe2d0',.42,1.0,.16,2.6); sun(5.0,(66,0,-58),(1,.78,.5))
def lamppost(x,y,s=1):
    cyl((x,y,1.5*s),.07*s,3*s,'#33304a',w=.014); cyl((x,y,.15*s),.16*s,.3*s,'#33304a'); lantern(x,y,3.0*s,1.9*s,45); ico((x,y,3.95*s),.24*s,'#f4f8ff',3,.4,.01,.03)
def drift(x,y,r,q=.4): return mound(x,y,-.05,r,q,'#f2f7ff')

if W in('plankx','plankb'): # along the ship's side: hull runs away on the left, plank side is open to the sea
    storm(56); ocean((0,38,-.2),rep=(4,4),scale=1.0,sd=4); rocks([(13,64,6,1.7),(19,70,8,2.2),(8,78,3.6,1.5)]); 
    X=-2.4
    for i in range(11):
        z=-.6+i*.42; cc='#e8dcc0' if i in(6,7) else ('#c8863c' if i==9 else ('#7a2c30','#8a363a','#6a2428')[i%3])
        for k in range(9): B((X-.05*i*.5,-6+k*4.2,z),(.3,4.17,.405),shade(cc,random.choice((.86,.94,1,1.07))),bev=.025,w=.02,noise=1.5)
    for k in range(7):
        y=-.4+k*4.3; B((X+.02,y,2.15),(.4,1.0,.86),'#e8a83a',w=.022); B((X+.12,y,2.15),(.3,.78,.66),'#1a1020',w=.012); B((X+.4,y,2.78),(.9,.95,.1),'#a83038',rot=(0,-.35,0),noise=2); gun(X+.15,y,1.5,.95,0)
    B((X-.25,12,4.15),(.75,40,.18),'#c8863c',noise=2,w=.024); 
    for k in range(34): rod((X-.25,-6+k*1.0,4.2),(X-.25,-6+k*1.0,5.0),.055,'#e8b04a',w=.014); 
    B((X-.25,12,5.06),(.42,40,.15),'#7a4a2c',noise=2,w=.02)
    for y in(5.6,14,23): B((X+.05,y,4.0),(.75,2.7,.14),'#6a3a24',noise=2); shroud((X+.35,y-1.15,4.1),(X+.35,y+1.15,4.1),(X-2.6,y,14)); mast(X-3,y,17,.34); sail(X-3,y-.3,7.2,12.2,7.6,-1.5,rz=.25); sail(X-3,y-.3,12.9,16.4,5.6,-1.1,rz=.25)
    for y in(2.2,9.8): lantern(X+.0,y,5.2,1.7,60)
    tor((X+.3,3.3,3.4),.42,.11,'#fff0dc',(0,H,0),w=.018); coil(X-.2,1.2,5.12,.6)
    for y in(4.2,): rod((X+.25,y,3.9),(X+.35,y,1.2),.05,'#3c4258'); 
    if W=='plankx': look((.9,-7.4,3.6),(.35,3.2,3.75),25)
    else: look((1.6,-6.0,2.3),(-.3,4.5,5.2),24)
    shoot(W)
if W in('deck','deckb','deckc'):
    storm(); ocean((0,30,-4.2),rep=(5,4),scale=1.0,sd=5); rocks([(-22,66,7,1.8),(18,72,8,2.1)])
    deckf(-4.4,4.4,-6,15.4); bulw((-4.4,-6,0),(-4.4,15,0),inside=1); bulw((4.4,15,0),(4.4,-6,0),inside=1)
    mast(-1.75,4.6,15,.34); sail(-1.75,4.2,6.6,11.8,7.4,-1.3); shroud((-4.5,3.2,1.2),(-4.5,6.2,1.2),(-2.0,4.7,12)); shroud((4.5,3.2,1.2),(4.5,6.2,1.2),(-1.5,4.7,12)); shroud((4.5,10.4,1.2),(4.5,13,1.2),(.8,12,12))
    # stern cabin
    for i in range(7): B((0,13.2,.2+i*.36),(8.8,.3,.35),WD('#7a2c30'),noise=2,w=.016)
    for x in(-4.2,-2.5,2.5,4.2,-1.05,1.05): B((x,13.0,1.35),(.24,.24,2.7),'#c8863c',noise=2)
    B((0,12.95,2.72),(9,.6,.2),'#e0a040',noise=2,w=.02); B((-.48,13.0,1.12),(.9,.12,2.2),'#4a2c24',noise=2.5); B((.48,13.0,1.12),(.9,.12,2.2),'#4a2c24',noise=2.5); [ico((q*.12,12.9,1.1),.06,'#ffc93a',2,1,.01,0) for q in(-1,1)]
    for x in(-1.78,1.78,-3.35,3.35): B((x,13.02,1.5),(1.05,.1,1.3),'#e0a040',w=.016); setm(B((x,12.98,1.5),(.88,.1,1.12),'#ffd080'),glow('#ffbc58',2.4)); [B((x+q,12.9,1.5),(.04,.04,1.12),'#5a3428',w=0) for q in(-.22,0,.22)]; [B((x,12.9,1.5+q),(.88,.04,.04),'#5a3428',w=0) for q in(-.28,.0,.28)]
    [lamp((x,11.9,1.6),50,(1,.68,.32),.5) for x in(-2.6,2.6)]
    B((0,15.6,2.86),(8.8,5.2,.12),'#c08848',noise=2)
    for i in range(23): cyl((-4.3+i*.39,12.95,3.2),.05,.66,'#e8d8b0',w=.012)
    B((0,12.95,3.58),(9,.26,.14),'#7a4a2c',noise=2); [lantern(x,12.95,3.68,1.8,55) for x in(-4.2,4.2)]
    tor((.2,14.4,4.1),.72,.07,'#7a4a2c',(H,0,0),w=.016); [rod((.2-.95*math.cos(a),14.4,4.1-.95*math.sin(a)),(.2+.95*math.cos(a),14.4,4.1+.95*math.sin(a)),.04,'#a86a3c',w=.01) for a in(0,.785,1.57,2.356)]
    mast(1.4,17,15,.3); sail(1.4,16.6,8,12.5,6.4,-1.1)
    # hatch, guns and clutter
    B((1.5,6.9,.14),(2.5,2.3,.28),'#6a3a24',noise=3); [B((.45+i*.3,6.9,.3),(.1,2.1,.08),'#a87040',noise=3,w=.008) for i in range(8)]; [B((1.5,5.95+i*.32,.3),(2.3,.1,.09),'#a87040',noise=3,w=.008) for i in range(7)]
    for y in(2.6,8.4): gun(3.35,y,0,1.05,.0)
    gun(-3.35,8.6,0,1.05,3.14); barrel_(-3.7,1.7); barrel_(-3.75,2.9,0,.95); barrel_(-2.95,2.35,0,.85); crate(3.5,10.6,0,1.0,rz=.2); crate(3.55,10.6,1.0,.7,rz=.6); crate(-3.4,11.2,0,1.05,rz=-.15); coil(-.6,2.7); coil(2.5,4.6,0,.9); 
    B((-3.2,6.4,.12),(1.1,.7,.2),'#6a3a24'); [ico((-3.55+(i%4)*.24+(i//4)*.05,6.2+(i//4)*.22,.32+(i//8)*.18),.13,'#33364a',2,1,.012,0,rough=.35) for i in range(11)]
    cyl((2.2,3.0,.22),.24,.42,'#a87850',r2=.28,noise=3); tor((2.2,3.0,.42),.27,.02,'#4a5068'); rod((.9,11.9,0),(1.7,12.7,2.6),.035,'#c8a070')
    if W=='deck': look((1.7,-5.6,2.95),(-.35,4.5,2.35),25)
    elif W=='deckb': look((-2.6,-4.6,2.7),(2.6,5.4,1.9),25)
    else: look((3.1,-4.4,2.5),(-2.6,5.0,2.6),25)
    shoot(W)
if W in('surf','surfb'):
    storm(); ocean((0,30,-.55),rep=(5,4),res=15,scale=1.25,sd=6)
    if W=='surf': bigship((4.3,14.5,.1),2.55,1.0); rocks([(-16,60,7,1.9),(-24,66,9,2.4)]); look((0,-6.6,2.5),(.3,6,3.5),28)
    else: bigship((-4.6,17,.1),.5,1.0); rocks([(9,34,4.6,2.0),(15,40,6,2.6),(5.4,40,2.4,1.4)]); look((0,-6.6,2.5),(-.2,6,3.4),28)
    shoot(W)
if W=='seafg': # front water with a real wave edge, cut out
    storm(); ocean((0,-4,-.2),rep=(2,1),res=18,scale=.62,chop=1.2,sd=8,spatial=22); bpy.ops.object.select_all(action='DESELECT')
    look((0,-11.5,2.4),(0,3.2,1.2),30); shoot(W,True)
if W=='railfg': # outside of the ship, rail on top, cut out
    storm()
    for i in range(12):
        z=-i*.42; cc='#e8dcc0' if i in(3,4) else ('#7a2c30','#8a363a','#6a2428')[i%3]
        for k in range(4): B((-7.5+k*5+R(-.4,.4)*0,0,z-.5),(4.97,.3,.405),shade(cc,random.choice((.86,.94,1,1.07))),bev=.025,w=.02,noise=1.5)
    B((0,-.1,-.06),(20,.75,.2),'#c8863c',noise=2,w=.026); B((0,-.2,-.24),(20,.4,.14),'#6a3a24',noise=2)
    for x in(-2.7,2.7): B((x,-.12,-1.95),(1.15,.3,.98),'#e8a83a',w=.024); B((x,-.2,-1.95),(.92,.3,.76),'#1a1020'); gun(x,-.35,-2.6,1.0,-H)
    [cyl((-7+i*.7,-.34,-.24),.05,.03,'#e8b04a',(H,0,0),w=.008) for i in range(21)]
    look((.6,-9,1.0),(0,0,-.55),30); shoot(W,True)
if W=='down':
    world('#bfe0ff','#bfe0ff',.8); sun(4.6,(48,0,-42),(1,.9,.74)); ocean((0,2,-.3),rep=(2,2),res=16,scale=.8,chop=1.3,sd=9,spatial=20); look((.8,-4.2,11.5),(0,0,0),30); shoot(W)
if W=='uw':
    world('#3fb4dc','#072a5c',.9); sun(4.6,(22,0,-24),(.75,.95,1)); v=[];n=120
    for j in range(n):
        for i in range(n): x=-14+28*i/(n-1); y=-7+40*j/(n-1); v.append((x,y,.35*nz.noise(Vector((x*.3,y*.3,1)))+.05*math.sin(y*5+2.2*nz.noise(Vector((x*.5,y*.4,4))))))
    mesh('sd',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],mat('#a8906e',.95,0,1.2),0,None,True)
    rocks([(-5.6,7,1.5,.9),(6.2,8,1.8,1.0),(-8,14,3,1.3),(9,15,3.4,1.3),(3.4,17,1.6,.8)],('#3a4a78','#465688','#33406a'))
    def wreck():
        for i in range(9):
            for q in(-1,1):
                pts=[Vector((i*1.15,q*(.2+2.1*math.sin(a)),2.2-2.2*math.cos(a)+(.0))) for a in[k*.3 for k in range(6 if i%3 else 5)]]
                for a,b in zip(pts,pts[1:]): rod(a,b,.16,WD('#5a4a4a'),noise=2,w=.022)
        for j in(1,2,3): [rod((k*1.15,-2.1*math.sin(j*.38)-.2,2.2-2.2*math.cos(j*.38)),((k+3)*1.15,-2.1*math.sin(j*.38)-.2,2.2-2.2*math.cos(j*.38)),.1,WD('#6a5650'),w=.016,noise=2) for k in(0,3)]
        rod((-.6,0,0),(10,0,.1),.24,'#4a3c40',w=.02); cyl((4,0,3),.22,6.2,'#5a4a4a',(.35,.3,0),noise=2,w=.02)
    grp(wreck,(-5.2,15.5,.2),.22,1.75,.2)
    for i in range(54):
        q=random.choice((-1,1)); x,y=q*R(2.8,8),R(2.5,16); h=R(2.2,5.6); c=random.choice(('#2f8a5a','#3a9a68','#247048')); p=Vector((x,y,-.1)); a=R(0,6)
        for k in range(7): b=p+Vector((.16*math.sin(a+k*.9),.08*math.cos(a+k),h/7)); rod(p,b,.05*(1-k*.1),c,w=.01); B((b.x+.14*(1 if k%2 else -1),b.y,b.z),(.3,.03,.12),c,rot=(0,.5*(1 if k%2 else -1),0),w=.008); p=b
    for i in range(26):
        q=random.choice((-1,1)); x,y=q*R(2.4,7),R(2.2,12); c=random.choice(('#d85a68','#e88a4a','#a85ac8','#d8a84a'))
        for k in range(7): a=k*.9; m_=Vector((x+.22*math.cos(a),y+.2*math.sin(a),R(.35,.7))); rod((x,y,-.05),m_,.07,c,w=.012); rod(m_,m_+Vector((.16*math.cos(a+.6),.1,.32)),.05,c,w=.01); rod(m_,m_+Vector((.1*math.cos(a-.9),.0,.3)),.045,c,w=.01)
    crate(-3.0,5.6,-.25,.8,'#6a5444',.4); barrel_(3.2,6.4,-.2,.8,'#6a5444')
    look((0,-5.6,2.1),(0,4,3.0),28); shoot(W)
if W=='lab':
    sky('#1a4aa8','#5a94dc','#dceaf8','#ffffff',.7,1.0,.2); sun(4.6,(50,0,-46),(1,.92,.76)); ocean((0,38,-.4),rep=(4,4),scale=.8,sd=11); rocks([(17,70,7,1.6),(24,76,8,2)],('#4f7a78','#5a8a80','#45706e'))
    for i in range(4): B((0,3.6,.1+i*.45),(18,.4,.44),('#e8ecf6','#dfe4f0')[i%2],noise=1.2,w=.02)
    B((0,3.35,1.62),(18,.12,.22),'#d8404a',w=.016); B((0,3.6,1.98),(18.2,.95,.16),'#5a6484',noise=2,w=.02); [tor((x,3.32,.75),.44,.15,'#2c2c3c',w=.018) for x in(-4.6,-1.5,1.6,4.7)]; [rod((x,3.3,1.2),(x,3.4,2.0),.03,'#e8d8b0') for x in(-4.6,-1.5,1.6,4.7)]
    B((0,8,1.9),(18,9,.12),'#7a86a4',noise=2)
    for i in range(10): rod((-6.8+i*1.5,3.6,2.0),(-6.8+i*1.5,3.6,3.05),.045,'#f0f2fa',w=.014)
    for z in(2.52,3.05): rod((-8,3.6,z),(8,3.6,z),.045,'#f0f2fa',w=.014)
    def cab():
        B((0,0,1.4),(4.2,3.6,2.8),'#eef0f8',noise=1,w=.024); B((0,0,2.9),(4.7,4.1,.2),'#d8404a',w=.02); B((.2,.2,3.8),(3.2,2.6,1.6),'#eef0f8',noise=1,w=.02); B((.2,.2,4.7),(3.6,3,.18),'#d8404a')
        for x in(-1.2,0,1.2): setm(B((x+.2,-1.13,3.95),(1.0,.08,.8),'#3a5a8a'),mat('#3a5a8a',.1,.2)); B((x+.2,-1.1,3.95),(1.12,.05,.92),'#5a6484')
        B((-1.1,-1.84,1.2),(1.0,.1,2.1),'#5a6484'); cyl((-1.1,-1.9,1.6),.24,.06,'#9ac4e8',(H,0,0)); [cyl((x,-1.84,1.7),.32,.1,'#5a6484',(H,0,0)) for x in(.4,1.4)]; [cyl((x,-1.9,1.7),.24,.08,'#9ac4e8',(H,0,0)) for x in(.4,1.4)]; tor((.9,-1.9,.7),.36,.11,'#f07a3a',(H,0,0)); rod((.8,.4,4.8),(.8,.4,7.6),.06,'#c8ccdc'); B((.8,.4,6.4),(1.7,.2,.24),'#f0f2fa'); [rod((1.6,.6,4.8),(1.7,.6,6.6+k*.3),.02,'#33304a') for k in(0,1)]; ico((-.8,.6,5.1),.42,'#f0f2fa',3,1,.02,0)
    grp(cab,(3.9,9.4,1.95),-.22)
    for q in(-1,1): rod((-4.9+q*1.5,5.4,1.95),(-4.9+q*1.2,4.2,6.6),.14,'#e8b03a',w=.022)
    rod((-6.3,4.2,6.6),(-3.5,4.2,6.6),.16,'#e8b03a',w=.022); rod((-4.9,4.2,6.6),(-4.9,4.2,4.6),.025,'#33304a'); tor((-4.9,4.2,4.45),.13,.04,'#5a6484',(H,0,0)); crate(-2.2,6.6,1.95,.9,'#d8a03a',.3); barrel_(-.9,7.2,1.95,1,'#3a7ab8'); coil(.6,5.2,1.98); ico((-6.6,6.4,2.7),.7,'#f07a3a',3,1,.022,0)
    look((0,-5.8,3.5),(0,4,2.9),28); shoot(W)
if W=='wall': # captain's cabin wall with a trophy board
    world('#2a1c30','#4a3040',.5); sun(1.2,(60,0,-40),(1,.7,.45)); lamp((-3,-1.4,4.4),420,(1,.66,.32),.5); lamp((2.6,-2,1),60,(.5,.6,1),1)
    for i in range(20): B((-5+i*.52,.1,4),(.505,.12,14),WD('#7a4a30'),noise=2,w=.014)
    B((0,-.02,1.0),(11,.2,.16),'#5a3424',noise=2); [B((-4.6+i*1.84,-.02,-.6),(1.55,.12,2.6),WD('#6a3e28'),noise=2,w=.016) for i in range(6)]; B((0,-.05,6.0),(11,.4,.34),'#5a3424',noise=2)
    B((0,-.05,4.5),(3.7,.12,1.7),'#4a2a1e',bev=.12,noise=2,w=.024); B((0,-.1,4.5),(3.4,.12,1.4),'#8a5634',bev=.1,noise=2,w=.012); lantern(-2.45,-.4,3.2,1.6,60); B((2.6,-.05,2.3),(1.2,.1,1.5),'#c8863c'); B((2.6,-.09,2.3),(1.0,.1,1.3),'#e8d8a8',noise=2); rod((2.25,-.16,2.0),(2.95,-.16,2.7),.02,'#a83038',w=0)
    look((.4,-7,3.0),(0,0,3.0),30); shoot(W)

if W in('yard','yardb','after'):
    dawn(); A_=W=='after'
    sground(lambda x,y:.5*max(0,abs(x-.5)-5)*.35+(.0 if y<10 else (y-10)*.03))
    mount(1.2,46,32,50,3.3,'#5a5f94',.95 if A_ else .60,n=210,w=.07); [pine2(x,y,s) for x,y,s in((-6.4,.6,2.0),(-7.4,-2.4,2.2),(-6.2,3.6,1.7))]; mount(-24,58,24,24,7.1,'#6468a0',.6,n=90,w=.08); mount(*((23,50,21,40,9.4,'#6468a0',.42) if A_ else (28,62,24,26,9.4,'#6468a0',.6)),n=130,w=.08)
    cabin((3.0,11.4,0),-.38,1.12,smoke=1); cabin((-7.8,18.5,.4),.5,1.0,'#7a5a4a','#2f6a8a'); cabin((10.5,22,.7),-.6,1.0,'#8a6a4a','#c8863c')
    for x,y,s in((-4.7,10.4,1.25),(-6.4,8.2,1.5),(8.2,10.8,1.5),(-3.4,17,1.4),(-10.5,13,1.8),(7.2,18.5,1.5),(11.5,14.5,1.8),(-1.6,22,1.5),(1.6,24,1.4),(-12,22,1.8),(14,19,1.9),(5,25,1.4)): pine2(x,y,s)
    if not A_:
        fence([(-7.5,6.6,0),(-3.4,5.4,0)]); fence([(-1.9,5.0,0),(6.8,2.6,0)]) if 0 else fence([(-1.7,5.9,0),(5.2,4.7,0),(9.5,7.0,0)])
        cyl((-2.75,4.7,.6),.075,1.3,'#7a4a2c',noise=4); B((-2.75,4.6,1.4),(.52,.85,.42),'#d8404a',bev=.14,w=.018); B((-2.46,4.5,1.62),(.04,.08,.36),'#ffd23a'); ico((-2.75,4.6,1.62),.36,'#f4f8ff',3,.42,.012,.03)
        foot([(1.2,9.0,0),(-.6,6.2,0),(-2.0,2.4,0),(-1.2,-1,0)]); foot([(2.6,1.2,0),(1.2,-1.5,0)])
        for x,y,r in((-5.4,4.6,.7),(4.8,3.6,.6),(6.4,4.2,.9),(-4.2,6.3,.6),(.2,6.4,.45),(3.0,6.0,.5)): drift(x,y,r)
        def sled(): [rod((-.7,q,.1),(.7,q,.1),.04,'#a83038') or rod((.7,q,.1),(.95,q,.42),.04,'#a83038') for q in(-.22,.22)]; [B((-.55+i*.27,0,.3),(.22,.6,.05),WD('#c08848'),noise=3) for i in range(5)]
        grp(sled,(-3.6,2.4,.1),.7,1.1)
    else:
        for i in range(150): x=R(-9,9); y=R(3.2,10); k=(y-2.6)/7; mound(x,y,R(-.2,.55)*k,R(.3,1.15),R(.5,.85),'#f2f7ff') if i%3 else ico((x,y,k*.9+.1),R(.15,.55),'#e6eeff',2,.9,.016,.16)
        for i in range(60): ico((R(-7,7),R(1.6,3.4),.1),R(.05,.2),'#f2f7ff',2,.85,.01,.14)
        for x,y,r in((-3.4,4.2,.6),(3.8,4.8,-.7),(-5.2,6,-.3),(1.6,5.2,1.1)): B((x,y,.95),(.17,.17,1.5),'#a87850',rot=(.3,r,0),noise=4); rod((x-.7,y,.8),(x+.8,y-.2,1.4),.06,'#a87850',noise=4)
        rod((-1.8,5,.5),(-2.5,4.6,1.8),.08,'#7a4a2c'); 
        pine2(-6.9,6.5,1.1); 
    if W=='yardb': look((-2.8,-1.6,2.1),(3.0,9.6,2.2),27)
    else: look((-1.2,-6.0,2.3),(.9,5.6,3.3),26)
    shoot(W)
if W in('town','townb'):
    dawn(); sground(lambda x,y:(.12*max(0,abs(x)-2.2)),-22,22,-7,44)
    mount(4,86,40,40,3.3,'#5a5f94',.60,n=150,w=.1); mount(-34,96,36,32,7.1,'#6468a0',.6,n=80,w=.1)
    C_=(('#9a5c34','#a83038'),('#7a6a8a','#c8863c'),('#a87850','#2f6a8a'),('#8a4a3a','#2f7a5a'),('#6a7a8a','#a83038'),('#b8884a','#5a4a8a'),('#8a5a4a','#c8863c'),('#7a5a3a','#2f6a8a'))
    for i in range(4): cabin((-5.6-.1*i,6+i*7.0,.25),1.05,1.12,*C_[i*2],smoke=i%2); cabin((6.0+.1*i,8.4+i*7.0,.25),-1.05,1.12,*C_[i*2+1],smoke=(i+1)%2)
    for i in range(4): lamppost(-2.7,3.2+i*6.6); lamppost(3.1,5.6+i*6.6)
    for i in range(3):
        a,b=Vector((-2.7,3.2+i*6.6,3.6)),Vector((3.1,5.6+i*6.6,3.6)); q=[a.lerp(b,k/14)-Vector((0,0,.75*math.sin(k/14*3.14))) for k in range(15)]
        for k in range(14): rod(q[k],q[k+1],.014,'#33304a',w=0); setm(ico(q[k]-Vector((0,0,.09)),.085,'#ffd080',2,1.2,.008,0),glow(('#ffd070','#ff8a6a','#8ad8ff','#a8f0a0')[k%4],3))
    B((1.0,38,3.2),(3.2,3.2,6.4),'#b8a8a8',noise=1.2,w=.03); cyl((1,38,8.4),2.5,4.2,'#3f4a78',r2=.05,v=4,rot=(0,0,math.pi/4),w=.03); setm(cyl((1,36.35,4.6),.75,.1,'#ffe0a0',(H,0,0)),glow('#ffd890',1.6)); rod((1,36.2,4.6),(1,36.2,5.1),.05,'#33304a',w=0); rod((1,36.2,4.6),(1.35,36.2,4.5),.05,'#33304a',w=0)
    for x,y,s in((-9.5,3,1.7),(-3.6,10.6,1.0),(10.5,4.5,1.8),(4.4,14.0,1.0),(-4,24,1.2),(4.6,28,1.2)): pine2(x,y,s)
    for q in(-.75,.75):
        for k in range(60): B((.2+q+.12*math.sin(k*.3),-4+k*.6,.13),(.22,.42,.02),'#a8b8e4',w=0,bev=0)
    for x,y,r in((-2.4,1.2,.6),(2.9,2.4,.7),(-3.0,6.2,.8),(3.5,9,.7),(-2.9,14,.8)): drift(x,y,r,.55)
    barrel_(-3.5,3.9,.2,.85); crate(-3.3,5.2,.2,.8,rz=.3); crate(3.9,6.6,.2,.9,rz=-.2); 
    if W=='town': look((.9,-6.0,2.7),(-.2,8,2.9),26)
    else: look((-1.5,-4.2,2.2),(3.4,8,3.0),26)
    shoot(W)
if W=='top': # on the loaded slope, town far below
    dawn(); v=[];n=150
    for j in range(n):
        for i in range(n): x=-12+24*i/(n-1); y=-6+17*j/(n-1); v.append((x,y,.9+.35*nz.noise(Vector((x*.22,y*.22,2)))+.06*nz.noise(Vector((x*1.6,y*1.6,2)))-(max(0,y-4.6)**2)*.30+.02*abs(x)**1.5+.05*math.sin(y*3.1+1.6*nz.noise(Vector((x*.5,y*.5,5))))))
    mesh('sl',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],sground(x0=-1,x1=1,y0=-60,y1=-58,n=4).data.materials[0],0,None,True)
    for x,y,r,h in((-4.4,4.4,1.1,1.2),(4.6,4.9,1.2,1.4),(-8.2,3,1.6,1.3),(8.4,3.2,1.5,1.4)):
        for i in range(6): ico((x+R(-.8,.8),y+R(-.7,.7),.9+R(-.2,.5)),r*R(.5,.95),random.choice(('#5a5f94','#4a4f80','#6a6fa4')),3,h*R(.7,1),.026,.1,noise=1.2)
        for i in range(4): mound(x+R(-.8,.8),y+R(-.6,.4),1.7+R(0,.8),R(.5,.9),.4,'#f2f7ff')
    mount(-26,74,30,30,3.3,'#5a5f94',.6,n=100,z=-20,w=.08); mount(26,84,34,34,7.1,'#5a5f94',.6,n=100,z=-22,w=.08); mount(2,120,46,34,9.1,'#7a80b8',.6,n=80,z=-22,w=.1)
    B((0,50,-19),(200,90,.2),'#dfe8ff',bev=0,w=0,noise=.2)
    for i in range(34): x,y=R(-9,9),R(30,50); B((x,y,-18.2),(1.2,1.0,1.2),random.choice(('#9a5c34','#8a4a3a','#7a6a8a')),w=.03); cyl((x,y,-17.2),1.1,.9,'#f4f8ff',r2=.1,v=4,rot=(0,0,.785),w=.03); setm(B((x,y-.52,-18.2),(.4,.05,.4),'#ffd080',w=0),glow('#ffc060',4))
    for i in range(90): x,y=R(-22,22),R(26,58); cyl((x,y,-17.6),.7,2.6,'#2a5a50',r2=.03,v=8,w=.03)
    pine2(-3.1,4.6,.62); pine2(3.7,3.4,.7); look((0,-5.6,5.0),(0,9,-1.6),25); shoot(W)
if W=='utah':
    sky('#184aa8','#4a8ad8','#dcecfc','#ffffff',.6,1.0,.2); sun(5.0,(52,0,-50),(1,.88,.68)); sground(lambda x,y:max(0,abs(x-.0)-3)*.22,-24,24,-7,50)
    mount(-24,52,28,34,4.4,'#9a6a60',.62,n=130,w=.08); mount(25,56,30,38,8.2,'#a87066',.62,n=130,w=.08); mount(1,92,34,36,2.2,'#8a6a78',.6,n=90,w=.1)
    v=[(q*1.9+1.6*math.sin((y+2)*.07)**2*2.4,y,.24) for y in range(-7,46) for q in(-1,1)]; mesh('rd',v,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(52)],mat('#4a4e68',.9,0,1.4),0)
    for i in range(20): y=-5+i*2.2; B((1.6*math.sin((y+2)*.07)**2*2.4,y,.27),(.13,1.1,.02),'#ffc93a',w=0,bev=0)
    for i in range(34): y=-6+i*1.4; x=1.6*math.sin((y+2)*.07)**2*2.4; [mound(x+q*2.3,y,.2,R(.45,.75),.6,'#eef3ff') for q in(-1,1)]
    for i in range(38): q=random.choice((-1,1)); y=R(5,36); pine2(q*R(4.2,13),y,R(1.1,2.0)*1.0)
    def lift(): B((0,0,3.4),(.4,.4,6.8),'#5a6484',w=.02); B((0,0,6.8),(3.4,.3,.3),'#5a6484',w=.02); [cyl((q*1.5,0,6.6),.28,.14,'#33304a',(0,H,0)) for q in(-1,1)]
    for y in(9,20,32): grp(lift,(-6.6+y*.03,y,.8),.12,1.1)
    for q in(-1.6,1.6): rod((-6.6+q,2,8.2),(-5.4+q,34,8.6),.03,'#33304a',w=0)
    for i in range(6): y=8+i*4.4; x=-6.5+(1.6 if i%2 else -1.6)+y*.035; rod((x,y,8.2),(x,y,6.4),.03,'#33304a',w=0); B((x,y,6.2),(.95,.3,.1),'#d8404a'); B((x,y+.15,6.5),(.95,.08,.6),'#d8404a')
    def plow(): B((0,0,1.0),(1.9,3.8,1.1),'#e8903a',w=.02,noise=1); B((0,-1.0,2.0),(1.8,1.5,1.2),'#e8903a',w=.02); setm(B((0,-1.78,2.1),(1.5,.06,.75),'#3a5a8a'),mat('#3a5a8a',.1,.2)); B((0,-2.5,.75),(2.7,.25,1.1),'#d8b03a',rot=(-.25,0,.12),w=.022); [cyl((q*1.0,y,.5),.48,.34,'#22202c',(0,H,0)) for q in(-1,1) for y in(-1.2,1.2)]; setm(ico((0,-1,2.75),.16,'#ffb03a',2,1),glow('#ff9a2a',5))
    grp(plow,(2.2,13.5,.25),.15,1.0); B((3.5,5.2,1.4),(.1,.1,2.6),'#8a90a8'); B((3.5,5.1,2.5),(1.3,.07,.95),'#ffc93a',rot=(0,0,-.2),w=.018); text('AVALANCHE',(3.5,5.03,2.66),.2,'#22202c',(H,0,-.2)); text('AREA',(3.5,5.03,2.35),.24,'#22202c',(H,0,-.2))
    look((-.6,-6.0,2.8),(.3,7,3.3),26); shoot(W)
if W=='table': # inside his cabin: table, window on the mountain
    sky('#1c3a8c','#4a78c8','#ffc9a0','#ffe2d0',.4,1.,.16); sun(3.6,(60,0,-150),(1,.8,.55)); lamp((-.4,-.3,5.2),260,(1,.68,.36),.4); lamp((3.4,1.6,2.0),160,(1,.5,.2),.5); lamp((-3.4,-2.6,3),60,(.5,.62,1),1)
    for i in range(34):
        z=-2.2+i*.36
        for a,b in((-6,-1.55),(1.55,6)) if 2.5<z<5.6 else ((-7,7),): rod((a,3.2,z),(b,3.2,z),.19,WD('#8a5636'),noise=2.2,w=.016)
    B((0,3.0,2.5),(3.5,.4,.18),'#c8a070',noise=2); B((0,3.0,5.65),(3.5,.3,.2),'#c8a070',noise=2); [B((q*1.62,3.0,4.1),(.2,.3,3.0),'#c8a070',noise=2) for q in(-1,1)]; [B((q,3.05,4.1),(.08,.08,3.0),'#c8a070') for q in(-.55,.55)]; B((0,3.05,4.1),(3.1,.08,.08),'#c8a070')
    for q in(-1,1):
        v=[(q*(1.3+.09*i+.0),2.75+.09*math.sin(i*1.7),5.7-j*.3+(0)) for j in range(11) for i in range(10)]; mesh('ct',v,[(j*10+i,j*10+i+1,j*10+i+11,j*10+i+10) for j in range(10) for i in range(9)],mat('#a83038',.9,0,1),0,None,True); S.objects[-1].modifiers.new('s','SOLIDIFY').thickness=.03
    rod((-2.6,2.7,5.85),(2.6,2.7,5.85),.05,'#33304a')
    mount(1,40,24,26,3.3,'#5a5f94',.6,n=100,w=.06); mount(-20,50,20,20,7.1,'#6468a0',.6,n=70); B((0,20,-.2),(80,30,.2),'#eef3ff',bev=0,w=0); [pine2(x,14+abs(x),1.6) for x in(-4,3.6)]
    [B((q*3.7,3.0,z),(2.0,.55,.1),'#a87850',noise=2.4) for q in(-1,1) for z in(3.0,4.3)]
    for q in(-1,1):
        for z in(3.05,4.35):
            for i in range(4): x=q*3.7-.7+i*.46; k=(i+int(z)+(q>0))%4; (cyl((x,2.95,z+.24),.15,.42,random.choice(('#c8563a','#3a7a8a','#d8a03a')),r2=.13,rough=.3) if k==0 else [cyl((x,2.95,z+.05+j*.05),.2,.035,'#e8e8f4') for j in range(4)] if k==1 else ico((x,2.95,z+.22),.2,'#5a8a6a',3,1.1,.014,0) if k==2 else [B((x-.1+j*.1,2.95,z+.24),(.08,.3,.44),random.choice(('#a83038','#2f6a8a','#5a4a8a'))) for j in range(3)])
    for x in(-3.6,): rod((x,2.8,2.6),(x,2.8,2.2),.03,'#33304a'); cyl((x,2.75,1.9),.42,.09,'#33364a',(H,0,0)); rod((x+.1,2.7,1.55),(x+.1,2.7,1.0),.04,'#33364a')
    for i in range(8): B((0,-3.3+i*.56,.98),(8.4,.55,.16),WD('#a86c40'),noise=2,w=.012,bev=.02)
    B((0,-3.62,.72),(8.2,.12,.42),'#8a5434',noise=2); rod((-.4,-.3,8),(-.4,-.3,5.9),.03,'#33304a'); cyl((-.4,-.3,5.7),.75,.5,'#2f6a5a',r2=.14,w=.02); setm(ico((-.4,-.3,5.4),.2,'#ffe0a0',3,1),glow('#ffd890',6))
    [B((q*2.6,.2,8.0),(.42,8,.5),'#6a3e28',noise=2) for q in(-1,0,1)]; [rod((q*3.3,-3.1,.8),(q*3.5,-3.2,-2.4),.2,'#8a5434',noise=2,w=.02) for q in(-1,1)]; [B((-7+i*.7,0,-2.35),(.68,9,.1),WD('#7a4a30'),noise=2) for i in range(21)]; B((0,0,10.2),(16,9,.2),'#5a3424',noise=2); look((0,-8.4,3.1),(0,3,2.5),30); shoot(W)
