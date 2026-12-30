# oil field sets
_f3=__file__.rsplit('/',1)[0]+'/bw2.py'; _s3=open(_f3).read(); __file__=_f3; exec(_s3.split("if W in('plankx','plankb'):")[0])
random.seed(11)
def gmat(a,b,c,sc=.5,rip=0,bump=.35):
    m=bpy.data.materials.new('gr'); m.use_nodes=True; q=m.node_tree; L=q.links.new; p=q.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=.92; ge=q.nodes.new('ShaderNodeNewGeometry')
    n=q.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.62; L(ge.outputs['Position'],n.inputs[0]); r=q.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=lin(a); e[1].position=.64; e[1].color=lin(c); k=e.new(.5); k.color=lin(b); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color'])
    f=q.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=6; f.inputs['Detail'].default_value=9; L(ge.outputs['Position'],f.inputs[0]); bp=q.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.12
    if rip:
        w=q.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=rip; w.inputs['Distortion'].default_value=5; w.inputs['Detail'].default_value=2; w.inputs['Detail Scale'].default_value=.6; w.bands_direction='Y'; L(ge.outputs['Position'],w.inputs[0]); ad=q.nodes.new('ShaderNodeMath'); ad.inputs[1].default_value=0; L(w.outputs[1],ad.inputs[0]); L(f.outputs[0],ad.inputs[1]); L(ad.outputs[0],bp.inputs['Height'])
    else: L(f.outputs[0],bp.inputs['Height'])
    L(bp.outputs[0],p.inputs['Normal']); return m
def ground(f=None,x0=-30,x1=30,y0=-8,y1=60,n=150,m=None,a=.16):
    v=[(x0+(x1-x0)*i/(n-1),y0+(y1-y0)*j/(n-1)) for j in range(n) for i in range(n)]
    v=[(x,y,a*nz.noise(Vector((x*.25,y*.25,3)))+.05*nz.noise(Vector((x*1.2,y*1.2,9)))+(f(x,y) if f else 0)) for x,y in v]
    return mesh('gd',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],m or gmat('#a8623c','#d8945a','#eab878'),0,None,True)
def mesa(x,y,r,h,sd=1,c=('#a8502f','#c86a40','#8a3f30','#d88a58')):
    n=46; Z=[(0,1.45),(.12,1.28),(.3,1.12),(.42,1.0),(.6,.97),(.62,.90),(.8,.88),(.82,.82),(1,.80)]
    for k in range(len(Z)-1):
        v=[]
        for z,s in(Z[k],Z[k+1]):
            for i in range(n): a=i/n*6.283; q=r*s*(1+.20*nz.noise(Vector((math.cos(a)*2,math.sin(a)*2,sd)))+.07*nz.noise(Vector((math.cos(a)*9,math.sin(a)*9,sd+z*.6)))); v.append((x+math.cos(a)*q,y+math.sin(a)*q*.8,z*h-.3))
        mesh('ms',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat(c[k%4],.95,0,.5),.05 if k>2 else 0)
    mesh('mt',[(x,y,h-.3)]+v[n:],[(0,i+1,(i+1)%n+1) for i in range(n)],mat('#e8a870',.95,0,.5),0)
def jackp(x,y,rz=0,s=1,c='#d8453e',tilt=.2):
    def f():
        B((0,0,.12),(4.4,1.1,.24),'#8a90a8',noise=2); [rod((q*.6,p*.42,.2),(0,p*.12,2.9),.09,c,w=.016) for q in(-1.2,1.2) for p in(-1,1)]; rod((-.4,-.3,1.4),(.4,-.3,1.4),.05,c); rod((-.4,.3,1.4),(.4,.3,1.4),.05,c)
        def beam():
            B((-.1,0,0),(4.2,.26,.36),c,w=.018,noise=1); B((2.15,0,-.1),(.42,.3,1.35),c,bev=.1,w=.02,noise=1); [B((-.1+k*.8,-.14,0),(.05,.03,.3),shade(c,.7),w=0) for k in range(-2,3)]
        grp(beam,(0,0,3.05),0,1,0,tilt); rod((2.3,0,2.3-tilt*2),(2.3,0,.3),.025,'#33304a'); cyl((2.3,0,.4),.14,.8,'#8a90a8'); B((2.3,0,.75),(.5,.2,.16),'#e8b03a')
        B((-1.75,0,.75),(.8,.7,.8),'#5a6484',w=.016); [cyl((-1.75,q*.48,1.05),.55,.16,'#33304a',(H,0,0)) for q in(-1,1)]; [rod((-1.75,q*.6,1.05),(-1.95,q*.3,3.0+tilt*1.7),.055,'#e8b03a') for q in(-1,1)]; [B((-1.45,q*.6,.7),(.9,.14,.6),'#e8b03a',bev=.08) for q in(-1,1)]
    grp(f,(x,y,0),rz,s)
