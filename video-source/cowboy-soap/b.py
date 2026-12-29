import sys; W_=sys.argv[1]; PC=int(sys.argv[2]); sys.argv=['x','isl',str(PC)]
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read()); PCT=PC
B=lambda l,s,c,**k: box(l,s,c,**{**dict(bev=.03,w=.014),**k})
R=random.uniform
def grass(x,y,z,n=7,h=.45,c=('#4aa03f','#6ac455','#3a8a3c')):
    for i in range(n):
        a=R(0,6.28); d=R(.05,.22)*h/.45; k=h*R(.6,1.15); b=(x+math.cos(a)*d*.3,y+math.sin(a)*d*.3,z)
        cyl(((b[0]*2+math.cos(a)*d)/2,(b[1]*2+math.sin(a)*d)/2,z+k/2),.045*h/.45,k,random.choice(c),(math.sin(a)*-.35,math.cos(a)*.35,0),r2=.004,v=6,w=.01)
def cloud(x,y,z,s):
    for a,c,r in((-1.1,0,.75),(0,.25,1.1),(1.1,.02,.85),(2,-.1,.5)): setm(ico((x+a*s,y,z+c*s),r*s,'#ffffff',3,.62,0,.04),glow('#ffffff',.75))
if W_=='mine':
    world('#1a1230','#2a1c3a',.35)
    # tunnel walls and roof: chunky rock
    for i in range(20):
        y=-3+i*1.05
        for s in(-1,1):
            for z in(.3,1.5,2.7,3.8): ico((s*(3.55+R(-.12,.2)-.08*z),y+R(-.2,.2),z),R(.78,1.0),random.choice(('#6a5570','#5d4a68','#7a6278')),2,.9,.016,.13,noise=1.6,rough=.9)
        for x in(-2.4,-1.2,0,1.2,2.4): ico((x+R(-.2,.2),y,4.95-.05*x*x+R(-.1,.15)),R(.75,.95),random.choice(('#5a4766','#51405e')),2,.7,.016,.13,noise=1.6,rough=.9)
    B((0,8,-.1),(9,30,.2),'#8a6a5e',bev=0,w=0,noise=1.1,rough=.95)
    for i in range(46): ico((R(-3,3),R(-3.6,9),.02),R(.05,.17),random.choice(('#6a5058','#a5826e','#4a3a4c')),1,.6,.01,.15)
    # rails
    for i in range(18): B((.0,-3.4+i*.95,.05),(2.3,.3,.12),'#7a4c32',noise=3)
    for s in(-.75,.75): B((s,6,.17),(.1,20,.13),'#aab4cc',bev=.02,rough=.3)
    # timber frames
    for y in(1.6,5.2,8.8,12.4):
        for s in(-1,1): B((s*2.72,y,2.05),(.42,.42,4.1),'#a8683c',noise=2.4,w=.018); rod((s*2.6,y-.05,3.1),(s*1.75,y-.05,3.95),.13,'#8a5230',w=.014,noise=3)
        B((0,y,4.15),(6.2,.46,.46),'#b8763f',noise=2.4,w=.018)
        for s in(-2.72,2.72): cyl((s,y-.25,4.15),.07,.08,'#3a3448',(H,0,0))
    # hanging lanterns, one per frame
    for y,x,e in((1.2,1.45,150),(4.8,-1.2,190),(8.4,.9,230),(12,-.6,320)):
        rod((x,y,3.95),(x,y,3.5),.025,'#2a2030'); cyl((x,y,3.46),.15,.09,'#3a3448'); setm(cyl((x,y,3.25),.13,.34,'#ffffff'),glow('#ffd27a',5)); cyl((x,y,3.05),.17,.08,'#3a3448'); lamp((x,y-.35,3.1),e,(1,.68,.34),.18)
    lamp((-1.5,-4.4,4.2),330,(1,.84,.66),1.2); lamp((0,17,2.2),500,(1,.62,.3),1)
    # coal cart, back right
    B((1.75,6.3,.95),(1.5,1.5,.95),'#5a6a94',bev=.08,w=.02); B((1.75,6.3,1.45),(1.68,1.68,.14),'#8190b8',bev=.04)
    for i in range(16): ico((1.75+R(-.55,.55),6.3+R(-.55,.55),1.58+R(0,.25)),R(.2,.32),'#2c2636',1,.85,.012,.16,rough=.3)
    for s in(-.45,.45): cyl((1.75+s,5.5,.4),.3,.14,'#3a3448',(H,0,0),bev=.03)
    # pickaxe against the left post
    rod((-2.35,1.2,.05),(-2.6,1.55,1.7),.05,'#c98a4a'); rod((-3.0,1.42,1.55),(-2.1,1.42,1.72),.07,'#aab4cc')
    look((0,-5.4,2.5),(0,3.2,1.6),30); shoot('mine')
if W_ in('stop','stop0','sign'):
    world('#3f7fe0','#ffd9a8',1.0); sun(4.2,(54,0,-36),(1,.88,.68))
    # road in front, kerb, then pavement
    B((0,-5,-.24),(30,8,.2),'#5f6278',bev=0,w=0,noise=1.0,rough=.95)
    for x in range(-4,5): B((x*1.3,-1.62,-.05),(1.27,.34,.24),'#e4dccf',bev=.03,noise=2)
    for i in range(-6,7):
        for j in range(4): B((i*1.15,-.88+j*1.15,-.06),(1.13,1.13,.18),random.choice(('#d5c9b8','#ccbfae','#ddd2c2')),bev=.02,w=.01,noise=1.6)
    B((0,14,-.12),(40,20.5,.2),'#79bf5a',bev=0,w=0,noise=1.2,rough=.95)
    # hedge
    for i in range(24):
        if abs(-7+i*.6)>1.0: ico((-7+i*.6,5.2+R(-.1,.1),.5),R(.5,.62),random.choice(('#3f9148','#4aa050')),2,1.0,.016,.07,noise=3)
    # long friendly building
    B((0,11,2.7),(17,2.4,5.4),'#c8604a',noise=1.4); setm(S.objects[-1],brick('#c8604a','#f0d8c0',1.6))
    B((0,10.9,5.5),(17.6,3.0,.3),'#fff1dc'); mesh('rf',[(-8.9,9.3,5.6),(8.9,9.3,5.6),(8.9,12.6,5.6),(-8.9,12.6,5.6),(-8.2,11,7.7),(8.2,11,7.7)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],mat('#5a6a9a',.8,0,2),.018)
    for x in(-6.6,-4.4,-2.2,2.2,4.4,6.6):
        for z in(1.5,4.0):
            B((x,9.74,z),(1.35,.12,1.55),'#fff6e6'); setm(B((x,9.68,z),(1.1,.1,1.3),'#ffffff'),glow('#ffe2a0',.75)); B((x,9.6,z),(.07,.08,1.3),'#fff6e6'); B((x,9.6,z+.1),(1.1,.08,.07),'#fff6e6'); B((x,9.62,z-.85),(1.5,.3,.12),'#fff6e6')
            for s in(-1,1): B((x+s*.38,9.61,z+.02),(.3,.04,1.2),'#f2a0a0',w=.008)
    B((0,9.7,1.3),(1.7,.2,2.6),'#fff6e6'); B((0,9.6,1.2),(1.3,.12,2.3),'#2f8a7a'); setm(B((0,9.52,1.75),(.8,.06,.8),'#ffffff'),glow('#ffe2a0',.9)); B((0,9.0,2.85),(2.5,1.6,.2),'#fff1dc')
    for i in range(5): B((0,8.6-i*.72,-.0),(1.4,.66,.06),'#ddd2c2',noise=2,w=.01)
    cloud(-5.4,60,24,2.6); cloud(9,64,27,3)
    # bus stop sign, on the left
    n0=snap(); L0=set(n0)
    cyl((1.3,.75,2.0),.07,4.0,'#dfe5f0',w=.016); cyl((1.3,.75,.06),.26,.14,'#8b98b4')
    cyl((1.3,.66,3.72),.62,.1,'#ffcf2e',(H,0,0),w=.02); cyl((1.3,.6,3.72),.52,.06,'#2f8a4a',(H,0,0),w=.012); text('BUS',(1.3,.55,3.72),.4,'#ffe14a')
    B((1.3,.68,2.62),(.8,.08,.95),'#fff6e6'); B((1.3,.62,2.95),(.68,.04,.16),'#3a62c0',w=.006)
    for i in range(4): B((1.3,.62,2.75-i*.13),(.6,.03,.035),'#9a93a8',w=0)
    # vine round the pole
    P=[(1.3+.13*math.cos(i*.7),.75+.13*math.sin(i*.7),.05+i*.055) for i in range(66)]
    for a,b in zip(P,P[1:]): rod(a,b,.028,'#3a8a3c',w=.008)
    for i in range(4,66,3):
        s=1 if i%2 else -1; ico((P[i][0]+s*.13,P[i][1]-.09,P[i][2]),.105,random.choice(('#5fb84c','#79cf5e','#4aa03f')),1,.75,.012,.06)
    SG=snap()-L0
    if W_=='sign': look((0,-5.6,2.35),(0,3.2,1.72),30); shoot('sign',True,[o for o in L0 if o.type not in('LIGHT','CAMERA')]); sys.exit()
    if W_=='stop0':
        for o in SG: o.location.z-=500
        look((0,-5.6,2.35),(0,3.2,1.72),30); shoot('stop0'); sys.exit()
    # weeds all along the kerb and out in the road
    for x,y,h in((-1.6,-1.86,.5),(-.75,-1.86,.36),(.35,-1.86,.5),(1.32,-1.86,.6),(2.6,-1.86,.5),(-2.0,-2.5,.42),(.9,-2.45,.5),(-.5,-2.75,.34),(2.0,-2.7,.42),(-2.9,-1.0,.3),(1.05,.42,.3),(1.6,.5,.42),(2.1,.6,.36)): grass(x,y,-.14 if y<-1.7 else .03,9,h)
    for x,y in((1.32,-1.95),(-1.55,-1.95),(.98,-2.5)):
        rod((x,y,-.1),(x+.05,y,.62),.018,'#3a8a3c',w=.008); cyl((x+.05,y-.02,.64),.07,.05,'#ffc93a',(H,0,0))
        for k in range(7): a=k*.9; cyl((x+.05+math.cos(a)*.11,y,.64+math.sin(a)*.11),.055,.03,'#fffdf4',(H,0,0),w=.01,v=14)
    # cracks
    for c in(((-2.2,-2.4),(-1.7,-2.2),(-1.2,-2.45),(-.6,-2.3),(-.2,-2.7)),((.6,-2.2),(1.0,-2.5),(1.5,-2.4),(2.1,-2.8))):
        for a,b in zip(c,c[1:]): rod((*a,-.135),(*b,-.135),.02,'#2c2a3a',w=0)
    # bench
    for z,y in((.62,2.15),(.62,1.9),(.62,1.65)): B((-.3,y,z),(3.4,.2,.09),'#c07c4c',noise=3)
    for z in(.95,1.2): B((-.3,2.32,z),(3.4,.08,.18),'#c07c4c',noise=3)
    for x in(-1.8,1.2): B((x,1.9,.3),(.12,.6,.6),'#3a3448'); B((x,2.36,.8),(.12,.1,1.1),'#3a3448')
    look((0,-5.6,2.35),(0,3.2,1.72),30); shoot('stop')
