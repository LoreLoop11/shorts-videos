# sets for the shark plank and snow cannon videos
exec(open(__file__.rsplit('/',1)[0]+'/b.py').read().split("if W_=='mine':")[0])
_b=open(__file__.rsplit('/',1)[0]+'/b.py').read(); exec(_b[_b.index('def pine('):_b.index('def slab(')]); exec(_b[_b.index('def house('):_b.index('def pine(')])
random.seed(9)
def ripples(y0,y1,n,c=('#dff8ff','#7fd8ee'),x=26,z=.02,k=1.):
    for i in range(n):
        y=R(y0,y1); s=.35+.02*max(0,y); B((R(-x,x)*min(1,.25+max(0,y)/40),y,z),(R(.7,2.2)*s*2*k,.10*s*2*k,.03),random.choice(c),bev=0,w=0)
def sea(c='#1f8fd0'):
    B((0,60,-.1),(400,170,.2),c,bev=0,w=0,noise=.12,rough=.22); B((0,178,-.05),(500,70,.2),'#1a78ba',bev=0,w=0)
def isle(x,y,r): ico((x,y,-.6),r,'#4f9a78',3,.55,.05,.07,noise=.3); ico((x+r*.7,y+1,-.6),r*.6,'#5cae84',3,.6,.05,.07,noise=.3)
def hull(x0,y,z0,z1,L,cs=('#8a4a2c','#a05c34','#7a4028')):
    n=int((z1-z0)/.42)
    for i in range(n): B((x0,y-.0+.10*(n-i)*.35,z0+.21+i*.42),(L,.3,.41),cs[i%3],bev=.03,w=.02,noise=1.8)
def ship(x,y,s=1,rz=0):
    o=snap()
    for i in range(6): B((0,0,.3+i*.42),(5.2+i*.42,2.0+.12*i,.43),('#8a4a2c','#a05c34')[i%2],bev=.08,w=.03,noise=1.4)
    B((0,-1.35,2.3),(7.8,.1,.22),'#e8b53a',w=.02); B((2.9,0,3.2),(2.0,2.4,1.1),'#a05c34',w=.03,noise=1.4)
    for i in range(4): B((-2.4+i*1.35,-1.35,1.45),(.62,.12,.55),'#2a2030',w=.03); cyl((-2.4+i*1.35,-1.62,1.45),.17,.6,'#4a4a62',(H,0,0),w=.02)
    for a,h in((-1.7,8.2),(1.3,9.2)):
        cyl((a,0,h/2+1),.16,h,'#7a4c32',w=.025)
        for z,w_ in((h*.52,3.0),(h*.86,2.2)):
            rod((a-w_/2,0,z+1.1),(a+w_/2,0,z+1.1),.08,'#5a3420',w=.02); v=[]
            for q in range(7):
                for p in range(7): u=p/6*2-1; k=q/6; v.append((a+u*w_/2*(1-.05*math.sin(k*3)),-.7*math.sin(k*3.14)*(1-.4*u*u)-.1,z+1.05-k*h*.32))
            mesh('sail',v,[(q*7+p,q*7+p+1,q*7+p+8,q*7+p+7) for q in range(6) for p in range(6)],mat('#fff3df',.9),0,None,True); m=S.objects[-1].modifiers.new('s','SOLIDIFY'); m.thickness=.04
    B((1.3,-.02,10.6),(1.3,.04,.8),'#2a2030',w=.02)
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); bpy.context.view_layer.update()
    for q in snap()-o:
        if q is not e and q.parent is None: q.parent=e
    e.location=(x,y,0); e.rotation_euler=(0,0,rz); e.scale=(s,s,s)
def day(): world('#2272ea','#c8eeff',1.05); sun(4.6,(48,0,-32),(1,.95,.82))
def snowworld(dusk=0):
    if dusk: world('#5a6ad8','#ffd0b0',.95); sun(3.6,(58,0,-36),(1,.86,.72))
    else: world('#2272ea','#d8f0ff',1.0); sun(3.9,(50,0,-32),(1,.94,.84))
SN=('#f4f8ff','#e2ecff','#fbfdff')
def mound(x,y,z,r,q=.45,c=None): o=ico((x,y,z),r,c or random.choice(SN),4,q,.02,.015,rough=.9); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
def snowg(): B((0,20,-.12),(120,80,.2),'#eef4ff',bev=0,w=0,noise=.5,rough=.95); [mound(R(2.5,9)*random.choice((-1,1)),R(4,18),-.1,R(.6,1.4),.22) for i in range(26)]
def spine(x,y,s):
    pine(x,y,0,s)
    for i in range(3): cyl((x,y,(1.5+i*.6)*s),(.62-.16*i)*s,.62*s,'#f4f8ff',r2=.06*s,v=9,w=.012)