def tank(x,y,r=1.3,h=2.2,c='#dfe4f0',z=0):
    cyl((x,y,z+h/2),r,h,c,v=32,w=.022,noise=.8); [tor((x,y,z+k*h),r*1.005,.035,shade(c,.8),w=.006) for k in(.03,.33,.66,.98)]; cyl((x,y,z+h+.16),r*1.02,.32,shade(c,.92),r2=.12,v=32,w=.02)
    [rod((x+q-.4*r,y-r*.98,z),(x+q-.4*r,y-r*.98,z+h+.3),.025,'#33304a') for q in(-.14,.14)]; [rod((x-.14-.4*r,y-r*.98,z+.2+i*.22),(x+.14-.4*r,y-r*.98,z+.2+i*.22),.018,'#33304a',w=0) for i in range(int(h/.22))]; B((x+.35*r,y-r*.97,z+h*.55),(.7*r,.05,.24),'#d8404a',w=.01)
def derrick(x,y,h=9,s=1,rz=0,rx=0,ry=0,c='#8a5634',steel=0,z=0):
    c='#6a7494' if steel else c
    def f():
        w0,w1=1.35,.35; n=7; P=lambda q,p,k:Vector((q*mix(w0,w1,k),p*mix(w0,w1,k),k*h))
        for q in(-1,1):
            for p in(-1,1): rod(P(q,p,0),P(q,p,1),.10,c,w=.018,noise=2)
        for i in range(n):
            a,b=i/n,(i+1)/n
            for (q,p),(q2,p2) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): rod(P(q,p,b),P(q2,p2,b),.055,WD(c),w=.012,noise=2); rod(P(q,p,a),P(q2,p2,b),.04,WD(c),w=.01,noise=2); rod(P(q2,p2,a),P(q,p,b),.04,WD(c),w=.01,noise=2)
        B((0,0,h+.05),(1.2,1.2,.14),shade(c,.8)); cyl((0,0,h+.35),.28,.12,'#e8b03a',(H,0,0)); B((0,0,.5),(3.4,3.4,.16),WD('#a8683c'),noise=3); [rod((.1*q,0,h),(.1*q,0,h*.42),.018,'#33304a',w=0) for q in(-1,1)]; B((0,0,h*.40),(.36,.3,.5),'#e8b03a')
    grp(f,(x,y,z),rz,s,rx,ry)
mix=lambda a,b,t:a+(b-a)*t
def wheel(x,y,z,r=.45,w_=.3): cyl((x,y,z),r,w_,'#26222e',(0,H,0),w=.018); cyl((x,y,z),r*.55,w_+.04,'#c8ccdc',(0,H,0),w=.01); cyl((x,y,z),r*.2,w_+.08,'#e8b03a',(0,H,0),w=.008)
def ftruck(x,y,rz=0,s=1): # old fire truck, nose at -y
    def f():
        c='#d8323c'; B((0,.6,.95),(1.7,3.6,.9),c,noise=1,w=.022,bev=.08); B((0,-1.9,1.0),(1.5,1.4,.85),c,noise=1,w=.022,bev=.14); B((0,-1.05,1.65),(1.6,.9,1.0),c,noise=1,w=.022,bev=.1); setm(B((0,-1.53,1.8),(1.3,.06,.6),'#8fc8f0'),mat('#8fc8f0',.1,.2)); [setm(B((q*.81,-1.05,1.8),(.05,.6,.5),'#8fc8f0'),mat('#8fc8f0',.1,.2)) for q in(-1,1)]
        B((0,-2.62,.95),(1.0,.1,.62),'#d8dcec',w=.014); [B((k*.2,-2.68,.95),(.05,.05,.56),'#5a6484',w=0) for k in(-2,-1,0,1,2)]; [setm(cyl((q*.62,-2.66,1.05),.17,.14,'#fff0b0',(H,0,0)),glow('#ffe48a',2)) for q in(-1,1)]; B((0,-2.75,.5),(1.8,.16,.18),'#d8dcec')
        [wheel(q*.86,k,.45) for q in(-1,1) for k in(-1.95,1.5)]; [B((q*.88,.6,1.0),(.05,3.2,.16),'#ffd23a',w=.006) for q in(-1,1)]; setm(ico((0,-1.05,2.3),.17,'#ff5a4a',2,1),glow('#ff4a3a',4))
        [rod((q*.3,-.7,1.95),(q*.3,2.8,1.95),.045,'#c8a070') for q in(-1,1)]; [rod((-.3,-.4+i*.36,1.95),(.3,-.4+i*.36,1.95),.03,'#c8a070',w=.006) for i in range(9)]; [tor((.98,.5+k,1.05),.32,.07,'#e8d8b0',(0,H,0)) for k in(0,)]; tor((-.98,.6,1.05),.32,.07,'#e8d8b0',(0,H,0)); B((0,2.45,.7),(1.8,.4,.14),'#d8dcec')
    grp(f,(x,y,0),rz,s)
