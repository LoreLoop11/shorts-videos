# pit lane + carrier, many camera angles: bw10.py <shot> <pct> [first last]
import sys,json
_g9=__file__; __file__=_g9.rsplit('/',1)[0]+'/bw9.py'; _s10=open(__file__).read(); exec(_s10.split("HF=len(_ar)>2")[0]); W=WW; random.seed(11)
from bpy_extras.object_utils import world_to_camera_view as w2c
def fin(ob,m,w=.013,*a,**k): return _fin(ob,m,w*1.02,*a,**k)
def coat(c,r=.22,me=.05):
    m=bpy.data.materials.new('coat'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me; b.inputs['Coat Weight'].default_value=.8; b.inputs['Coat Roughness'].default_value=.06; return m
MK={}
def mark(n,p):
    RS(); bpy.context.view_layer.update(); p=Vector(p); c=w2c(S,cam,p); d=w2c(S,cam,p+Vector((0,0,1)))
    MK[n]=[round(c.x*1080,1),round((1-c.y)*1920,1),round((d.y-c.y)*1920,1)]
def save(name): 
    p=D+'mk/'; import os; os.makedirs(p,exist_ok=True); json.dump(MK,open(p+name+'.json','w'))
def RS():
    S.render.resolution_x=1080; S.render.resolution_y=1920
def plate_(name,fg=None): # fg: objects drawn as their own layer over a background that still has their shadow
    RS(); save(name)
    if not fg: shoot(name); return
    for o in fg: o.visible_camera=False
    shoot(name)
    for o in fg: o.visible_camera=True
    shoot(name+'_f',True,[o for o in S.objects if o not in fg and o.type not in('LIGHT','CAMERA')])
def seq_(name,f,n):
    import os
    if os.environ.get('QF'):
        for K in map(int,os.environ['QF'].split(',')): f(K/4/(n-1)); RS(); ends(name+'_q%03d'%K)
        return
    a,b=(_ar+[0,n-1])[:2] if len(_ar)>1 else (0,n-1)
    import os
    for i in sorted(set(range(a,b+1,int(os.environ.get('STEP','1'))))|{b}): f(i/(n-1)); RS(); save(name+'_%02d'%i); ends(name+'_%02d'%i)
def kids(e): return [e]+[q for c in e.children for q in kids(c)]
RC,NV,WT,YE='#e02634','#1e2a52','#fdfbf4','#ffc42e'
def tyre(x,y,r,wd,word='ZOOM',glowd=0):
    s=1 if x>0 else -1; cyl((x,y,r),r,wd,'#2a2832',(0,H,0),w=.012,v=64,bev=.07,noise=4); cyl((x+s*(wd/2+.002),y,r),r*.93,.012,'#34323e',(0,H,0),w=0,v=60)
    tor((x+s*(wd/2+.008),y,r),r*.86,.014,RC,(0,H,0),w=0); tor((x+s*(wd/2+.004),y,r),r*.66,.03,'#c8d0e4',(0,H,0),w=.006); cyl((x+s*(wd/2-.02),y,r),r*.63,.05,'#3a4058',(0,H,0),w=.0,v=48); setm(cyl((x+s*(wd/2-.005),y,r),r*.36,.03,'#ff7a2a' if glowd else '#5a6280',(0,H,0),w=.004,v=40),glow('#ff5a1a',3.5) if glowd else mat('#7a84a0',.3,.6))
    for i in range(10):
        a=i*.6283; setm(rod((x+s*(wd/2+.012),y+math.cos(a)*r*.10,r+math.sin(a)*r*.10),(x+s*(wd/2+.012),y+math.cos(a+.12)*r*.62,r+math.sin(a+.12)*r*.62),.020,'#dfe5f0',w=.004),mat('#c8d0e4',.25,.7))
    cyl((x+s*(wd/2+.03),y,r),r*.13,.07,YE,(0,H,0),w=.006,v=6); [text(word,(x+s*(wd/2+.012),y+math.cos(a)*r*.77,r+math.sin(a)*r*.77),r*.17,WT,(H-0,0,s*H)) for a in(H,-H)]
    for i in range(4): tor((x+(i-1.5)*wd*.2,y,r),r*1.0,.006,'#17151d',(0,H,0),w=0)
def racer2(steer=0,hot=0,helm=1):
    rm=coat(RC); wm=coat(WT,.25); nm=coat(NV,.25); cb=mat('#20202c',.35,.25)
    P=lambda o,m:setm(o,m)
    # front wing: 4 curved planes, plates, vanes
    for k in range(4):
        for s in(-1,1): P(B((s*.60,-.10+k*.135,.135+k*.075),(.98,.17,.022),RC,rot=(-.16-k*.14,s*-.045,s*-.10),bev=.008,w=.008),(cb,rm,wm,rm)[k])
    P(B((0,-.06,.155),(.5,.34,.03),RC,bev=.01,w=.008),cb)
    for s in(-1,1): P(prism([(-.24,.06),(-.26,.30),(.30,.48),(.46,.46),(.50,.06)],s*1.075,s*1.10,RC,bev=.01,w=.008),rm); B((s*1.105,.12,.26),(.012,.42,.12),WT,w=0); text('ZOOM',(s*1.114,.12,.26),.12,RC,(H,0,s*H)); [rod((s*(.55+.2*k),-.05,.20),(s*(.55+.2*k),.32,.36),.010,'#20202c',w=0) for k in range(2)]
    # nose and tub
    P(loft([(-.20,.33,.055,.045),(-.12,.34,.10,.07),(.1,.37,.145,.10),(.7,.47,.19,.15),(1.4,.57,.25,.21),(2.0,.65,.32,.27),(2.4,.67,.37,.31),(3.1,.68,.40,.33),(4.4,.62,.36,.28),(5.4,.52,.16,.17)],RC,n=44,w=.012),rm); P(loft([(-.215,.33,.03,.025),(-.17,.332,.075,.056),(.04,.36,.138,.093)],WT,n=44,w=.006),wm)
    P(loft([(.62,.462,.189,.146),(.70,.476,.197,.154),(.78,.486,.203,.160)],WT,n=44,w=0),wm); cyl((0,.98,.725),.145,.02,WT,(-.13,0,0),w=.006,v=40); text('7',(0,.95,.742),.25,NV,(.0,0,0)); text('GARY',(0,1.52,.832),.17,WT,(-.12,0,0)); [B((s*.10,1.0+k*.18,.70+k*.022),(.012,.12,.004),NV,w=0,rot=(-.13,0,0)) for s in(-1,1) for k in range(0)]
    for s in(-1,1): rod((s*.17,.12,.2),(s*.10,.18,.36),.025,'#20202c',w=.006)
    # cockpit rim, screen, wheel, belts
    P(loft([(2.18,.94,.24,.05),(2.35,.985,.34,.07),(3.0,1.02,.37,.09),(3.2,1.03,.33,.07)],NV,n=36,w=.008,m=None),nm); B((0,2.66,1.05 if helm else .93),(.50,.86,.10),'#12121a',bev=.05,w=.0); 
    if helm:
        P(ico((0,2.78,1.17),.21,YE,4,1.06,.010,0),coat(YE)); P(B((0,2.60,1.19),(.34,.12,.12),'#18284e',bev=.05,w=.006),mat('#18284e',.05,.5)); B((0,2.545,1.235),(.24,.02,.018),'#9ac8ff',w=0); B((0,2.78,1.385),(.07,.26,.02),RC,w=0); [B((s*.2,2.80,1.12),(.02,.16,.06),RC,w=0) for s in(-1,1)]; B((0,2.86,.98),(.5,.24,.18),WT,bev=.06,w=.006)
    # halo
    hm=nm; P(rod((0,2.02,.94),(0,2.20,1.36),.030,NV,w=.008),hm); L=[(math.sin(a)*.36,2.22+(1-math.cos(a))*.52,1.38-(1-math.cos(a))*.05) for a in [i*H/6 for i in range(-6,7)]]
    for a,b in zip(L,L[1:]): P(rod(a,b,.034,NV,w=.008),hm)
    [P(rod((s*.36,2.74,1.33),(s*.385,3.18,1.18),.036,NV,w=.008),hm) for s in(-1,1)]; [B((s*.30,2.47,1.42),(.02,.2,.03),WT,w=0,rot=(0,0,-s*.5)) for s in(-1,1)]
    # airbox, fin, camera pod
    P(prism([(3.05,1.0),(3.02,1.60),(3.12,1.68),(3.45,1.62),(5.35,.80),(5.4,.55),(3.1,.7)],-.17,.17,RC,bev=.07,w=.012),rm); P(B((0,3.02,1.48),(.22,.05,.20),'#0c0c12',bev=.05,w=.008),mat('#0c0c12')); P(prism([(3.6,1.52),(3.75,1.66),(5.5,1.20),(5.5,.75)],-.012,.012,WT,bev=0,w=.006),wm); text('7',(.016,4.9,1.16),.3,RC,(H,0,H)); text('7',(-.016,4.9,1.16),.3,RC,(H,0,-H)); B((0,3.1,1.74),(.22,.12,.05),YE,w=.006); rod((0,1.75,.92),(0,1.70,1.10),.008,'#20202c',w=0)
    for s in(-1,1):
        # sidepods with inlets, undercut, floor edge, decals
        P(prism([(2.42,.36),(2.32,.80),(2.50,.94),(3.2,.93),(4.75,.50),(4.8,.30),(3.0,.26)],s*.34,s*.86,RC,bev=.10,w=.012),rm); P(B((s*.61,2.36,.71),(.44,.06,.26),'#0c0c12',bev=.05,w=.008),mat('#0c0c12')); [B((s*.61,2.335,.63+k*.07),(.38,.02,.012),'#3a4058',w=0) for k in range(3)]
        P(prism([(2.9,.44),(2.86,.72),(3.9,.72),(4.3,.46)],s*.862,s*.872,WT,bev=0,w=.0),wm); text('TURBO',(s*.878,3.46,.585),.22,NV,(H,0,s*H)); B((s*.80,3.4,.10),(.46,3.2,.03),'#20202c',bev=.008,w=.006); B((s*1.02,3.4,.13),(.015,2.9,.08),RC,w=.004); [rod((s*(.45+.1*k),2.0,.14),(s*(.5+.1*k),2.4,.40),.012,'#20202c',w=0) for k in range(4)]
        [B((s*.6,3.75+k*.13,.835-k*.035),(.26,.05,.01),'#12121a',w=0,rot=(-.26,0,0)) for k in range(5)]
        # suspension and wheels
        for a,b,r in(((.18,.86,.55),(.82,1.04,.55),.020),((.20,1.34,.58),(.82,1.08,.55),.020),((.17,.90,.34),(.82,1.02,.24),.020),((.2,1.42,.36),(.82,1.08,.24),.020),((.22,1.24,.66),(.80,1.05,.28),.017)): rod((s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),r,'#20202c',w=.005)
        for a,b in(((.2,4.5,.56),(.78,4.95,.56)),((.18,5.15,.54),(.78,5.0,.56)),((.2,4.6,.3),(.78,4.98,.25)),((.16,5.2,.3),(.78,5.05,.25))): rod((s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),.022,'#20202c',w=.005)
        o=snap(); tyre(s*1.0,1.05,.38,.33,glowd=hot); w_=bpy.data.objects.new('wh',None); S.collection.objects.link(w_); bpy.context.view_layer.update()
        for q in snap()-o:
            if q is not w_: q.parent=w_; q.matrix_parent_inverse=Matrix.Translation((-s*1.0,-1.05,0))
        w_.location=(s*1.0,1.05,0); w_.rotation_euler=(0,0,steer); B((s*.76,1.05,.40),(.10,.34,.36),'#20202c',bev=.05,w=.006)
        tyre(s*.98,5.0,.39,.42,glowd=hot); B((s*.74,2.28,1.12),(.24,.09,.12),RC,bev=.04,w=.008); setm(B((s*.74,2.335,1.12),(.20,.01,.09),'#bfe0ff',w=0),mat('#bfe0ff',.05,.9)); rod((s*.36,2.34,.97),(s*.64,2.29,1.10),.014,'#20202c',w=.004)
        P(prism([(5.12,.35),(5.05,1.18),(5.15,1.30),(5.78,1.32),(5.82,.35)],s*.80,s*.822,NV,bev=.02,w=.008),nm); text('GARY',(s*.828,5.45,1.05),.17,YE,(H,0,s*H))
    P(B((0,5.30,1.16),(1.58,.34,.035),WT,rot=(-.18,0,0),w=.008),wm); P(B((0,5.60,1.27),(1.58,.24,.035),RC,rot=(-.5,0,0),w=.008),rm); text('ZOOM',(0,5.73,1.24),.17,WT,(H,0,math.pi)); B((0,5.35,.35),(1.5,.6,.04),'#20202c',rot=(.35,0,0),w=.008); [B((k*.24,5.62,.33),(.02,.35,.24),'#20202c',w=.004) for k in range(-3,4)]; setm(B((0,5.72,.50),(.13,.05,.20),'#ff3a2a',bev=.02,w=.008),glow('#ff2a1a',7)); cyl((0,5.62,.72),.075,.25,'#8a92a8',(H,0,0),w=.006)
def pitset(wet=0,garage=1):
    if wet: sky('#3c4a72','#7a8ab4','#b8c4dc','#d8e0f0',.75,.8,.35,1.6); sun(1.0,(38,0,30),(.8,.88,1))
    else: sky('#1c6ad4','#5fb0f6','#d8efff','#ffffff',.36,1.0,.30,1.6); sun(3.6,(46,0,36),(1,.95,.85))
    B((0,40,-.1),(60,130,.2),'#4a5270' if wet else '#666e88',bev=0,w=0,noise=.7,rough=.10 if wet else .75)
    for y in range(-6,60,4): B((R(-1.2,1.2),y+R(-1,1),.002),(R(.05,.1),R(1.5,4),.004),'#3c4460' if wet else '#4c546e',w=0,bev=0,rot=(0,0,R(-.05,.05)))
    for x,w_ in((-3.1,.14),(3.1,.14),(5.4,.2)): B((x,40,.006),(w_,130,.012),WT,w=0,bev=0)
    for k in range(9): 
        y=k*7.0; [B(((x0+x1)/2,(y0+y1)/2,.008),(x1-x0,y1-y0,.014),YE if k==0 else '#dfe5f0',w=0,bev=0) for x0,x1,y0,y1 in((-1.75,1.75,y-.25,y-.13),(-1.75,-1.63,y-.13,y+5.8),(1.63,1.75,y-.13,y+5.8))]
    C=(RC,'#2f6fd0','#f09a1e','#2a9486','#7a4ab8','#d8407a','#3a9a4a',RC,'#2f6fd0')
    for i in range(9): # garages on the left, open doors with depth
        y=1.2+i*7.0; x=-4.6; c=C[i]
        B((x-3.2,y,4.6),(6.4,7.0,1.2),'#e8ecf6',w=.01); B((x+.06,y,4.55),(.16,6.9,.95),c,w=.010); text(('GARY RACING','TURBO','ZOOM','BLITZ','RAPID','VROOM','NITRO','DASH','COMET')[i],(x+.155,y,4.55),.62,WT,(H,0,H)); B((x-3.2,y,5.32),(7.0,7.0,.16),'#8a94ae',w=.01); [B((x+.02,y+a*3.35,2.0),(.36,.32,4.0),'#dfe4f0',w=.010) for a in(-1,1)]; B((x+.02,y,3.75),(.3,6.4,.5),'#b8c0d4',w=.008); setm(B((x+.0,y,3.52),(.12,6.0,.05),'#ffffff',w=0),glow('#fff8ea',5))
        if i<4:
            B((x-5.6,y,2.0),(.1,6.6,4.0),'#c4ccdf',w=0); B((x-2.9,y,.015),(5.6,6.4,.02),'#9aa4bc',w=0,bev=0,rough=.25); [B((x-2.9,y+a*3.3,2.0),(5.6,.08,4.0),'#d4daea',w=0) for a in(-1,1)]; lamp((x-2.4,y,3.2),70,(1,.96,.9),.5)
            B((x-5.0,y,.65),(.7,4.4,1.3),c,w=.010); [B((x-4.64,y-1.7+k*.85,.35+j*.36),(.03,.74,.28),WT,w=.006) for k in range(5) for j in range(3)]; B((x-5.4,y,2.3),(.08,2.6,1.1),'#1a2240',w=.01); [setm(B((x-5.35,y-.9+k*.6,2.1+.2*(k%2)),(.03,.36,.3),'#ffffff',w=0),glow(('#4ad0ff','#ffb02e','#5aff9a','#ff5a6a')[k],1.6)) for k in range(4)]
        else: B((x-.6,y,1.8),(.1,6.4,3.6),'#39436a',w=0)
        for q in range(2): [cyl((x+.55,y-2.4+q*.95,.18+k*.34),.42,.32,'#2a2832',w=.010,bev=.06,v=40) for k in range(3)]; tor((x+.55,y-2.4+q*.95,1.03),.30,.022,RC if q else YE,w=0)
        if i%2==0: B((x+.55,y+2.2,.55),(.7,1.0,1.1),RC if i else '#2f6fd0',w=.010,bev=.04); [B((x+.91,y+2.2,.25+k*.28),(.02,.84,.20),WT,w=.005) for k in range(3)]
        rod((x+.3,y+.1,4.1),(x+3.0,y+.1,4.1),.035,'#5a6484',w=.008); rod((x+2.9,y+.1,4.1),(x+2.9,y+.1,3.3),.012,'#20202c',w=0)
    B((5.9,40,.55),(.45,130,1.1),'#f0f2f8',w=.012); [B((5.665,-6+i*2.6,.55),(.02,1.3,1.08),RC,w=0) for i in range(34)]; [rod((5.9,-6+i*2.4,1.1),(5.9,-6+i*2.4,3.4),.035,'#7a86a4',w=.005) for i in range(34)]; [rod((5.9,-8,z),(5.9,90,z),.012,'#7a86a4',w=.0) for z in(1.5,1.9,2.3,2.7,3.1,3.4)]
    B((13.5,40,3.0),(9,90,.3),'#8a94ae',rot=(0,-.44,0),w=.01); Cw=('#e02634','#ffc42e','#2f6fd0','#fdfbf4','#2a9486','#ff8a3a','#d8407a')
    for k in range(9):
        for j in range(60): ico((9.8+k*.86,1+j*1.15+R(-.3,.3),1.75+k*.41+R(-.06,.06)),.34,random.choice(Cw),1,1.15,.010,0)
    B((14.5,40,9.2),(12,90,.35),RC,rot=(0,-.10,0),w=.02); [rod((18,2+j*11,2),(18,2+j*11,9),.18,'#dfe5f0',w=.01) for j in range(8)]
    for i in range(3): # flags and gantry
        y=15+i*22; rod((-4.5,y,7.2),(6.6,y,7.2),.14,'#dfe5f0',w=.012); rod((6.4,y,0),(6.4,y,7.2),.16,'#dfe5f0',w=.012); B((.8,y-.12,6.5),(6.4,.18,1.25),NV,w=.014); text(('PIT LANE','GARY GP','ZOOM')[i],(.8,y-.23,6.5),.86,YE)
def mancar(z=1.35,at_=(0,0,0),rz=0,rx=0,**k):
    e=grp(lambda:racer2(**k),at_,rz,z); e.rotation_euler=(rx,0,rz); return e
Z=1.45
def cam_front(a=0): look((-.55+.25*a,-5.5+.5*a,.80),(.30,4,1.75),23)
# ---------- pit lane shots
if W=='p_in': # first scene: car thunders in at him
    pitset(); e=mancar(Z); lamp((-2,-5,3.6),150,(1,.96,.88),1.4)
    def f(k): y=.25+15.5*(1-k)**1.8; e.location=(.55,y,0); cam_front(k); mark('man',(-.95,-1.35,0)); mark('nose',(.55,y-.3,.3))
    seq_('pin',f,26)
if W=='p_inw':
    pitset(1); e=mancar(Z,hot=1); lamp((-2,-5,3.6),190,(.85,.9,1),1.4)
    def f(k): y=1.2+24*(1-k)**1.5; e.location=(.55+.5*math.sin(k*8)*(1-k),y,0); e.rotation_euler=(0,0,.30*math.sin(k*9+.6)*(1-k*.6)); cam_front(k); mark('man',(-.95,-1.35,0)); [mark('w%d'%s,(.55+s*1.45,y+1.5,.0)) for s in(-1,1)]
    seq_('pinw',f,22)
if W in('p_sd','p_sdw'): # from the side: the nose, the jack, the man
    pitset(W=='p_sdw'); e=mancar(Z,(0,0,0),H); lamp((-2,-4.6,3),170,(1,.96,.9),1.3)
    look((-2.35,-4.4,.62),(-.65,4,1.75),24)
    def f(k): x=-.35+7.5*(1-k)**2; e.location=(x,.6,0); mark('man',(-2.05,.35,0)); mark('nose',(x-.3,.6,.34)); mark('fw',(x+1.5,-.85,0))
    e.rotation_euler=(0,0,-H)
    if W=='p_sd': f(1); plate_('psd',kids(e))
    else: seq_('psdw',f,18)
if W=='p_up': # nose lifted on the jack, seen from the front corner
    pitset(); e=mancar(Z,(0,0,0),0,-.075); e.location=(0,.1,.03); lamp((-3,-4,3),200,(1,.96,.9),1.3); look((-3.3,-3.1,.80),(.55,3.0,1.30),24)
    mark('man',(-.25,-1.25,0)); [mark(n,p) for n,p in(('fl',(-2.25,1.5,0)),('fr',(2.3,1.5,0)),('rl',(-2.35,7.2,0)),('rr',(2.4,7.4,0)))]; plate_('pup',kids(e))
if W=='p_ck': # driver's own view down the nose
    pitset(); e=mancar(Z,helm=1); lamp((0,-9,4),200,(1,.96,.9),1.5)
    # steering wheel and gloves
    def whl():
        B((0,2.30,1.13),(.34,.05,.17),'#20202c',bev=.05,w=.006,rot=(.35,0,0)); setm(B((0,2.325,1.155),(.14,.02,.08),'#ffffff',w=.003,rot=(.35,0,0)),glow('#7affb0',1.6)); [B((s*.115,2.328,1.15-k*.035),(.022,.012,.018),(RC,YE,'#4ad0ff')[k],w=.002,rot=(.35,0,0)) for s in(-1,1) for k in range(3)]; [ico((s*.18,2.34,1.12),.062,WT,3,1.25,.006,0) for s in(-1,1)]; [rod((s*.18,2.38,1.10),(s*.32,2.9,.98),.055,RC,w=.006) for s in(-1,1)]
    g_=grp(whl,(0,0,0),0,Z)
    def f(k):
        y=.6+26*(1-k)**1.25; e.location=(0,y,0); g_.location=(0,y,0); look((.0,y+Z*3.95,Z*1.98),(0,y-3.2,.75),19); mark('man',(0,-1.0,0))
    seq_('pck',f,16)
if W=='p_drv': # driver face in the cockpit, halo in front
    pitset(1); e=mancar(Z,helm=0); lamp((-1.6,1.2,2.9),120,(1,.95,.9),.7); lamp((1.4,1.0,2.2),50,(.6,.8,1),.6); look((-.95,1.55,1.95),(.08,4.35,1.62),30); mark('drv',(0,2.80*Z,.98*Z)); save('pdrv'); RS()
    halo=[o for o in kids(e) if o.type in('MESH','FONT') and (lambda b:b)(1) and (sum(((o.matrix_world@Vector(q)).y for q in o.bound_box))/8<2.62*Z if o.type=='MESH' else True)]
    bpy.context.view_layer.update(); halo=[o for o in kids(e) if o.type in('MESH','FONT') and (sum((o.matrix_world@Vector(q)).y for q in o.bound_box)/8)<2.60*Z]; plate_('pdrv'); shoot('pdrv_f',True,[o for o in S.objects if o not in halo and o.type not in('LIGHT','CAMERA')])
if W=='p_whl': # locked front wheel sliding in the wet
    pitset(1); e=mancar(Z,(0,0,0),0,hot=1); lamp((-3.4,-.6,1.6),130,(1,.9,.8),.6); look((-3.45,-1.35,.42),(-1.15,1.75,.80),22); mark('w',(-1.68,1.52,0)); plate_('pwh')
if W=='p_nose': # nose touching the jack, very close
    pitset(1); e=mancar(Z,(.0,.0,0),0); lamp((-1.8,-3.2,2.0),110,(1,.95,.9),.7); look((-1.55,-2.75,.80),(.35,.6,.85),27); mark('man',(-.15,-1.05,0)); mark('nose',(0,-.3,.48)); plate_('pno',kids(e))
if W=='p_rear': # leaving: from behind, low
    pitset(); e=mancar(Z,(0,0,0),math.pi); lamp((2,-4,3),160,(1,.96,.9),1.2)
    def f(k): y=9.4+30*k**1.6; e.location=(.5,y,0); look((-.7,-1.6-2*k*0,.62),(.4,8,1.5),24); mark('man',(-1.7,2.4,0)); mark('l',(.5-1.4,y-7.2,0)); mark('r',(.5+1.4,y-7.2,0))
    seq_('prr',f,14)
if W=='p_top': # crew waiting all around the box, from above
    pitset(1); lamp((0,-3,5),260,(.9,.94,1),1.6); look((-3.2,-5.6,4.9),(.3,3.4,.3),22); mark('man',(0,-1.0,0)); [mark('c%d%d'%(i,s),(s*(2.5+.35*(i%2)),.8+i*1.55,0)) for i in range(5) for s in(-1,1)]; plate_('ptp')
if W=='p_fin': # finish line
    pitset(0); e=mancar(Z,(0,0,0),0); e.location=(-.35,0,0); e.rotation_euler=(0,0,-.10); [B((-2.6+i*.52,-1.9+j*.52,.02),(.52,.52,.012),WT if (i+j)%2 else '#17171f',w=0,bev=0) for i in range(12) for j in range(3)]; e2=mancar(Z,(0,0,0)); e2.location=(2.0,9.5,0)
    lamp((-3,-5,3),200,(1,.96,.9),1.3); look((-2.0,-4.1,.45),(.4,3.5,1.9),22); mark('flag',(-2.6,-.9,0)); plate_('pfn',kids(e))
if W=='p_pod': # podium
    sky('#1c6ad4','#5fb0f6','#d8efff','#ffffff',.36,1.0,.30,1.6); sun(3.4,(46,0,-30),(1,.95,.85)); B((0,4,-.1),(16,14,.2),'#39436a',w=0,rough=.3); B((0,6.4,3.6),(9,.3,6.4),NV,w=.014); [text(t,(x,6.22,z),.55,c) for t,x,z,c in(('GARY GP',0,5.6,YE),('ZOOM',-2.4,4.3,WT),('TURBO',2.4,4.3,WT),('GARY GP',-2.4,2.9,YE),('ZOOM',2.4,2.9,WT))]
    for x,h,n,c in((0,1.5,'1',YE),(-2.1,.95,'2','#c8d0e4'),(2.1,.6,'3','#d88a4a')): B((x,3.6,h/2),(2.05,1.8,h),WT,w=.014,bev=.03); B((x,2.68,h/2),(1.7,.04,h*.72),c,w=.008); text(n,(x,2.64,h/2),h*.55,NV)
    [ico((R(-5,5),R(-2.6,-1.6),R(.2,.6)),.42,random.choice((RC,YE,'#2f6fd0',WT)),2,1.1,.014,0) for _ in range(0)]; lamp((0,-1,4.5),330,(1,.97,.9),1.2); look((-1.5,-2.3,1.0),(.1,4.4,2.75),24); [mark('p%d'%i,(x,3.3,h)) for i,(x,h) in enumerate(((0,1.5),(-2.1,.95),(2.1,.6)))]; plate_('ppd')
if W=='p_gar': # inside the garage looking out
    pitset(); look((-9.2,-1.6,1.45),(-4.2,2.0,1.65),24); 0; mark('man',(-6.55,.75,0)); plate_('pgr')

# ---------- aircraft carrier
def jet2(gear=1,hook=1,pilot=1,burn=0,lit=0):
    g1=coat('#93a2c2',.34,.25); g2=coat('#7e8eb2',.34,.25); g3=mat('#56638a',.4,.3); P=setm; A='#93a2c2'
    P(loft([(-.06,-.06,.02,.02),(.25,-.05,.13,.115),(.7,-.03,.27,.25),(1.4,0,.42,.40),(2.4,.04,.54,.54),(3.6,.08,.64,.65),(5.0,.07,.78,.66,0,.9),(6.6,.05,.98,.60,0,.75),(8.6,.05,1.06,.56,0,.7),(10.4,.05,.95,.48,0,.7)],A,n=48,w=.013),g1); P(loft([(-.07,-.06,.022,.022),(.25,-.05,.137,.122),(.72,-.03,.285,.262)],A,n=48,w=.0),g3); rod((0,-.06,-.06),(0,-.5,-.06),.014,'#56638a',w=.004)
    for y,a,b in((1.05,.352,.335),(1.75,.468,.452),(5.6,.87,.655)): 
        n=40; L=[(a*math.cos(i/n*6.283),y,.03+b*math.sin(i/n*6.283)) for i in range(n)]; [rod(L[i],L[(i+1)%n],.006,'#3a4468',w=0) for i in range(n)] if y<5 else None
    # canopy, frame, seat
    cg=mat('#2a4a78',.04,.4); C_=loft([(1.62,.33,.06,.03),(1.95,.46,.22,.17),(2.45,.56,.31,.31),(3.1,.60,.33,.35),(3.8,.60,.28,.28),(4.7,.56,.10,.10)],'#2a4a78',n=40,w=.010)
    P(C_,cg)
    for y,a,b,z in((2.12,.262,.225,.50),(3.32,.325,.335,.60)): [rod((a*1.03*math.cos(i*.2618),y,z+b*1.03*math.sin(i*.2618)),(a*1.03*math.cos((i+1)*.2618),y,z+b*1.03*math.sin((i+1)*.2618)),.022,'#56638a',w=.004) for i in range(12)]
    text('GARY',(-.565,2.7,.12),.20,'#ffffff',(H,0,-H)); text('GARY',(.575,2.7,.12),.20,'#ffffff',(H,0,H))
    for s in(-1,1):
        P(prism([(3.75,-.50),(3.42,.40),(6.6,.46),(6.6,-.54)],s*.60,s*1.20,A,bev=.09,w=.013),g2); P(B((s*.92,3.50,-.05),(.44,.10,.74),'#0c0c14',bev=.07,w=.006),mat('#0c0c14')); B((s*1.205,5.0,.0),(.012,1.9,.012),'#3a4468',w=0); [B((s*1.207,y,-.05),(.010,.012,.8),'#3a4468',w=0) for y in(4.3,5.6)]; text('82',(s*1.212,4.95,.14),.36,'#ffffff',(H,0,s*H))
        v=[(s*.45,2.3,.20),(s*.75,3.6,.20),(s*1.15,4.7,.18),(s*4.7,7.1,.10),(s*4.7,8.4,.10),(s*1.0,8.6,.14),(s*.45,8.6,.14)]; t=[(x,y,z-.13) for x,y,z in v]; n=7
        o=mesh('wg',v+t,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],g2,0); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); fin(o,g2,.013)
        P(B((s*2.55,8.62,-.06),(2.7,.62,.05),A,rot=(.62,0,0),w=.008),g3); rod((s*1.15,4.7,.19),(s*4.7,7.1,.11),.03,'#c8d0e4',w=0); [rod((s*x,5.2+x*.55,.195),(s*x,8.4,.15),.006,'#3a4468',w=0) for x in(1.7,2.6,3.6)]
        for x in(1.75,3.1): cyl((s*x,6.6+x*.3,-.42),.135,2.5,'#eef1f8',(H,0,0),w=.008,v=28); cyl((s*x,5.15+x*.3,-.42),.135,.42,RC,(H,0,0),r2=.02,w=.008,v=28); [B((s*x,7.6+x*.3,-.42),(.5,.3,.015) if q else (.015,.3,.5),'#eef1f8',w=.004,rot=(0,.785,0)) for q in(0,1)]; P(B((s*x,6.8+x*.3,-.16),(.07,1.3,.32),A,w=.006),g3)
        rod((s*4.72,6.6,.06),(s*4.72,8.6,.06),.05,'#c8d0e4',w=.006)
        e=grp(lambda:(P(prism([(7.3,.4),(8.7,2.75),(9.7,2.75),(10.2,.4)],-.04,.04,A,bev=.02,w=.012),g1),B((0,9.25,2.45),(.09,.92,.32),RC,w=.004),text('82',(s*.05,8.9,1.6),.62,'#ffffff',(H,0,s*H)))); e.location=(s*.84,0,0); e.rotation_euler=(0,s*.33,0)
        P(B((s*2.0,10.2,.0),(2.2,1.2,.07),A,rot=(0,0,-s*.35),w=.012),g2); cyl((s*.46,10.75,.05),.45,.8,'#4a5270',(H,0,0),r2=.37,w=.012,v=40); [rod((s*.46+math.cos(a)*.45,10.4,.05+math.sin(a)*.45),(s*.46+math.cos(a)*.37,11.12,.05+math.sin(a)*.37),.010,'#20202c',w=0) for a in [i*.4488 for i in range(14)]]
        setm(cyl((s*.46,11.1,.05),.33,.05,'#ffffff',(H,0,0),w=0,v=36),glow('#ff9a3a',9 if burn else 2.5)); setm(cyl((s*.46,11.13,.05),.18,.05,'#ffffff',(H,0,0),w=0,v=36),glow('#fff0c0',14 if burn else 3))
        if burn: setm(loft([(11.1,.05,.28,.28,s*.46),(12.2,.05,.22,.22,s*.46),(13.4,.05,.03,.03,s*.46)],'#ffffff',w=0),glow('#ffb04a',6))
        P(ico((s*4.72,6.6,.06),.06,'#ffffff',2,1,0,0),glow('#ff3a2a' if s<0 else '#3aff7a',12))
        if gear:
            rod((s*.95,7.1,-.4),(s*1.42,7.3,-1.45),.085,'#eef1f8',w=.008); rod((s*.6,7.2,-.4),(s*1.35,7.3,-1.1),.05,'#c8d0e4',w=.006); cyl((s*1.55,7.3,-1.5),.36,.24,'#24222c',(0,H,0),w=.010,v=44,bev=.05); cyl((s*1.68,7.3,-1.5),.20,.04,'#eef1f8',(0,H,0),w=.006,v=30); cyl((s*1.71,7.3,-1.5),.07,.04,YE,(0,H,0),w=.004); P(B((s*.72,7.2,-.85),(.03,1.0,.7),A,w=.006),g1); B((s*.74,7.2,-.85),(.01,.9,.6),'#fdfbf4',w=0)
    if gear:
        rod((0,2.2,-.4),(0,2.05,-1.4),.075,'#eef1f8',w=.008); rod((0,2.9,-.4),(0,2.1,-1.1),.045,'#c8d0e4',w=.006); [cyl((s*.16,2.05,-1.58),.28,.15,'#24222c',(0,H,0),w=.008,v=40,bev=.03) for s in(-1,1)]; [cyl((s*.24,2.05,-1.58),.14,.02,'#eef1f8',(0,H,0),w=.004) for s in(-1,1)]; P(cyl((0,1.95,-.85),.11,.12,'#ffffff',(H,0,0),w=.006),glow('#fff4d0',22)); P(cyl((0,1.97,-.6),.06,.1,'#ffffff',(H,0,0),w=.004),glow('#7affb0',9)); [P(B((s*.24,2.5,-.72),(.025,1.1,.55),A,w=.006),g1) for s in(-1,1)]
    else:
        [P(ico((s*.16,1.0,-.40),.10,'#ffffff',2,1,0,0),glow('#fff4d0',22)) for s in(-1,1)]; [B((s*.72,7.2,-.52),(.8,1.6,.03),'#7e8eb2',w=.006) for s in(-1,1)]; B((0,2.6,-.50),(.5,1.5,.03),'#7e8eb2',w=.006)
    if hook: rod((0,9.6,-.42),(0,11.4,-1.85),.05,'#fdfbf4',w=.006); [rod((0,9.6+1.8*k,-.42-1.43*k),(0,9.6+1.8*(k+.12),-.42-1.43*(k+.12)),.054,'#20202c',w=0) for k in(.2,.5,.8)]; B((0,11.45,-1.9),(.16,.26,.14),'#20202c',bev=.04,w=.006)