if W_ in('rock','rockfg'):
    world('#1f78f0','#bfeaff',1.05); sun(4.6,(50,0,-30),(1,.94,.8))
    # sea, beach and far headlands, seen from up on the hill
    B((0,70,-6),(260,120,.2),'#1f9ad0',bev=0,w=0,noise=.12,rough=.25); B((0,150,-5.9),(400,60,.2),'#187ab8',bev=0,w=0)
    for i in range(16): B((R(-26,26),R(26,75),-5.86),(R(2,6),.22,.04),'#dff8ff',bev=0,w=0)
    v=[(-40,8,-5.4)]; mesh('bch',[(-40,9,-5.2),(40,9,-5.2),(40,21,-5.82),(18,24,-5.82),(4,21,-5.82),(-12,25,-5.82),(-40,21,-5.82)],[(0,1,2,3,4,5,6)],mat('#f4dca0',.9,0,.6)); 
    fo=[(40,21.4),(18,24.5),(4,21.5),(-12,25.5),(-40,21.5)]
    for a,b in zip(fo,fo[1:]): rod((*a,-5.8),(*b,-5.8),.28,'#ffffff',w=.03)
    for x,y,r,q in((-24,62,9,.8),(-15,72,7,.7),(27,66,10,.75),(18,78,6,.6)): ico((x,y,-6),r,'#4f9a78',3,q,.05,.07,noise=.3)
    # palms/pines far below on the beach
    for x,y in((-6.5,14),(-9,16),(7.5,15),(11,13)): cyl((x,y,-4),.2,2.6,'#8a5a3a',(.05,.12,0)); [ico((x+math.cos(a)*.8,y+math.sin(a)*.8,-2.7),.75,'#3f9a4a',2,.45,.02,.1) for a in(0,1.3,2.5,3.8,5)]
    BG=snap()
    # grassy hilltop, dropping away
    gv=[];gf=[];NX,NY=30,22
    for j in range(NY):
        for i in range(NX):
            x=-9+18*i/(NX-1);y=-7+13.5*j/(NY-1);z=-max(0,y-3.2)**2*.35+.05*math.sin(x*2+y)+.04*math.sin(y*3-x)-.02*abs(x); gv.append((x,y,z-.02))
    for j in range(NY-1):
        for i in range(NX-1): a=j*NX+i; gf.append((a,a+1,a+NX+1,a+NX))
    mesh('hill',gv,gf,mat('#7cc552',.95,0,1.0),.0,None,True)
    # worn dirt path
    zz=lambda x,y:-max(0,y-3.2)**2*.35+.05*math.sin(x*2+y)+.04*math.sin(y*3-x)-.02*abs(x)
    for wd,h,up in((1.02,'#c79a62',.03),(.84,'#e2bd86',.045)):
        pv=[];pf=[];N=70
        for k in range(N):
            y=-6.5+k*.155; c=-.95+.3*math.sin(y*.7); w=wd+.07*math.sin(y*4.1)+.05*math.sin(y*7.3+1)
            for q in range(7): x=c-w+2*w*q/6; pv.append((x,y,zz(x,y)+up-(.03 if q in(0,6) else 0)))
        for k in range(N-1):
            for q in range(6): a_=k*7+q; pf.append((a_,a_+1,a_+8,a_+7))
        mesh('path',pv,pf,mat(h,.95,0,1.4),0,None,True)
    for i in range(60):
        x,y=R(-4.2,4.2),R(-3.4,3.6)
        if abs(x+.95)>1.35: grass(x,y,-.03,5,R(.16,.32))
    for i in range(16):
        x,y=R(-4,4),R(-3,3.2)
        if abs(x+.95)>1.35: ico((x,y,.18),.07,random.choice(('#ff8fb0','#fffdf4','#ffd75a')),1,.8,.012,.05)
    # the stone: tall, rough, standing on a plinth
    random.seed(9)
    prof=[(-1.15,0),(-1.22,1.2),(-1.08,2.5),(-.72,3.35),(-.1,3.72),(.55,3.5),(1.0,2.75),(1.2,1.4),(1.12,0)]
    cx,cy=1.12,2.0; n=len(prof); vs=[(cx+a,cy-.42+.05*math.sin(i*2),b+.3) for i,(a,b) in enumerate(prof)]+[(cx+a*.94,cy+.42,b*.98+.3) for a,b in prof]
    o=mesh('st',vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],mat('#a9a6bd',.95,0,1.3),0); b=o.modifiers.new('b','BEVEL'); b.width=.12; b.segments=3
    o.data.materials.append(ink); q=o.modifiers.new('o','SOLIDIFY'); q.thickness=.024; q.offset=1; q.use_flip_normals=True; q.material_offset=1; q.use_rim=False
    bpy.context.view_layer.update()
    B((cx,cy,.15),(3.0,1.5,.34),'#8f8ba6',bev=.08,noise=1.4,w=.02)
    for i,(t,s) in enumerate((('DO NOT',.5),('BUILD',.6),('BELOW',.54),('HERE',.6))): text(t,(cx,cy-.475,3.12-i*.62),s,'#2c2438'); text(t,(cx+.025,cy-.468,3.09-i*.62),s,'#e4e2f0')
    for x,z,r in((-1.0,.55,.3),(-.75,.42,.24),(1.0,.6,.3),(.8,.42,.22)): ico((cx+x,cy-.38,z),r,'#6fae4a',2,.6,.014,.12,noise=4)
    for x in(-1.5,-1.1,1.2,1.55): grass(cx+x,cy-.85,-.02,9,.42)
    if W_=='rockfg': look((0,-5.6,2.6),(0,3.2,1.75),30); shoot('rockfg',True,[o for o in BG if o.type not in('LIGHT','CAMERA')]); sys.exit()
    cloud(-6,80,17,3.2); cloud(7,86,21,2.6)
    look((0,-5.6,2.6),(0,3.2,1.75),30); shoot('rock')

def house(x,y,z=0,w=3.0,d=2.4,h=1.9,c='#f3e6cc',rf='#4a5a86',door='#8a4e32',s=1):
    B((x,y,z+h/2),(w,d,h),c,noise=1.5); 
    for q in(-w/2,0 if w>3.4 else w/2,w/2): B((x+q,y-d/2-.02,z+h/2),(.14,.1,h),'#7a4c32',noise=3)
    B((x,y-d/2-.02,z+.12),(w+.1,.12,.2),'#7a4c32'); B((x,y-d/2-.02,z+h-.08),(w+.1,.12,.16),'#7a4c32')
    e=.5; v=[(x-w/2-e,y-d/2-e,z+h-.1),(x+w/2+e,y-d/2-e,z+h-.1),(x+w/2+e,y+d/2+e,z+h-.1),(x-w/2-e,y+d/2+e,z+h-.1),(x-w/2+.35,y,z+h+1.15),(x+w/2-.35,y,z+h+1.15)]
    mesh('hr',v,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],mat(rf,.7,0,2.5),.016)
    rod((x-w/2+.2,y,z+h+1.2),(x+w/2-.2,y,z+h+1.2),.13,rf,w=.014)
    for i in range(int(w/.42)): 
        a=-w/2+.2+i*.42; rod((x+a,y-d/2-e-.02,z+h-.08),(x+a*.86,y-.05,z+h+1.12),.045,rf,w=.008)
    B((x-w*.22,y-d/2-.05,z+.72),(.78,.08,1.4),door); setm(B((x+w*.22,y-d/2-.05,z+1.02),(.9,.08,.8),'#ffffff'),glow('#ffe6ac',.8)); [B((x+w*.22+q,y-d/2-.1,z+1.02),(.05,.05,.8),'#7a4c32',w=0) for q in(-.22,.0,.22)]