def dozer(x,y,rz=0,s=1,boom=1): # yellow bulldozer with a long arm and a heat shield, nose at -y
    def f():
        c='#f0a828'; [B((q*.85,0,.5),(.42,3.0,.9),'#33304a',bev=.3,w=.02) for q in(-1,1)]; [cyl((q*1.08,k,.45),.26,.08,'#8a90a8',(0,H,0)) for q in(-1,1) for k in(-1,-.35,.35,1)]
        [B((q*.85,-1.3+i*.26,.97),(.46,.12,.07),'#5a6484',w=.006) for q in(-1,1) for i in range(11)]
        B((0,-.5,1.15),(1.15,1.9,.85),c,noise=1,bev=.1,w=.022); B((0,-1.48,1.15),(.95,.08,.7),'#33304a'); [B((k*.18,-1.53,1.15),(.05,.04,.62),c,w=0) for k in(-2,-1,0,1,2)]; cyl((.3,-.6,1.95),.08,.8,'#33304a'); B((0,.9,1.3),(1.3,.9,1.0),c,noise=1,w=.02); B((0,.6,2.0),(1.0,.12,.5),'#33304a')
        [rod((q*.62,p,1.7),(q*.62,p,3.0),.05,'#33304a') for q in(-1,1) for p in(.45,1.35)]; B((0,.9,3.05),(1.7,1.4,.1),'#c8ccdc',noise=2,w=.018); B((0,.35,2.2),(1.6,.06,.9),'#c8ccdc',noise=2)
        B((0,-2.1,.6),(2.5,.2,1.0),c,rot=(-.18,0,0),noise=1,w=.022); B((0,-2.2,.16),(2.55,.12,.16),'#c8ccdc'); [rod((q*.9,-.3,.6),(q*.9,-2.0,.5),.08,c) for q in(-1,1)]
        if boom: [rod((q*.35,.2,1.9),(q*.08,-5.0,3.5),.07,'#5a6484',w=.016) for q in(-1,1)]; [rod((.32-.05*i,-.6*i,1.95+.18*i),(-.32+.05*i,-.6*i-.6,2.1+.18*i),.035,'#5a6484',w=.008) for i in range(8)]; rod((0,-5.0,3.5),(0,-5.0,2.7),.03,'#33304a'); cyl((0,-5.0,2.4),.28,.62,'#d8404a',noise=1)
    grp(f,(x,y,0),rz,s)
def cactus(x,y,s=1):
    c='#4a8a4a'; cyl((x,y,.9*s),.2*s,1.8*s,c,noise=2); ico((x,y,1.8*s),.2*s,c,3,1,.012,0); 
    for q,z,h in((-1,.8,.7),(1,1.05,.6)): rod((x,y,z*s),(x+q*.5*s,y,z*s+.05),.13*s,c); ico((x+q*.5*s,y,z*s+.05),.135*s,c,2,1,.01,0); rod((x+q*.5*s,y,z*s),(x+q*.5*s,y,(z+h)*s),.13*s,c); ico((x+q*.5*s,y,(z+h)*s),.13*s,c,2,1,.01,0)
def bush(x,y,s=1):
    for i in range(16): a=R(0,6.28); rod((x,y,0),(x+math.cos(a)*R(.2,.5)*s,y+math.sin(a)*R(.2,.5)*s,R(.2,.6)*s),.022*s,random.choice(('#8a8a4a','#a89a5a','#6a7a4a')),w=.007)
def stones(n,x0,x1,y0,y1,c=('#a8623c','#c8845a','#8a5040'),r=(.05,.22)): [ico((R(x0,x1),R(y0,y1),.03),R(*r),random.choice(c),2,.7,.012,.16) for i in range(n)]
def pipe(pts,r=.12,c='#8a90a8'):
    for a,b in zip(pts,pts[1:]): rod(a,b,r,c,w=.016); d=(Vector(b)-Vector(a)); 
    for p in pts: ico(p,r*1.25,shade(c,.85),2,1,.012,0)
    for a,b in zip(pts,pts[1:]):
        a,b=Vector(a),Vector(b); q=(b-a).to_track_quat('Z','Y').to_euler(); [cyl(a.lerp(b,k),r*1.7,.07,'#d8404a',q,w=.01) for k in(.2,.8)]
def well(x,y,s=1,z=0): # casing with bolted flanges, open top
    def f():
        cyl((0,0,.1),1.5,.2,'#8a8296',v=28,noise=2,w=.02); cyl((0,0,.6),.34,1.0,'#5a6484',v=24,noise=1); 
        for z in(.35,.95,1.25): cyl((0,0,z),.56,.13,'#7a86a4',v=28,w=.014); [cyl((.46*math.cos(a*.628),.46*math.sin(a*.628),z+.09),.05,.09,'#e8b03a',v=6,w=.006) for a in range(10)]
        cyl((0,0,1.6),.3,.6,'#5a6484',v=24); tor((0,0,1.9),.3,.06,'#33304a'); cyl((0,0,1.905),.27,.02,'#0c0812',w=0)
        for q in(-1,1): rod((0,0,.68),(q*1.15,0,.68),.13,'#7a86a4'); cyl((q*.75,0,.68),.27,.12,'#d8404a',(0,H,0)); tor((q*.98,-.28,.68),.24,.045,'#d8404a',(H,0,0)); rod((q*.98,-.28,.68),(q*.98,0,.68),.04,'#33304a'); rod((q*.98-.24,-.28,.68),(q*.98+.24,-.28,.68),.03,'#d8404a',w=.006); cyl((q*1.18,0,.68),.24,.1,'#7a86a4',(0,H,0))
    grp(f,(x,y,z),0,s)
