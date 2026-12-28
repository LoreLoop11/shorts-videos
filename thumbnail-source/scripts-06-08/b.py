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
if W_=='stop':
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
    n0=snap()
    cyl((1.3,.75,2.0),.07,4.0,'#dfe5f0',w=.016); cyl((1.3,.75,.06),.26,.14,'#8b98b4')
    cyl((1.3,.66,3.72),.62,.1,'#ffcf2e',(H,0,0),w=.02); cyl((1.3,.6,3.72),.52,.06,'#2f8a4a',(H,0,0),w=.012); text('BUS',(1.3,.55,3.72),.4,'#ffe14a')
    B((1.3,.68,2.62),(.8,.08,.95),'#fff6e6'); B((1.3,.62,2.95),(.68,.04,.16),'#3a62c0',w=.006)
    for i in range(4): B((1.3,.62,2.75-i*.13),(.6,.03,.035),'#9a93a8',w=0)
    # vine round the pole
    P=[(1.3+.13*math.cos(i*.7),.75+.13*math.sin(i*.7),.05+i*.055) for i in range(66)]
    for a,b in zip(P,P[1:]): rod(a,b,.028,'#3a8a3c',w=.008)
    for i in range(4,66,3):
        s=1 if i%2 else -1; ico((P[i][0]+s*.13,P[i][1]-.09,P[i][2]),.105,random.choice(('#5fb84c','#79cf5e','#4aa03f')),1,.75,.012,.06)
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
if W_=='rock':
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
    cloud(-6,80,17,3.2); cloud(7,86,21,2.6)
    look((0,-5.6,2.6),(0,3.2,1.75),30); shoot('rock')
