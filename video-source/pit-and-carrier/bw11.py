# reference-matched look: bw11.py <shot> <pct> [first last]
import os
_g11=__file__; __file__=_g11.rsplit('/',1)[0]+'/bw9.py'; exec(open(_g11.rsplit('/',1)[0]+'/kit10.py').read().replace("__file__=_g9.rsplit","__file__=_g9.rsplit",1)); random.seed(21)
def sky2(N=0,st=1.0): # clean gradient, stars at night
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree; bg=n.nodes['Background']; L=n.links.new; tc=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB'); L(tc.outputs['Generated'],sx.inputs[0]); L(sx.outputs[2],r.inputs[0]); e=r.color_ramp.elements
    P_=((0,'#2c5aa8'),(.10,'#1f48a2'),(.38,'#153894'),(.8,'#102a74')) if N else ((0,'#a9d2f0'),(.07,'#7db8ea'),(.24,'#4a96e4'),(.60,'#2f74cc'),(1,'#2766b8'))
    e[0].position=P_[0][0]; e[0].color=lin(P_[0][1]); e[1].position=P_[-1][0]; e[1].color=lin(P_[-1][1])
    for p,c in P_[1:-1]: q=e.new(p); q.color=lin(c)
    lp=n.nodes.new('ShaderNodeLightPath'); mu=n.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; L(lp.outputs['Is Camera Ray'],mu.inputs[0]); fill=(.62 if N else .80)*st; mu.inputs[1].default_value=1-fill; mu.inputs[2].default_value=fill; L(mu.outputs[0],bg.inputs[1]); out=r.outputs[0]
    if N:
        vo=n.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=95; L(tc.outputs['Generated'],vo.inputs[0]); lt=n.nodes.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=.085; L(vo.outputs['Distance'],lt.inputs[0])
        sp=n.nodes.new('ShaderNodeSeparateColor'); L(vo.outputs['Color'],sp.inputs[0]); pw=n.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=5; L(sp.outputs[0],pw.inputs[0]); m2=n.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L(lt.outputs[0],m2.inputs[0]); L(pw.outputs[0],m2.inputs[1])
        mx=n.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L(m2.outputs[0],mx.inputs[0]); L(out,mx.inputs[6]); mx.inputs[7].default_value=(.85,.92,1,1); out=mx.outputs[2]
    L(out,bg.inputs[0])
def tarmac(wet=0,sc=.22,cols=('#8a8781','#96928c','#a09c95'),rough=.88): # warm grey road: broad patches plus fine grit
    m=bpy.data.materials.new('tar'); m.use_nodes=True; n=m.node_tree; L=n.links.new; p=n.nodes['Principled BSDF']; g=n.nodes.new('ShaderNodeNewGeometry')
    t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=5; L(g.outputs['Position'],t.inputs[0]); r=n.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[1].position=.66; e[0].color=lin(cols[0]); e[1].color=lin(cols[2]); q=e.new(.5); q.color=lin(cols[1]); L(t.outputs[0],r.inputs[0])
    f=n.nodes.new('ShaderNodeTexVoronoi'); f.inputs['Scale'].default_value=16; L(g.outputs['Position'],f.inputs[0]); r2=n.nodes.new('ShaderNodeValToRGB'); e=r2.color_ramp.elements; e[0].position=.0; e[0].color=(1.10,1.10,1.12,1); e[1].position=.09; e[1].color=(1,1,1,1); L(f.outputs['Distance'],r2.inputs[0])
    x=n.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; L(r.outputs[0],x.inputs[0]); L(r2.outputs[0],x.inputs[1]); L(x.outputs[0],p.inputs['Base Color'])
    if wet:
        w=n.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=.45; w.inputs['Detail'].default_value=3; L(g.outputs['Position'],w.inputs[0]); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.42; mr.inputs[2].default_value=.60; mr.inputs[3].default_value=.07; mr.inputs[4].default_value=.42; L(w.outputs[0],mr.inputs[0]); L(mr.outputs[0],p.inputs['Roughness'])
    else: p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=.25
    return m