def dusk(e=3.4,az=-52,st=.95): sky('#241a5c','#8a3f8a','#ff9a4a','#ff8a5a',.42,st,.17,2.0); sun(e,(70,0,az),(1,.62,.36))
SAND=lambda:gmat('#8a4a38','#c87a4c','#e8a868')
def junk(): # what is left of the rig round the well
    derrick(-7.8,17,7.2,1.05,.3,steel=1); derrick(9.5,26,9,1.1,.2)
    [rod((x,y,.1),(x+d,y+e,.2+h),.09,random.choice(('#5a4a5a','#4a4058','#6a4a4a')),w=.014) for x,y,d,e,h in((-1.4,9.5,2,.8,.9),(-2.2,8.6,1.4,-1.2,.3),(3.8,9.2,1.6,1.0,.8),(4.4,8.2,1.7,-.5,.1),(.2,12.6,2.2,1.4,1.3),(-3.0,11,1.8,.5,1.2))]
if W in('oil','oiln','oilb','oilbn','oilw','oilh'):
    lit=W in('oil','oilb','oilw','oilh'); dusk(2.6 if lit else 3.8)
    def f(x,y): return .05*max(0,abs(x)-7)*.5+ (.28*math.exp(-((x-1.5)**2+(y-10)**2)/7))
    ground(f,m=SAND()); WX,WY=1.6,10.
    mesa(-17,56,8,10,1); mesa(-4,72,7,8.5,4); mesa(20,60,10,13,7); mesa(36,70,9,9,9); mesa(-36,64,10,12,5)
    well(WX,WY,1.1,.25); junk()
    jackp(-7.2,24,.2,1.2,'#e8a02e',.22); jackp(6.6,34,-.3,1.3,'#3a8a9a',-.2); jackp(-14,34,.3,1.3,'#d8453e',.1); jackp(15.5,30,.4,1.3,'#e8a02e',-.1); derrick(-12.5,44,10,1.2); derrick(3.5,50,10,1.2); derrick(17,46,10,1.2,steel=1)
    tank(-4.6,20,1.35,2.3); tank(-3.4,23,1.2,2.0,'#e8c890'); tank(8.8,17,1.6,2.6)
    pipe([(-9,13.2,.35),(-4.5,13.2,.35),(-2.4,12.0,.35),(.3,10.1,.9)],.13); pipe([(3.0,10,.9),(5.4,11.6,.4),(12,12.4,.4)],.13)
    stones(90,-9,9,-4,14); [bush(x,y,s) for x,y,s in((-4.6,2.6,1),(4.9,3.0 if W!='oilh' else 13,1.1),(-6.4,6.5,1.2),(6.4,6.2,1),(-3.6,5.6,.7))]; cactus(-6.4,9.6,1.3); cactus(7.6,10.4,1.4); 
    barrel_(-3.9,7.4,0,.85,'#3a6ab8'); barrel_(-4.6,8.2,0,.85,'#d8453e'); barrel_(-3.0,8.2,0,.8,'#e8a02e'); crate(4.6,6.6,0,.8,rz=.4); coil(3.6,5.6,.05,.9)
    [cyl((1.2+R(-2,2)*k*.4,9-k*1.2,.05+.2*math.exp(-k*k/4)),R(.35,.8),.012,'#1c1424',w=0,rough=.5) for k in range(7) if k!=2]
    if lit: lamp((WX,WY-.6,4.5),4200,(1,.50,.16),1.6); lamp((WX,WY-1.0,1.8),700,(1,.55,.2),.7)
    if W in('oilb','oilbn'): # looking away from the well at the crew's camp
        ftruck(-3.6,2.4,2.5,1.05); 
        look((2.4,14.5,2.2),(-4.6,1,2.0),26)
    elif W=='oilw': look((-1.5,4.6,1.5),(1.75,10,3.1),27)
    elif W=='oilh': look((6.4,1.2,1.7),(-2.8,16,3.4),25)
    else: look((-.4,-5.6,2.35),(.55,6,4.0),25)
    shoot(W)