def pine(x,y,z,s=1):
    cyl((x,y,z+.6*s),.12*s,1.2*s,'#7a4c32',noise=4)
    for i in range(3): cyl((x,y,z+(1.2+i*.6)*s),(.85-.2*i)*s,1.0*s,('#3a8a4a','#46a056','#58b45e')[i],r2=.08*s,v=9,w=.016,noise=3)
def slab(cx,cy,z=0,k=1.0,txt=True):
    prof=[(-1.15,0),(-1.22,1.2),(-1.08,2.5),(-.72,3.35),(-.1,3.72),(.55,3.5),(1.0,2.75),(1.2,1.4),(1.12,0)]; n=len(prof)
    vs=[(cx+a*k,cy-.42*k,z+b*k+.3*k) for a,b in prof]+[(cx+a*.94*k,cy+.42*k,z+b*.98*k+.3*k) for a,b in prof]
    o=mesh('st',vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],mat('#a9a6bd',.95,0,1.3),0); b=o.modifiers.new('b','BEVEL'); b.width=.1*k; b.segments=3
    o.data.materials.append(ink); q=o.modifiers.new('o','SOLIDIFY'); q.thickness=.022; q.offset=1; q.use_flip_normals=True; q.material_offset=1; q.use_rim=False
    B((cx,cy,z+.15*k),(3.0*k,1.5*k,.34*k),'#8f8ba6',bev=.06,noise=1.4,w=.018)
    for i,(t,s) in enumerate((('DO NOT',.5),('BUILD',.6),('BELOW',.54),('HERE',.6))): text(t,(cx,cy-.475*k,z+(3.12-i*.62)*k),s*k,'#2c2438')
if W_=='pit':
    world('#3a86f0','#ffe0b0',1.05); sun(4.4,(50,0,-32),(1,.9,.72))
    B((0,8,-.1),(40,34,.2),'#c79a6c',bev=0,w=0,noise=.8,rough=.95)
    # hill with the timbered entrance
    random.seed(5)
    for x,y,z,r in((-6,12,.5,4.2),(6.2,12,.5,4.4),(0,13.5,4.2,4.2),(-3.4,12.4,3.4,2.9),(3.5,12.4,3.4,3.0),(-9.5,14,1,4.5),(9.8,14,1,4.6)): ico((x,y,z),r,'#6aa552',3,.85,.03,.05,noise=.7,rough=.95)
    for i in range(20): s=random.choice((-1,1)); ico((s*R(2.0,4.8),R(8.2,9.2),R(.1,.5)),R(.35,.75),random.choice(('#8a7a92','#7a6a84','#9a8aa0')),2,.85,.016,.13,noise=1.8)
    setm(B((0,9.6,1.7),(3.4,1.6,3.5),'#120c1c'),glow('#120c1c',.02))
    for s in(-1,1): B((s*1.75,8.6,1.75),(.42,.5,3.5),'#b8763f',noise=2.4,w=.018); rod((s*1.6,8.5,2.6),(s*.9,8.5,3.4),.12,'#8a5230',w=.014)
    B((0,8.55,3.6),(4.6,.6,.5),'#c98a4a',noise=2.4,w=.018); B((0,8.2,4.25),(2.5,.14,.72),'#fff1d6',w=.016); text('MINE 3',(0,8.1,4.25),.52,'#4a2a1a')
    for i in range(20): B((0,-4+i*.7,.03),(2.1,.26,.1),'#7a4c32',noise=3)
    for s in(-.7,.7): B((s,3,.13),(.1,16,.12),'#aab4cc',bev=.02,rough=.3)
    # winding wheel tower
    for a,b in(((-5.4,10,0),(-4.4,10,7.2)),((-3.2,10,0),(-4.0,10,7.2)),((-5.1,10,2.2),(-3.5,10,2.2)),((-4.8,10,4.4),(-3.7,10,4.4)),((-5.1,10,2.2),(-3.75,10,4.4)),((-3.45,10,2.2),(-4.75,10,4.4))): rod(a,b,.11,'#8a5a3a',w=.014)
    tor((-4.2,9.9,7.4),.95,.09,'#e8424e',(H,0,0)); [rod((-4.2-math.cos(i*1.047)*.95,9.9,7.4-math.sin(i*1.047)*.95),(-4.2+math.cos(i*1.047)*.95,9.9,7.4+math.sin(i*1.047)*.95),.04,'#e8424e') for i in range(3)]
    # hut and coal heap
    B((5.0,7.4,1.1),(2.8,2.4,2.2),'#c8604a',noise=1.5); mesh('hf',[(3.3,5.9,2.1),(6.7,5.9,2.1),(6.7,8.9,2.1),(3.3,8.9,2.1),(3.3,7.4,3.4),(6.7,7.4,3.4)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],mat('#4a5a86',.8,0,2),.018); B((4.6,6.15,.95),(.8,.1,1.8),'#2f8a7a'); setm(B((5.7,6.15,1.3),(.8,.1,.8),'#ffffff'),glow('#ffe2a0',.8))
    for i in range(40): a=R(0,6.28); d=R(0,1.1); ico((-4.4+math.cos(a)*d,5.6+math.sin(a)*d*.7,.15+(1.1-d)*.75),R(.2,.34),'#2c2636',1,.85,.012,.16,rough=.35)
    for i in range(26): x=R(-4.5,4.5); (abs(x)>1.4) and grass(x,R(-3,7),0,6,R(.2,.4))
    cloud(4,60,22,2.8); cloud(-9,62,26,2.4)
    look((0,-5.6,2.45),(0,3.2,1.85),30); shoot('pit')
if W_=='kit':
    world('#ffd9a8','#ffe8c8',.55); sun(1.6,(40,12,-24),(1,.9,.76)); lamp((0,2.0,4.4),260,(1,.8,.5),.5); lamp((-1,-3.8,3.6),260,(1,.9,.78),1.4)
    for i in range(-5,6):
        for j in range(-4,7): B((i*1.1,j*1.1,-.05),(1.08,1.08,.1),('#f6ead0','#d98a6a')[(i+j)%2],bev=.01,w=.008,rough=.3,noise=1.4)
    B((0,7,3.5),(14,.3,7.4),'#ffd98a',bev=0,w=0,noise=.5); B((0,6.82,.55),(14,.1,1.1),'#fff6e6')
    for i in range(12): B((-5.5+i,6.8,3.9),(.1,.04,5.6),'#ffcf72',bev=0,w=0)
    # window at night
    B((-1.7,6.75,3.5),(2.3,.16,2.1),'#fff6e6'); setm(B((-1.7,6.68,3.5),(2.0,.1,1.8),'#ffffff'),glow('#5a6ac8',.6)); B((-1.7,6.6,3.5),(.09,.1,1.8),'#fff6e6'); B((-1.7,6.6,3.5),(2.0,.1,.09),'#fff6e6')
    for s in(-1,1): B((-1.7+s*1.1,6.5,3.45),(.55,.14,2.4),'#e8646a',bev=.06)
    B((-1.7,6.48,4.7),(3.0,.18,.3),'#e8646a')
    # stove with a steaming pot
    B((1.75,6.0,.85),(1.9,1.5,1.7),'#4aa89e',bev=.08,w=.018); B((1.75,5.2,.75),(1.4,.08,.9),'#2c2636',bev=.06); setm(B((1.75,5.15,.75),(1.05,.06,.55),'#ffffff'),glow('#ffb050',1.2)); [cyl((1.15+i*.4,5.2,1.45),.1,.1,'#fff6e6',(H,0,0)) for i in range(4)]
    cyl((1.55,5.7,2.0),.46,.6,'#e8424e',w=.018); cyl((1.55,5.7,2.33),.5,.08,'#c23a44'); ico((1.55,5.7,2.44),.1,'#2c2636',2,1,.01,0)
    B((1.75,6.4,4.3),(2.0,1.0,.24),'#dfe5f0'); B((1.75,6.5,5.4),(1.1,.7,2.2),'#dfe5f0')
    # shelf, table and plates
    B((-3.6,6.6,3.6),(1.5,.5,.12),'#a8683c'); [cyl((-4.0+i*.4,6.5,3.86),.15,.4,c) for i,c in enumerate(('#e8424e','#4a86d8','#ffc93a'))]
    B((0,3.0,1.32),(4.6,1.8,.14),'#c07c4c',noise=2.4,w=.018); B((0,3.0,1.42),(3.2,1.84,.03),'#fff6e6'); [cyl((x,y,.65),.1,1.3,'#a8683c') for x in(-2.0,2.0) for y in(2.4,3.6)]
    for x in(-1.2,0,1.2): cyl((x,2.65,1.47),.4,.05,'#ffffff'); cyl((x,2.65,1.51),.27,.04,'#8fc8f0')
    rod((0,2.2,7),(0,2.2,5.05),.03,'#3a3448'); cyl((0,2.2,4.9),.62,.45,'#e8424e',r2=.16); setm(ico((0,2.2,4.62),.18,'#ffffff',2,1,.01,0),glow('#fff0b8',3))
    look((0,-5.4,2.5),(0,3.2,1.75),30); shoot('kit')