def flat(c,a=1):
    m=bpy.data.materials.new('fl'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=.9; b.inputs['Alpha'].default_value=a; b.inputs['Specular IOR Level'].default_value=.1; return m
def ribbon(P,w,m,z=.004):
    v=[];f=[]
    for i,(x,y) in enumerate(P):
        a=P[max(0,i-1)]; b=P[min(len(P)-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1; ww=w(i/(len(P)-1)) if callable(w) else w; v+=[(x-dy/l*ww/2,y+dx/l*ww/2,z),(x+dy/l*ww/2,y-dx/l*ww/2,z)]
    for i in range(len(P)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    return mesh('rb',v,f,m,0)
def skid(x,y0,y1,w=.34,cur=0,a=.42):
    k=[(x+cur*(i/14)**2,y0+(y1-y0)*i/14) for i in range(15)]; ribbon(k,w,flat('#26231f',a*.55),.0032+random.random()*.002)
    for j in(-.36,-.12,.12,.36): ribbon([(p+w*j,q) for p,q in k],w*.13,flat('#1c1a18',a),.0062+random.random()*.001)
CR=flat('#3a3733',.75)
def crack(x,y,L=2.0,a=0,sd=0):
    r=random.Random(sd); P=[]; h=a
    for i in range(11): P.append((x,y)); h+=r.uniform(-.75,.75)-.25*(h-a); x+=math.cos(h)*L/10; y+=math.sin(h)*L/10
    ribbon(P,lambda u:.022*(1.1-u)+.004,CR,.0075)
LEAF=('#4f8f3e','#5fa04a','#3f7d3a','#6fae4e'); LEAFN=('#1f4a5a','#245468','#1a3f50','#2a5e6c')
def bush(x,y,z,r,N,n=16):
    for i in range(n):
        a,b=R(0,6.28),R(-.3,1.3); q=r*R(.35,.8); ico((x+math.cos(a)*math.cos(b)*q,y+math.sin(a)*math.cos(b)*q*.6,z+math.sin(b)*q*.8),r*R(.26,.42),random.choice(LEAFN if N else LEAF),2,.8,.010,.22,rough=.95)
def oak(x,y,s=1,N=0):
    c='#2a3048' if N else '#6a5138'; rod((x,y,-.2),(x+.1*s,y,2.4*s),.16*s,c,w=.012); [rod((x+.1*s,y,1.8*s),(x+q*s,y,2.9*s),.08*s,c,w=.01) for q in(-.8,.9)]; bush(x,y,3.2*s,1.75*s,N,20)
YH=-14
def hills(N=0,x0=8,xs=(-1,1)):
    g=('#1d4456','#23505f','#2a5b68') if N else ('#6fa64a','#7fb556','#93c264')
    for s in xs:
        n=26; v=[];f=[]; r=random.Random(5+s)
        for j in range(9):
            for i in range(n): u=j/8; y=YH+i*9; v.append((s*(x0+u*90),y,-.03+(1-math.cos(min(1,u*1.3)*3.14))*.5*(3.0+2.2*math.sin(i*.55+s))*min(1,.25+i/6)))
        f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(8) for i in range(n-1)]; o=mesh('hl',v,f,gmat(*g,.12,0,.2),0,None,True)
def puffy(N=0,L=((-34,230,20,9),(26,240,17,8),(70,250,24,10))):
    m=glow('#2f5aa0',.55) if N else glow('#ffffff',.72)
    for x,y,z,s in L:
        for i in range(9): u=i/8*2-1; setm(ico((x+u*s*1.7,y+R(-2,2),z*.55+R(0,.5)*s*(1-u*u)),s*(.30+.34*(1-u*u))*R(.85,1.15),'#ffffff',3,.75,0,.05),m)
_sun=sun
def light(N,az=-34,el=46):
    if N: _sun(1.05,(42,0,az),(.55,.68,1))
    else: _sun(3.7,(el,0,az),(1,.965,.90))
def pit2(N=0,wet=0,box=1,back=0):
    sky2(N); light(N,34); B((0,60,-.1),(60,190,.2),'#928e89',bev=0,w=0); S.objects[-1].data.materials[0]=tarmac(wet,cols=('#6a6568','#767073','#827b7c') if N else ('#93897b','#a09586','#ab9f90')); hills(N,9.5,(1,)); hills(N,30,(-1,)); puffy(N,((40,240,20,9),(8,250,14,7),(84,235,26,11)))
    for q in((.95,2,20,.34,.5),(-1.0,1,16,.34,.4),(2.4,-6,9,.36,-.5),(-2.6,6,30,.34,.2),(.4,9,40,.32,-.6)): skid(*q[:4],q[4])
    for i,q in enumerate(((-2.2,-2.6,1.8,.4),(1.6,-1.2,2.4,2.2),(-.6,3.2,2.0,1.2),(3.0,5,2.6,1.9),(-3.0,9,3,.9),(1.2,12,3,2.6))): crack(*q[:3],q[3],i)
    wl=flat('#e9e7e2' if not N else '#c9d0e0',.92); yl=flat('#f2b92c',.95)
    for x,w_ in((-3.1,.15),(5.0,.18)): ribbon([(x,-8),(x,150)],w_,wl,.006)
    for i in range(24): ribbon([(3.1,-6+i*6),(3.1,-3+i*6)],.15,wl,.006)
    for k in range(1 if box else 0): 
        y=0; [ribbon([a_,b_],.13,yl,.0066) for a_,b_ in(((-1.75,y-.2),(1.75,y-.2)),((-1.7,y-.2),(-1.7,y+6)),((1.7,y-.2),(1.7,y+6)))]
    C=(RC,'#2f6fd0','#f09a1e','#2a9486','#7a4ab8','#d8407a','#3a9a4a',RC,'#2f6fd0','#f09a1e','#2a9486'); wall='#dcdad4' if not N else '#8f9ab8'
    for i in range(-9 if back else 0,11):
        y=1.2+i*7.0; x=-4.9; c=C[i%11]
        B((x-3.2,y,4.5),(6.4,7.0,1.2),wall,w=.012); B((x+.06,y,4.5),(.18,6.9,.95),c,w=.012); text(('GARY','TURBO','ZOOM','BLITZ','RAPID','VROOM','NITRO','DASH','COMET','ZIP','BOLT')[i%11],(x+.165,y,4.5),.70,WT,(H,0,H)); B((x-3.2,y,5.2),(7.0,7.0,.16),'#8a8a88',w=.012); [B((x+.02,y+a*3.35,2.0),(.36,.32,4.0),wall,w=.012) for a in(-1,1)]; B((x+.02,y,3.70),(.3,6.4,.42),'#b4b2ac',w=.008); setm(B((x+.0,y,3.46),(.14,6.0,.06),'#ffffff',w=0),glow('#ffdf9a' if N else '#fff8ea',9 if N else 3))
        if i<5 and i>-6:
            B((x-5.6,y,2.0),(.1,6.6,4.0),'#c8b494' if N else '#cfcac0',w=0); B((x-2.9,y,.015),(5.6,6.4,.02),'#a8a49c',w=0,bev=0,rough=.4); [B((x-2.9,y+a*3.3,2.0),(5.6,.08,4.0),'#d8d2c6',w=0) for a in(-1,1)]; lamp((x-2.0,y,3.1),150 if N else 60,(1,.80,.50) if N else(1,.94,.84),.5)
            if N: lamp((x+1.0,y,3.2),70,(1,.72,.38),.4)
            B((x-5.0,y,.65),(.7,4.4,1.3),c,w=.012); [B((x-4.64,y-1.7+k*.85,.35+j*.36),(.03,.74,.28),'#efece4',w=.006) for k in range(5) for j in range(3)]; B((x-5.4,y,2.3),(.08,2.6,1.1),'#22252e',w=.012)
            rod((x-3.2,y-2.6,.2),(x-3.2,y-2.6,2.1),.04,'#5a5e68'); B((x-3.2,y-1.4,1.0),(.6,1.6,.08),'#8a8e98',w=.01); [B((x-3.2,y-1.9+k*.45,1.18),(.3,.3,.26),(YE,c,'#3a4a68')[k],w=.01) for k in range(3)]
        else: B((x-.6,y,1.8),(.1,6.4,3.6),'#6a6e7a',w=0)
        for q in range(2):
            for k in range(3): cyl((x+.60,y-2.4+q*.95,.18+k*.34),.42,.32,'#26262a',w=.012,bev=.07,v=40,noise=3); tor((x+.6,y-2.4+q*.95,.35+k*.34),.30,.018,(RC,YE)[q],w=0)
        if i%2==0: B((x+.6,y+2.2,.55),(.7,1.0,1.1),c,w=.012,bev=.05); [B((x+.96,y+2.2,.25+k*.28),(.02,.84,.20),'#efece4',w=.006) for k in range(3)]; [cyl((x+.75,y+1.75+k*.9,.06),.09,.12,'#222226',w=.006) for k in(0,1)]
        else: [ (cyl((x+.9,y+1.9+k*.6,.36),.15,.72,'#f07a1e',r2=.03,w=.010),tor((x+.9,y+1.9+k*.6,.38),.095,.035,'#fdfbf4',w=0),B((x+.9,y+1.9+k*.6,.02),(.42,.42,.05),'#26262a',w=.006)) for k in(0,1)]
    # pit wall, fence, floodlights, trees
    for i in range(-24 if back else 0,38): B((5.6,-8+i*3.0,.50),(.42,2.94,1.0),('#e4e1da' if i%2 else RC) if not N else('#a8b0c8' if i%2 else '#c02a3a'),w=.012,bev=.05)
    [rod((5.7,-8+i*3.0,1.0),(5.7,-8+i*3.0,2.9),.035,'#7a7e86',w=.006) for i in range(-24 if back else 0,34)]; [rod((5.7,-80 if back else -8,z),(5.7,94,z),.014,'#8a8e96',w=0) for z in(1.35,1.7,2.05,2.4,2.85)]
    for i in range(9): oak(R(13,30),8+i*13+R(-3,3),R(1.1,1.7),N)
    for i in range(7): oak(R(-26,-16),30+i*16,R(1.4,2),N)
    if back: hills(N,7,(1,-1)); [oak(s_*R(12,26),-16-i*11,R(1.2,1.8),N) for i in range(7) for s_ in(-1,1)]; puffy(N,((-30,-230,20,9),(30,-240,17,8),(4,-250,12,6))); S.objects[-1]
    for i in range(-3 if back else 0,4):
        y=9+i*24; rod((6.6,y,0),(6.6,y,10.5),.14,'#7a7e86',w=.012); B((6.4,y,10.6),(1.9,.3,.95),'#33363e',w=.012); [setm(B((5.75+k*.44,y-.17,10.6+j*.4-.2),(.34,.04,.30),'#ffffff',w=0),glow('#fff2d0',16 if N else 1.0)) for k in range(4) for j in(0,1)]
        if N: 
            l=bpy.data.lights.new('fl','SPOT'); l.energy=2600; l.color=(1,.86,.62); l.spot_size=1.5; l.spot_blend=.8; l.shadow_soft_size=.6; o=bpy.data.objects.new('fl',l); S.collection.objects.link(o); o.location=(6.2,y-.3,10.4); o.rotation_euler=(Vector((0,y-5,0))-o.location).to_track_quat('-Z','Y').to_euler()
CRN=dict(night=1,day=0,dusk=0)
_ship=ship
def ship2(t='day',park=1): # same ship, warm grey deck, clean sky
    N=t=='night'; g=globals(); o=(g['sky'],g['sun'],g['gmat']); 
    g['sky']=lambda *a,**k:sky2(N); g['sun']=lambda *a,**k:light(N,-44); g['gmat']=lambda *a,**k:tarmac(0,.35,('#5a5f70','#656a7a','#707686') if N else ('#90877a','#9c9284','#a69c8e'))
    try: _ship('night' if N else 'day',park)
    finally: g['sky'],g['sun'],g['gmat']=o
    puffy(N,((-50,400,14,17),(60,420,10,15),(-140,430,20,22)))
    for q in((1.4,-6,18,.42,.3),(3.2,-3,22,.42,.2),(2.2,-8,8,.30,-.2),(-.6,2,24,.4,.6)): skid(*q[:4],q[4])
    for i,q in enumerate(((-2.0,-3.0,2,.5),(4.6,-1,2.4,2),(-1.2,3.4,2,1.1),(1.0,8,3,2))): crack(*q[:3],q[3],i+30)

OV_=lambda:cam.data.sensor_height/36
def mark(n,p):
    RS(); bpy.context.view_layer.update(); p=Vector(p); o=OV_(); f=lambda q:(540+(q.x-.5)*1080*o,960+(.5-q.y)*1920*o); c=f(w2c(S,cam,p)); d=f(w2c(S,cam,p+Vector((0,0,1))))
    MK[n]=[round(c[0],1),round(c[1],1),round(c[1]-d[1],1)]
def seqm(name,f,n): cam.data.sensor_height=36; seq_(name,f,n)
def spot(l,t,e,c=(1,.8,.5),a=1.2,r=.4):
    q=bpy.data.lights.new('sp','SPOT'); q.energy=e; q.color=c; q.spot_size=a; q.spot_blend=.9; q.shadow_soft_size=r; o=bpy.data.objects.new('sp',q); S.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); return o
def ctr(o): bpy.context.view_layer.update(); return sum((o.matrix_world@Vector(q) for q in o.bound_box),Vector())/8
WARM=(1,.78,.48)
W,_N=(W[:-1],1) if W.endswith('N') else (W,0); sfx='n' if _N else 'd'
def headl(e,): # warm running lights so the car reads at night
    if _N: [setm(ico((s*.62,-.02,.62),.06,'#ffffff',2,1,.004,0),glow('#fff2c8',30)) for s in(-1,1)]
# ===== pit
if W=='r_in': # dead centre, low, he stands at the line
    pit2(_N,_N); e=mancar(Z,hot=_N); look((-.10,-4.7,1.02),(.10,4,1.62),25); lamp((-2.8,-5,3.2),110 if _N else 40,WARM if _N else(1,.95,.88),1)
    if _N: l=spot((.3,0,.9),(.2,-6,.1),110,(1,.93,.75),1.0,.2)
    def f(k):
        y=.75+21*(1-k)**1.7; x=.45+(.5*math.sin(k*8)*(1-k) if _N else 0); e.location=(x,y,0); e.rotation_euler=(0,0,.22*math.sin(k*9+.6)*(1-k) if _N else 0)
        if _N: l.location=(x,y-.6,.95); l.rotation_euler=(Vector((x,y-7,.2))-l.location).to_track_quat('-Z','Y').to_euler()
        mark('man',(-1.25,-.35,0)); mark('nose',(x,y-.3,.3)); [mark('w%d'%s,(x+s*1.45,y+1.5,0)) for s in(-1,1)]
    seqm('rin'+sfx,f,22)
if W=='r_low': # jack, wing and tyre right at the lens
    pit2(_N,_N); e=mancar(Z); e.location=(.35,.55,0); look((-1.75,-2.75,.55),(.55,2.4,1.02),24); lamp((-3,-3,2.4),90 if _N else 40,WARM if _N else(1,.95,.88),.8); mark('man',(-.35,-.75,0)); mark('nose',(.35,.12,.45)); plate_('rlow'+sfx,kids(e))
if W=='r_side': # along the side, driver up in the cockpit, lane behind
    pit2(_N,_N); e=mancar(Z,helm=0); e.location=(.95,-1.2,0); e2=mancar(Z); e2.location=(1.6,26,0); look((-1.05,-1.05,1.42),(.40,5.2,1.35),20); lamp((-1.4,-.6,2.6),45 if _N else 22,WARM if _N else(1,.95,.88),.6); bpy.context.view_layer.update()
    fg=[o for o in kids(e) if o.type in('MESH','FONT') and ctr(o).z<1.44 and not(2.55*Z-1.2<ctr(o).y<3.3*Z-1.2 and abs(ctr(o).x-.95)<.45*Z and ctr(o).z>.98*Z)]; mark('drv',(.95-.05,2.80*Z-1.2,.98*Z)); mark('rim',(.95-.36*Z,2.7*Z-1.2,1.0*Z)); plate_('rsid'+sfx,fg)
if W=='r_ck': # driver face over the nose, number on the nose
    pit2(_N,_N,0); e=mancar(Z,helm=0); lamp((-1.3,2.4,2.5),26 if _N else 30,WARM if _N else(1,.95,.88),.5); lamp((.2,3.45,1.55),6 if _N else 3,WARM,.2); look((-.62,.40,1.96),(.05,4.05,1.56),27); mark('drv',(0,2.80*Z,.98*Z)); bpy.context.view_layer.update()
    for o in [o for o in kids(e) if o.type=='MESH' and abs(ctr(o).x)<.03 and (abs(ctr(o).y-2.11*Z)<.10 and ctr(o).z>1.5 or abs(ctr(o).y-1.725*Z)<.06 and abs(ctr(o).z-1.01*Z)<.08)]: print('GONE',o.name); bpy.data.objects.remove(o)
    fg=[o for o in kids(e) if o.type in('MESH','FONT') and ctr(o).y<2.60*Z]; plate_('rck'+sfx,fg)
if W=='r_hero': # him at the garage mouth, tools and screens all around
    pit2(_N,_N,0); y=1.2; x=-4.9
    B((x-1.2,y+2.35,.62),(1.5,1.1,1.24),RC,w=.014,bev=.05); [B((x-.44,y+1.98+j*.0,.24+j*.30),(.03,.9,.25),'#efece4',w=.008) for j in range(4)]; B((x-1.2,y+2.35,1.27),(1.6,1.2,.07),'#3a3d46',w=.012); cyl((x-.9,y+2.1,1.42),.09,.24,'#2f6fd0',w=.010); tor((x-.9,y+1.98,1.42),.06,.018,'#2f6fd0',(0,H,0),w=.006); [cyl((x-1.4+k*.2,y+2.5,1.40),.06,.2,(YE,'#e8e4dc','#3a9a4a')[k],w=.008) for k in range(3)]
    B((x-5.45,y,2.35),(.1,5.4,2.0),'#5a5e68',w=.012); [rod((x-5.36,y-2.2+k*.42,1.8+.35*(k%3)),(x-5.36,y-2.2+k*.42,2.3+.35*(k%3)),.045,('#c8ccd4',RC,YE)[k%3],w=.008) for k in range(11)]
    for k in range(3): B((x-3.6,y-2.2+k*.75,2.15),(.10,.66,.46),'#22252e',w=.012,rot=(0,0,.25)); setm(B((x-3.54,y-2.2+k*.75,2.15),(.02,.56,.36),'#ffffff',w=0,rot=(0,0,.25)),glow(('#2a7aa8','#c88a2a','#2a9a5a')[k],1.3)); [setm(rod((x-3.52,y-2.42+k*.75+j*.1,2.08+.05*math.sin(j*2+k)),(x-3.52,y-2.32+k*.75+j*.1,2.08+.05*math.sin(j*2+2+k)),.008,'#ffffff',w=0),glow('#ffffff',2)) for j in range(4)]
    rod((x-3.65,y-2.5,.1),(x-3.65,y-2.5,2.6),.05,'#5a5e68',w=.01); rod((x-.2,y-3.2,3.0),(x-.2,y+3.2,3.0),.05,'#8a8e98',w=.008); [ (rod((x-.2,y-2+k*1.6,3.0),(x-.1,y-2+k*1.6,1.9-.2*k),.022,(RC,YE,'#2f6fd0')[k],w=.006)) for k in range(3)]
    for q in range(3): 
        for k in range(4): cyl((x-2.6+q*.0,y-1.9+q*.9+.0,.18+k*.34) if q<1 else (x-4.6,y-1.0+q*.95,.18+k*.34),.42,.32,'#26262a',w=.012,bev=.07,v=40,noise=3)
    lamp((x-1.6,y,3.0),110 if _N else 55,WARM if _N else(1,.90,.74),.6); lamp((-2.6,-2.6,2.8),75 if _N else 45,(.8,.86,1) if _N else(1,.95,.88),.8); look((-1.75,-2.35,1.42),(-5.3,1.9,1.55),21); mark('man',(-3.75,.05,0)); plate_('rhr'+sfx)
if W=='r_up': # nose in the air
    pit2(_N,_N); e=mancar(Z,(0,0,0),0,-.085); e.location=(0,.1,.03); look((-3.05,-2.65,.62),(.35,3.0,1.25),23); lamp((-3,-4,3),60,(1,.95,.88) if not _N else WARM,1); mark('man',(-.05,-1.15,0)); [mark(n,p) for n,p in(('fl',(-2.25,1.5,0)),('fr',(2.3,1.5,0)),('rl',(-2.35,7.2,0)))]; plate_('rup'+sfx,kids(e))
if W=='r_whl': # wheel fills the frame
    pit2(_N,_N); e=mancar(Z,(0,0,0),0,hot=_N); look((-3.15,-.75,.52),(-.9,2.1,.86),22); lamp((-3.4,-.6,1.8),60 if _N else 20,WARM if _N else(1,.95,.88),.6); mark('w',(-1.68,1.52,0)); mark('cw',(-2.6,2.3,0)); plate_('rwh'+sfx)
if W=='r_rear': # leaving, dead centre from behind
    pit2(_N,_N); e=mancar(Z,(0,0,0),math.pi); look((.10,-4.4,.92),(.10,6,1.5),25); lamp((-2.2,-4,3),70 if _N else 30,WARM if _N else(1,.95,.88),1)
    if _N: lamp((.35,-.6,.9),22,(1,.2,.12),.2); rl=S.objects[-1]
    def f(k): y=8.5+30*k**1.7; e.location=(.35,y,0); [setattr(rl,'location',(.35,y-8.6,.9))] if _N else 0; mark('man',(-1.55,-.2,0)); mark('l',(.35-1.4,y-7.6,0)); mark('r',(.35+1.4,y-7.6,0)); mark('c',(.35,y-8,.7))
    seqm('rre'+sfx,f,14)
if W=='r_pov': # his own view down the nose
    YH=-160; pit2(_N,_N,1,1); e=mancar(Z,helm=1); lamp((0,-9,4),120,(1,.96,.9) if not _N else WARM,1.5)
    def whl():
        B((0,2.30,1.13),(.34,.05,.17),'#20202c',bev=.05,w=.008,rot=(.35,0,0)); setm(B((0,2.325,1.155),(.14,.02,.08),'#ffffff',w=.003,rot=(.35,0,0)),glow('#ffb84a' if _N else '#7affb0',1.6)); [B((s*.115,2.328,1.15-k*.035),(.022,.012,.018),(RC,YE,'#4ad0ff')[k],w=.002,rot=(.35,0,0)) for s in(-1,1) for k in range(3)]; [ico((s*.18,2.34,1.12),.062,WT,3,1.25,.008,0) for s in(-1,1)]; [rod((s*.18,2.38,1.10),(s*.32,2.9,.98),.055,RC,w=.008) for s in(-1,1)]
    g_=grp(whl,(0,0,0),0,Z)
    if _N: l=spot((0,0,.9),(0,-6,.1),420,(1,.93,.75),.9,.2)
    def f(k):
        y=.9+20*(1-k)**1.25; e.location=(0,y,0); g_.location=(0,y,0); look((.0,y+Z*3.95,Z*1.95),(0,y-3.2,.95),19); mark('man',(0,-1.0,0))
        if _N: l.location=(0,y-.7,.95); l.rotation_euler=(Vector((0,y-7,.2))-l.location).to_track_quat('-Z','Y').to_euler()
    seqm('rpv'+sfx,f,14)
if W in('r_mir','r_mis'): # lane mirror: the car coming up behind (r_mis = pink dusk)
    N=_N; pit2(N,N)
    if W=='r_mis':
        S.world.node_tree.nodes['Color Ramp'].color_ramp.elements[0].color=lin('#ffb0a0'); el=S.world.node_tree.nodes['Color Ramp'].color_ramp.elements; [setattr(q,'color',lin(c)) for q,c in zip(el,('#ffb890','#ff8f94','#c86aa8','#5a56b0','#34449a'))]
    e=mancar(Z); e2=None
    # mirror on a bracket, camera looks up the lane at the garages and trees; the glass shows the lane behind the camera
    mm=bpy.data.materials.new('mir'); mm.use_nodes=True; b=mm.node_tree.nodes['Principled BSDF']; b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.0; b.inputs['Base Color'].default_value=(.95,.95,.97,1)
    cx,cy,cz=.45,2.45,1.95; C0=Vector((-.45,.55,1.80)); T0=Vector((.4,-14,1.1)); M0=Vector((cx,cy,cz)); nrm=((C0-M0).normalized()+(T0-M0).normalized()).normalized(); q=nrm.to_track_quat('-Y','Z').to_euler()
    def fr():
        B((0,.06,0),(1.02,.16,1.66),'#1c1d22',bev=.09,w=.02); o=B((0,-.035,.18),(.84,.02,1.10),'#ffffff',bev=.03,w=0); setm(o,mm); o=B((0,-.035,-.60),(.84,.02,.32),'#ffffff',bev=.03,w=0); setm(o,mm); rod((-.2,.12,-.7),(-.25,.5,-2.3),.05,'#1c1d22',w=.012); rod((.2,.12,-.7),(.25,.5,-2.3),.05,'#1c1d22',w=.012); text('OBJECTS IN MIRROR',(0,-.055,-.27),.055,'#e8e8f0'); text('WILL NOT STOP',(0,-.055,-.33),.055,'#e8e8f0')
    g_=grp(fr,(0,0,0),0,1); g_.location=M0; g_.rotation_euler=q
    # lane behind the camera
    ribbon([(-3.1,-8),(-3.1,-90)],.15,flat('#e9e7e2'),.006); [ribbon([(3.1,-6-i*6),(3.1,-9-i*6)],.15,flat('#e9e7e2'),.006) for i in range(12)]; B((0,-100,-.1),(60,130,.2),'#a09586',bev=0,w=0); S.objects[-1].data.materials[0]=tarmac(N,cols=('#6a6568','#767073','#827b7c') if N else('#93897b','#a09586','#ab9f90')); hills(N,9,(1,-1)); [oak(R(12,22)*s,-14-i*12,1.5,N) for i in range(5) for s in(-1,1)]; [B((s*5.4,-6-i*3,.5),(.4,2.9,1.0),RC if i%2 else '#e4e1da',w=.012) for i in range(24) for s in(-1,1)]
    if N: l=spot((0,-20,1),(0,0,1),900,(1,.93,.75),.7,.2); hl=[setm(ico((s*.7,0,.8),.13,'#ffffff',2,1,0,0),glow('#fff4d0',40)) for s in(-1,1)]
    look(C0,M0+Vector((-.12,0,-.10)),19)
    def f(k):
        y=-46+34*k; e.rotation_euler=(0,0,math.pi); e.location=(.2,y,0)
        if N: l.location=(.2,y+1,.9); l.rotation_euler=(Vector((.2,0,.8))-l.location).to_track_quat('-Z','Y').to_euler(); [setattr(h,'location',(.2+s*.55,y+.5,.85)) for h,s in zip(hl,(-1,1))]
    if W=='r_mis': f(.2); plate_('rmis')
    else: seqm('rmi'+sfx,f,12)
if W=='r_crew': # the whole crew under one work light
    pit2(_N,_N); rod((2.9,3.2,0),(2.9,3.2,3.4),.05,'#5a5e68',w=.012); B((2.9,3.05,3.5),(.9,.2,.5),'#33363e',w=.012); setm(B((2.9,2.94,3.5),(.76,.03,.38),'#ffffff',w=0),glow('#fff2d0',26)); lamp((2.6,2.2,3.3),260,(1,.88,.62),.5); lamp((-2,-4,2.6),60,WARM,1)
    for i,(x,y) in enumerate(((-2.2,2.6),(2.2,2.7),(-2.35,6.2),(2.35,6.2))): cyl((x,y,.42),.42,.36,'#26262a',(0,H,0),w=.014,bev=.07,v=40,noise=3); tor((x-.19,y,.42),.30,.02,YE,(0,H,0),w=0)
    ribbon([(-3.6,.6),(-2.6,.2),(-1.4,.9),(0,.5),(1.4,1.2),(2.4,.6),(3.4,1.4)],.09,flat('#c02432'),.03); look((-.15,-4.6,.95),(.05,4,1.55),25); [mark('c%d'%i,p) for i,p in enumerate(((-2.0,1.4,0),(-1.25,2.5,0),(-.45,3.3,0),(.45,3.3,0),(1.25,2.5,0),(2.0,1.4,0)))]; mark('man',(0,-.2,0)); plate_('rcr'+sfx)
if W=='r_sd': # side on: the nose slides up to the jack
    pit2(_N,_N,1); e=mancar(Z,(0,0,0),-H); look((-2.3,-3.9,.62),(-.55,4,1.55),24); lamp((-2,-4.0,2.6),80 if _N else 30,WARM if _N else(1,.95,.88),1)
    def f(k): x=-.55+7.5*(1-k)**2; e.location=(x,.6,0); mark('man',(-1.65,.35,0)); mark('nose',(x-.3,.6,.34))
    seqm('rsd'+sfx,f,16)
if W=='r_nose': # one inch
    pit2(_N,_N); e=mancar(Z); e.location=(.10,.0,0); look((-1.35,-2.35,.62),(.42,.9,.80),27); lamp((-1.8,-3.0,2.0),50 if _N else 20,WARM if _N else(1,.95,.88),.7); mark('man',(-.10,-1.0,0)); mark('nose',(.10,-.3,.48)); plate_('rno'+sfx,kids(e))
if W=='r_fin': # finish line, dead centre
    pit2(_N,_N,0); e=mancar(Z); e.location=(.25,1.2,0); e2=mancar(Z); e2.location=(-1.9,17,0); [B((-4.4+i*.6,-.9+j*.6,.012),(.6,.6,.012),'#f2efe8' if (i+j)%2 else '#1c1b1f',w=0,bev=0) for i in range(16) for j in range(3)]
    rod((-4.4,3.4,0),(-4.4,3.4,6.0),.13,'#5a5e68',w=.014); rod((5.2,3.4,0),(5.2,3.4,6.0),.13,'#5a5e68',w=.014); B((.4,3.4,5.6),(10.0,.3,1.1),'#1c1d22',w=.014); text('FINISH',(.4,3.22,5.6),.85,WT); [setm(cyl((-3.4+k*.42,3.22,4.95),.10,.05,'#ffffff',(H,0,0),w=0),glow('#ffb02e',7)) for k in range(18)]
    lamp((-2.8,-4.6,3),100 if _N else 50,WARM if _N else(1,.95,.88),1); lamp((.4,2.6,4.6),120,WARM,.6); look((-.10,-4.9,.82),(.05,4,2.0),24); mark('flag',(-1.75,-.6,0)); plate_('rfi'+sfx,kids(e))
if W=='r_pod': # podium from below
    sky2(_N); light(_N,-30); puffy(_N,((-24,190,16,8),(38,200,14,7))); B((0,4,-.1),(60,40,.2),'#8a8278',w=0); S.objects[-1].data.materials[0]=tarmac(0,cols=('#6a6568','#767073','#827b7c') if _N else ('#93897b','#a09586','#ab9f90')); B((0,6.4,3.0),(8.6,.3,5.0),'#1e2a52',w=.016); [rod((s*4.4,6.4,0),(s*4.4,6.4,6.4),.12,'#8a8e98',w=.012) for s in(-1,1)]; rod((-4.6,6.2,6.3),(4.6,6.2,6.3),.10,'#8a8e98',w=.012); [text(t,(x,6.22,z),.62,c) for t,x,z,c in(('GARY GP',0,4.6,YE),('ZOOM',-2.7,3.4,WT),('TURBO',2.7,3.4,WT),('GARY GP',-2.7,2.0,YE),('ZOOM',2.7,2.0,WT))]
    for k in range(6): B((-3.5+k*1.4,5.9,6.0),(.5,.3,.4),'#26262a',w=.012); setm(cyl((-3.5+k*1.4,5.72,5.95),.17,.06,'#ffffff',(H,0,0),w=0),glow('#fff0c8',22 if _N else 4))
    for x,h,n,c in((0,1.5,'1',YE),(-2.1,.95,'2','#c8ccd4'),(2.1,.6,'3','#d88a4a')): B((x,3.6,h/2),(2.05,1.8,h),'#efece4',w=.016,bev=.04); B((x,2.68,h/2),(1.7,.04,h*.72),c,w=.010); text(n,(x,2.64,h/2),h*.55,'#1e2a52')
    lamp((-1.4,.2,4.4),170 if _N else 90,(1,.88,.66),1.0); lamp((0,5.2,4.6),60,WARM,.6); look((-.9,-2.0,.95),(.05,4.4,2.55),24); [mark('p%d'%i,(x,3.2,h)) for i,(x,h) in enumerate(((0,1.5),(-2.1,.95),(2.1,.6)))]; mark('g',(-1.2,1.2,0)); mark('g2',(1.4,1.2,0)); plate_('rpo'+sfx)

# ===== carrier
def station(N=0,x=-3.9,y=1.2): # landing officer's post: console, screens, wind screen, lamp, mug
    P=setm; dk='#4a4f5a'; md='#6a707c'; yl='#f2b92c'
    B((x-.95,y,.60),(1.3,1.0,1.20),dk,w=.016,bev=.05); B((x-.95,y-.52,.62),(1.16,.03,.92),md,w=.010); text('LSO 07',(x-.95,y-.55,.72),.30,'#f4efe4'); [B((x-1.45+k*.125,y-.545,.28),(.07,.02,.16),yl if k%2==0 else '#1c1b1f',w=0,rot=(0,.5,0)) for k in range(9)]; [cyl((x-.95+a*.52,y-.54,.62+b*.40),.025,.03,'#c8ccd4',(H,0,0),w=.004,v=10) for a in(-1,1) for b in(-1,1)]
    B((x-.95,y-.12,1.27),(1.36,.86,.09),md,rot=(.24,0,0),bev=.03,w=.012)
    for k,(a,c) in enumerate(((-1.38,'#1f6a5a'),(-.72,'#7a4a12'))): 
        B((x+a,y+.32,1.72),(.62,.14,.52),dk,w=.014,bev=.04,rot=(-.10,0,.12-.2*k)); P(B((x+a+.0,y+.235,1.72),(.50,.02,.38),'#ffffff',w=.004,rot=(-.10,0,.12-.2*k)),glow(c,1.5)); g_=glow(('#7affc0','#ffc86a')[k],4); P(rod((x+a-.22,y+.215,1.72),(x+a+.22,y+.215,1.72),.004,'#ffffff',w=0),g_); P(rod((x+a,y+.215,1.56),(x+a,y+.215,1.88),.004,'#ffffff',w=0),g_); P(rod((x+a-.2,y+.21,1.86),(x+a+.16,y+.21,1.62),.008,'#ffffff',w=0),g_); P(ico((x+a-.05,y+.205,1.765),.028,'#ffffff',2,1,0,0),glow('#ffffff',5))
    cyl((x-.52,y-.26,1.33),.10,.06,yl,(.24,0,0),w=.008); P(cyl((x-.52,y-.275,1.38),.075,.07,'#e8202a',(.24,0,0),w=.008,bev=.02),glow('#e8202a',.5)); [cyl((x-1.45+k*.11,y-.30,1.33),.026,.05,('#5ad08a',yl,'#5ab0f0','#e8e4dc','#e8e4dc')[k],(.24,0,0),w=.004) for k in range(5)]; [rod((x-1.42+k*.12,y-.10,1.34),(x-1.42+k*.12,y-.12,1.45),.014,'#c8ccd4',w=.004) for k in range(5)]
    cyl((x-.38,y+.05,1.42),.075,.17,'#2f6fd0',w=.010); tor((x-.29,y+.05,1.42),.045,.014,'#2f6fd0',(H,0,0),w=.005); B((x-.80,y-.36,1.345),(.26,.20,.015),'#f4efe4',w=.005,rot=(.24,0,.2))
    # wind screen frame behind, coiled hose, fire bottle, stool
    for k in range(4): rod((x-1.75+k*1.0,y+1.15,0),(x-1.75+k*1.0,y+1.15,2.5),.045,yl,w=.012)
    [rod((x-1.75,y+1.15,z),(x+1.25,y+1.15,z),.04,yl,w=.012) for z in(.9,2.5)]; gl=mat('#a8d0e8',.05,.0); gm=bpy.data.materials.new('gg'); gm.use_nodes=True; b=gm.node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value=.16; b.inputs['Base Color'].default_value=lin('#bfe0f4'); b.inputs['Roughness'].default_value=.05
    P(B((x-.25,y+1.15,1.7),(3.0,.02,1.55),'#ffffff',w=0),gm); [B((x-1.25+k*1.0,y+1.13,.45),(.94,.05,.84),'#e8e2d4' if k%2 else RC,w=.012) for k in range(3)]
    cyl((x+1.05,y+.55,.42),.15,.80,RC,w=.012,bev=.05); cyl((x+1.05,y+.55,.88),.05,.14,'#26262a',w=.008); [tor((x-2.0,y-.35,.05+k*.055),.30,.03,'#26262a',w=.006) for k in range(3)]
    rod((x-1.62,y+.45,1.2),(x-1.62,y+.45,2.35),.03,dk,w=.008); rod((x-1.62,y+.45,2.35),(x-1.15,y+.1,2.45),.03,dk,w=.008); cyl((x-1.12,y+.08,2.40),.15,.16,dk,r2=.06,w=.010); P(ico((x-1.12,y+.08,2.33),.07,'#ffffff',2,1,0,0),glow('#ffcf80',18 if N else 3)); lamp((x-1.05,y-.05,2.2),26 if N else 6,WARM,.12)
def board(x=0,y=8,z=2.4,red=0,s=1.0): # big landing light board on a frame, dead square to camera
    B((x,y,z),(5.0*s,.30,2.3*s),'#1c1b1f',w=.02,bev=.08); c=('#ffb02e','#ff2a1c')[red]; E_=glow(c,7); off=glow('#3a2a18',.2)
    for k in range(9): setm(cyl((x+(k-4)*.42*s,y-.17,z),.13*s,.06,'#ffffff',(H,0,0),w=0,v=26),E_)
    for sd in(-1,1):
        for k in range(1,4): [setm(cyl((x+sd*(2.1*s-k*.36*s),y-.17,z+q*k*.27*s),.13*s,.06,'#ffffff',(H,0,0),w=0,v=26),E_) for q in(-1,1)]
    B((x,y+.1,z-1.75*s),(4.6*s,.24,.72*s),'#1c1b1f',w=.016,bev=.04); n=12
    for k in range(n): B((x+(k-(n-1)/2)*.38*s,y-.04,z-1.75*s),(.17*s,.03,.80*s),'#f2b92c',w=0,rot=(0,(.7 if k<n/2 else -.7),0),bev=0) 
    [rod((x+q*2.0*s,y+.2,0),(x+q*2.0*s,y+.2,z),.09,'#5a5e68',w=.014) for q in(-1,1)]; [rod((x+q*2.0*s,y+.2,z-.9),(x+q*2.9*s,y+1.6,0),.06,'#5a5e68',w=.012) for q in(-1,1)]; [setm(cyl((x+q*2.12*s,y-.06,z-1.75*s+j*.20),.12*s,.06,'#ffffff',(H,0,0),w=.006),glow('#ff3a24',7)) for q in(-1,1) for j in(-1,1)]
    cc=(1,.62,.22) if not red else (1,.10,.05); l=bpy.data.lights.new('ar','AREA'); l.energy=900; l.color=cc; l.shape='RECTANGLE'; l.size=5*s; l.size_y=1.6; o=bpy.data.objects.new('ar',l); S.collection.objects.link(o); o.location=(x,y-.6,z-.3); o.location=(x,y-1.0,z-.9); o.rotation_euler=(-.75,0,0)
def jl(e): return None
if W=='k_in': # jet lands straight at the lens, him at the edge
    ship2('night' if _N else 'day',0); e=grp(lambda:jet2(gear=not _N,burn=_N),(0,0,0),0,1.08); look((-.35,-5.0,1.05),(.0,4,2.15),24); lamp((-3.0,-4.6,2.8),110 if _N else 35,WARM if _N else(1,.95,.88),1); station(_N,-4.4,3.4)
    if _N: lamp((-1.5,-1.5,3.6),130,(.8,.88,1),1.0)
    if _N: l=spot((1,0,2),(0,-9,0),500,(1,.95,.82),.9,.3)
    def f(k):
        if _N: y=2.2+52*(1-k)**1.4; z=JZ*1.08+.30+4.5*(1-k)**1.2; x=.95+.9*math.sin(k*6)*(1-k); jt(e,x,y,z,-.12,.10*math.sin(k*8)*(1-k*.7)); l.location=(x,y-.8,z-.5); l.rotation_euler=(Vector((x*.4,y-11,-.4))-l.location).to_track_quat('-Z','Y').to_euler()
        else: y=1.7+34*(1-k)**1.7; z=JZ*1.08+6.0*(1-k)**1.25; x=.95; jt(e,x,y,z,-.12*(1-k)**.4,.05*math.sin(k*8)*(1-k))
        mark('man',(-1.75,-.6,0)); mark('wh',(x+1.65,y+7.6,0)); mark('wl',(x-1.65,y+7.6,0)); mark('nw',(x,y+2.2,0)); mark('lt',(x,y+1.0,z-.42) if _N else (x,y+2.1,z-.9))
    seqm('kin'+sfx,f,22)
if W=='k_st': # him at his post
    ship2('night' if _N else 'day',1); station(_N,-3.0,1.2); lamp((-2.6,-3.2,2.8),42 if _N else 40,(.75,.85,1) if _N else(1,.95,.88),.8)
    if _N: lamp((-3.6,.4,2.3),40,WARM,.3)
    look((-2.75,-2.75,1.62),(-2.35,3.6,1.62),22); mark('man',(-2.05,.75,0)); plate_('kst'+sfx)
if W=='k_ck': # tiny ship through the cockpit glass
    ship2('night' if _N else 'day',1)
    def ckp():
        dk='#2a2d36'; B((0,1.5,-.62),(1.5,.9,.7),dk,bev=.12,w=.010); [(B((x,1.03,-.40),(.42,.03,.32),'#14161c',bev=.03,w=.006),setm(B((x,1.01,-.40),(.35,.01,.25),'#ffffff',w=0),glow(c,.9))) for x,c in((-.48,'#1f6a5a'),(0,'#1a4a80'),(.48,'#7a4a12'))]; [setm(rod((-.62+k*.06,1.0,-.42+.05*math.sin(k)),(-.56+k*.06,1.0,-.42+.05*math.sin(k+1)),.006,'#ffffff',w=0),glow('#7affc0',3)) for k in range(5)]; [setm(rod((.36+k*.06,1.0,-.40+.04*math.cos(k*2)),(.42+k*.06,1.0,-.40+.04*math.cos(k*2+2)),.006,'#ffffff',w=0),glow('#ffc86a',3)) for k in range(4)]
        [B((-.66+k*.11,1.05,-.66),(.07,.02,.05),'#6a707c',w=.003) for k in range(13)]; [rod((s*.22,1.2,-.28),(s*.20,1.1,.12),.018,'#4a4f5a',w=.006) for s in(-1,1)]; rod((-.20,1.1,.12),(.20,1.1,.12),.014,'#4a4f5a',w=.004)
        gg=glow('#7affc0',4); [setm(rod(a,b,.0032,'#ffffff',w=0),gg) for a,b in(((-.13,1.1,-.02),(-.05,1.1,-.02)),((.05,1.1,-.02),(.13,1.1,-.02)),((-.16,1.1,.06),(-.16,1.1,-.13)),((.16,1.1,.06),(.16,1.1,-.13)))]
        L=[(1.02*math.cos(a),1.35-.25*math.sin(a),-.35+1.12*math.sin(a)) for a in [i*math.pi/16 for i in range(17)]]; [rod(a,b,.055,'#4a4f5a',w=.012) for a,b in zip(L,L[1:])]; [B((s*1.05,.6,-.45),(.30,2.4,.30),dk,bev=.08,w=.010) for s in(-1,1)]
        rod((0,.85,-.75),(0,.95,-.50),.035,'#17171f',w=.006); ico((0,.96,-.46),.075,'#5a6a3a',3,1.2,.008,0); [ico((s*.03,.90,-.455),.02,RC,2,1,.003,0) for s in(1,)]; ico((-.80,.8,-.25),.075,'#5a6a3a',3,1.1,.008,0); lamp((0,.4,.5),8 if _N else 2.5,WARM if _N else(1,.95,.88),.2)
    c_=grp(ckp,(0,0,0),0,1)
    def f(k): y=-250+190*k; z=60-46*k; X=6*(1-k); look((X,y,z),(2.5,40,-3),20); q=cam.rotation_euler; c_.location=(X,y,z); c_.rotation_euler=(q.x-H,0,q.z+.02*math.sin(k*9)); mark('ship',(2.5,30,2))
    seqm('kck'+sfx,f,12)
if W in('k_btn','k_btr'): # the button
    red=W[-1]=='r'; ship2('night' if _N else 'day',1); station(_N,-3.0,1.2); lamp((-3.4,-.3,2.6),14,(1,.2,.12) if red else WARM if _N else(1,.95,.88),.3)
    if red: lamp((-3.4,.7,1.75),16,(1,.12,.06),.1); lamp((-1,4,3),260,(1,.10,.05),.5)
    look((-3.18,-.18,2.02),(-3.62,1.75,1.12),22); mark('btn',(-3.52,.915,1.40)); plate_(('kbr' if red else 'kbt')+sfx)
if W=='k_hook': # hook bites the wire
    ship2('night' if _N else 'day',0); e=grp(lambda:jet2(),(0,0,0),0,1.0); jt(e,2.2,-10.85,JZ+.05,0); lamp((-3,1.4,2.6),50 if not _N else 120,(1,.95,.88) if not _N else WARM,.8); [rod((-3.9,.5,.1),(2.2,.62,.14),.045,'#5a5e68',w=.010),rod((2.2,.62,.14),(8.2,.5,.1),.045,'#5a5e68',w=.010)]; look((.75,2.9,.42),(2.35,-.6,.95),23); mark('hook',(2.2,.6,.1)); plate_('khk'+sfx)
if W=='k_wr': # full side view, stopping on the wire
    ship2('night' if _N else 'day',0); e=grp(lambda:jet2(),(0,0,0),0,1.0); look((-5.6,-3.6,.95),(1.5,4.6,1.85),21); lamp((-5,-2,3),260 if _N else 90,WARM if _N else(1,.95,.88),1)
    def f(k): y=11-10.5*(1-(1-k)**2); jt(e,2.4,y,JZ+.45*(1-k)**2,-.09*(1-k)); mark('hook',(2.4,y+11.4,.05)); mark('wh',(.9,y+7.3,0)); mark('man',(-3.5,-.6,0))
    seqm('kwr'+sfx,f,12)
if W=='k_rear': # from behind, dead centre: two engines
    ship2('night' if _N else 'day',1); e=grp(lambda:jet2(1,1,1,_N),(0,0,0),0,1.0); jt(e,.1,0,JZ,0,0,math.pi); e.location=(.1,12.0+1.6,JZ); look((.05,-3.6,1.0),(.08,6,2.0),24); lamp((-2.6,-3,3),110 if _N else 40,WARM if _N else(1,.95,.88),1); mark('man',(-1.9,.4,0)); plate_('kre'+sfx)
if W in('k_bd','k_bdr'): # light board dead centre, amber then red
    ship2('night',0); board(.15,3.4,2.70,W[-1]=='r',.92); lamp((-2,-4,3),20,(.7,.8,1),1); look((.10,-4.4,1.05),(.12,4,2.25),25); mark('b',(.15,3.4,2.75)); plate_('kb'+('r' if W[-1]=='r' else 'a'))
if W=='k_pil': # pilot over the nose of the jet, cockpit lit warm
    ship2('night' if _N else 'day',0); e=grp(lambda:jet2(1,1,0),(0,0,0),0,1.0); bpy.context.view_layer.update()
    for o in kids(e):
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('#2a4a78'): o.hide_render=True
        elif o.type=='MESH' and (lambda c:c.z>.45 and 1.9<c.y<3.6 and abs(c.x)<.5)(ctr(o)) and max(o.dimensions)<.4: o.hide_render=True
    jt(e,0,0,6); T=6; m0=snap()
    B((0,3.66,T+.86),(.56,.16,.92),'#6a4a36',bev=.07,w=.012); B((0,3.54,T+1.18),(.40,.12,.26),'#8a5a3a',bev=.06,w=.010); B((0,3.9,T+.7),(.95,.3,.5),'#3a3d46',bev=.05,w=.01); [rod((s*.18,3.56,T+.5),(s*.14,3.56,T+1.1),.03,'#d8b050',w=.006) for s in(-1,1)]; [B((s*.46,3.2,T+.52),(.14,.9,.16),'#3a3d46',bev=.03,w=.008) for s in(-1,1)]
    m1=snap(); prism([(1.72,T+.32),(1.80,T+.50),(2.15,T+.70),(2.45,T+.70),(2.45,T+.32)],-.44,.44,'#2a2d36',bev=.05,w=.014); setm(B((-.0,2.47,T+.62),(.56,.02,.12),'#ffffff',w=0),glow('#ffb84a',2)); [prism([(2.1,T+.38),(2.1,T+.60),(3.8,T+.68),(3.8,T+.38)],s*.45,s*.60,'#8a94a8',bev=.04,w=.014) for s in(-1,1)]; cyl((.30,2.35,T+.78),.055,.15,'#2f6fd0',w=.008)
    text('VIPER 07',(-.02,1.28,T+.40),.16,'#f4efe4',(.18,0,0)); [B((s*.30,1.35,T+.30),(.04,.5,.02),RC,w=0,rot=(.2,s*.6,0)) for s in(-1,1)]
    L=[(.66*math.cos(a),3.42+.10*math.sin(a),T+.62+1.05*math.sin(a)) for a in [i*math.pi/18 for i in range(19)]]; [rod(a,b,.045,'#8a94a8',w=.014) for a,b in zip(L,L[1:])]; L=[(.62*math.cos(a),4.4,T+.55+.95*math.sin(a)) for a in [i*math.pi/18 for i in range(19)]]; [rod(a,b,.04,'#8a94a8',w=.012) for a,b in zip(L,L[1:])]; rod((0,3.5,T+1.67),(0,4.4,T+1.5),.04,'#8a94a8',w=.012)
    fr={o for o in snap()-m1 if ctr(o).y<3.2}|{o for o in kids(e) if o.type in('MESH','FONT') and ctr(o).y<2.0 and not o.hide_render}
    lamp((-.40,2.3,T+1.25),12 if _N else 5,WARM,.15); lamp((.42,3.2,T+1.35),6 if _N else 2,WARM,.1); lamp((-1.4,.2,T+2.2),46 if _N else 60,(.78,.87,1) if _N else(1,.95,.88),.6); look((-.55,.10,T+1.30),(.05,3.0,T+1.00),27); mark('pil',(0,2.95,T+.42)); mark('hd',(0,2.95,T+1.02))
    hid=[o for o in S.objects if o.hide_render]; RS(); save('kpl'+sfx); shoot('kpl'+sfx,False,hid); shoot('kpl'+sfx+'_f',True,hid+[o for o in S.objects if o not in fr and o.type not in('LIGHT','CAMERA')])
if W=='k_net': # the net off the edge
    ship2('night',1); lamp((-8.4,-1.6,2.8),70,(.75,.85,1),.8); lamp((-6.9,3,1.6),60,WARM,.5); look((-10.2,-3.4,2.0),(-6.7,3.2,-.35),21); mark('man',(-7.6,1.0,-.1)); mark('edge',(-6.2,1.0,0)); plate_('knen')
if W=='k_ov': # the jet right over him
    ship2('night',1); e=grp(lambda:jet2(0,1,0,1),(0,0,0),0,1.0); look((-7.4,-3.2,.35),(-1.2,5.2,4.3),18); lamp((-6.6,-2.6,1.6),18,WARM,.4); fl=lamp; q=bpy.data.objects.new('q',bpy.data.lights.new('q','POINT')); S.collection.objects.link(q); q.data.energy=600; q.data.color=(1,.88,.66); q.data.shadow_soft_size=1
    def f(k): y=15-34*k; jt(e,-2.7,y,3.7+2.2*k*k,-.15,-.14); q.location=(-5.6,y+3,1.4); mark('man',(-6.9,-.6,.0))
    seqm('kov',f,40)
if W in('k_g0','k_g1'): # belly: no wheels, then wheels
    ship2('night',0); e=grp(lambda:jet2(W=='k_g1',1,0),(0,0,0),0,1.0); jt(e,0,0,6.2,-.08,.10); lamp((-2.6,-1.0,3.4),190,WARM,.9); lamp((2.6,4,3.2),90,(.7,.82,1),.8); look((-1.9,-1.9,3.75),(.35,4.4,5.75),20); plate_('kg'+W[-1])
if W=='k_pk': # parked, his ladder down, side of the jet fills the frame
    ship2('day',1); e=grp(lambda:jet2(1,0,0),(0,0,0),0,1.0); jt(e,1.35,-1.4,JZ,0,0,.0); lamp((-3,-4,3),70,(1,.95,.88),1.2); look((-3.35,-2.9,1.22),(.55,2.6,1.78),21)
    [rod((.25,y-1.0,0),(.70,y-.9,2.3),.035,'#f2b92c',w=.010) for y in(2.9,3.3)]; [rod((.27+k*.075,1.9+.02*k,.35+k*.36),(.27+k*.075,2.3+.02*k,.35+k*.36),.025,'#f2b92c',w=.007) for k in range(6)]; mark('man',(-2.05,.1,0)); mark('pil',(-.75,.35,0)); mark('lad',(.05,1.9,0)); plate_('kpk')