if W=='camp':
    dusk(3.0,-120); ground(m=SAND()); mesa(-16,50,8,10,2); mesa(3,66,8,9,6); mesa(19,52,9,12,8)
    ftruck(3.4,9.5,-.55,1.15); dozer(-4.2,12.0,.75,1.1); 
    def tent(): 
        v=[(-1.6,-1.8,0),(1.6,-1.8,0),(0,-1.8,2.3),(-1.6,1.8,0),(1.6,1.8,0),(0,1.8,2.3)]; mesh('tn',v,[(0,3,5,2),(1,2,5,4),(3,4,5)],mat('#e8d0a0',.9,0,1),.022); mesh('tn',[(-1.6,-1.8,0),(-.45,-1.95,0),(0,-1.8,2.3)],[(0,1,2)],mat('#d8b880',.9,0,1),.018,None); mesh('tn',[(1.6,-1.8,0),(.45,-1.95,0),(0,-1.8,2.3)],[(0,1,2)],mat('#d8b880',.9,0,1),.018,None); mesh('tn',[(-1,-.6,.02),(1,-.6,.02),(0,-.6,1.9)],[(0,1,2)],mat('#4a2a3a'),0); rod((0,-1.95,0),(0,-1.95,2.5),.05,'#7a4a2c')
    grp(tent,(-1.0,15.5,0),.2,1.3); grp(tent,(8.4,17,0),-.3,1.3); derrick(-10,24,9,1.1); derrick(10.5,30,9.5,1.1,steel=1); jackp(2.8,28,.2,1.2,'#3a8a9a',.2); tank(-8.6,18,1.4,2.3); 
    for i in range(3): crate(5.9+i*.1,6.4-i*.2,i*.82,.8,rz=.3+i*.2)
    crate(6.9,7.2,0,.85,rz=-.2); barrel_(-6.0,7.4,0,.95,'#3a6ab8'); barrel_(-6.9,8.2,0,.95,'#d8453e'); barrel_(-5.2,8.6,0,.9,'#e8a02e'); coil(-2.6,6.6,.05,.9); [bush(x,y,1.1) for x,y in((-5.4,4.2),(5.6,3.6),(1.4,12.6))]; cactus(-9,12.5,1.4); stones(80,-9,9,-4,14)
    B((.2,7.0,1.0),(.12,.12,2.0),'#7a4a2c',noise=3); B((.2,6.9,1.75),(1.5,.08,.8),'#ffd23a',rot=(0,.05,0),w=.018); text('DANGER',(.2,6.84,1.9),.27,'#c82a34',(H,-.05,0)); text('FIRE',(.2,6.84,1.58),.27,'#2a1b22',(H,-.05,0))
    lamp((0,-7,5),900,(1,.55,.22),2.5); look((-.2,-5.8,2.4),(.1,7,2.9),26); shoot(W)
if W in('hillt','hilltn'): # spectators' hill, field far below
    lit=W=='hillt'; dusk(3.2 if lit else 4.2); 
    ground(lambda x,y:1.4+.16*math.sin(x*.4)-(max(0,y-5.5)**2)*.22,-14,14,-7,12,130,gmat('#8a7a3a','#b89a4a','#d8b860'))
    B((0,150,-8.2),(700,330,.2),'#c87a4c',bev=0,w=0,noise=.12)
    grp(lambda:(mesa(-30,104,12,18,2),mesa(4,124,13,15,6),mesa(38,104,14,21,8)),(0,0,-8)); 
    for x,y in((-9,34),(-15,48),(10,40),(17,56),(-4,60),(8,66),(-20,66)): derrick(x,y,9,1.1,R(0,1),z=-8) if (x+y)%2 else grp(lambda:jackp(0,0,.3,1.3,'#e8a02e'),(x,y,-8))
    for x,y in((-5,30),(-3,33),(6.5,32),(13,34)): tank(x,y,1.8,2.6,z=-8)
    well(1.2,38,1.6,-8); [rod((-20+i*5,44,-7.8),(-15+i*5,44,-7.8),.16,'#8a90a8') for i in range(9)]
    for i in range(70): bush(R(-9,9),R(0,7),R(.5,1.1)) if 0 else None
    for i in range(46):
        x,y=R(-8,8),R(.5,6.4); a=ico((x,y,1.45+.16*math.sin(x*.4)-(max(0,y-5.5)**2)*.22),R(.05,.16),random.choice(('#a8623c','#8a5040')),2,.7,.01,.16)
    for i in range(60):
        x,y=R(-8,8),R(1,6.6); z=1.42+.16*math.sin(x*.4)-(max(0,y-5.5)**2)*.22; [rod((x,y,z),(x+R(-.15,.15),y,z+R(.2,.42)),.018,random.choice(('#c8a84a','#a89a4a','#8a8a3a')),w=.006) for k in range(5)]
    if lit: lamp((1.2,35,2),30000,(1,.5,.16),4)
    look((-.2,-6.0,5.3),(.5,12,.6),25); shoot(W)
if W=='wellc': # looking down on the open pipe
    dusk(3.4); ground(m=SAND()); well(0,3.0,1.9,0); pipe([(2.2,3,1.3),(6,4.2,.5),(12,4.2,.5)],.22); pipe([(-2.2,3,1.3),(-6,4.6,.5),(-12,4.6,.5)],.22); stones(120,-7,7,-2,12); [cyl((R(-3,3),R(-.5,6),.05),R(.4,.9),.012,'#1c1424',w=0,rough=.12) for i in range(12)]
    mesa(-16,44,8,10,2); mesa(15,50,9,11,8); derrick(-7,18,9,1.1,.2); jackp(6,20,-.3,1.3,'#e8a02e'); tank(1.6,20,1.6,2.5); barrel_(-4.4,8,0,1,'#d8453e'); barrel_(-3.4,8.6,0,1,'#3a6ab8'); lamp((0,-2,6),500,(1,.6,.3),2)
    look((.2,-5.0,4.6),(0,4,2.5),27); shoot(W)