if W_=='home':
    world('#4f8cf0','#ffe2b8',1.0); sun(4.2,(52,0,-34),(1,.9,.72))
    B((0,14,-.12),(40,44,.2),'#79bf5a',bev=0,w=0,noise=1.0,rough=.95)
    for i in range(15): B((0,-6+i*.98,.0),(2.3,.94,.08),random.choice(('#ddd2c2','#d3c7b5')),noise=2,w=.01)
    B((0,11,3.2),(13,2.4,6.4),'#c8604a'); setm(S.objects[-1],brick('#c8604a','#f0d8c0',1.6)); B((0,10.9,6.5),(13.6,3.0,.3),'#fff1dc')
    mesh('rf',[(-6.9,9.3,6.6),(6.9,9.3,6.6),(6.9,12.6,6.6),(-6.9,12.6,6.6),(-6.0,11,9.0),(6.0,11,9.0)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],mat('#5a6a9a',.8,0,2),.018)
    for x in(-4.7,-2.5,2.5,4.7):
        for z in(1.7,4.6):
            B((x,9.74,z),(1.5,.12,1.75),'#fff6e6'); setm(B((x,9.68,z),(1.24,.1,1.5),'#ffffff'),glow('#ffe2a0',.75)); B((x,9.6,z),(.07,.08,1.5),'#fff6e6'); B((x,9.6,z+.1),(1.24,.08,.07),'#fff6e6'); B((x,9.62,z-.95),(1.65,.3,.12),'#fff6e6')
            for s in(-1,1): B((x+s*.42,9.61,z+.02),(.32,.04,1.4),'#f2a0a0',w=.008)
            if z<2:
                for k in range(5): ico((x-.6+k*.3,9.4,z-.72),.16,('#ff8fb0','#ffd75a','#ffffff')[k%3],1,.8,.01,.08)
    B((0,9.68,1.55),(2.3,.2,3.1),'#fff6e6'); 
    for s in(-1,1): B((s*.47,9.55,1.42),(.88,.12,2.75),'#2f8a7a'); setm(B((s*.47,9.47,2.0),(.55,.06,1.0),'#ffffff'),glow('#ffe2a0',.9)); ico((s*.12,9.42,1.3),.07,'#f7bd2a',2,1,.008,0)
    B((0,8.7,3.35),(3.4,2.2,.24),'#fff1dc',w=.018); [cyl((s*1.45,7.8,1.65),.11,3.3,'#fff6e6',w=.016) for s in(-1,1)]
    B((0,9.6,4.6),(3.6,.14,.95),'#2f5fa8',w=.018); text('CARE HOME',(0,9.5,4.6),.56,'#fff6e6')
    for s in(-1,1):
        for i in range(9): ico((s*(1.75+R(-.05,.05)),7.4-i*1.2,.32),R(.38,.46),random.choice(('#3f9148','#4aa050')),2,.95,.016,.07,noise=3)
        cyl((s*2.9,6.2,1.0),.16,2.0,'#7a4c32',noise=4); [ico((s*2.9+a,6.2,b),r,c,3,.95,.016,.07) for a,b,r,c in((0,2.7,.95,'#58b34a'),(.45,2.3,.6,'#4aa03f'),(-.4,2.4,.62,'#6ac455'))]
    cloud(-5.4,60,27,2.6); cloud(7,64,31,2.6)
    look((0,-5.6,2.35),(0,3.2,2.1),30); shoot('home')
if W_ in('beach','dry'):
    random.seed(8); dry=W_=='dry'
    world('#2a84f4' if not dry else '#5a78c8','#c4ecff' if not dry else '#ffe4c0',1.05); sun(4.6,(48,0,-30),(1,.94,.8))
    B((0,4,-.1),(60,22,.2),'#f6dfa4',bev=0,w=0,noise=.7,rough=.95)
    for i in range(30): ico((R(-7,7),R(-3.6,9),.0),R(.05,.14),random.choice(('#ffffff','#ffb0a0','#d9b27a')),1,.6,.01,.12)
    if not dry:
        B((0,70,-.12),(260,113,.2),'#1f9ad0',bev=0,w=0,noise=.12,rough=.25); B((0,170,-.1),(400,60,.2),'#187ab8',bev=0,w=0)
        fo=[(x*1.5,13.6+.7*math.sin(x*.9)) for x in range(-9,10)]
        for a,b in zip(fo,fo[1:]): rod((*a,.0),(*b,.0),.2,'#ffffff',w=.03)
        for i in range(18): B((R(-26,26),R(19,70),.0),(R(2,5),.25,.04),'#dff8ff',bev=0,w=0)
    else:
        B((0,60,-.3),(260,100,.3),'#b98a5e',bev=0,w=0,noise=.35,rough=.6)
        for i in range(12): a=R(-14,14); ico((a,R(17,48),-.12),R(.9,2.4),'#7ab8d8',3,.05,0,.05,rough=.1)
        for i in range(46): ico((R(-22,22),R(15,60),.0),R(.25,1.0),random.choice(('#6a5a6e','#7a6a7a','#8a5a6a')),2,.7,.02,.14,noise=2)
        for i in range(26):
            x,y=R(-13,13),R(14,32)
            for k in range(4): rod((x+k*.16,y,-.1),(x+k*.16+R(-.3,.3),y,R(.5,1.0)),.07,random.choice(('#3f8a5a','#e8646a','#f0955a')),w=.012)
        # stranded boat, tipped over
        o=snap(); B((3.4,17,.6),(3.4,1.4,1.0),'#ffffff',bev=.3,w=.02); B((3.4,17,.25),(3.0,1.3,.5),'#e8424e',bev=.2,w=.02); B((3.1,17,1.5),(1.3,1.0,.9),'#fff6e6',w=.018); setm(B((3.1,16.45,1.6),(.8,.06,.45),'#ffffff'),glow('#8fd6f2',.6)); rod((4.0,17,1.0),(4.0,17,3.4),.06,'#8a5230')
        for q in snap()-o: q.matrix_world=Matrix.Translation((3.4,17,0))@Matrix.Rotation(.3,4,'Y')@Matrix.Translation((-3.4,-17,0))@q.matrix_world
        B((0,175,-.1),(500,26,.3),'#2a7ab8',bev=0,w=0)
    # headland and palms
    for x,y,r,q in((-26,60,9,.7),(-17,70,6,.6),(27,64,9,.75)): ico((x,y,-1),r,'#4f9a78',3,q,.05,.07,noise=.3)
    for x,y,s in((-3.0,9.5,1.0),(3.3,11,.9)):
        P=[(x+.09*i*i*.14*(-1 if x>0 else 1),y,i*.62) for i in range(8)]
        for a,b in zip(P,P[1:]): rod(a,b,.15*s,'#a87c50',w=.014,noise=4)
        tx,ty,tz=P[-1]
        for k in range(9):
            a=k*.7; pp=[(tx+math.cos(a)*r,ty+math.sin(a)*r*.8,tz+.45*math.sin(r*1.5)-r*r*.16) for r in(0,.5,1.0,1.5,2.0)]
            for u,(m,n) in enumerate(zip(pp,pp[1:])): rod(m,n,(.17,.2,.16,.09)[u],random.choice(('#3f9a3a','#58b34a','#6cc05a')),w=.012)
        [ico((tx+q,ty-.15,tz-.15),.16,'#7a4c32',2,1,.01,.02) for q in(-.18,.16)]
    if not dry: cloud(-5,80,20,3.2); cloud(8,86,26,2.8)
    else: cloud(6,84,22,3)
    look((0,-5.6,2.4),(0,3.2,1.75),30); shoot(W_)
if W_ in('up','vill'):
    world('#2a7cf0','#c8ecff',1.05); sun(4.6,(50,0,-30),(1,.94,.8)); random.seed(11)
if W_=='up':
    # looking up the hill: path, the stone, and the village at the top
    zz=lambda x,y:(max(0,y+2)*.17+.05*math.sin(x*1.7+y)+.04*math.sin(y*2.1-x)) if y<22 else 24*.17
    gv=[];gf=[];NX,NY=36,40
    for j in range(NY):
        for i in range(NX): x=-14+28*i/(NX-1);y=-7+34*j/(NY-1); gv.append((x,y,zz(x,y)))
    for j in range(NY-1):
        for i in range(NX-1): a=j*NX+i; gf.append((a,a+1,a+NX+1,a+NX))
    mesh('hill',gv,gf,mat('#7cc552',.95,0,.8),0,None,True)
    pv=[];pf=[]
    for k in range(120):
        y=-6.5+k*.25; c=-.5+.5*math.sin(y*.35); w=.95+.06*math.sin(y*4.1)
        for q in range(7): x=c-w+2*w*q/6; pv.append((x,y,zz(x,y)+.05-(.05 if q in(0,6) else 0)))
    for k in range(119):
        for q in range(6): a_=k*7+q; pf.append((a_,a_+1,a_+8,a_+7))
    mesh('path',pv,pf,mat('#e2bd86',.95,0,1.2),0,None,True)
    slab(1.75,8.0,zz(1.75,8)-.05,.72)
    for i,(x,y,c,rf) in enumerate(((-4.6,21,'#f3e6cc','#4a5a86'),(-.6,23,'#ffe9c4','#a8483c'),(3.4,21.5,'#f3e6cc','#4a5a86'),(7.4,23,'#e8d6b8','#3f7a6a'),(-8.4,23,'#ffe9c4','#a8483c'))): house(x,y,zz(x,y),3.0,2.4,1.9,c,rf)
    for x,y,s in((-6.6,19,1.0),(5.5,19.5,1.1),(1.5,25,1.3),(-2.6,24.5,1.2),(9.5,20,1.1),(-4.2,10,.9),(4.6,11,.95)): pine(x,y,zz(x,y),s)
    for i in range(90):
        x,y=R(-6,6),R(-3.5,16)
        if abs(x+.5)>1.6 and not(.2<x<3.4 and 6.4<y<9): grass(x,y,zz(x,y),5,R(.18,.36))
    cloud(-7,80,40,3.4); cloud(9,86,46,3)
    look((0,-5.6,2.6),(0,3.2,2.75),30); shoot('up')