def ship(t='dusk',park=1):
    N=t=='night'
    if N: sky('#050a1e','#101c42','#22335e','#3c4c78',.7,.75,.30,1.8); sun(1.35,(38,0,-40),(.62,.74,1))
    elif t=='day': sky('#1a5ec8','#5aa8f0','#e0f0ff','#ffffff',.4,1.0,.28,1.8); sun(3.4,(48,0,-44),(1,.95,.86))
    else: sky('#26327e','#d86a66','#ffc070','#ffd8b0',.45,1.0,.24,2.0); sun(3.2,(62,0,-50),(1,.76,.5))
    B((0,60,-16),(1400,1400,.4),'#0e2444' if N else '#2a6a9c',bev=0,w=0,noise=.10,rough=.16)
    for i in range(170): B((R(-110,110),R(-10,210),-15.76),(R(2,8),R(.15,.4),.05),random.choice(('#2a4a78','#3a5c8a') if N else('#5a9ac0','#8ac0d8','#ffe0b0' if t!='day' else '#dff0ff')),w=0,bev=0,rot=(0,0,R(-.1,.1)))
    c=('#2c3452','#343d5e','#3c4668') if N else('#4a5474','#545e80','#5e698c')
    mesh('dk',[(-6.2,-14,0),(11,-14,0),(11,95,0),(-6.2,95,0)],[(0,1,2,3)],gmat(*c,1.2,0,.4),0); B((2.4,95.2,-2),(17.2,.4,4),'#3c4668',w=.01); B((-6.3,40,-3.5),(.4,108,7),'#465070',w=.012); B((2.4,-14.1,-4),(17.4,.4,8),'#465070',w=.012)
    for i in range(40): B((2.2,-13+i*2.8,.008),(.28,1.6,.012),WT,w=0,bev=0)
    for x in(-3.4,7.8): B((x,40,.008),(.2,108,.012),WT,w=0,bev=0)
    for x in(-3.05,): [B((x,-13+i*1.5,.008),(.16,.75,.012),RC,w=0,bev=0) for i in range(60)]
    for i in range(46): [cyl((R(-6,10.8),R(-12,40),.006),.07,.012,'#20283e',w=0,v=14) for _ in(0,)]
    for i in range(30): B((R(-1,6),R(-10,40),.007),(R(.08,.25),R(2,6),.008),'#262e48',w=0,bev=0)
    for y in(0.5,6,11.5,17): rod((-3.9,y,.10),(8.2,y,.10),.03,'#17171f',w=.004); [ (cyl((x,y,.08),.26,.16,'#8a92a8',w=.010),cyl((x,y,.2),.12,.14,YE,w=.008)) for x in(-4.0,8.3)]
    # island
    IX=14.2; ic='#59658a' if N else '#8492b4'; B((IX,36,4.5),(4.6,15,9),ic,w=.014,noise=.6); B((IX-.3,33,10.2),(5.6,9,2.6),ic,w=.014,noise=.6); B((IX,35,12.4),(4.0,6,1.8),ic,w=.014); [setm(B((IX-3.12,29.4+k*1.05,10.4),(.06,.86,1.0),'#ffffff',w=.008),glow('#ffc468',3.2 if N else 1.4)) for k in range(8)]; [setm(B((IX-2.32,30.2+k*2.2,z),(.06,.7,.7),'#ffffff',w=.008),glow('#ffb850',2.4 if N else .9)) for k in range(6) for z in(3,6)]; text('82',(IX-2.36,40.5,5.6),2.6,'#ffffff',(H,0,-H))
    rod((IX,34,13),(IX,34,22),.18,'#aab4cc',w=.012); [rod((IX-w2,34,z),(IX+w2,34,z),.07,'#aab4cc',w=.008) for z,w2 in((15.5,2.2),(17.6,1.6),(19.6,1.0))]; B((IX,33.4,16.3),(2.6,.12,.7),'#aab4cc',w=.01,rot=(0,0,.4)); cyl((IX+.6,38,14.4),.9,.4,'#aab4cc',(1.2,0,.3),r2=.3,w=.01); setm(ico((IX,34,22.2),.22,'#ffffff',2,1,0,0),glow('#ff2a1a',16)); [rod((IX-2.4,28.6+i*1.6,8.95),(IX-2.4,28.6+i*1.6,9.0),.01,'#ffffff',w=0) for i in(0,)]
    for i in range(3): # parked jets near the island
        e=grp(lambda:jet2(1,0,0),(9.3,17+i*24,1.86),2.35,1.0) if i<2 and park else None
    # edge lights, catwalk rail, net
    for i in range(36): [setm(ico((x,-12+i*3,.07),.07,'#ffffff',2,1,.0,0),glow('#6ac8ff' if x<0 else '#ffd070',10 if N else 5)) for x in(-5.95,10.7)]
    for i in range(30): rod((-6.4,-12+i*1.5,-.35),(-8.7,-12+i*1.5,.10),.035,YE,w=.006)
    for k in range(9): rod((-6.5-k*.27,-12,-.32+k*.052),(-6.5-k*.27,31.5,-.32+k*.052),.013,'#e8ecf6',w=0)
    for i in range(110): rod((-6.45,-12+i*.4,-.30),(-8.7,-12+i*.4,.12),.011,'#e8ecf6',w=0)