if W=='saha': # Algeria, 1962
    sky('#2a68b8','#7ab0e0','#f4e4c0','#ffffff',.35,1.0,.2); sun(5.4,(48,0,-50),(1,.9,.7)); 
    def f(x,y): return 1.1*max(0,nz.noise(Vector((x*.09,y*.07,5)))+.15)*min(1,max(0,(y-9)/12)+max(0,(abs(x)-6)/8))*3
    ground(f,-46,46,-8,80,200,gmat('#d8a050','#eabc6c','#f8d890',.2,.55,.5)); well(1.6,12,1.2,.1); 
    cyl((1.4,12,.05),5.6,.06,'#3a8ab8',v=40,rough=.05,w=.02); cyl((1.4,12,.02),6.1,.06,'#a87038',v=40)
    dozer(-4.4,8.6,2.35,1.15); derrick(9.5,24,8,1.1,.4,.0,.5,steel=1); tank(-9,20,1.5,2.4); tank(-12,22,1.5,2.4)
    def camel():
        c='#c8904a'; ico((0,0,1.55),.62,c,3,.75,.02,.03); ico((-.05,0,2.05),.36,c,3,1.1,.018,.03); rod((.5,0,1.6),(.95,0,1.75),.17,c); rod((.95,0,1.75),(1.15,0,2.5),.14,c); ico((1.3,0,2.55),.22,c,3,.8,.016,.02); [rod((q*.35,p*.22,1.4),(q*.4,p*.22,0),.09,c) for q in(-1,1) for p in(-1,1)]; B((-.05,0,2.0),(.7,.9,.1),'#d8404a')
    grp(camel,(5.4,8.4,0),2.6,1.0); grp(camel,(7.4,10.2,0),2.9,.95); 
    for x,y in((-7,14),(11,16)): rod((x,y,0),(x+.3,y,3.4),.14,'#8a5a34',noise=4); [mesh('lf',[(x+.3,y,3.4),(x+.3+math.cos(a)*.8-math.sin(a)*.22,y+math.sin(a)*.8,3.75),(x+.3+math.cos(a)*1.7,y+math.sin(a)*1.7,2.9),(x+.3+math.cos(a)*.8+math.sin(a)*.22,y+math.sin(a)*.8,3.7)],[(0,1,2,3)],mat('#3a8a4a',.8),.014) for a in[k*.78 for k in range(8)]]
    lamp((1.6,11.4,4.5),2600,(1,.55,.2),1.6); look((-.5,-6,2.7),(.5,8,4.0),25); shoot(W)
