exec(open(__file__.rsplit('/',1)[0]+'/b.py').read().split("if W_=='mine':")[0])
WALL,WALL2,TRIM='#7fc4b4','#5a9c94','#2f5f6a'
def lampc(x,y,z,e=260,c=(1,.86,.62)):
    rod((x,y,z+.7),(x,y,z),.03,'#2a2030'); cyl((x,y,z),.34,.2,'#e8a03a',r2=.12,w=.016); setm(cyl((x,y,z-.12),.2,.08,'#ffffff',w=0),glow('#fff0c0',6)); lamp((x,y,z-.45),e,c,.25)
def door(x,y,z,ry,op=0,n='1'):
    # steel cell door, hinge on its -x side; ry faces it
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); n0=snap()
    B((0,0,1.35),(1.5,.14,2.7),'#e07a3a',bev=.03,w=.018,noise=2)
    B((0,-.08,2.05),(.7,.06,.6),'#b85a28'); setm(B((0,-.1,2.05),(.56,.05,.46),'#ffffff'),glow('#ffd890',.55))
    for k in(-.16,0,.16): rod((k,-.15,1.8),(k,-.15,2.3),.025,'#3a3448')
    B((0,-.1,.95),(.8,.06,.26),'#b85a28'); B((0,-.14,.95),(.66,.04,.05),'#2a2030',w=0)
    B((.56,-.12,1.3),(.14,.08,.34),'#c8ccdc'); rod((.56,-.2,1.3),(.34,-.2,1.3),.04,'#c8ccdc')
    for a in(-.62,.62):
        for b in(.15,.75,1.6,2.5): cyl((a,-.08,b),.035,.03,'#f6b070',(H,0,0),w=.006,v=12)
    B((0,-.02,2.98),(.5,.08,.34),'#fff6e6'); text(n,(0,-.08,2.98),.3,'#2a2030')
    bpy.context.view_layer.update()
    for o in snap()-n0:
        if o is not e and o.parent is None: o.parent=e
    e.location=(x,y,z); e.rotation_euler=(0,0,ry)