def desk(x=-4.75,y=1.0,on=0): # the officer's console: screen, phone, big red button
    B((x,y,.62),(.95,.55,1.24),'#39436a',bev=.05,w=.012); B((x,y-.10,1.32),(1.05,.62,.10),'#56638a',rot=(.32,0,0),bev=.03,w=.010); B((x,y+.26,1.62),(1.05,.10,.55),'#39436a',bev=.04,w=.010); setm(B((x-.1,y+.20,1.64),(.66,.02,.40),'#ffffff',w=.004),glow('#0c3a3a',1)); [setm(rod(a,b,.008,'#ffffff',w=0),glow('#5affb0',3)) for a,b in(((x-.40,y+.185,1.52),(x+.20,y+.185,1.76)),((x-.40,y+.185,1.62),(x+.20,y+.185,1.62)),((x-.1,y+.185,1.46),(x-.1,y+.185,1.83)))]
    cyl((x+.30,y-.14,1.40),.15,.07,YE,(.32,0,0),w=.008,v=32); setm(cyl((x+.30,y-.165,1.455),.115,.10,'#ff2a2a',(.32,0,0),w=.008,v=32,bev=.03),glow('#ff2020',3 if on else .5)); [setm(cyl((x-.36+k*.13,y-.2,1.345),.03,.05,'#ffffff',(.32,0,0),w=.003),glow(('#5aff9a','#ffc42e','#6ac8ff')[k],3)) for k in range(3)]
