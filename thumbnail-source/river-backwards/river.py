import sys; PC=int(sys.argv[1]); sys.argv=['x','river',str(PC)]
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
from mathutils import noise as NZ
W=.012; WZ=-.75
def P(l,s,c,**k): k.setdefault('w',W*.7); k.setdefault('bev',.012); return box(l,s,c,**k)
world('#0a1440','#4a62b8',.62)
sun(1.5,(50,0,28),(.62,.74,1))
SNOW='#e8f0ff'
# ---- dock ----
planks(-4,4,-3.2,.35,-.04,'#8a5a3c',.34,'y')
P((0,.37,-.12),(8,.16,.26),'#5e3a28',noise=4)
for x in(-1.55,1.95): cyl((x,.47,-.35),.13,1.3,'#4a2e22',w=W); cyl((x,.47,.33),.15,.07,SNOW,w=.006,bev=.02)
for x,y,r in((1.25,-1.0,.2),(1.55,-.55,.36),(-1.6,-.2,.4),(-1.1,.2,.2),(.35,.2,.2),(1.15,.2,.3)): ico((x,y,-.02),r,SNOW,3,.28,.008,.05)
# ---- water: long streaks rushing away from us ----
nx,ny=150,420; V=[];F=[]
for j in range(ny):
    y=.2+ (j/ny)**1.7*46
    for i in range(nx):
        x=-5+10*i/(nx-1); a=min(1,8/(y+1))
        z=.13*NZ.noise(Vector((x*1.3,y*.38,0)))+.05*NZ.noise(Vector((x*4,y*1.1,3)))
        d=y-7.0; z+= (.0 if d<0 else -.28*min(1,d/.7))+.16*math.exp(-((d-1.1)/.5)**2)*(1+NZ.noise(Vector((x*3,y*2,7))))
        V.append((x,y,WZ+z*(.5+.5*a)))
for j in range(ny-1):
    for i in range(nx-1): k=j*nx+i; F.append((k,k+1,k+nx+1,k+nx))
wm=bpy.data.materials.new('water'); wm.use_nodes=True; n=wm.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.16
g=n.nodes.new('ShaderNodeNewGeometry'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.1,.2,1); n.links.new(g.outputs['Position'],mp.inputs[0])
t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1.5; t.inputs['Detail'].default_value=1.6; t.inputs['Distortion'].default_value=.5; n.links.new(mp.outputs[0],t.inputs[0])
r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; cr=r.color_ramp; cr.elements[0].color=lin('#17484f'); cr.elements[0].position=0; cr.elements[1].color=lin('#d9ffd8'); cr.elements[1].position=.68
for p,c in((.4,'#1f6462'),(.52,'#2f8673'),(.62,'#62bd8e')): e_=cr.elements.new(p); e_.color=lin(c)
n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color']); n.links.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.2
mesh('water',V,F,wm,0,None,True)
# ---- broken timber dam ----
random.seed(8); x=-4.4
while x<4.4:
    gap=.2<x<2.6; w=random.uniform(.24,.3); h=random.uniform(1.25,1.5)
    if gap: h=random.uniform(.05,.42)
    c=random.choice(['#8f5f3a','#7d5030','#a06c42']); lean=random.uniform(-.03,.03)+(.0 if not(-.1<x<2.9) else random.uniform(-.14,.14))
    P((x+w/2,7,WZ-.3+(h+.4)/2),(w*.95,.16,h+.4),c,rot=(0,lean,0),noise=3)
    if gap: 
        for q in range(2): cyl((x+w*(.3+.4*q),7,WZ-.3+h+.4+.1),w*.24,.26,'#d8a468',r2=.0,v=4,w=.006)
    else: P((x+w/2,7,WZ-.3+h+.4+.03),(w*1.0,.2,.07),SNOW,rot=(0,lean,0),w=.004,bev=.03)
    x+=w
for a,b_ in((-4.4,.2),(2.7,4.4)): P(((a+b_)/2,6.86,WZ+.75),(b_-a,.12,.18),'#5e3a28',noise=4)
P((.42,6.82,WZ+.55),(.9,.1,.16),'#5e3a28',rot=(0,.5,.1),noise=4); P((2.7,6.8,WZ+.5),(.8,.1,.16),'#5e3a28',rot=(0,-.6,-.1),noise=4)
# foam boiling at the gap
for i in range(60):
    q=random.random(); X_=random.uniform(.25,2.6); ico((X_,7.25+q*1.3,WZ-.18+random.uniform(0,.22)*(1-q*.4)),random.uniform(.07,.19),'#f2ffdc',2,.8,.007,.05)