_b=open(__file__.rsplit('/',1)[0]+'/b.py').read(); exec(_b[_b.index('def pine('):_b.index('def slab(')]); exec(_b[_b.index('GS={}'):_b.index("if W_ in('hill','hillb'")])
random.seed(12)
DK=W_.endswith('d'); NZ=W_.startswith('nz'); KIND=W_[:-1] if DK else W_
def disc(cx,cy,z,r,h,c,sd=0,wob=.09,w=.02,m=None,sq=1.,n=72,noise=1.4):
    f=lambda a:r*(1+wob*(math.sin(3*a+sd)+.6*math.sin(5*a+sd*2.1)+.35*math.sin(9*a+sd*3.7)))
    P_=[(math.cos(i*6.2832/n),math.sin(i*6.2832/n),f(i*6.2832/n)) for i in range(n)]
    v=[(cx+a*q,cy+b*q*sq,z) for a,b,q in P_]+[(cx+a*q*.96,cy+b*q*.96*sq,z+h) for a,b,q in P_]
    fs=[tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    return mesh('disc',v,fs,m or mat(c,.8,0,noise),w)
def mesa(x,y,r,h,sd,cs):
    z=-.3; k=len(cs)
    for i,c in enumerate(cs): disc(x,y,z,r*(1.18-.36*i/k+(.05 if i%2 else 0)),h/k,c,sd+i*.35,.07,.06,noise=.5); z+=h/k
def cactus(x,y,s,c='#4a9a5a'):
    cyl((x,y,1.0*s),.2*s,2.0*s,c,w=.016,noise=3,v=14); ico((x,y,2.0*s),.2*s,c,2,.9,.016,.03)
    for q,zz_ in((-1,.8),(1,1.15)): rod((x,y,zz_*s),(x+q*.5*s,y,zz_*s),.13*s,c,w=.016); rod((x+q*.5*s,y,zz_*s),(x+q*.5*s,y,(zz_+.6)*s),.13*s,c,w=.016); ico((x+q*.5*s,y,(zz_+.6)*s),.13*s,c,2,1,.016,.03)
def water(e=.75): return glow('#2fd0d8' if not DK else '#2a9ac8',e)
PX,PY=0,1.75
def pool(k=1.,z0=0):
    T_=(('#e8743a',1.0,.2),('#ffb04a',.92,.17),('#ffe08a',.85,.16),('#fff6dc',.77,.13)); z=z0
    for i,(c,r,h) in enumerate(T_): disc(PX,PY,z,2.15*r*k,h*k,c,1+i*.5,.045,.018,sq=.8,noise=2.5); z+=h*k
    disc(PX,PY,z-.03*k,1.42*k,.045*k,'#ffffff',2.5,.05,.014,water(.8),.8); disc(PX,PY,z-.01*k,1.02*k,.035*k,'#ffffff',3,.06,0,glow('#12a8c0' if not DK else '#1a6aa8',.7),.8); disc(PX,PY,z+.008*k,.46*k,.02*k,'#ffffff',3.4,.08,0,glow('#0b4a78',.5),.8)
def wagon(x,y,rz=0):
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); n0=snap()
    B((0,0,.95),(2.7,1.25,.14),'#a8683c',noise=2,w=.02)
    for s in(-1,1):
        for k in range(3): B((0,s*.66,1.12+k*.24),(2.8,.08,.22),('#c8804a','#b8713e','#c8804a')[k],w=.016,noise=2)
        for a in(-.9,.95):
            r=.62 if a<0 else .5; tor((a,s*.82,r),r-.06,.07,'#7a4a2a',(H,0,0),w=.018); cyl((a,s*.82,r),.12,.14,'#5a3420',(H,0,0),w=.014)
            for q in range(8): c_,s_=math.cos(q*.785),math.sin(q*.785); rod((a,s*.82,r),(a+c_*(r-.08),s*.82,r+s_*(r-.08)),.035,'#9a6236',w=.01,)
    for s in(-1,1): B((s*1.38,0,1.36),(.08,1.3,.72),'#b8713e',w=.016,noise=2)
    rod((1.4,0,.8),(2.3,0,.62),.06,'#7a4a2a')
    for i in range(64):
        k=int((i/64)**.8*4); B((R(-1.15+.22*k,1.15-.22*k),R(-.42+.08*k,.42-.08*k),1.62+k*.17),(.5,.22,.17),random.choice(('#ffc62e','#ffd75a','#f5b01e')),rot=(R(-.2,.2),R(-.2,.2),R(0,3)),bev=.03,w=.014,rough=.28,metal=.25)
    bpy.context.view_layer.update()
    for o in snap()-n0:
        if o is not e and o.parent is None: o.parent=e
    e.location=(x,y,0); e.rotation_euler=(0,0,rz)
