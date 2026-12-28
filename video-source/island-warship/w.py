import sys; PC=int(sys.argv[2]); W_=sys.argv[1]; sys.argv=['x','isl',str(PC)]
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read()); PCT=PC
exec(open(__file__.rsplit('/',1)[0]+'/trop.py').read())
def mv(old,x,y,a): # turn & move everything made since `old`
    p=bpy.data.objects.new('grp',None); S.collection.objects.link(p)
    for o in set(S.objects)-old-{p}:
        if o.parent is None and o.location.z>-400: o.parent=p
    p.location=(x,y,0); p.rotation_euler=(0,0,a)
if W_=='A':
    world('#1668d8','#9fdcff',1.05); sun(3.4,(48,-14,-36))
    o=snap(); warship(); foamring(); mv(o,4.5,14,-.5)
    sea(-26,26,2.2,90,sc=.55); isle(-15,52,5,3,2); isle(13,60,6,3,5); cloud(-7,85,24,4.5,1); cloud(12,88,33,5,2)
    # beach
    V=[];F=[];nx,ny=90,50
    for j in range(ny):
        for i in range(nx): x=-6+12*i/(nx-1); y=-4+9.5*j/(ny-1); V.append((x,y,.42-.115*max(0,y+1.2+.35*math.sin(x*1.1))+.05*NZ.noise(Vector((x*.9,y*1.2,0)))))
    for j in range(ny-1):
        for i in range(nx-1): k=j*nx+i; F.append((k,k+1,k+nx+1,k+nx))
    mesh('sand',V,F,mat('#f3d48e',.9,0,3),0,None,True)
    fm=glow('#f6fffb',.3)
    for i in range(80): x=-6+12*i/79; setm(ico((x,2.55-.35*math.sin(x*1.1)+R.uniform(-.1,.1),.02),R.uniform(.1,.2),'#ffffff',2,.4,.009,.05),fm)
    ico((2.1,-.6,.35),.36,'#8f94a8',3,.7,.013,.12,noise=4); ico((2.55,-.1,.3),.25,'#a3a8ba',3,.7,.013,.12,noise=4); bush((-2.35,-.3,.3),.6); bush((2.75,.6,.2),.5)
    look((0,-5.6,2.3),(.2,6,1.95),33); shoot('A')
if W_=='B':
    world('#1668d8','#9fdcff',1.0); sun(3.4,(42,-18,-40))
    o=snap(); warship(gun=.2); foamring(); mv(o,.3,1.5,-.62)
    s_=sea(-42,42,-22,110,sc=.32,str_=(1,.75),pw=1.25,amp=.14); isle(-11.5,9,4.2,3,2); isle(12,19,5,3,5); isle(-8,34,5,3,7); isle(9,48,6,3,9); isle(10.8,-7,2.6,2,11)
    look((0,-24,19),(0,12.5,0),50); shoot('B')
if W_=='C':
    world('#1668d8','#9fdcff',1.05); sun(3.4,(50,-16,-34)); 
    warship(gun=.55)
    for o in S.objects:
        if o.name.startswith('hull'):
            for v in o.data.vertices:
                if v.co.z<0: v.co.z*=1.85
    R.seed(21)
    for sd in(-1,1):
        for k in range(15): t=.05+k*.062; bush((sd*(bd(t)*.93+.12),-6.8+13.6*t+.25*(1-t)**5,.62+.5*(k%2)+.5*(1-t)**3),R.uniform(.42,.58),8)
    lamp((3,-13,-3),900,(.6,.85,1),2); lamp((-4,-12,-2),500,(.6,.85,1),2)
    look((4.7,-15.2,.35),(.05,-2.2,-.25),39); shoot('C',True)
if W_=='D': # sky, islands and horizon behind variant C
    world('#1668d8','#9fdcff',1.05); sun(3.4,(50,-16,-34)); isle(-13,38,5,3,2); isle(14,48,6,3,5); cloud(-13,85,21,5,1); cloud(12,88,31,5,2); cloud(0,95,12,3.4,4)
    look((0,-15.5,.35),(0,20,.35),33); shoot('D')
if W_=='E':
    world('#1668d8','#9fdcff',1.05); sun(3.4,(50,-16,-34)); R.seed(5); bush((-.62,0,0),.62,8); bush((.62,0,.02),.62,8); bush((0,-.35,-.1),.7,8)
    look((0,-9,.5),(0,0,.5),70); shoot('E',True)
