import sys; sys.argv=['x','lab',sys.argv[1]]
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
world('#8fc0d8','#e4f4f4',.95); sun(2.4,(50,14,-40)); lamp((0,-2.5,5.2),260,(1,.96,.86),.8)
def tile(h,mh): 
    m=brick(h,mh,2.0); t=[n for n in m.node_tree.nodes if n.type=='TEX_BRICK'][0]; t.offset=0; t.inputs['Brick Width'].default_value=.5; t.inputs['Row Height'].default_value=.5; c=lin(h); t.inputs['Color2'].default_value=[x*.9 for x in c[:3]]+[1]; return m
setm(box((0,3,3.5),(14,.2,9),'#9fd3cc',bev=0,w=0),tile('#8fcfc6','#5b9a96')); box((0,2.85,1.55),(14,.1,.16),'#f3ead2',w=.02)
planks(-6,6,-4,3,-.04,'#c9c2b4',1.0)
for x,c in((-3.0,'#3f7d9a'),(-1.0,'#3f7d9a'),(1.0,'#3f7d9a'),(3.0,'#3f7d9a')):
    box((x,2.3,.65),(1.95,1.0,1.3),c,w=.025); box((x-.48,1.77,.62),(.82,.06,1.0),'#4f93b2',w=.018); box((x+.48,1.77,.62),(.82,.06,1.0),'#4f93b2',w=.018); [cyl((x+s*.14,1.7,.7),.05,.08,'#e9d9a0',(H,0,0),w=.01) for s in(-1,1)]
box((0,2.25,1.37),(8.4,1.2,.14),'#efe6d2',w=.025)
def flask(x,y,z,c,k=1,kind=0):
    if kind==0: cyl((x,y,z+.17*k),.2*k,.34*k,c,r2=.07*k,w=.014,rough=.12); cyl((x,y,z+.44*k),.065*k,.22*k,'#e8f4f4',w=.012,rough=.1); cyl((x,y,z+.57*k),.085*k,.05*k,'#e8f4f4',w=.01)
    elif kind==1: cyl((x,y,z+.25*k),.15*k,.5*k,c,w=.014,rough=.12); cyl((x,y,z+.56*k),.17*k,.12*k,'#5a3a2a',w=.012); box((x,y-.15*k,z+.25*k),(.2*k,.02,.2*k),'#fbf4e2',w=.008)
    else: cyl((x,y,z+.22*k),.17*k,.44*k,'#dff0f0',w=.014,rough=.1); cyl((x,y-.002,z+.14*k),.172*k,.26*k,c,w=0,rough=.1)
cs=['#58b84a','#e0483a','#f0b830','#3f7fd0','#a04fb0','#e87a2a']
for i,z in enumerate((3.3,4.5)):
    box((2.35,2.7,z),(3.4,.6,.1),'#b5804a',w=.02,noise=3); [box((x,2.75,z-.18),(.1,.45,.28),'#8a5a30',w=.014) for x in(.9,3.8)]
    for j in range(7): flask(.95+j*.47,2.6,z+.05,cs[(j*2+i*3+j//3)%6],1.15 if j%2 else .95,(j+i)%3)
for x,c,k,q in((-3.3,'#58b84a',1.3,0),(-2.7,'#f0b830',1.1,2),(3.0,'#e0483a',1.3,1),(2.5,'#3f7fd0',1.2,0),(3.5,'#a04fb0',1.2,2)): flask(x,2.1,1.44,c,k,q)
# microscope
X=-1.9; box((X,2.1,1.5),(.6,.7,.12),'#33384c',w=.018); rod((X+.2,2.2,1.5),(X+.24,2.2,2.3),.08,'#33384c'); box((X,2.1,1.85),(.5,.45,.07),'#545b78',w=.014); rod((X-.05,2.05,2.0),(X-.12,1.95,2.75),.1,'#545b78'); cyl((X-.13,1.94,2.8),.12,.14,'#d9a531',w=.012)
look((0,-9,2.7),(0,0,2.75),50); cam.data.sensor_height=36*1.1; OV=1.1
S.render.engine='CYCLES'; shoot('../p5/lab')