if W=='orbit': # out of a capsule window
    world('#05061c','#0a0c30',.35); sun(5.2,(38,0,-60),(1,.95,.85)); lamp((-1.6,-3.4,1.8),60,(.6,.75,1),.8); lamp((1.8,-3.2,3.6),40,(1,.6,.35),.6)
    m=bpy.data.materials.new('ea'); m.use_nodes=True; q=m.node_tree; L=q.links.new; p=q.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=.6; ge=q.nodes.new('ShaderNodeNewGeometry'); n=q.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.05; n.inputs['Detail'].default_value=9; L(ge.outputs['Position'],n.inputs[0]); r=q.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='EASE'; e=r.color_ramp.elements; e[0].position=.46; e[0].color=lin('#1c5aa8'); e[1].position=.70; e[1].color=lin('#e8b868'); 
    for k,c in((.505,'#2f86c8'),(.515,'#e8c884'),(.6,'#d89a50')): z=e.new(k); z.color=lin(c)
    L(n.outputs[0],r.inputs[0]); n2=q.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=.11; n2.inputs['Detail'].default_value=10; n2.inputs['Distortion'].default_value=1.2; L(ge.outputs['Position'],n2.inputs[0]); c2=q.nodes.new('ShaderNodeValToRGB'); c2.color_ramp.elements[0].position=.56; c2.color_ramp.elements[1].position=.68; L(n2.outputs[0],c2.inputs[0]); mx=q.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L(c2.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(1,1,1,1); L(mx.outputs[2],p.inputs['Base Color'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=90,radius=60,location=(6,92,-42)); o=bpy.context.object; o.data.materials.append(m); [setattr(z,'use_smooth',True) for z in o.data.polygons]
    for i in range(170): setm(ico((R(-60,60),118,R(-30,100)),R(.08,.26),'#ffffff',1,1,0,0),glow('#ffffff',3))
    # hull with a big square window
    wx,wz,ww,wh=.1,3.15,3.5,3.3
    for a,b,c_,d in((-6,wx-ww/2,-4,10),(wx+ww/2,6,-4,10),(wx-ww/2,wx+ww/2,wz+wh/2,10),(wx-ww/2,wx+ww/2,-4,wz-wh/2)): B(((a+b)/2,.3,(c_+d)/2),(b-a,.4,d-c_),'#7a86a8',noise=1.4,w=.01,bev=.01)
    for q in(-1,1): B((wx+q*ww/2,-.0,wz),(.32,.34,wh+.4),'#c8d0e4',bev=.08,w=.02); B((wx,-.0,wz+q*wh/2),(ww+.5,.34,.32),'#c8d0e4',bev=.08,w=.02)
    for i in range(8): [cyl((wx+q*ww/2,-.2,wz-1.5+i*.43),.05,.05,'#8a90a8',(H,0,0),w=.006) for q in(-1,1)]; [cyl((wx-1.5+i*.43,-.2,wz+q*wh/2),.05,.05,'#8a90a8',(H,0,0),w=.006) for q in(-1,1)]
    for i in range(5):
        for j in range(4):
            for q in(-1,1): x=q*2.55+(i-2)*.0; 
    for q in(-1,1):
        B((q*2.5+.1,-.1,3.4),(1.0,.3,3.6),'#4a5478',noise=1,w=.018,bev=.05)
        for j in range(6): cyl((q*2.5+.1-.24,-.3,2.0+j*.52),.15,.08,'#f4f6ff',(H,0,0)); rod((q*2.5-.14,-.36,2.0+j*.52),(q*2.5-.14+.09,-.36,2.0+j*.52+.08),.014,'#d8404a',w=0); setm(cyl((q*2.5+.34,-.3,2.1+j*.52),.07,.08,'#ffffff',(H,0,0)),glow(('#5ae08a','#ffb03a','#ff5a4a')[(j+(q>0))%3],2.4)); B((q*2.5+.34,-.3,1.9+j*.52),(.16,.1,.1),'#e8b03a',w=.006)
    B((0,-.3,.9),(6.4,.9,.8),'#4a5478',rot=(.5,0,0),noise=1,w=.02); [setm(B((-2.2+i*.55,-.62,1.12),(.3,.12,.2),'#ffffff',rot=(.5,0,0)),glow(('#8fd8ff','#5ae08a','#ffb03a','#ff6a5a')[i%4],1.6)) for i in range(9)]; [cyl((-2.2+i*.55,-.74,.82),.1,.1,'#e8ecf6',(H+.5,0,0)) for i in range(9)]
    B((.1,-.1,5.6),(5.6,.4,.7),'#4a5478',noise=1,w=.02); [B((-2+i*.5,-.34,5.6),(.1,.14,.3),'#d8dcec',w=.008) for i in range(9)]; 
    for i in range(4): a=Vector((-3.2,-.3,5.2+.1*i)); b=Vector((-1.9,-.4,.9)); pts=[a.lerp(b,k/8)+Vector((-.25*math.sin(k/8*3.14)-i*.08,-.05*i,0)) for k in range(9)]; [rod(c_,d,.045,('#d8404a','#e8b03a','#3a8a9a','#e8ecf6')[i],w=.01) for c_,d in zip(pts,pts[1:])]
    look((.1,-6.4,2.9),(.1,0,2.95),27); shoot(W)
if W=='bday': # party table with a cake
    world('#6a4a6a','#8a6a7a',.5); sun(2.2,(55,0,-40),(1,.85,.65)); lamp((-2.4,-2.6,5),420,(1,.78,.5),.8); lamp((3,-2,3),120,(.6,.7,1),1)
    for i in range(24): B((-6+i*.52,3.2,4),(.5,.1,12),('#8fc4d8','#a8d4e4')[i%2],noise=.8,w=.006,bev=.01)
    B((0,3.08,1.35),(13,.16,.2),'#fff6e6',w=.016); B((0,3.1,.2),(13,.1,2.2),'#e8d8c0',noise=1)
    B((2.1,3.0,5.0),(2.3,.14,2.6),'#fff6e6',w=.02); setm(B((2.1,2.95,5.0),(1.95,.1,2.25),'#bfe0ff'),glow('#a8d4ff',.9)); B((2.1,2.88,5.0),(.1,.08,2.25),'#fff6e6',w=.008); B((2.1,2.88,5.0),(1.95,.08,.1),'#fff6e6',w=.008); [B((2.1+q*1.35,2.8,4.95),(.6,.14,3.0),'#e8707a',noise=1,bev=.06) for q in(-1,1)]; rod((.4,2.75,6.5),(3.8,2.75,6.5),.05,'#8a5a34')
    B((-2.2,3.0,5.0),(1.7,.1,1.35),'#c8863c'); B((-2.2,2.94,5.0),(1.45,.06,1.1),'#f0dca8'); mesa(-2.4,2.9,.0001,.0001) if 0 else None; cyl((-2.2,2.88,4.85),.3,.03,'#e8a02e',(H,0,0))
    a=Vector((-4.2,2.3,7.3)); b=Vector((4.4,2.3,7.1)); q=[a.lerp(b,k/22)-Vector((0,0,1.0*math.sin(k/22*3.14))) for k in range(23)]; [rod(c_,d,.02,'#33304a',w=0) for c_,d in zip(q,q[1:])]; [mesh('fl',[q[k]+Vector((-.2,0,0)),q[k]+Vector((.2,0,0)),q[k]+Vector((0,0,-.55))],[(0,1,2)],mat(('#e8404a','#ffd23a','#3a9a8a','#8a6ac8')[k%4],.9),.016) for k in range(1,22)]
    for x,z,c in((-3.6,5.2,'#e8404a'),(-3.1,6.1,'#ffd23a'),(-4.0,6.6,'#3a8ad8')): ico((x,1.4,z),.46,c,3,1.15,.02,0,rough=.25); rod((x,1.4,z-.5),(-3.2,1.2,2.0),.012,'#33304a',w=0)
    cyl((0,.6,1.0),3.4,.2,'#fff0f0',v=48,w=.022,noise=.6); cyl((0,.6,.2),3.36,1.5,'#e8404a',v=48,noise=.8,w=.01); [ico((3.36*math.cos(k*.196),.6+3.36*math.sin(k*.196),.92),.18,'#fff6f0',3,1,.012,0) for k in range(32)]
    cyl((0,.2,1.16),1.55,.1,'#e8ecf6',v=40,w=.018,rough=.2); cyl((0,.2,1.62),1.28,.84,'#8a4a2c',v=40,w=.02,noise=1); cyl((0,.2,2.0),1.32,.26,'#fff0f4',v=40,w=.018); [cyl((1.31*math.cos(k*.35),.2+1.31*math.sin(k*.35),1.84-.06*(k%3)),.12,.3+.12*(k%3),'#fff0f4',w=.012) for k in range(18)]; [ico((1.08*math.cos(k*.57),.2+1.08*math.sin(k*.57),2.2),.14,'#e8303e' if k%2 else '#fffaf4',3,1,.014,0,rough=.25) for k in range(11)]; tor((0,.2,1.28),1.3,.07,'#ffd23a',w=.012)
    cyl((0,.2,2.62),.1,1.0,'#8fd8ff',w=.016); [tor((0,.2,2.25+i*.2),.105,.025,'#e8404a',(.35,0,0),w=.005) for i in range(5)]; rod((0,.2,3.1),(0,.2,3.26),.02,'#33304a',w=0)
    for x,y,c in((-2.3,-.2,'#3a9a8a'),(2.35,.1,'#ffd23a'),(1.95,1.4,'#8a6ac8')): B((x,y,1.45),(.8,.8,.7),c,w=.018,rot=(0,0,.3)); B((x,y,1.46),(.84,.16,.73),'#fff6e6',w=.008,rot=(0,0,.3)); B((x,y,1.46),(.16,.84,.73),'#fff6e6',w=.008,rot=(0,0,.3)); [ico((x+q*.14,y,1.9),.15,'#fff6e6',2,.7,.012,0) for q in(-1,1)]
    [cyl((x,-1.3,1.14),.5,.05,'#e8ecf6',v=24) for x in(-1.5,1.5)]; lamp((0,-.4,3.7),40,(1,.7,.3),.2); look((.1,-6.4,3.4),(0,.4,3.1),28); shoot(W)

if W=='hillr': # the crowd's hill, seen from the field
    dusk(3.4,-120); ground(lambda x,y:.16*math.sin(x*.4)+max(0,y-9)*.03,-24,24,-7,40,130,gmat('#8a7a3a','#b89a4a','#d8b860')); mesa(-15,46,8,11,2); mesa(4,60,9,9,6); mesa(19,48,9,13,8); derrick(-10,26,8,1.1); jackp(9.5,26,-.3,1.3,'#3a8a9a',.2)
    ftruck(6.6,13.5,-.5,1.1); cactus(-6.4,10.5,1.6); cactus(3.0,16,1.5); 
    B((-2.6,12.6,1.2),(3.6,1.4,.12),'#a8683c',noise=3); [rod((-2.6+q*1.6,12.6+p*.5,0),(-2.6+q*1.6,12.6+p*.5,3.2),.07,'#8a5634',w=.014) for q in(-1,1) for p in(-1,1)]; B((-2.6,12.2,.6),(3.4,.1,1.1),'#d8404a',noise=1); [B((-4.1+i*.5,12.1,.6),(.24,.06,1.1),'#fff6e6',w=.004) for i in range(7)]
    [B((-4.2+i*.54,12.4,3.3),(.5,1.9,.1),('#d8404a','#fff6e6')[i%2],rot=(.25,0,0),w=.012) for i in range(7)]; B((-2.6,11.6,2.35),(2.2,.08,.62),'#ffd23a',w=.018); text('SNACKS',(-2.6,11.54,2.35),.42,'#c82a34',(H,0,0)); [barrel_(-3.6+i*.7,12.4,1.25,.4,('#e8c890','#d8453e','#3a6ab8')[i]) for i in range(3)]
    for i in range(70):
        x,y=R(-8,8),R(-.5,9); z=.16*math.sin(x*.4); [rod((x,y,z),(x+R(-.15,.15),y,z+R(.2,.42)),.018,random.choice(('#c8a84a','#a89a4a','#8a8a3a')),w=.006) for k in range(5)]
    stones(50,-8,8,-3,10); lamp((0,-8,5),1500,(1,.55,.22),2.5); look((-.2,-5.8,2.5),(.1,7,3.0),26); shoot(W)