if W_=='vill':
    B((0,10,-.1),(50,40,.2),'#7cc552',bev=0,w=0,noise=.8,rough=.95)
    for i in range(16): ico((R(-.15,.15),-5+i*.85,-.0),1.35,'#e2bd86',3,.05,0,.03,noise=1.2,rough=.95)
    for x,y,c,rf in((-3.5,5.4,'#f3e6cc','#4a5a86'),(3.6,6.2,'#ffe9c4','#a8483c'),(-3.7,10,'#ffe9c4','#3f7a6a'),(3.8,11,'#f3e6cc','#4a5a86'),(0,14.5,'#e8d6b8','#a8483c')): house(x,y,0,3.2,2.6,2.0,c,rf)
    for x,y,s in((-1.6,12.3,1.2),(1.9,13,1.2),(-5.8,8,1.4),(5.9,8.6,1.4),(-6.4,14,1.7),(6.6,15,1.6)): pine(x,y,0,s)
    for x in(-1.55,1.6): rod((x,3.6,0),(x,3.6,2.2),.05,'#7a4c32'); setm(ico((x,3.5,2.0),.24,'#ffffff',3,1.15,.014,0),glow('#ff6a4a',.8))
    for i in range(40):
        x,y=R(-4.5,4.5),R(-3.5,4)
        if abs(x)>1.5: grass(x,y,0,5,R(.16,.32))
    cloud(-6,80,24,3.2); cloud(7,86,29,2.8)
    look((0,-5.6,2.45),(0,3.2,1.9),30); shoot('vill')

if W_ in('farm','farmfg','eaten'):
    random.seed(12); world('#2f7cf0','#ffe0b0',1.05); sun(4.6,(50,0,-34),(1,.92,.76))
    B((0,14,-.12),(70,50,.2),'#86c456',bev=0,w=0,noise=.8,rough=.95)
    # parade yard
    for i in range(22): ico((R(-.2,.2),-6+i*.75,-.02),3.6+.3*math.sin(i),'#dcb37c',3,.02,0,.02,noise=1.0,rough=.95)
    for i in range(60): x=R(-4,4); ico((x,R(-3.6,8),.03),R(.04,.1),random.choice(('#c49a66','#f0d2a0')),1,.6,.008,.12)
    # wheat behind the fence
    EAT=W_=='eaten'
    for j in range(0 if EAT else 13):
        for i in range(44):
            x=-13+i*.6+R(-.2,.2); y=12.6+j*.9; h=R(.95,1.3); rod((x,y,0),(x+R(-.12,.12),y,h),.05,'#d9a83a',w=0); ico((x,y,h),.17,random.choice(('#f2c84a','#e8b53a','#ffd96a')),1,1.9,.012 if j<4 else 0,.05)
    if not EAT: B((0,20,.35),(60,14,.7),'#d9a83a',bev=0,w=0,noise=2)
    else:
        B((0,20,.0),(60,16,.2),'#a87a4c',bev=0,w=0,noise=1.4)
        for q in range(130): x=R(-9,9); y=R(12.4,19); h=R(.15,.45); rod((x,y,0),(x+R(-.08,.08),y,h),.045,'#c49a5a',w=0)
    # hills and windmill-free skyline
    for x,y,r,c in((-16,46,13,'#6fb04e'),(4,54,15,'#7dbd58'),(22,46,12,'#64a548')): ico((x,y,-5),r,c,3,.7,.05,.03,noise=.4,rough=.95)
    # barn
    bx,by=3.9,10.4; B((bx,by,1.7),(4.2,3.4,3.4),'#d0453c',noise=1.2,w=.02)
    mesh('gb',[(bx-2.1,by-1.7,3.4),(bx+2.1,by-1.7,3.4),(bx+1.5,by-1.7,4.7),(bx,by-1.7,5.5),(bx-1.5,by-1.7,4.7),(bx-2.1,by+1.7,3.4),(bx+2.1,by+1.7,3.4),(bx+1.5,by+1.7,4.7),(bx,by+1.7,5.5),(bx-1.5,by+1.7,4.7)],[(0,1,2,3,4),(9,8,7,6,5),(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0)],mat('#d0453c',.8,0,1.2),.018)
    for a,b in(((-2.35,3.25),(-1.6,4.75)),((-1.6,4.75),(0,5.65)),((0,5.65),(1.6,4.75)),((1.6,4.75),(2.35,3.25))):
        mesh('rfp',[(bx+a[0],by-2.0,a[1]),(bx+b[0],by-2.0,b[1]),(bx+b[0],by+2.0,b[1]),(bx+a[0],by+2.0,a[1]),(bx+a[0],by-2.0,a[1]+.18),(bx+b[0],by-2.0,b[1]+.18),(bx+b[0],by+2.0,b[1]+.18),(bx+a[0],by+2.0,a[1]+.18)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)],mat('#5a5470',.8,0,2),.018)
    for s in(-1,1): 
        B((bx+s*.62,by-1.76,1.2),(1.2,.12,2.4),'#b8352e'); [B((bx+s*.62+q,by-1.84,1.2),(.1,.06,2.4),'#fff6e6',w=.008) for q in(-.55,.55)]; [B((bx+s*.62,by-1.84,z),(1.2,.06,.1),'#fff6e6',w=.008) for z in(.06,1.2,2.36)]; rod((bx+s*1.1,by-1.86,.1),(bx+s*.12,by-1.86,1.15),.05,'#fff6e6',w=.008)
    setm(B((bx,by-1.76,3.9),(.9,.1,.8),'#ffffff'),glow('#4a2a3a',.3)); [B((bx+q,by-1.8,3.9),(.1,.1,.98),'#fff6e6') for q in(-.47,.47)]
    # tree and hay
    cyl((-4.4,10.8,1.1),.22,2.2,'#7a4c32',noise=4)
    if EAT: [rod((-4.4,10.8,1.9),(-4.4+a,10.8,b),.09,'#7a4c32',w=.012) for a,b in((-1.3,3.6),(-.5,4.2),(.5,4.1),(1.2,3.4),(-.9,2.9),(.9,2.8))]
    else: [ico((-4.4+a,10.8+q,b),r,c,3,.95,.018,.06) for a,q,b,r,c in((0,0,3.0,1.25,'#4a9a3e'),(.8,-.3,2.5,.8,'#5ab04a'),(-.8,-.3,2.6,.8,'#408c38'))]
    for x,y,z in((-3.6,6.9,.45),(-4.7,7.1,.45),(-4.1,7.0,1.2)): cyl((x,y,z),.45,1.0,'#f0c654',(H,0,0),noise=5,w=.018)
    cloud(-5.5,60,27,2.8); cloud(6.5,64,30,2.6)
    BG=list(S.objects)
    fz=[]; o=snap()
    for i in range(12):
        x=-6.6+i*1.2
        B((x,8.2,.62),(.2,.16,1.3),'#fff6e6',noise=3,w=.016)
    for z in(.45,.95): B((0,8.12,z),(14.4,.1,.17),'#fff6e6',noise=3,w=.016)
    look((0,-5.6,2.55),(0,3.2,1.8),30)
    if W_=='farmfg': shoot('farmfg',True,[q for q in BG if q.type not in('LIGHT','CAMERA')])
    else: shoot(W_)

if W_=='garden':
    random.seed(21); world('#2f7cf0','#ffe0b0',1.0); sun(4.2,(50,0,-34),(1,.92,.76))
    B((0,14,-.12),(70,50,.2),'#7cc552',bev=0,w=0,noise=.8,rough=.95)
    for j in range(5):
        y=1.6+j*1.55
        for s in(-1,1):
            o=ico((s*2.6,y,-.02),1,'#7a4c32',3,.22,.014,.04,noise=2.4); o.scale=(1.75,.52,1)
            for i in range(4):
                x=s*(1.35+i*.85)
                if j%2==0: 
                    for a in range(6): t=a*1.047; ico((x+.2*math.cos(t),y-.02+.2*math.sin(t),.36),.2,('#6cc05a','#58b34a')[a%2],2,.8,.012,.08)
                    ico((x,y,.46),.22,'#a8e08a',2,1,.012,.05)
                else:
                    for a in range(5): t=a*1.256; rod((x,y,.2),(x+.2*math.cos(t),y+.2*math.sin(t),.8),.05,'#4aa03f',w=.01)
                    ico((x,y-.05,.26),.17,'#ff8a2e',2,1,.012,.03)
    for i in range(16): B((-6.6+i*.88,10,.7),(.5,.12,1.5),'#fff6e6',noise=2,w=.016)
    for z in(.4,1.0): B((0,10.08,z),(15,.08,.16),'#fff6e6')
    house(3.2,14,0,4.4,3.0,2.5,'#ffe9c4','#a8483c')
    for x,y,s in((-4.8,13,1.7),(-2.8,15,1.4)): pine(x,y,0,s)
    for i in range(30): 
        x=R(-1.0,1.0); grass(x,R(-3.4,9),0,4,R(.1,.2))
    for x,y,r,c in((-16,46,13,'#6fb04e'),(4,54,15,'#7dbd58')): ico((x,y,-5),r,c,3,.7,.05,.03,noise=.4,rough=.95)
    cloud(-5.5,60,27,2.8); cloud(6.5,64,30,2.6)
    look((0,-5.6,2.55),(0,3.2,1.8),30); shoot('garden')