NI=W_.startswith('n')
if W_ in('airsea','airship','airbare'):
    world('#1668d8','#9fdcff',1.0); sun(3.4,(42,-18,-40)); al=W_!='airsea'
    if al:
        if W_=='airbare': bush=lambda *a,**k:None; palm=lambda *a,**k:None
        o=snap(); warship(gun=.2); mv(o,.3,1.5,-.62)
    else: sea(-42,42,-22,110,sc=.32,str_=(1,.75),pw=1.25,amp=.14); isle(-11.5,9,4.2,3,2); isle(12,19,5,3,5); isle(-8,34,5,3,7); isle(9,48,6,3,9); isle(10.8,-7,2.6,2,11)
    look((0,-24,19),(0,12.5,0),50); shoot(W_,al)
if W_ in('side','sideb'):
    world('#1668d8','#9fdcff',1.05); sun(3.6,(50,-10,-30))
    if W_=='sideb': bush=lambda *a,**k:None; palm=lambda *a,**k:None
    warship(gun=.3); look((-36,-13,3.2),(0,0,2.6),62); cam.data.sensor_fit='VERTICAL'; shoot(W_,True)
if W_=='open':
    world('#1668d8','#a6e0ff',1.05); sun(3.4,(48,-14,-36)); sea(-40,40,-3.5,160,sc=.45,pw=1.8,amp=.2); cloud(-13,85,21,5,1); cloud(13,88,31,5.5,2); cloud(1,96,11,3.6,4); look((0,-5.6,2.3),(0,6,1.7),33); shoot(W_)
if W_=='coast':
    world('#3a6ee0','#ffd9a8',1.05); sun(3.8,(56,-10,-40),(1,.86,.66)); sea(-40,40,-3.5,60,sc=.45,pw=1.8,amp=.2); R.seed(9)
    for i in range(26): x=-30+i*2.4; ico((x,52+R.uniform(-3,3),R.uniform(.5,2)),R.uniform(2.6,4.4),R.choice(['#d0683a','#e08848','#b8542e','#e8a05a']),3,.9,.05,.1,noise=.8)
    V=[(-60,40,.25),(60,40,.25),(60,60,1.2),(-60,60,1.2)]; mesh('sand',V,[(0,1,2,3)],mat('#f3d08a',.9,0,1),0)
    for x in(-11,-7,8,12,16): bush((x,43,.4),1.2,6)
    cyl((5,45,5.2),1.2,9.6,'#fdfdff',r2=.85,w=.06); [cyl((5,45,z),1.19-.035*z,1.5,'#d3343f',r2=1.13-.035*z,w=.05) for z in(2.6,6.0)]; cyl((5,45,10.2),1.15,.3,'#2a2440',w=.05); setm(cyl((5,45,10.9),.7,1.2,'#ffffff',w=.05),glow('#ffe28a',4)); cyl((5,45,11.9),1.0,.9,'#d3343f',r2=.05,w=.05)
    cloud(-13,95,21,5,1); cloud(12,98,33,5.5,2); look((0,-5.6,2.3),(0,6,1.7),40); shoot(W_)
if W_=='bay':
    world('#1668d8','#9fdcff',1.05); sun(3.4,(48,-14,-36)); sea(-26,26,2.2,90,sc=.55); isle(-15,52,5,3,2); isle(13,60,6,3,5); cloud(-7,85,24,4.5,1); cloud(12,88,33,5,2)
    V=[];F=[];nx,ny=90,50
    for j in range(ny):
        for i in range(nx): x=-6+12*i/(nx-1); y=-4+9.5*j/(ny-1); V.append((x,y,.42-.115*max(0,y+1.2+.35*math.sin(x*1.1))+.05*NZ.noise(Vector((x*.9,y*1.2,0)))))
    for j in range(ny-1):
        for i in range(nx-1): k=j*nx+i; F.append((k,k+1,k+nx+1,k+nx))
    mesh('sand',V,F,mat('#f3d48e',.9,0,3),0,None,True); R.seed(5); palm((-2.3,.6,.2),3.4,(-.4,0),1.2); palm((2.6,1.1,.1),3.9,(.4,0),1.3); bush((-2.6,-.2,.3),.6); bush((2.9,.2,.2),.6)
    for x,y in((-1.5,1.2),(1.7,.1),(.7,1.5)): cyl((x,y,.35),.17,.5,'#8f6640',w=.013,noise=4); cyl((x,y,.61),.16,.02,'#e8c088',w=0)
    o=snap(); globals().update(bush=lambda *a,**k:None,palm=lambda *a,**k:None); warship(); foamring(); mv(o,2.6,18,-.5)
    look((0,-5.6,2.3),(.2,6,1.95),33); shoot(W_)
print('DONE',W_)