def shouse(x,y,s=1,c='#c8683c',rf='#8a3a3a',lit=1):
    o=snap(); house(0,0,0,3.0,2.4,1.9,c,rf); 
    v=[(-2.05,-1.75,1.9),(2.05,-1.75,1.9),(1.25,-.02,3.22),(-1.25,-.02,3.22)]
    B((0,-.0,3.12),(2.6,.5,.3),'#f4f8ff',bev=.12,w=.02)
    mesh('sr',[(a,b,z+q) for q in(0,.24) for a,b,z in v],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mat('#f4f8ff',.9),.02)
    B((.9,.3,3.4),(.4,.4,1.0),'#a8584a',w=.016); B((.9,.3,3.95),(.5,.5,.16),'#f4f8ff',bev=.06)
    for q in snap()-o: q.scale=[k*s for k in q.scale]; q.location=(q.location.x*s+x,q.location.y*s+y,q.location.z*s)
def peak(x,y,r,h,sd,snow=.45,c='#6a6aa8',z=-1):
    rg=random.Random(sd); n=11; m=9; v=[]
    for j in range(m):
        k=j/(m-1)
        for i in range(n*2): a=i*math.pi/n; q=r*(1-k)**1.05*(1+.17*math.sin(a*3+sd)+rg.uniform(-.10,.10)); v.append((x+math.cos(a)*q,y+math.sin(a)*q*.7,z+h*k+rg.uniform(-.02,.02)*h*(j>0)))
    N=n*2; f=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(m-1) for i in range(N)]
    o=mesh('pk',v,f,mat(c,.95,0,.35),.05); o.data.materials.append(mat('#f6faff',.9)); si=len(o.data.materials)-1
    for q,p in enumerate(o.data.polygons):
        k=(q//N)/(m-1)
        if k>1-snow+.12*math.sin((q%N)*2.1+sd) : p.material_index=si
W=W_
if W in('plank','plankx'): # looking along the ship's side: hull at left, open sea at right, camera low over the water
    day(); sea(); ripples(-3,60,150); isle(18,90,8); cloud(-6,80,30,3.4); cloud(12,90,38,4)
    hull(-6.6,3.6,-.2,4.0,7.4); B((-6.6,3.35,4.15),(7.7,.7,.3),'#e8b53a',w=.02)
    for i in range(6): cyl((-9.8+i*1.2,3.3,4.75),.09,.95,'#c98a4a',w=.016)
    B((-6.6,3.3,5.25),(7.7,.36,.2),'#7a4028',w=.02)
    for x in(-8.6,-5.4): B((x,2.9,2.4),(1.0,.2,.95),'#2a2030',w=.024); cyl((x,2.5,2.35),.26,.9,'#4a4a62',(H,0,0),w=.02)
    if W=='plank': B((-1.35,3.2,4.0),(5.3,.95,.16),'#c98a4a',w=.022,noise=2.4)
    look((0,-6.6,3.2),(0,3.2,3.3),28); shoot(W)
if W=='deck': # on deck, facing the rail and the sea
    day(); B((0,60,-6),(400,120,.2),'#1f8fd0',bev=0,w=0,noise=.12,rough=.22); ripples(14,90,90,z=-5.8,x=40,k=1.6); isle(-20,96,9); cloud(-8,90,34,4); cloud(13,96,28,4)
    planks(-7,7,-5,6.2,-.04,'#c98a50',.5); 
    for i in range(-5,6): cyl((i*1.2,6.1,.5),.1,1.0,'#a8683c',w=.016)
    B((-4.3,6.1,1.1),(6.4,.4,.2),'#7a4028',w=.02); B((4.3,6.1,1.1),(6.4,.4,.2),'#7a4028',w=.02)
    cyl((-1.75,3.6,4),.34,8,'#8a5230',w=.024,noise=2.4); [tor((-1.75,3.6,z),.36,.06,'#e8d8b0',w=.014) for z in(1.0,1.12,2.7,2.82)]
    for z in range(9): rod((3.2+z*.16,5.8,1.1+z*.72),(5.6-z*.02,5.8,1.1+z*.72),.03,'#e8d8b0',w=.01)
    for a in(0,.33,.66,1): rod((3.2+a*2.4,5.8,1.1),(4.5+a*.9,5.8,7.6),.04,'#e8d8b0',w=.012)
    for x,y in((3.5,3.2),(4.4,3.9)): cyl((x,y,.55),.5,1.1,'#a8683c',w=.02,noise=2.4,bev=.05); [tor((x,y,z),.5,.035,'#5a6484',w=.01) for z in(.25,.85)]
    v=[]; 
    for q in range(7):
        for p in range(7): u=p/6*2-1;k=q/6; v.append((-1.75+u*4,3.2-1.1*math.sin(k*3.14),9.2-k*3.2))
    mesh('sail',v,[(q*7+p,q*7+p+1,q*7+p+8,q*7+p+7) for q in range(6) for p in range(6)],mat('#fff3df',.9),0,None,True)
    look((0,-5.4,2.5),(0,3.2,1.75),30); shoot(W)
if W=='surf': # at the waterline, ship behind
    day(); sea(); ripples(-3,70,190); isle(-22,96,8); cloud(-7,84,30,3.6); cloud(10,92,36,4); ship(4.2,24,1.0,.12); look((0,-6.4,2.3),(0,6,2.4),30); shoot(W)
if W=='down': # looking straight down at the water
    world('#bfe8ff','#bfe8ff',.9); sun(4.2,(40,0,-32),(1,.96,.86)); B((0,0,-.1),(40,40,.2),'#1f8fd0',bev=0,w=0,noise=.25,rough=.25)
    for i in range(70): x,y,s=R(-5,5),R(-8,8),R(.4,1.1); [ico((x+a*s,y+.12*math.sin(a*4)*s,.0),.13*s,random.choice(('#dff8ff','#8fe0f2')),2,.12,0,.05) for a in(-.5,-.3,-.1,.1,.3,.5)]
    look((0,-.6,10),(0,0,0),26); shoot(W)
if W=='uw': # underwater
    world('#4fd0f0','#0e3f8a',1.0); sun(3.4,(24,0,-20),(.8,.95,1)); B((0,10,-.1),(70,60,.2),'#d8c088',bev=0,w=0,noise=.7,rough=.95)
    for i in range(24): ico((R(-9,9),R(0,22),-.02),R(.7,1.8),random.choice(('#e0ca94','#c8ae74')),3,.12,0,.05,rough=.95)
    for i in range(20): x=random.choice((-1,1))*R(2.6,8); ico((x,R(3,16),.2),R(.4,1.4),random.choice(('#4a5a9a','#5a6aaa','#6a5a9a')),2,.8,.024,.13,noise=1.4)
    for i in range(30):
        x,y=random.choice((-1,1))*R(2.2,7),R(2,14); c=random.choice(('#ff6a7a','#ff9a4a','#c86ae0','#3aa86a'))
        for k in range(5): a=k*1.26; rod((x,y,0),(x+.4*math.cos(a),y+.3*math.sin(a),R(.7,1.7)),.08,c,w=.014)
    look((0,-5.4,2.5),(0,3.2,2.3),30); shoot(W)
if W=='lab': # research boat, open sea behind
    day(); sea(); ripples(6,70,120); isle(16,90,8); cloud(-8,84,30,3.6)
    B((0,3.4,.9),(16,.5,1.8),'#fffdf6',w=.024,bev=.12); B((0,3.1,1.25),(16,.1,.3),'#e8424e',w=.016); B((0,3.3,1.9),(16.2,.75,.16),'#5a6484',w=.02)
    B((0,-1,.0),(16,8.6,.2),'#7fd0ea',bev=0,w=0,noise=.4,rough=.2)
    for i in range(5): rod((-4+i*2,3.4,1.9),(-4+i*2,3.4,2.9),.06,'#c8ccdc',w=.012)
    rod((-8,3.4,2.9),(8,3.4,2.9),.07,'#c8ccdc',w=.014)
    look((0,-5.4,3.0),(0,3.2,1.8),30); shoot(W)
if W in('yard','yardb'): # snowy garden, his house, the mountain right on top of it
    snowworld(); snowg(); peak(1.2,36,15,25,3,.62); peak(-15,48,12,17,5,.5); peak(17,50,13,18,8,.5)
    shouse(2.0,13.5,1.25); shouse(-6.4,17,1.1,'#5a8ab8','#4a4a7a'); shouse(8.6,18,1.0,'#e8b53a','#7a4a3a')
    for x,y,s in((-4.4,9.8,1.2),(6.0,10.6,1.35),(-7.8,12.6,1.5),(8.6,13,1.5),(-2.4,17,1.3),(5.6,19,1.4)): spine(x,y,s)
    if W=='yard':
        for i in range(12):
            x=-6.6+i*1.2
            if abs(x-1.8)<.6: continue
            B((x,8.0,.5),(.3,.1,1.0),'#fff6e6',w=.016); mound(x,8.0,1.02,.2,.5)
        for z in(.35,.72): B((0,8.06,z),(13.6,.08,.13),'#fff6e6',w=.014)
        cyl((-2.6,7.3,.55),.08,1.1,'#8a5230',w=.014); B((-2.6,7.2,1.25),(.75,.5,.45),'#e8424e',bev=.12,w=.018); mound(-2.6,7.2,1.5,.34,.35)
    cloud(-9,80,36,3); look((0,-5.4,2.2),(0,3.2,2.4),29); shoot(W)
if W=='town': # the other way: street, neighbours' houses
    snowworld(); snowg(); 
    for x,y,s,c,r in((-5.0,10,1.25,'#5a8ab8','#4a4a7a'),(5.2,10.5,1.25,'#e8b53a','#7a4a3a'),(-1.6,18,1.1,'#d87a6a','#5a3a5a'),(2.6,19,1.1,'#7ab88a','#3a5a4a'),(-8.5,18,1.2,'#c8a0e0','#5a3a7a'),(9,19,1.2,'#f0f0f0','#8a3a3a')): shouse(x,y,s,c,r)
    for x,y,s in((-2.7,11.5,1.1),(2.6,12.5,1.15),(-7.6,8.5,1.3),(8,8.4,1.3)): spine(x,y,s)
    B((0,24,2.6),(1.5,1.5,5.2),'#fff6e6',w=.03); cyl((0,24,6.3),1.25,2.4,'#5a4a8a',r2=.05,w=.03,v=4,rot=(0,0,math.pi/4)); cyl((0,23.2,4.2),.5,.1,'#ffffff',(H,0,0),w=.03)
    peak(-12,64,12,13,7,.5); peak(14,66,14,15,12,.5); cloud(4,80,30,3.2); look((0,-5.4,2.3),(0,3.2,1.9),30); shoot(W)
if W in('top','topc'): # the loaded snow cap, close up
    snowworld(); peak(-14,50,14,18,4,.6,z=-9); peak(15,54,15,20,6,.6,z=-9)
    for x,y,z,r in((-6,11,-2.2,4.4),(6.2,11,-2.0,4.6),(0,13,-1.0,5.0)): ico((x,y,z),r,'#6a6aa8',3,.8,.04,.08,noise=.5)
    for i in range(12): ico((R(-6,6),R(4,8),R(-1.4,-.4)),R(.6,1.3),random.choice(('#6a6aa8','#5a5a98','#7a7ab8')),2,.8,.024,.13,noise=.8)
    for x,y,z,r,q in((-4,9.4,2.3,3.2,.5),(3.8,9.4,2.4,3.4,.5),(0,9.6,3.1,4.0,.62),(-1.8,7.6,1.9,2.4,.5),(2.2,7.6,1.9,2.4,.5),(0,7.0,1.6,2.0,.5)): mound(x,y,z,r,q,'#f4f8ff')
    mound(0,3,-2.4,7,.25,'#f4f8ff'); cloud(-6,70,20,3); look((0,-5.4,2.3),(0,6,2.6),30); shoot(W)
if W=='utah': # canyon road with the ski town cannon
    snowworld(); snowg(); peak(-11,40,14,22,11,.7,'#a86a5a'); peak(11,42,15,24,14,.7,'#b87a62'); peak(0,60,14,20,2,.75,'#a86a5a')
    B((0,10,.02),(3.0,34,.06),'#5f6278',bev=0,w=.012,noise=1); [B((0,-3+i*2,.07),(.14,1.0,.02),'#ffd23a',bev=0,w=0) for i in range(14)]
    for x,y,s in((-4.6,8,1.3),(5.0,9,1.4),(-6.6,12,1.5),(6.8,13,1.5),(-3.4,15,1.2),(3.8,16,1.3),(-8,18,1.6),(8,19,1.6)): spine(x,y,s)
    for a in range(6): rod((-4+a*1.8,24+a,4+a*1.0),(-2.2+a*1.8,25+a,5+a*1.0),.03,'#3a3448',w=0)
    look((0,-5.4,2.3),(0,3.2,2.3),29); shoot(W)
if W=='after': # the same yard with the slide stopped right at the front
    snowworld(); snowg(); peak(1.2,36,15,25,3,.25); peak(-15,48,12,17,5,.5); peak(17,50,13,18,8,.5)
    shouse(2.0,14.5,1.25); shouse(-6.4,17,1.1,'#5a8ab8','#4a4a7a'); shouse(8.6,18,1.0,'#e8b53a','#7a4a3a')
    for x,y,s in((-7.8,12.6,1.5),(8.6,13,1.5)): spine(x,y,s)
    for i in range(70): x=R(-7,7); y=R(3.4,10.5); mound(x,y,R(-.2,.5)*(y-2)/6,R(.4,1.3),R(.55,.8))
    for i in range(30): ico((R(-6,6),R(2.6,4),.08),R(.08,.3),random.choice(SN),2,.8,.014,.12)
    for x,y,r in((-3.2,4.6,.5),(3.6,5.2,-.6)): B((x,y,.9),(.3,.1,1.3),'#fff6e6',rot=(.2,r,0),w=.016)
    cloud(-9,80,36,3); look((0,-5.4,2.2),(0,3.2,2.2),29); shoot(W)
