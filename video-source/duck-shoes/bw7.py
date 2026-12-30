# trucks really driving out of the prison gate at night: bw7.py go <pct> <first> <last> [step]
import sys; _ar=[int(q) for q in sys.argv[3:]] or [0,19]; sys.argv=sys.argv[:3]
_f7=__file__.rsplit('/',1)[0]+'/bw6.py'; _s7=open(_f7).read(); __file__=_f7; exec(_s7.split("if W=='truck':")[0])
_t=_s7.split("if W=='truck':\n")[1].split("    look((-5.2")[0].split('\n',1)[1]
def vehicle():
    exec("if 1:\n"+_t,globals()); 
    for s in(-1,1):
        l=bpy.data.lights.new('hl','SPOT'); l.energy=950; l.color=(1,.9,.66); l.spot_size=.95; l.spot_blend=.7; l.shadow_soft_size=.12; o=bpy.data.objects.new('hl',l); S.collection.objects.link(o); o.location=(s*.66,-3.15,1.16); o.rotation_euler=(math.radians(76),0,math.radians(180))
W='exit'; e=open(D+'bw4.py').read(); e=e[e.index("if W in('exit','exitc')"):]; e=e[:e.rindex("    look((0,-5.6")]
a=e.index("sky('#1f6ad0'"); b=e.index("\n",a); e=e[:a]+"sky('#0a1030','#1a2a66','#3a549a','#5068b0',.3,.62,.2,2.2); sun(1.35,(46,0,-38),(.56,.68,1))"+e[b:]
e=e.replace("(0,25,.16),(3.0,27,.08),'#d8b884'","(0,25,.10),(4.2,27,.08),'#5a607a'").replace("(0,13.5+i*3,.22)","(0,13.5+i*3,.15)")
e=e.replace("B((0,4.0,.07),(1.9,15,.05),'#a8b0c2'","B((0,4.0,.05),(4.0,16,.05),'#5a607a'").replace("(x,4,.09),(.1,15,.04),'#e8b83a',w=0) for x in(-1.1,1.1)","(x,4,.085),(.12,16,.03),'#e8b83a',w=0) for x in(-1.85,1.85)")
import re as _r; e=_r.sub(r'stones\(26[^\n]*?\); B','B',e,count=1) if 0 else e.replace('stones(26','stones(0'); exec(e)
[lamp((x,10.3,5.2),240,(1,.82,.5),.3) for x in(-2.75,2.75)]; [setm(ico((x,10.6,5.2),.18,'#ffffff',2,1,.01,0),glow('#ffe0a0',5)) for x in(-2.75,2.75)]; lamp((-4,-4.4,4.2),260,(.6,.72,1),1.6)
E_=[grp(vehicle,(0,0,.08)) for _ in range(3)]
red=[m for m in bpy.data.materials if m.name.startswith('gl')]
fl=[]
def kids(o): 
    for c in o.children: yield c; yield from kids(c)
bar=[]
for t in E_:
    for c in kids(t):
        if c.type=='LIGHT' and c.data.type=='POINT' and c.location.z>3: bar.append((c.data,c.data.color[0]>.9))
S.render.use_persistent_data=True
look((-3.9,-6.4,1.75),(.35,5.2,2.35),29); cam.data.sensor_height=36
S.render.engine='CYCLES'; S.cycles.samples=12; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=12; S.cycles.max_bounces=3; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.06
S.render.image_settings.color_mode='RGB'; S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=PC; S.view_settings.view_transform='Standard'
for i in range(_ar[0],_ar[1]+1,(_ar[2] if len(_ar)>2 else 1)):
    k=i/19; y=mix(8.2,.5,k)
    for t,dy,x in zip(E_,(0,9.2,18.4),(.15,-.05,.05)): t.location=(x,y+dy,.08+.018*math.sin(i*1.9+dy)); t.rotation_euler=(.006*math.sin(i*1.3+dy),0,-.015)
    on=(i//3)%2
    for d,r in bar: d.energy=520 if (r==bool(on)) else 20
    S.render.filepath=D+'p/tk_%02d.png'%i; bpy.ops.render.render(write_still=True)