if W_=='barnin':
    random.seed(9); world('#ffd9a8','#ffe8c8',.35); lamp((0,1.5,5.6),420,(1,.76,.42),.5); lamp((0,-4,3.4),240,(1,.84,.66),1.4)
    for i in range(18): B((-6+i*.7,3,-.05),(.69,18,.1),'#a8683c',noise=2.4,w=.01)
    for i in range(20): B((-6.6+i*.7,9,6),(.69,.2,12.4),random.choice(('#b8432f','#c04a36')),noise=2,w=.012)
    for s in(-1,1): B((s*4.3,3,6),(.2,14,12),'#a83c2c',noise=2); [B((s*4.1,y,6),(.3,.34,12),'#7a4c32',noise=3) for y in(1,5,8.4)]
    for z in(7.0,): B((0,5,z),(9,.4,.45),'#7a4c32',noise=3)
    # three-storey bunks along the back
    for lv,z in enumerate((.9,2.75,4.6)):
        B((0,7.6,z),(7.8,1.9,.18),'#c98a4a',noise=2.4,w=.018); B((0,6.62,z+.2),(7.8,.1,.3),'#e0a860',noise=2.4,w=.014)
        for i in range(90): a=R(-3.7,3.7); rod((a,R(6.8,8.2),z+.1),(a+R(-.3,.3),R(6.6,8.2),z+R(.2,.42)),.035,random.choice(('#f2cc5a','#e0b440')),w=.006)
    for x in(-3.8,-1.27,1.27,3.8): B((x,6.6,3.0),(.24,.24,6.4),'#8a5230',noise=3,w=.016)
    for i in range(120): x=R(-4,4); rod((x,R(-3,6),.02),(x+R(-.3,.3),R(-3,6),.05) if 0 else (x+R(-.3,.3),R(-3,6)*0+R(-3,6),.05),.02,'#f2cc5a',w=0) if 0 else None
    rod((0,1.5,8),(0,1.5,6.2),.03,'#3a3448'); cyl((0,1.5,6.0),.5,.4,'#3a5a4a',r2=.14); setm(ico((0,1.5,5.75),.16,'#ffffff',2,1,.01,0),glow('#fff0b8',3))
    look((0,-5.6,2.55),(0,3.2,2.6),30); shoot('barnin')

def palm(x,y,s=1,lean=1,z=0):
    P=[(x+lean*.1*i*i*.14*s,y,z+i*.62*s) for i in range(8)]
    for a,b in zip(P,P[1:]): rod(a,b,.15*s,'#a87c50',w=.014,noise=4)
    tx,ty,tz=P[-1]
    for k in range(10):
        a=k*.63+.2; pp=[(tx+math.cos(a)*r*s,ty+math.sin(a)*r*.8*s,tz+(.45*math.sin(r*1.5)-r*r*.16)*s) for r in(0,.5,1.0,1.5,2.0)]
        for u,(m,n) in enumerate(zip(pp,pp[1:])): rod(m,n,(.17,.24,.2,.1)[u]*s,('#3f9a3a','#58b34a','#6cc05a')[k%3],w=.014)
    [ico((tx+q,ty-.15,tz-.2),.17*s,'#7a4c32',2,1,.012,.02) for q in(-.2,.18)]
def bigwave(y0,h,cx=0,W=17,foam=1,fall=0):
    # curling wall of water: profile runs from the back, over the lip, down the hollow face
    pr=[(6,-.4),(3.6,.52),(1.6,.88),(.2,1.0),(-1.0,1.0),(-1.75,.93),(-2.1,.83),(-1.9,.76),(-1.2,.72),(-.35,.6),(.15,.44),(.2,.28),(-.2,.13),(-1.1,.03),(-2.4,-.02)]
    cs=['#0e4f9a','#1766b4','#1f7ec8','#4ab4e4','#8fdcf4','#d8f6ff','#bfeefc','#5fc4ea','#2f9ad6','#1f80c4','#1a6eb2','#1f80c4','#49b0de','#a8e6f6']
    N=90; k=h/7; H_=lambda x: h*(1-fall*abs(x-cx)/W+.05*math.sin(x*.9)+.03*math.sin(x*2.3+1)); Y_=lambda x: y0+.35*math.sin(x*.7)+.05*(x-cx)**2*.35
    vs=[];
    for i in range(N):
        x=cx-W+2*W*i/(N-1)
        for j,(a,b) in enumerate(pr): vs.append((x+.12*math.sin(j*2+i*.5),Y_(x)+a*k*1.15+.12*math.sin(i*.8+j),max(-.3,b*H_(x)+.06*math.sin(i*.6+j*1.3))))
    m=len(pr); fs=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(N-1) for j in range(m-1)]
    o=mesh('wv',vs,fs,mat(cs[0],.25),0,None,True); o.data.materials.clear(); [o.data.materials.append(mat(c,.22,0,.5)) for c in cs]
    for q,p in enumerate(o.data.polygons): p.material_index=(q%(m-1))
    sb=o.modifiers.new('s','SUBSURF'); sb.levels=sb.render_levels=1
    # ribs of light and dark running up the face
    for i in range(int(W*2.4)):
        x=cx-W+i/1.2+R(-.2,.2); pp=[(x+.25*math.sin(j),Y_(x)+pr[j][0]*k*1.15-.06,pr[j][1]*H_(x)) for j in range(8,14)]
        for a,b in zip(pp,pp[1:]): rod(a,b,.045*k,random.choice(('#a8ecff','#e8fbff','#0f5aa0')),w=0)
    for i in range(int(W*7*foam)):
        x=cx+R(-W,W); t=random.random(); ico((x,Y_(x)-R(1.3,2.35)*k*1.15,H_(x)*R(.76,.98)),R(.16,.52)*k,random.choice(('#ffffff','#f2fbff','#e2f5ff')),3,.92,.024,.03,rough=.9); fm=S.objects[-1]; [setattr(q,'use_smooth',True) for q in fm.data.polygons]
    for i in range(int(W*4*foam)):
        x=cx+R(-W,W); ico((x,Y_(x)-R(.8,3.2)*k,R(-.1,.35)),R(.2,.55)*k,random.choice(('#ffffff','#eaf8ff')),3,.85,.02,.03,rough=.9); [setattr(q,'use_smooth',True) for q in S.objects[-1].data.polygons]
    for i in range(int(W*5)):
        x=cx+R(-W*.7,W*.7); ico((x,Y_(x)-R(2,5)*k,H_(x)*R(.5,1.15)),R(.03,.12),'#ffffff',1,1,.01,.02)
def beachhouse(x,y,z=0,s=1,rz=0,rx=0,ry=0):
    o=snap(); L=lambda a,b,c:(a*s,b*s,c*s); BB=lambda l,d,c,**q: B(L(*l),L(*d),c,**q)
    [cyl(L(a,b,.35),.09*s,.7*s,'#8a5a3a',noise=3) for a in(-1.5,1.5) for b in(-1.2,1.2)]
    BB((0,-.3,.75),(3.7,3.3,.14),'#c98a4a',noise=2.4,w=.018)
    BB((0,.1,1.75),(3.0,2.2,1.9),'#fff1cf',noise=1.2,w=.02)
    for q in range(6): BB((0,-1.02,1.0+q*.3),(3.02,.03,.03),'#d8c090',w=0,bev=0)
    mesh('br',[L(*v) for v in((-1.9,-1.5,2.6),(1.9,-1.5,2.6),(1.9,1.5,2.6),(-1.9,1.5,2.6),(-1.9,0,3.7),(1.9,0,3.7))],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],mat('#ff7a5a',.7,0,2),.02)
    for q in range(8): rod(L(-1.75+q*.5,-1.53,2.64),L(-1.75+q*.5,-.02,3.72),.035*s,'#d8553c',w=.008)
    BB((-.75,-1.04,1.5),(.72,.08,1.35),'#2f8fd8',w=.016); ico(L(-.5,-1.12,1.45),.05*s,'#ffd24a',2,1,.008,0)
    for a in(.65,): 
        BB((a,-1.04,1.75),(1.0,.08,.85),'#ffffff',w=.016); setm(BB((a,-1.08,1.75),(.84,.06,.69),'#ffffff'),glow('#ffe2a0',.8)); BB((a,-1.12,1.75),(.05,.05,.7),'#ffffff'); BB((a,-1.12,1.75),(.84,.05,.05),'#ffffff'); BB((a,-1.14,1.24),(1.1,.22,.16),'#e8424e'); [ico(L(a-.4+q*.2,-1.18,1.38),.1*s,('#ff8fb0','#ffd75a','#ffffff')[q%3],1,.8,.01,.08) for q in range(5)]
    for q in range(9): BB((-1.75+q*.44,-1.85,1.05),(.07,.07,.55),'#ffffff')
    BB((0,-1.85,1.35),(3.7,.1,.08),'#ffffff')
    BB((0,-1.2,2.42),(1.5,.08,.36),'#c98a4a',w=.014); text('HOME',L(0,-1.27,2.42),.3*s,'#fff6e6')
    M4=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
    for q in snap()-o: q.matrix_world=M4@q.matrix_world
def umb(x,y,z=0,s=1,rx=0,ry=0):
    o=snap(); rod((0,0,0),(0,0,2.6*s),.05*s,'#fff6e6')
    n=12; vs=[(0,0,2.95*s)]+[(1.45*s*math.cos(i*6.2832/n),1.45*s*math.sin(i*6.2832/n),2.3*s) for i in range(n)]
    ob=mesh('um',vs,[(0,i+1,(i+1)%n+1) for i in range(n)],mat('#e8424e',.7),.02); ob.data.materials.append(mat('#fff6e6',.7)); 
    for i,p in enumerate(ob.data.polygons): p.material_index=0 if i%2 else 2
    M4=Matrix.Translation((x,y,z))@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
    for q in snap()-o: q.matrix_world=M4@q.matrix_world