def land():
    if NZ:
        world('#2a7ae0','#cdeeff',1.05); sun(4.4,(48,0,-34),(1,.95,.85)); g0,g1='#63a848',('#74bc54','#549a40','#80c45c')
    elif DK: world('#1c1a5a','#8a4a9a',.8); sun(2.3,(52,0,-34),(.78,.7,1)); g0,g1='#8a5a7a',('#9a6684','#7a4e70','#a87090')
    else: world('#1a74e8','#ffe0b0',1.05); sun(4.6,(48,0,-34),(1,.92,.76)); g0,g1='#e8954e',('#f0a860','#d8803e','#f4b870')
    B((0,20,-.12),(120,80,.2),g0,bev=0,w=0,noise=.7,rough=.95)
    for i in range(34): ico((R(-8,8),R(-4,14),-.03),R(.7,1.9),random.choice(g1),3,.02,0,.05,noise=1.2,rough=.95)
    st=('#8f8ba6','#a9a6bd') if NZ else('#6a4468','#7e5478') if DK else('#c8683a','#e0854e')
    for i in range(44):
        x,y=R(-7,7),R(-3.6,11)
        if abs(x-PX)<2.7 and abs(y-PY)<2.4: continue
        ico((x,y,.04),R(.07,.28),random.choice(st),2,.75,.013,.14,noise=2)
    if NZ:
        for x,y,r,h in((-14,40,14,.55),(6,48,17,.6),(22,40,13,.5)): ico((x,y,-3),r,'#4a9a50',3,h,.05,.08,noise=.5,rough=.95)
        for x,y,s in((-5.5,11,1.4),(5.8,10,1.5),(-3.6,15,1.3),(3.4,16,1.4),(-7,16,1.6),(7.8,16,1.6)): pine(x,y,0,s)
        for i in range(12): B((-6.6+i*1.2,8.0,.8),(.16,.16,1.6),'#a8683c',w=.014)
        for z in(.5,1.1,1.5): rod((-7,7.95,z),(7,7.95,z),.03,'#6a6a7a',w=.01)
        for a in(-1,1):
            for b in(-1,1): rod((3.1+a*.8,10+b*.6,0),(3.1+a*.5,10+b*.5,3.4),.09,'#8a5230',w=.014)
        B((3.1,10,3.5),(1.7,1.5,.14),'#a8683c'); B((3.1,9.4,3.95),(1.7,.1,.7),'#c8804a'); B((3.1,10,5.1),(2,1.8,.16),'#c8483a'); [rod((3.1+a*.75,10+b*.6,3.5),(3.1+a*.75,10+b*.6,5.1),.06,'#8a5230') for a in(-1,1) for b in(-1,1)]
        for i in range(170): x,y=R(-7,7),R(-3.4,11); (abs(x-PX)>2.4 or abs(y-PY)>2.1) and GG(x,y,0,5,R(.14,.3),('#4a9a3f','#6ac455','#3a8a3c'))
        GD(); cloud(-6,60,26,3); cloud(9,64,31,3)
    else:
        cs=('#b8452a','#d8623a','#c8502e','#e8804a','#c8502e') if not DK else('#4a2a6a','#5e3680','#523074','#6e4490','#523074')
        for x,y,r,h,sd in((-9,34,6.2,13,1),(11,38,6.6,17,2.4),(0,62,9,15,3.3),(-24,50,9,19,4.2),(27,54,9,15,5)): mesa(x,y,r,h,sd,cs)
        for x,y,s in((-4.6,8.5,1.2),(5.0,9.5,1.45),(-6.4,12,1.1),(3.2,13.5,1.0)): cactus(x,y,s,'#4a9a5a' if not DK else '#3a5a7a')
        for x,y,r in((-5.4,5.5,.9),(-4.6,6.4,.6),(5.4,5.8,.85),(6.1,4.6,.6)): ico((x,y,.2),r,st[0],2,.85,.02,.12,noise=1.2)
        for x,y,z,s in((-12,80,34,4.5),(10,84,42,5)):
            for a,e,r in((-1.3,0,.8),(-.4,.35,1.0),(.6,.2,1.1),(1.6,-.05,.8)): setm(ico((x+a*s*.8,y,z+e*s),r*s*.8,'#ffffff',3,.5,0,.04),glow('#ffffff' if not DK else '#8a5aa8',.85 if not DK else .5))
if KIND in('sp','nz'): land(); pool(); look((0,-5.4,2.6),(0,3.2,1.95),30); shoot(W_)
if KIND=='spf': # front rim only
    pool(); look((0,-5.4,2.6),(0,3.2,1.95),30); shoot(W_,True)
if KIND=='wide': PX,PY=-.0,2.4; land(); pool(.8); look((0,-10.5,4.4),(0,4,2.6),30); shoot(W_)
if KIND=='trail': PX=99; land(); look((0,-5.4,1.5),(0,4,2.2),28); shoot(W_)
if KIND=='hole': # looking down into the spring
    land(); pool(); look((0,-1.75,5.2),(0,1.55,.4),26); shoot(W_)
if KIND=='wag': 
    sun(4.6,(48,0,-34),(1,.92,.76)); world('#ffe0b0','#ffe0b0',.7); wagon(0,0,.28); look((0,-9,2.3),(0,0,1.15),44); shoot(W_,True)
