"""Original blocky character + rainbow obstacle run. usage: scene.py SHOT OUT [scale%] [samples]"""
import bpy,os,sys,math,random,colorsys
from mathutils import Vector as V, Matrix
SHOT,OUT=sys.argv[1:3]; PCT=int(sys.argv[3]) if len(sys.argv)>3 else 100; SAM=int(sys.argv[4]) if len(sys.argv)>4 else 96
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection; random.seed(4)
def mat(n,c,r=.45,e=0,sss=0,metal=0):
    m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal
    if e: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.25,.1,.05); b.inputs['Subsurface Scale'].default_value=.3
    return m
def add(ob,m,par=None,loc=(0,0,0),rot=(0,0,0)):
    C.objects.link(ob)
    if m: ob.data.materials.append(m)
    ob.parent=par; ob.location=loc; ob.rotation_euler=rot; return ob
def mesh(vs,fs,smooth=True):
    me=bpy.data.meshes.new('m'); me.from_pydata(vs,[],fs); me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(fs))
    return bpy.data.objects.new('o',me)
def box(sx,sy,sz,bev,m,par=None,loc=(0,0,0),rot=(0,0,0),seg=8):
    x,y,z=sx/2,sy/2,sz/2
    o=mesh([(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    add(o,m,par,loc,rot); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='NONE'
    o.modifiers.new('w','WEIGHTED_NORMAL'); return o
def ball(r,m,par=None,loc=(0,0,0),sc=(1,1,1),rot=(0,0,0)):
    import bmesh
    me=bpy.data.meshes.new('s'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=r); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=add(bpy.data.objects.new('s',me),m,par,loc,rot); o.scale=sc; return o
def tube(pts,r,m,par=None,radii=None,cyc=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.resolution_u=12; c.use_fill_caps=True
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyc
    for i,(b,p) in enumerate(zip(s.bezier_points,pts)):
        b.co=p; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=radii[i] if radii else 1
    return add(bpy.data.objects.new('c',c),m,par)
def empty(par=None,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new('e',None); C.objects.link(o); o.parent=par; o.location=loc; o.rotation_euler=rot; return o
R=math.radians
def prism(poly,y0,y1,m,par):
    n=len(poly); vs=[(x,y0,z) for x,z in poly]+[(x,y1,z) for x,z in poly]
    return add(mesh(vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],False),m,par)
def clip(poly,z0,above):
    out=[]; ins=lambda p:(p[1]>=z0)==above
    for i,p in enumerate(poly):
        q=poly[(i+1)%len(poly)]
        if ins(p): out.append(p)
        if ins(p)!=ins(q):
            t=(z0-p[1])/(q[1]-p[1]); out.append((p[0]+t*(q[0]-p[0]),z0))
    return out
def hero(loc=(0,0,0),rot=(0,0,0),face='scream',head=(0,0,0),arms=((0,0,0,0),)*2,legs=((0,0),)*2,look=(0,0),lean=0):
    if os.environ.get('NOHERO'): return
    skin=mat('skin',(.78,.36,.18),.42,sss=.12); lip=mat('lip',(.55,.13,.08),.35); hair=mat('hair',(.85,.13,.015),.38)
    hood=mat('hood',(.98,.56,.02),.7); dark=mat('pants',(.035,.03,.10),.7); shoe=mat('shoe',(.9,.9,.92),.4); blk=mat('blk',(.012,.012,.018),.3)
    wht=mat('wht',(.95,.95,.95),.12); iris=mat('iris',(.10,.50,.12),.2); inn=mat('inn',(.10,.006,.010),.6); ton=mat('ton',(.75,.10,.12),.3); cy=mat('cy',(.0,.75,1),.3,2.5); tooth=mat('tooth',(.93,.90,.80),.2)
    root=empty(None,loc,rot); body=empty(root,(0,0,1.3),(lean,0,0))
    # torso
    box(1.75,1.05,1.65,.3,hood,body,(0,0,.78)); box(1.1,.25,.5,.11,hood,body,(0,-.47,.42))
    box(1.6,1.0,.4,.18,dark,body,(0,0,.02))
    tube([(-.78,0,1.52),(-.45,-.5,1.45),(0,-.62,1.36),(.45,-.5,1.45),(.78,0,1.52),(.5,.55,1.55),(0,.7,1.5),(-.5,.55,1.55)],.2,hood,body,cyc=True)
    for s in(-1,1): tube([(s*.22,-.72,1.3),(s*.25,-.68,1.0),(s*.22,-.6,.75)],.045,wht,body)
    bolt=[(-.1,1.15),(.2,1.15),(.06,.93),(.24,.93),(-.12,.5),(-.02,.8),(-.2,.8)]
    prism([(x*1.1,z-.03) for x,z in bolt],.5,.56,cy,body)
    for i,s in enumerate((-1,1)):
        sx,sy,sz,el=arms[i]; a=empty(body,(s*.95,0,1.35),(R(sx),R(sy),R(sz)))
        box(.5,.52,.95,.2,hood,a,(0,0,-.35)); e=empty(a,(0,0,-.72),(R(el),0,0)); box(.48,.5,.8,.19,hood,e,(0,0,-.25))
        box(.5,.5,.2,.08,hood,e,(0,0,-.62)); box(.42,.44,.3,.14,skin,e,(0,0,-.82))
        for k in range(4): tube([((k-1.5)*.115,-.04,-.9),((k-1.5)*.15,-.1,-1.08),((k-1.5)*.17,-.16,-1.2)],.062,skin,e)
        tube([(-s*.18,-.05,-.8),(-s*.33,-.12,-.93),(-s*.36,-.16,-1.02)],.068,skin,e)
        hx,kn=legs[i]; l=empty(root,(s*.43,0,1.3),(R(hx),0,0)); box(.66,.68,.85,.2,dark,l,(0,0,-.3)); k=empty(l,(0,0,-.62),(R(kn),0,0))
        box(.62,.64,.65,.19,dark,k,(0,0,-.2)); box(.68,.98,.34,.14,shoe,k,(0,-.14,-.5)); box(.7,1.0,.1,.04,cy,k,(0,-.14,-.64))
    # head
    H=empty(body,(0,0,2.72),head); hh={'smile':2.05,'gasp':2.2,'scream':2.44}[face]
    hd=box(2.15,1.95,hh,.37,skin,H,seg=12); hd.data.materials.append(inn)
    N=64
    def sup(rx,rz,cz,p=2.6,low=0):
        o=[]
        for i in range(N):
            t=2*math.pi*i/N; c,s=math.cos(t),math.sin(t); x=rx*math.copysign(abs(c)**(2/p),c); z=rz*math.copysign(abs(s)**(2/p),s); o.append((x*(1-low*z/rz),cz+z))
        return o
    if face=='smile': poly=[(.52*math.cos(t),-.3+.16*math.cos(t)**2) for t in [math.pi*i/24 for i in range(25)]]+[(.52*math.cos(t),-.3+.16*math.cos(t)**2+.5*math.sin(t)) for t in [math.pi+math.pi*i/24 for i in range(1,24)]]
    elif face=='gasp': poly=sup(.37,.31,-.46,2.3,.08)
    else: poly=sup(.57,.38,-.47,2.9,.12)
    cut=prism(poly,-1.6,-.35,inn,H); cut.hide_render=True; cut.display_type='WIRE'
    b=hd.modifiers.new('c','BOOLEAN'); b.object=cut; b.operation='DIFFERENCE'; b.solver='EXACT'; b.material_mode='TRANSFER'
    hd.modifiers.move(2,1)
    zs=[z for _,z in poly]; top,bot=max(zs),min(zs); inner=[(x*.97,z) for x,z in poly]
    tube([(x,-.965,z) for x,z in poly[::2]],.05,lip,H,cyc=True)
    def teeth(z0,ab):
        t=prism(clip(inner,z0,ab),-.93,-.72,tooth,H); b=t.modifiers.new('b','BEVEL'); b.width=.03; b.segments=3
        for k in range(-3,4): box(.012,.02,.16,.004,lip,H,(k*.15,-.935,z0+(.09 if ab else -.07)),seg=1)
    teeth(top-.17,True)
    if face!='smile': teeth(bot+.13,False)
    ball(.3,ton,H,(0,-.62,bot+.1),(1.05,.9,.62))
    wide=face!='smile'
    for s in(-1,1):
        r=.37 if wide else .31; ez=.27
        ball(r,wht,H,(s*.47,-.9,ez),(1,.5,1.08)); tube([(s*.47+r*1.03*math.cos(t),-.945,ez+r*1.1*math.sin(t)) for t in [i*math.pi/8 for i in range(16)]],.035,lip if face=='scream' else skin,H,cyc=True)
        ix,iz=s*.47+look[0]*.13,ez+look[1]*.13; ir=.15 if wide else .19
        yy=-.9-.5*r*math.sqrt(max(0,1-((look[0]*.13)**2+(look[1]*.13)**2)/r/r))
        ball(ir,iris,H,(ix,yy+.005,iz),(1,.22,1)); ball(ir*.56,blk,H,(ix,yy-.02,iz),(1,.25,1)); ball(.04,mat('hl',(1,1,1),.2,2),H,(ix-.05,yy-.045,iz+.06),(1,.4,1))
        a={'scream':.17,'gasp':-.13,'smile':-.03}[face]; bz=.80 if face!='scream' else .70
        tube([(s*.16,-1.02,bz-a),(s*.48,-1.07,bz+.06),(s*.82,-.98,bz+a*.8-.03)],.085,hair,H,[.9,1.15,.6])
        if face=='scream': tube([(s*.06,-.985,.50),(s*.09,-.99,.62),(s*.07,-.985,.74)],.028,lip,H,[.3,1,.3])
        for fx,fz in((.68,-.14),(.82,-.08),(.76,-.25)): ball(.032,lip,H,(s*fx,-.965 if fx<.8 else -.93,fz),(1,.4,1))
    box(.3,.3,.24,.11,skin,H,(0,-1.03,-.0))
    # swept-up flame hair
    for iy in range(7):
        for ix in range(8):
            x=-.88+ix*.25+random.uniform(-.05,.05); y=-.84+iy*.28; L=.62*(1-.25*abs(x))*random.uniform(.85,1.2); z=hh/2-.14-.14*(abs(x)>.8)
            tube([(x,y,z),(x*1.05+.06,y-.10,z+L*.55),(x*1.1+.3,y+.02,z+L)],.2,hair,H,[1,.85,.03])
    for iz in range(4):
        for ix in range(7):
            x=-.9+ix*.3+(iz%2)*.13; z=hh/2-.12-iz*.34; j=random.uniform(-.1,.1); k=random.uniform(.8,1.25)
            if x<1.0: tube([(x,.84,z),(x+j*.5,1.1+.03*iz,z-.3*k),(x+.1+j,1.2,z-.85*k)],.24,hair,H,[1,1.05,.03])
        for s in(-1,1):
            for k in range(3): 
                if iz<2+(k>0): tube([(s*1.0,-.3+k*.42,hh/2-.25-iz*.33),(s*1.16,-.3+k*.42,hh/2-.45-iz*.33),(s*1.14,-.26+k*.42,hh/2-.8-iz*.33)],.18,hair,H,[1,.85,.03])
    # headset
    tube([(1.32*math.cos(t),.08,-.02+(hh/2+.52)*math.sin(t)) for t in [i*math.pi/10 for i in range(11)]],.1,blk,H)
    for s in(-1,1):
        box(.34,.86,.98,.16,blk,H,(s*1.27,.08,-.02)); box(.08,.5,.6,.035,cy,H,(s*1.45,.08,-.02))
    return root
def track(P,s0,s1,w=5,band=.9,sat=.95,val=1,e=1.1,grey=False,skip=()):
    """Chevron tiles along P(s)->(pos,side)."""
    n=int((s1-s0)/band)
    for i in range(n):
        if i in skip: continue
        g=(.05 if i%2 else .22); c=(g,g,g) if grey else colorsys.hsv_to_rgb((i*.055)%1,sat,val)
        c=tuple(x**2.2 for x in c) if not grey else c; m=mat(f'tr{grey}{i%200}',c,.25,.0 if grey else e)
        vs=[];sub=4
        for j in range(sub+1):
            for u in(-1,-.5,0,.5,1):
                p,sd=P(s0+(i+j/sub*.97)*band+(1-abs(u))*w*.28); vs.append(p+sd*(u*w/2))
        fs=[(5*j+k,5*j+k+1,5*j+k+6,5*j+k+5) for j in range(sub) for k in range(4)]
        o=add(mesh(vs,fs,False),m); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.28; so.offset=-1 
    for u in(-1,1):
        pts=[P(s0+(s1-s0)*k/120) for k in range(121)]
        if not skip: tube([p+sd*(u*w/2) for p,sd in pts],.11,mat('rail'+str(grey),(.9,.95,1),.2,.15 if grey else 1.2))
def puff(x,y,z,k):
    m=mat('cloud',(.93,.96,1),.9,.12)
    for i in range(11):
        t=(i-5)/5; ball(k*(1.15-.6*abs(t))*random.uniform(.8,1.1),m,None,(x+t*k*2.5,y+random.uniform(-.5,.5)*k,z+random.uniform(-.1,.45)*k*(1-abs(t))),(1,1,.8))
def gate(p,sd,w,col,n):
    m=mat('gate'+n,col,.25,1.6); fr=mat('frame',(.05,.05,.11),.3); sd=sd.normalized()
    tube([p+sd*(w/2)*a+UP*b for a,b in((-1,0),(-1,2.6),(-.72,4.6),(0,5.5),(.72,4.6),(1,2.6),(1,0))],.34,fr)
    tube([p+V((0,-.3,0))+sd*(w/2)*a+UP*b for a,b in((-1,0),(-1,2.6),(-.72,4.6),(0,5.5),(.72,4.6),(1,2.6),(1,0))],.15,m)
def blocks(ps):
    for i,(x,y,z,k) in enumerate(ps):
        c=colorsys.hsv_to_rgb((i*.23+.05)%1,.85,1); a=[random.uniform(-.5,.5) for _ in range(3)]
        box(k,k,k,k*.14,mat(f'blk{i%5}',tuple(v**2.2 for v in c),.25),None,(x,y,z),a); 
def light(kind,loc,e,col=(1,1,1),size=3,target=(0,0,3)):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA': l.size=size
    else: l.angle=.05
    o=bpy.data.objects.new('l',l); C.objects.link(o); o.location=loc; o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
def cam(loc,target,lens,w,h,roll=0):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=2000; o=bpy.data.objects.new('c',c); C.objects.link(o); o.location=loc
    o.rotation_euler=((V(target)-V(loc)).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(R(roll),3,'Z')).to_euler(); S.camera=o
    S.render.resolution_x=w; S.render.resolution_y=h
def world(kind):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes; L=t.links
    bg=next(x for x in N if x.type=='BACKGROUND')
    if kind=='flat': bg.inputs[0].default_value=(.55,.65,.8,1); bg.inputs[1].default_value=.55; return
    co=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); no=N.new('ShaderNodeTexNoise'); cr=N.new('ShaderNodeValToRGB')
    L.new(co.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],no.inputs['Vector']); L.new(no.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],bg.inputs[0])
    no.inputs['Detail'].default_value=8; E=cr.color_ramp.elements
    if kind=='sky': mp.inputs['Scale'].default_value=(2,2,6); no.inputs['Scale'].default_value=1.5; E[0].position=.47;E[0].color=(.02,.17,.72,1);E[1].position=.68;E[1].color=(.95,.97,1,1); bg.inputs[1].default_value=.95
    else: no.inputs['Scale'].default_value=3; E[0].position=.4;E[0].color=(.004,.004,.004,1);E[1].position=.8;E[1].color=(.07,.07,.07,1)
UP=V((0,0,1))
if SHOT in('face_scream','face_gasp'):
    world('flat'); f=SHOT[5:]
    hero(rot=(0,0,R(24)),face=f,head=(R(-4),R(-7),0),look=(.5,.1) if f=='gasp' else (.35,0))
    light('AREA',(-4,-8,8),900,(1,.95,.88),4,(0,0,4)); light('AREA',(6,-3,4),500,(.45,.7,1),3,(0,0,4)); light('AREA',(3,6,7),1200,(1,.5,.9),3,(0,0,4)); light('AREA',(-6,3,5),700,(.3,.9,1),3,(0,0,4))
    u=.35 if f=='scream' else 0; cam((0,-11,4.1+u),(0,0,3.75+u),80 if u else 85,1200,1080); S.render.film_transparent=True
elif SHOT=='run':
    world('sky')
    def P(s): return V((1.2*math.sin(max(0,s-18)*.05)*max(0,s-18)*.12,s,max(0,s-24)**1.5*.028)),V((1,0,0))
    track(P,-8,110,6.4,1.15)
    for k,s in enumerate((9,16,23,31,40,50,61,73)):
        p,_=P(s); box(6.5,.8,.75,.12,mat('haz',(.85,.012,.01),.3,.7),None,p+V((0,0,.45)))
        for q in range(9):
            sp=mesh([(-.3,-.3,0),(.3,-.3,0),(.3,.3,0),(-.3,.3,0),(0,0,.75)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],False); add(sp,mat('spk',(.95,.45,.03),.25,.6),None,p+V(((q-4)*.7,0,.8)))
    for (x,y,z,tw) in((-26,62,10,.5),(30,80,22,-.6),(-34,100,30,.7)):
        track(lambda s,x=x,y=y,z=z,tw=tw:(V((x+s*.55*(1 if x<0 else -1),y+s*.3,z+3*math.sin(s*.2))),V((0,math.cos(s*tw*.3),math.sin(s*tw*.3)))),0,34,5,1.2)
    for i,s in enumerate((27,45,67)): p,sd=P(s); gate(p,sd,7.6,[(0,.8,1),(1,.05,.6),(1,.6,0)][i],'r%d'%i)
    for c in((-13,48,-3,3.2),(13,42,1,2.6),(20,70,16,4),(-9,80,22,3.5),(11,20,-4,2),(-10,24,-5,2.4)): puff(*c)
    blocks([(9,24,5,1.7),(11.5,33,10,2.2),(8.5,15,1.5,1.2),(15,46,17,3),(-7,40,13,2.2),(-6,28,7,1.5),(10,52,24,2.6)])
    hero((.2,1.2,0),(0,0,R(180)),'scream',arms=((-60,0,-10,-75),(50,0,10,-75)),legs=((48,-70),(-38,-25)) and ((-50,65),(28,38)),lean=R(10))
    light('SUN',(-6,-8,14),3.6,(1,.95,.85)); cam((-.9,-15.5,9.4),(-4.0,10,2.2),36,1920,1080)
elif SHOT=='easy':
    world('sky')
    def P(s): return V((s*.35+2*math.sin(s*.08),s,-.0+max(0,s-8)**1.3*.05)),V((1,-.25,0)).normalized()
    track(P,-14,70,5.5,1.0)
    for i,s in enumerate((13,30)): p,sd=P(s); gate(p,sd,6.6,[(1,.05,.6),(0,.8,1)][i],'e%d'%i)
    for c in((-5,26,3,2.2),(9,30,9,3),(-2,40,14,3),(6,12,-3,1.5),(-7,14,-3,1.8)): puff(*c)
    blocks([(-3.6,10,6.2,1.1),(5.6,14,8.2,1.5),(-4.2,20,10.5,1.7),(4.4,6,1.2,.8),(1,26,13.5,1.7)])
    hero((0,-2,0),(0,0,R(12)),'smile',arms=((35,12,0,-70),(-12,-138,0,-20)),legs=((34,38),(-50,62)),head=(0,R(6),0),look=(-.2,0))
    light('SUN',(-5,-9,12),3.8,(1,.95,.85)); cam((-3.0,-12.2,3.9),(-1.95,0,3.45),38,1210,1080)
elif SHOT=='hard':
    world('dark')
    def P(s):
        a=s*.16; return V((5*math.sin(a),12+5*math.cos(a)+s*.05,-14+s*.28)),V((math.sin(a)*.8,math.cos(a)*.8,.5)).normalized()
    track(P,0,120,4,1.3,grey=True,skip={i for i in range(95) if random.random()<.24})
    for i in range(26):
        box(1.6,1.1,.28,.04,mat('deb',(.2,.2,.2),.5),None,(random.uniform(-7,7),random.uniform(1,12),random.uniform(-6,9)),[random.uniform(0,6) for _ in range(3)],2)
    # giant watcher in the dark
    G=empty(None,(0,15,9.2)); blk=mat('void',(.012,.012,.012),.55); gl=mat('glow',(1,1,1),.3,7); box(15,6,13,2.2,blk,G)
    for s in(-1,1): ball(1.5,gl,G,(s*3.5,-2.9,1.6),(1,.3,.8)); ball(.35,blk,G,(s*3.3,-3.5,1.5),(1,.5,1)); tube([(s*1.6,-3.3,2.5),(s*3.5,-3.5,3.5),(s*5.6,-3.2,4.1)],.35,blk,G)
    teeth=[(-5+i*1.0,(-1.5-.0+.055*(i-5)**2) -(1.0 if i%2 else 0)) for i in range(11)]; low=[(x,z-1.5) for x,z in teeth[::-1]]
    prism([(x,z+.3) for x,z in teeth]+low,-3.3,-3.0,gl,G)
    hero((-.2,-4.2,-.9),(R(-34),R(-14),R(8)),'scream',arms=((-150,-28,0,-25),(-140,30,0,-30)),legs=((-55,45),(-15,60)),look=(0,.1))
    light('AREA',(-5,-9,9),1100,(1,1,1),3,(0,-2,3)); light('AREA',(5,4,7),1500,(1,1,1),3,(0,-2,3)); cam((0,-14.5,2.7),(0,0,3.9),40,710,1080,5)
S.render.engine='CYCLES'; S.cycles.samples=SAM; S.cycles.use_denoising=True; S.cycles.max_bounces=6
S.view_settings.view_transform='Standard'; S.render.resolution_percentage=PCT
S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=OUT; bpy.ops.render.render(write_still=True)