def cooler(x,y,z,s=1,rz=.3):
    o=snap(); B((0,0,.3*s),(.9*s,.6*s,.6*s),'#2f9ad6',bev=.06,w=.018); B((0,0,.64*s),(.96*s,.66*s,.14*s),'#ffffff',bev=.04,w=.018); B((0,-.31*s,.32*s),(.5*s,.03*s,.2*s),'#ffffff',w=.01); rod((-.4*s,-.1*s,.72*s),(.4*s,-.1*s,.72*s),.04*s,'#8b98b4')
    for q in snap()-o: q.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@q.matrix_world
def surf(x,y,z,s=1,ry=.12):
    ob=ico((0,0,0),1,'#ffd24a',3,1,.03,0); ob.scale=(.36*s,.07*s,1.5*s); ob.matrix_world=Matrix.Translation((x,y,z+1.35*s))@Matrix.Rotation(ry,4,'Y')@Matrix.Diagonal((.36*s,.07*s,1.5*s,1))
    o2=B((0,0,0),(.12*s,.17*s,2.5*s),'#e8424e',w=0); o2.matrix_world=Matrix.Translation((x,y,z+1.35*s))@Matrix.Rotation(ry,4,'Y')
if W_=='tb':
    random.seed(31); world('#12256a','#ffb27a',.8); sun(5.2,(56,0,-46),(1,.86,.62))
    B((0,4,-.1),(60,34,.2),'#f2cf8a',bev=0,w=0,noise=.7,rough=.95)
    for i in range(70): ico((R(-6,6),R(-4,9),.0),R(.03,.11),random.choice(('#ffffff','#ffb0a0','#d9b27a','#c49a66')),1,.6,.008,.12)
    for i in range(12): x=R(-4,4); y=R(-3,3); B((x,y,.0),(R(.12,.2),R(.24,.3),.02),'#d2a565',w=0)
    bigwave(16.5,11.5,0,20)
    beachhouse(-3.3,9.6,0,1.15,.28)
    palm(4.6,10.6,1.25,-1); palm(-6.4,11.6,1.3,1); palm(6.6,12.6,1.1,1)
    umb(2.55,3.7,0,1.05,.0,.16); cooler(2.75,2.2,0,.95); surf(-3.55,5.6,0,1.05,.16)
    # sandcastle, bucket, ball, towel
    for a,b,h in((0,0,.5),(.5,.1,.38),(-.45,.1,.38)): cyl((-2.1+a,1.6+b,h/2),.27,h,'#e0b066',noise=2,w=.016); cyl((-2.1+a,1.6+b,h+.12),.25,.3,'#e8bc74',r2=.02,w=.014)
    rod((-2.1,1.6,.7),(-2.1,1.6,1.15),.02,'#7a4c32'); B((-1.97,1.6,1.07),(.26,.02,.15),'#e8424e'); cyl((-1.25,1.15,.16),.17,.34,'#e8424e',r2=.21,w=.014)
    for i in range(5): B((1.6-.0,.9+i*.36,.02),(1.3,.36,.03),('#ff5a78','#fff6ea')[i%2],w=.01,bev=0)
    # beach things in the wind
    for i in range(26): ico((R(-6,6),R(4,12),R(1.5,7)),R(.05,.12),random.choice(('#58b34a','#ffd24a','#ffffff')),1,.5,.01,.2)
    for x,y,z,s,c in((-9,62,44,6,'#4a4a92'),(8,66,50,7,'#40408a'),(-2,70,58,7,'#36367c'),(15,60,40,5,'#6a5a9a'),(-16,58,36,5,'#7a62a0')):
        for a,e,r in((-1.3,0,.8),(-.4,.35,1.0),(.6,.2,1.1),(1.6,-.05,.8),(2.5,-.15,.5)): setm(ico((x+a*s*.8,y,z+e*s),r*s*.8,'#ffffff',3,.5,0,.04),glow(c,.55))
    look((.1,-5.4,1.25),(0,4.4,3.0),23); shoot('tb')
if W_=='tw':
    random.seed(8); world('#2a78ee','#ffe2b4',1.0); sun(5.0,(54,0,-42),(1,.9,.72))
    B((0,80,-7.2),(300,150,.2),'#1f8ed2',bev=0,w=0,noise=.12,rough=.25)
    for i in range(34): B((R(-30,30),R(26,90),-7.0),(R(2,5),.22,.04),'#dff8ff',bev=0,w=0)
    # hilltop, then the slope down to the bay
    B((0,1,-.5),(18,13,1),'#7cc552',bev=.3,w=0,noise=.9,rough=.95)
    gv=[];gf=[];NX,NY=30,24
    for j in range(NY):
        for i in range(NX): x=-20+40*i/(NX-1); y=6.8+17*j/(NY-1); gv.append((x,y,-.15-6.9*((y-6.8)/17)**.8+.18*math.sin(x*1.4+y)))
    for j in range(NY-1):
        for i in range(NX-1): a=j*NX+i; gf.append((a,a+1,a+NX+1,a+NX))
    mesh('sl',gv,gf,mat('#6cb84a',.95,0,.8),0,None,True)
    zz=lambda y:-.15-6.9*(max(0,y-6.8)/17)**.8
    for i,(x,y,c,rf) in enumerate(((-3.6,9.6,'#f3e6cc','#a8483c'),(-1.0,11.4,'#ffe9c4','#4a5a86'),(4.7,10.2,'#ffe9c4','#3f7a6a'),(-5.6,14,'#f3e6cc','#4a5a86'),(-2.6,16.5,'#ffe9c4','#a8483c'),(-8.6,17.5,'#ffe9c4','#3f7a6a'),(-4.6,19.5,'#f3e6cc','#a8483c'),(-1.0,20.5,'#e8d6b8','#4a5a86'),(6.6,15,'#f3e6cc','#a8483c'),(9,18.5,'#ffe9c4','#4a5a86'))): house(x,y,zz(y)*.42-.9,2.3,1.9,1.6,c,rf)
    for x,y,s in((-7.4,12.4,1.2),(-3.9,12.8,1.0),(4.9,12.6,1.2),(8.4,13,1.4),(-.4,17.6,1.1),(-6.7,20,1.2)): pine(x,y,zz(y)-.1,s)
    for i in range(16): B((-.1+.5*math.sin(i*.6),-4+i*.82,.02),(2.0+R(-.1,.1),.74,.07),random.choice(('#d8cbb8','#cfc0aa','#e2d6c2')),noise=2,w=.012)
    slab(1.55,5.2,0,1.36)
    for i in range(16): a=R(0,6.28); x=1.55+math.cos(a)*2.1; y=5.0+math.sin(a)*1.1; ico((x,y,.1),R(.14,.34),random.choice(('#8f8ba6','#a9a6bd','#7a7692')),2,.8,.014,.14,noise=2)
    # stone lanterns, fence and flowers
    for x,y in((-1.5,4.6),(4.5,4.2)):
        cyl((x,y,.12),.34,.24,'#9a96b0',noise=2); cyl((x,y,.7),.14,1.0,'#a9a6bd',noise=2); B((x,y,1.4),(.55,.55,.46),'#b8b4ca',noise=2); setm(B((x,y-.27,1.4),(.3,.06,.28),'#ffffff'),glow('#ffc870',2)); mesh('lr',[(x-.5,y-.5,1.62),(x+.5,y-.5,1.62),(x+.5,y+.5,1.62),(x-.5,y+.5,1.62),(x,y,2.05)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],mat('#8f8ba6',.9,0,2),.016)
    for i in range(16):
        x=-7.6+i*1.0
        if -2.6<x<3.8: continue
        B((x,6.6,.45),(.16,.14,1.0),'#8a5a3a',noise=3)
    for s in((-7.6,-2.6),(4.0,8.4)): [rod((s[0],6.55,z),(s[1],6.55,z),.05,'#a8703f') for z in(.35,.75)]
    for i in range(130):
        x,y=R(-6,6),R(-3.6,6.2)
        if abs(x)>1.3 and not(-.6<x<3.8 and 3.7<y): grass(x,y,0,5,R(.16,.4))
    for i in range(50):
        x,y=R(-5,5),R(-3,6)
        if abs(x)>1.4: ico((x,y,R(.14,.3)),R(.06,.11),random.choice(('#ff8fb0','#ffd75a','#ffffff')),1,.7,.01,.1)
    # cherry tree framing the top corner
    for a,b,r in(((-5.0,4.2,0),(-4.5,4.2,2.6),.3),((-4.5,4.2,2.6),(-3.4,4.0,4.6),.2),((-4.5,4.2,2.6),(-5.4,4.0,4.8),.2),((-3.4,4.0,4.6),(-1.9,3.8,5.6),.12)): rod(a,b,r,'#6a4238',w=.018,noise=4)
    for i in range(34): a=random.random(); ico((-5.4+a*4.3+R(-.4,.4),R(3.4,4.6),4.9+a*1.0+R(-.6,.7)),R(.4,.8),random.choice(('#ff9ec0','#ffb4d0','#ff8ab0','#ffc8dc')),2,.85,.018,.12)
    for i in range(40): ico((R(-5,5),R(0,7),R(.6,6)),R(.04,.07),'#ffb4d0',1,.4,.008,.2)
    cloud(-7,70,20,3.2); cloud(9,76,25,3.4); cloud(1,90,14,2.6)
    look((-.3,-5.3,1.5),(.15,4,2.55),24); shoot('tw')
