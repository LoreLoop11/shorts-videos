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
_N=0; sfx='d'
def headl(e,): # warm running lights so the car reads at night
    if _N: [setm(ico((s*.62,-.02,.62),.06,'#ffffff',2,1,.004,0),glow('#fff2c8',30)) for s in(-1,1)]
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