for i in range(26): ico((random.choice((.2,2.65))+random.uniform(-.25,.25),6.8+random.uniform(-.25,.1),WZ+random.uniform(0,.12)),random.uniform(.05,.12),'#f2ffdc',2,.8,.006,.05)
# ---- quay walls and warehouses ----
stone=brick('#7c86a8','#3a4060',1.5)
for s in(-1,1): 
    setm(box((s*5.2,24,-.35),(.8,48,1.5),'#7c86a8',bev=0,w=W),stone); P((s*5.15,24,.43),(1.0,48,.12),SNOW,bev=.04)
wins=[glow('#ffc24a',3.2),glow('#ff9d38',2.4),mat('#26325e',.15)]
def bld(s,y0,y1,h,c,fl,nw):
    x=s*(5.0+1.6); setm(box((x+s*.35,(y0+y1)/2,h/2+.3),(3.2,y1-y0,h),c,bev=0,w=W),brick(c,'#2a1a28',2.2)); fx=x+s*.35-s*1.6
    P((fx-s*.05,(y0+y1)/2,h+.22),(.5,y1-y0+.1,.22),'#5a4a62'); P((x+s*.2,(y0+y1)/2,h+.4),(3.6,y1-y0+.14,.16),SNOW,bev=.06); P((fx,(y0+y1)/2,.3+h/fl),(.16,y1-y0,.09),'#c9b8a8')
    for f in range(fl):
        for k in range(nw):
            y=y0+(y1-y0)*(k+.5)/nw; z=.3+(h-.5)*(f+.52)/fl; ww=(y1-y0)/nw*.5; hh=(h-.5)/fl*.55
            P((fx,y,z),(.1,ww+.16,hh+.16),'#cbb9a4'); setm(P((fx-s*.03,y,z),(.1,ww,hh),'#ffffff',w=.006),random.choice(wins+wins[:1])); P((fx-s*.09,y,z),(.03,.05,hh),'#3a2a38',w=0); P((fx-s*.09,y,z),(.03,ww,.05),'#3a2a38',w=0); P((fx-s*.09,y,z-hh/2-.1),(.2,ww+.24,.08),SNOW,bev=.03,w=.005)
random.seed(3)
bld(-1,2.6,7.4,4.6,'#a8503e',3,4); bld(-1,7.7,12.6,6.4,'#8a5a78',4,4); bld(-1,13,19,5.2,'#b0684a',3,5); bld(-1,19.5,27,7.4,'#6a5a90',5,5)
bld(1,2.8,8.2,5.4,'#7a5a9a',3,4); bld(1,8.6,13.4,4.4,'#b8583f',3,4); bld(1,13.8,20,7,'#8f5468',5,5); bld(1,20.5,28,5.6,'#a8644c',4,5)
# water tower + chimneys
for x,y,z in((-6.2,10,6.9),(6.4,17,7.5)):
    [rod((x+a,y+b_,z),(x+a*.8,y+b_*.8,z+1.1),.05,'#3a2a38',w=.006) for a in(-.5,.5) for b_ in(-.5,.5)]; cyl((x,y,z+1.75),.72,1.3,'#9a6240',w=W); cyl((x,y,z+2.75),.84,.75,SNOW,r2=.02,w=W); [tor((x,y,z+q),.725,.03,'#3a2a38',w=0) for q in(1.4,1.8,2.2)]
for x,y,z in((6.3,6,5.6),(-6.4,16,5.4),(6.6,11,4.6)): P((x,y,z+.8),(.6,.6,1.7),'#8a4638',noise=3); P((x,y,z+1.68),(.74,.74,.16),SNOW)
# iron arch bridge in the distance
def arc(y,c):
    p=[(-5+10*i/16,y,1.0+1.7*math.sin(math.pi*i/16)) for i in range(17)]
    for a,b_ in zip(p,p[1:]): rod(a,b_,.1,c,w=.02)
    for q in p[1:-1]: rod(q,(q[0],y,1.0),.05,c,w=.012)
for y in(21,22.6): arc(y,'#c04a3a')
P((0,21.8,.95),(10.4,2,.2),'#7a2f34'); P((0,21.8,1.08),(10.4,2.1,.08),SNOW)
# street lamps with warm pools
for x,y in((-4.75,4.6),(4.75,5.4),(-4.75,11),(4.75,12),(-4.75,18),(4.75,18.5)):
    cyl((x,y,1.35),.06,1.9,'#2a2440',w=.008); cyl((x,y,.5),.13,.24,'#2a2440',w=.008); setm(cyl((x,y,2.5),.13,.4,'#ffffff',r2=.2,w=.01),glow('#ffd477',7)); cyl((x,y,2.8),.26,.2,'#2a2440',r2=.03,w=.008); lamp((x-(.35 if x>0 else -.35),y,2.45),150,(1,.68,.3),.15)
lamp((-.2,-1.9,3.2),190,(1,.78,.5),.6); lamp((1.7,8.2,1.0),60,(.8,1,.6),.6)
look((0,-3.35,2.1),(.1,6,1.02),33)
shoot('river'); print('DONE')