if W_=='tc':
    random.seed(17); world('#1a3a9a','#ffc08a',.9); sun(5.2,(50,0,-40),(1,.88,.66))
    gv=[];gf=[];NX,NY=34,34
    zz=lambda x,y:-.15*y+.07*math.sin(x*1.5+y)+.05*math.sin(y*2.1-x)
    for j in range(NY):
        for i in range(NX): x=-15+30*i/(NX-1);y=-6+22*j/(NY-1); gv.append((x,y,zz(x,y)))
    for j in range(NY-1):
        for i in range(NX-1): a=j*NX+i; gf.append((a,a+1,a+NX+1,a+NX))
    mesh('hl',gv,gf,mat('#74c04c',.95,0,.8),0,None,True)
    pv=[];pf=[]
    for k in range(90):
        y=-5.8+k*.22; c=.7*math.sin(y*.3); w=1.45+.08*math.sin(y*4.1)
        for q in range(7): x=c-w+2*w*q/6; pv.append((x,y,zz(x,y)+.05-(.05 if q in(0,6) else 0)))
    for k in range(89):
        for q in range(6): a_=k*7+q; pf.append((a_,a_+1,a_+8,a_+7))
    mesh('pt',pv,pf,mat('#e2bd86',.95,0,1.2),0,None,True)
    bigwave(15.5,11.5,0,19)
    beachhouse(-3.4,10.6,3.7,1.1,.4,.2,.5); umb(3.7,9.6,4.6,1.0,.6,-1.0); surf(4.6,8.6,1.2,1.1,.9); palm(6.4,11,1.2,-2.2,-1)
    cooler(1.9,8.2,3.0,.9,1.0)
    # spray and splashes breaking over the path
    for i in range(110): x=R(-8,8); ico((x,R(7.6,9.4),-1.3+abs(random.gauss(0,.9))),R(.2,.6),random.choice(('#ffffff','#eaf8ff','#d2effc')),3,.88,.02,.03,rough=.9); [setattr(q,'use_smooth',True) for q in S.objects[-1].data.polygons]
    for i in range(70): ico((R(-6,6),R(3,8),R(-.4,5)),R(.03,.1),'#ffffff',1,1,.01,.02)
    for x,y,s in((-4.0,4.6,1.15),(4.3,5.2,1.25),(-5.6,7,1.4)): pine(x,y,zz(x,y),s)
    for i in range(16):
        for s in(-1,1): 
            y=-4+i*.95; x=s*(2.35)+.7*math.sin(y*.3)
            if i%2==0 and y<7: rod((x,y,zz(x,y)-.1),(x+R(-.08,.08),y,zz(x,y)+.75),.07,'#8a5a3a',w=.014,noise=3)
    for i in range(110):
        x,y=R(-6,6),R(-4.2,7)
        if abs(x-.7*math.sin(y*.3))>1.7: grass(x,y,zz(x,y),5,R(.18,.42))
    for i in range(26): x,y=R(-5,5),R(-3.6,6); (abs(x)>2) and ico((x,y,zz(x,y)+.12),R(.12,.3),random.choice(('#8f8ba6','#a9a6bd')),2,.8,.014,.14,noise=2)
    for x,y,z,s,c in((-9,62,44,6,'#4a4a92'),(8,66,50,7,'#40408a'),(-2,70,58,7,'#36367c'),(15,60,40,5,'#6a5a9a'),(-16,58,36,5,'#7a62a0')):
        for a,e,r in((-1.3,0,.8),(-.4,.35,1.0),(.6,.2,1.1),(1.6,-.05,.8),(2.5,-.15,.5)): setm(ico((x+a*s*.8,y,z+e*s),r*s*.8,'#ffffff',3,.5,0,.04),glow(c,.55))
    look((.1,-5.4,1.75),(0,4.4,2.6),23); shoot('tc')
GS={}
def GG(x,y,z,n,h,c):
    for i in range(n):
        a=R(0,6.28); d=R(.05,.22)*h/.45; k=h*R(.6,1.15); r=.05*h/.45; q=random.choice(c); V,F_=GS.setdefault(q,([],[])); o=len(V); bx,by=x+math.cos(a)*d*.3,y+math.sin(a)*d*.3
        V.extend([(bx+r*math.cos(j*1.571),by+r*math.sin(j*1.571),z-.02) for j in range(4)]+[(bx+math.cos(a)*d*.8,by+math.sin(a)*d*.8,z+k)]); F_.extend([(o+j,o+(j+1)%4,o+4) for j in range(4)])
def GD(w=.01):
    for q,(V,F_) in GS.items(): mesh('gr',V,F_,mat(q,.9),w)
if W_ in('hill','hillb','fpine','fpineb'):
    random.seed(21); BN=W_ in('hillb','fpineb')
    if BN: world('#5a6ad0','#ffc890',1.0); sun(4.2,(52,0,-34),(1,.86,.7))
    else: world('#33206e','#ff9040',.95); sun(4.6,(50,0,-34),(1,.8,.55))
    def tree(x,y,s,z=0):
        if BN:
            rod((x,y,z),(x+.1*s,y,z+3.1*s),.13*s,'#2c2430',w=.014,noise=4)
            for q in range(7): a=q*1.3+x; h=(.9+q*.3)*s; rod((x+.03,y,z+h),(x+math.cos(a)*(.95-q*.09)*s,y+math.sin(a)*.4*s,z+h+.3*s),.05*s,'#2c2430',w=.012)
        else: pine(x,y,z,s*1.25)
    if W_[0]=='f':
        tree(0,2,1.5); look((0,-5.6,2.55),(0,3.2,1.8),30); shoot(W_,True)
    else:
        g0,dirt='#dcae4c','#c98f4a'
        if BN: g0,dirt='#38303c','#2c2632'
        B((0,14,-.12),(80,60,.2),g0,bev=0,w=0,noise=.8,rough=.95)
        for i in range(26): ico((R(-6,6),R(-3,11),-.02),R(.7,1.7),random.choice(('#4a404c','#2c2632','#544854') if BN else('#c99a3e','#e8c060','#d0a040')),3,.02,0,.05,noise=1.2,rough=.95)
        cg=('#241e2a','#3c343e','#5a4e58') if BN else('#e8b84a','#f4cf6a','#c98f34')
        for i in range(140 if BN else 620):
            x=R(-7,7); y=R(-3.4,11.5)
            if abs(x)<2.0 and y<2.5 and random.random()<.55: continue
            GG(x,y,0,5,R(.12,.22) if BN else R(.22,.55),cg)
        for i in range(26):
            x=R(-7,7); y=R(-3,11)
            if abs(x)<2.6 and y<4: continue
            ico((x,y,.05),R(.09,.3),random.choice(('#8a849a','#a49eb4','#726c86') if not BN else('#5a5462','#6c6674','#48424e')),2,.75,.013,.14,noise=2)
        if BN:
            for i in range(60): ico((R(-6,6),R(-3,11),.0),R(.05,.14),random.choice(('#e8e0e0','#b8aeb4','#8a8088')),1,.35,0,.2)
            for i in range(26): setm(ico((R(-6,6),R(0,12),.03),R(.03,.07),'#ff7a2a',1,.6,0,.1),glow('#ff7a2a',3))
        for x,y,s in((-5.0,9.4,1.15),(5.1,9.0,1.25),(-7.4,12.5,1.5),(7.8,12.6,1.5),(-3.4,13.8,1.2),(3.6,14.4,1.25),(.4,16.4,1.2),(-1.9,17.5,1.3),(2.4,18,1.3),(-5.6,17,1.4),(6.1,17.5,1.4)): tree(x,y,s)
        for x,y,r,h,c in((-13,44,13,.75,'#4a3a7a'),(5,52,15,.8,'#5a4488'),(21,44,12,.7,'#463672')): ico((x,y,-4),r,c if not BN else '#8a7ab8',3,h,.05,.09,noise=.4,rough=.95)
        for x,y,z,s,c in((-8,60,31,4,'#7a4a8a'),(8,64,35,4.6,'#6a3f86'),(0,70,43,4.6,'#523074')):
            c='#fff0e0' if BN else c
            for a,e,r in((-1.3,0,.8),(-.4,.35,1.0),(.6,.2,1.1),(1.6,-.05,.8)): setm(ico((x+a*s*.8,y,z+e*s),r*s*.8,'#ffffff',3,.5,0,.04),glow(c,.6))
        GD(); look((0,-5.6,2.55),(0,3.2,1.8),30); shoot(W_)
if W_ in('top','topb'):
    random.seed(5); BN=W_=='topb'; world('#ffd8a0','#ffd8a0',.7); sun(4.4,(42,0,-34),(1,.85,.62))
    B((0,0,-.1),(40,40,.2),'#38303c' if BN else '#dcae4c',bev=0,w=0,noise=.8,rough=.95)
    cg=('#241e2a','#3c343e','#5a4e58') if BN else('#e8b84a','#f4cf6a','#c98f34')
    for i in range(40): ico((R(-7,7),R(-11,11),0),R(.7,1.7),random.choice(('#4a404c','#2c2632','#544854') if BN else('#c99a3e','#e8c060','#d0a040')),3,.02,0,.05,noise=1.2,rough=.95)
    for i in range(220 if BN else 1000): GG(R(-7,7),R(-11,11),0,5,R(.15,.25) if BN else R(.3,.6),cg)
    for i in range(22): ico((R(-7,7),R(-11,11),.05),R(.12,.3),random.choice(('#8a849a','#a49eb4')),2,.75,.013,.14,noise=2)
    if BN: [ico((R(-6,6),R(-10,10),.0),R(.05,.14),random.choice(('#e8e0e0','#b8aeb4')),1,.35,0,.2) for i in range(80)]
    GD(); look((0,-.01,13),(0,0,0),30); shoot(W_)