def lights(x=-5.3,y=9.5,red=0,s=1.0): # landing light tower
    B((x,y,1.9*s),(1.0*s,.3,2.6*s),'#20284a',w=.012,bev=.04); [setm(ico((x,y-.17,(.95+k*.46)*s),.13*s,'#ffffff',3,1,.006,0),glow('#ff2a1a' if red else('#ffb02e' if k==2 else '#12331f'),9 if red or k==2 else .3)) for k in range(5)]; [setm(ico((x+q*s,y-.05,1.87*s),.09*s,'#ffffff',3,1,.006,0),glow('#ff2a1a' if red else '#3aff8a',8)) for q in(-1.3,-1.0,-.72,.72,1.0,1.3)]; rod((x-1.4*s,y,1.87*s),(x+1.4*s,y,1.87*s),.05,'#20284a',w=.008); rod((x,y,0),(x,y,.8*s),.10,'#20284a')
JZ=1.88 # wheels on the deck when the jet axis is this high
def jt(e,x,y,z,p=0,r=0,yaw=0): e.location=(x,y,z); e.rotation_euler=(p,r,yaw)
if W in('j_in','j_nt'):
    N=W=='j_nt'; ship('night' if N else 'dusk',0); e=grp(lambda:jet2(gear=not N,burn=N),(0,0,0),0,1.12); desk(-3.1,2.2); lights(-5.0,12,0); lamp((-2.6,-3.6,3),130,(1,.88,.74) if not N else(.7,.8,1),1.2)
    if N: lamp((-3.1,1.2,2.6),35,(.5,1,.75),.3)
    look((-2.35,-5.2,1.05),(.1,4,2.55),23); fl=bpy.data.objects.new('fl',bpy.data.lights.new('fl','POINT')); S.collection.objects.link(fl); fl.data.energy=420 if not N else 1100; fl.data.color=(1,.86,.7) if not N else(.75,.85,1); fl.data.shadow_soft_size=.9
    def f(k):
        if N: y=1.2+56*(1-k)**1.35; z=JZ*1.12+.25+3.2*(1-k)+.5*math.sin(k*9)*(1-k); x=1.3+1.1*math.sin(k*6)*(1-k); jt(e,x,y,z,-.13,.10*math.sin(k*8)*(1-k*.7))
        else: y=-.9+36*(1-k)**1.7; z=JZ*1.12+6.2*(1-k)**1.25; x=1.75; jt(e,x,y,z,-.12*(1-k)**.4,.05*math.sin(k*8)*(1-k))
        fl.location=(x-2.2,y-4,z+1.2); mark('man',(-2.05,-1.2,0)); mark('wh',(x+1.5,y+7.3,0)); mark('nw',(x,y+2,0)); mark('lt',(x,y+1.9,z-.85))
    seq_('jnt' if N else 'jin',f,24)
if W in('j_ck','j_ckn'): # the pilot's view: tiny ship
    N=W=='j_ckn'; ship('night' if N else 'dusk'); 
    def ckp():
        B((0,1.5,-.62),(1.5,.9,.7),'#1c2440',bev=.12,w=.010); [ (B((x,1.03,-.40),(.40,.03,.30),'#0c1020',bev=.03,w=.006),setm(B((x,1.01,-.40),(.34,.01,.24),'#ffffff',w=0),glow(c,.7))) for x,c in((-.48,'#0f4a3a'),(0,'#123a6a'),(.48,'#0f4a3a'))]; [setm(rod((-.62+k*.06,1.0,-.42+.05*math.sin(k)),(-.56+k*.06,1.0,-.42+.05*math.sin(k+1)),.006,'#ffffff',w=0),glow('#5affb0',3)) for k in range(5)]
        [rod((s*.22,1.2,-.28),(s*.20,1.1,.12),.018,'#39436a',w=.006) for s in(-1,1)]; rod((-.20,1.1,.12),(.20,1.1,.12),.014,'#39436a',w=.004); g_=B((0,1.12,-.06),(.40,.008,.36),'#5affb0',w=0); m=bpy.data.materials.new('hg'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value=.05; b.inputs['Base Color'].default_value=lin('#5affb0'); setm(g_,m)
        gg=glow('#6affb8',4); [setm(rod(a,b,.0035,'#ffffff',w=0),gg) for a,b in(((-.12,1.1,-.05),(-.04,1.1,-.05)),((.04,1.1,-.05),(.12,1.1,-.05)),((-.02,1.1,-.05),(0,1.1,-.03)),((.02,1.1,-.05),(0,1.1,-.03)),((-.16,1.1,.04),(-.16,1.1,-.15)),((.16,1.1,.04),(.16,1.1,-.15)))]
        L=[(1.02*math.cos(a),1.35-.25*math.sin(a),-.35+1.12*math.sin(a)) for a in [i*math.pi/16 for i in range(17)]]; [rod(a,b,.055,'#39436a',w=.010) for a,b in zip(L,L[1:])]; [B((s*1.05,.6,-.45),(.30,2.4,.30),'#1c2440',bev=.08,w=.010) for s in(-1,1)]
        rod((0,.85,-.75),(0,.95,-.50),.035,'#17171f',w=.006); ico((0,.96,-.46),.075,'#2a3a2e',3,1.2,.008,0); ico((-.80,.8,-.25),.075,'#2a3a2e',3,1.1,.008,0); lamp((0,.4,.5),3.5,(.7,.85,1),.2)
    c_=grp(ckp,(0,0,0),math.pi,1)
    def f(k): y=-330+262*k; z=78-60*k; c_.location=(6*(1-k),y,z); c_.rotation_euler=(0,0,0); look((6*(1-k),y,z),(2.5,40,-4),20); q=cam.rotation_euler; c_.rotation_euler=(q.x-H,0,q.z+.02*math.sin(k*9)); 
    seq_('jcn' if N else 'jck',f,14)
if W in('j_st','j_stn'): # him at the deck edge, console and tower behind
    N=W=='j_stn'; ship('night' if N else 'dusk'); desk(-4.35,1.35); lights(-5.2,7.5,0); lamp((-3.2,-4.4,3.2),170,(1,.88,.74) if not N else(.72,.82,1),1.2); look((-3.0,-4.9,1.35),(-1.6,4,2.35),25); mark('man',(-2.75,.2,0)); plate_('jsn' if N else 'jst')
if W in('j_wr','j_hk','j_wrn'): # side view: the hook grabs the wire
    N=W=='j_wrn'; ship('night' if N else 'dusk'); e=grp(lambda:jet2(),(0,0,0),0,1.0); lamp((-5,-2,3),220 if not N else 620,(1,.86,.7) if not N else(.75,.85,1),1.0)
    if W=='j_hk':
        jt(e,2.2,-10.85,JZ+.05,0); [rod((-3.9,.5,.1),(2.2,.62,.14),.045,'#8a92a8',w=.006),rod((2.2,.62,.14),(8.2,.5,.1),.045,'#8a92a8',w=.006)]; look((.75,2.9,.42),(2.35,-.6,.95),23); mark('hook',(2.2,.6,.1)); plate_('jhk')
    else:
        look((-6.0,-3.4,.95),(1.6,4.6,1.75),21)
        def f(k): y=11-10.5*(1-(1-k)**2); jt(e,2.4,y,JZ+.45*(1-k)**2,-.09*(1-k)); mark('hook',(2.4,y+11.4,.05)); mark('wh',(.9,y+7.3,0)); mark('man',(-3.6,-.2,0))
        seq_('jwn' if N else 'jwr',f,12)
if W=='j_pil': # pilot through the open front of the canopy
    ship('night',0); e=grp(lambda:jet2(1,1,0),(0,0,0),0,1.0); [setattr(o,'hide_render',True) for o in kids(e) if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('#2a4a78')]
    for o in kids(e): 
        if o.type=='MESH' and (lambda c:c.z>.45 and 1.9<c.y<3.6 and abs(c.x)<.5)(sum((o.matrix_world@Vector(q) for q in o.bound_box),Vector())/8) and max(o.dimensions)<.4: o.hide_render=True
    jt(e,0,0,6); T=6; m0=snap()
    B((0,3.62,T+.80),(.50,.16,.80),'#39436a',bev=.06,w=.008); B((0,3.52,T+1.10),(.34,.10,.22),'#7a4a3a',bev=.05,w=.006); back=snap()-m0; m1=snap()
    prism([(1.75,T+.34),(1.80,T+.50),(2.15,T+.66),(2.45,T+.66),(2.45,T+.34)],-.42,.42,'#1c2440',bev=.04,w=.010); setm(B((-.0,2.47,T+.60),(.5,.02,.10),'#ffffff',w=0),glow('#5affb0',2)); [prism([(2.1,T+.40),(2.1,T+.60),(3.8,T+.66),(3.8,T+.40)],s*.44,s*.56,'#7e8eb2',bev=.04,w=.010) for s in(-1,1)]
    L=[(.60*math.cos(a),3.40+.10*math.sin(a),T+.60+.92*math.sin(a)) for a in [i*math.pi/18 for i in range(19)]]; [setm(rod(a,b,.036,'#7e8eb2',w=.008),mat('#7e8eb2',.3,.2)) for a,b in zip(L,L[1:])]; fr={o for o in snap()-m1 if (sum((o.matrix_world@Vector(q)).y for q in o.bound_box)/8)<3.2}
    lamp((-.35,2.5,T+.95),7,(.45,1,.7),.15); lamp((-1.6,.6,T+2.4),110,(.72,.84,1),.8); lamp((1.5,2.4,T+1.9),26,(1,.7,.5),.5); look((-.62,.55,T+1.22),(.06,3.0,T+.98),30); mark('pil',(0,2.95,T+.42)); mark('hd',(0,2.95,T+1.02))
    hid=[o for o in S.objects if o.hide_render]; RS(); save('jpl'); shoot('jpl',False,hid); shoot('jpl_f',True,hid+[o for o in S.objects if o not in fr and o.type not in('LIGHT','CAMERA')])
if W in('j_bt','j_btr','j_btd','j_btdr'): # the red button, then every light goes red
    red=W[-1]=='r'; ship('dusk' if 'td' in W else 'night'); desk(-4.35,1.35,red); lights(-5.6,5.2,red,1.15); lamp((-3.3,-.2,2.9),32,(1,.25,.2) if red else(.8,.88,1),.5); look((-3.75,-.35,1.98),(-4.25,2.6,1.33),24); mark('btn',(-4.05,1.19,1.48))
    if red: [setm(ico((-5.95,-12+i*3,.10),.13,'#ffffff',2,1,0,0),glow('#ff2010',18)) for i in range(36)]; lamp((-5,4,2.4),120,(1,.12,.08),.5)
    plate_(('jbr' if red else 'jbt')+('d' if 'td' in W else ''))
if W=='j_net': # over the side: net, sea far below
    ship('night'); lamp((-8.4,-1.6,2.8),130,(.8,.88,1),.8); lamp((-7,3,1.6),45,(1,.4,.3),.5); look((-10.6,-3.6,2.1),(-6.6,3.2,-.55),21); mark('man',(-7.6,1.0,-.1)); mark('edge',(-6.2,1.0,0)); plate_('jne')
if W=='j_ov': # lying in the net, the jet goes over
    ship('night'); e=grp(lambda:jet2(0,1,0,1),(0,0,0),0,1.0); look((-7.4,-3.2,.35),(-1.2,5.2,4.3),18); fl=bpy.data.objects.new('fl',bpy.data.lights.new('fl','POINT')); S.collection.objects.link(fl); fl.data.energy=700; fl.data.color=(.85,.9,1); fl.data.shadow_soft_size=1
    lamp((-6.6,-2.6,1.6),18,(.8,.88,1),.4)
    def f(k): y=15-34*k; jt(e,-2.7,y,3.7+2.2*k*k,-.15,-.14); fl.location=(-5.6,y+3,1.4); mark('man',(-6.9,-.6,.0))
    seq_('jov',f,14)
if W=='j_pk': # parked, ladder down
    ship('day'); e=grp(lambda:jet2(1,0,0),(0,0,0),0,1.0); jt(e,1.75,.3,JZ); lamp((-3,-4,3),180,(1,.95,.88),1.2); look((-2.6,-4.7,1.0),(1.0,4.6,2.15),22)
    [rod((x,2.7,0),(x+.45,2.8,2.2),.03,YE,w=.006) for x in(.35,)]; [rod((.35,3.05,0),(.8,3.15,2.2),.03,YE,w=.006)]; [rod((.37+k*.075,2.7,.35+k*.36),(.37+k*.075,3.07,.35+k*.36),.022,YE,w=.004) for k in range(6)]
    mark('man',(-2.35,-1.0,0)); mark('pil',(-.75,-.4,0)); plate_('jpk')

if W in('j_g0','j_g1'): # under the belly, wheels up then wheels down
    ship('night',0); e=grp(lambda:jet2(W=='j_g1',1,0),(0,0,0),0,1.0); jt(e,0,0,6.2,-.08,.10); lamp((-2.6,-1.0,3.4),260,(.8,.88,1),.9); lamp((2.6,4,3.2),120,(1,.6,.4),.8); look((-1.9,-1.9,3.75),(.35,4.4,5.75),20); plate_('jg'+W[-1])
