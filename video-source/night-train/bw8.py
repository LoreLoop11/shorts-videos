# night railway: bw8.py <plate|seq> <pct> [first last]
import sys; _ar=[int(q) for q in sys.argv[3:]]; WW=sys.argv[1]; sys.argv=['x','go',sys.argv[2]]
_f8=__file__.rsplit('/',1)[0]+'/bw6.py'; _s8=open(_f8).read(); __file__=_f8; exec(_s8.split("if W=='truck':")[0]); W=WW
def fin(ob,m,w=.013,*a,**k): return _fin(ob,m,w*1.55,*a,**k)
_t5=open(D+'bw5.py').read(); exec(_t5[_t5.index('def tree('):_t5.index("if W in('wood'")]); random.seed(12)
BL,RD,GO,ST='#38446a','#c8323c','#f0b43a','#aab4cc'; steel=mat('#b8c4dc',.25,.7); brass=mat('#f0b43a',.3,.55); blk=mat('#38446a',.38,.2)
def wheelx(s,y,r,c=RD,n=12,w_=.14): # wheel in the yz plane, spokes facing out
    x=s*.86; e=bpy.data.objects.new('w',None); S.collection.objects.link(e); e.location=(x,y,r+.2); o=snap()
    tor((0,0,0),r*.92,r*.09,'#8a92a8',(0,H,0)); tor((0,0,0),r*.8,r*.08,c,(0,H,0)); cyl((0,0,0),r*.2,w_+.1,c,(0,H,0)); [rod((0,math.cos(a)*r*.18,math.sin(a)*r*.18),(0,math.cos(a)*r*.8,math.sin(a)*r*.8),r*.045,c) for a in [i*6.283/n for i in range(n)]]; cyl((s*.08,0,-r*.42),r*.12,.2,'#d8dcec',(0,H,0))
    for q in snap()-o:
        if q.parent is None: q.parent=e
    WH_.append((e,r)); return e
WH_=[]
if W=='rk_wide': sys.exit()
def loco(): # nose at y=0, runs back along +y
    # pilot (cow catcher), beam, coupler
    for i in range(9): k=(i-4)/4; rod((k*1.15,-.05,.95),(k*.98,-1.05+abs(k)*.75,.22),.055,RD,w=.014)
    rod((-1.0,-.3,.2),(0,-1.08,.2),.05,GO); rod((1.0,-.3,.2),(0,-1.08,.2),.05,GO); B((0,.02,1.08),(2.6,.26,.36),RD,bev=.05,w=.02); B((0,-.13,1.08),(2.4,.03,.06),GO,w=0); cyl((0,-.3,1.06),.13,.4,'#5a6484',(H,0,0)); [cyl((s*.92,-.16,1.08),.17,.14,'#5a6484',(H,0,0),w=.014) for s in(-1,1)]
    # smokebox, boiler with brass bands, domes, stack
    setm(cyl((0,.95,2.55),1.08,1.5,BL,(H,0,0),v=40,w=.022),blk); setm(cyl((0,.17,2.55),1.13,.14,'#3c4668',(H,0,0),v=40,w=.018),mat('#3c4668',.4,.3)); [cyl((math.cos(a)*1.03,.085,2.55+math.sin(a)*1.03),.04,.05,ST,(H,0,0),w=.005,v=8) for a in [i*6.283/20 for i in range(20)]]
    setm(cyl((0,.06,2.55),.80,.12,BL,(H,0,0),v=36,w=.016),blk); setm(cyl((0,-.06,2.55),.70,.16,'#3c4668',(H,0,0),v=36,r2=.52,w=.012),mat('#46527a',.35,.3)); [B((q*.34,-.0,2.0+k*.0),(.5,.05,.07),ST,w=.006) for q in(-1,1) for k in(0,)]; cyl((0,-.17,2.6),.36,.06,GO,(H,0,0),v=30,w=.014); setm(cyl((0,-.21,2.6),.30,.05,'#a8242e',(H,0,0),v=30,w=.005),mat('#c22c38',.5)); text('207',(0,-.25,2.6),.30,'#ffe9a8')
    setm(cyl((0,4.6,2.6),1.06,5.8,'#3f66b0',(H,0,0),v=40,w=.022),mat('#3f66b0',.32,.25)); [setm(tor((0,y,2.6),1.075,.035,GO,(H,0,0),w=.006),brass) for y in(1.75,3.0,4.3,5.6,6.9)]
    setm(cyl((0,.95,4.05),.27,1.1,BL,r2=.36,v=28,w=.02),blk); setm(tor((0,.95,4.62),.38,.075,GO,w=.012),brass); cyl((0,.95,3.6),.4,.12,'#3c4668',w=.012)
    for y,r in((2.9,.42),(5.1,.46)): setm(cyl((0,y,3.72),r,.5,GO,v=28,w=.016),brass); setm(ico((0,y,3.95),r,GO,3,.75,.016,0),brass)
    rod((-.28,2.0,3.6),(-.28,2.0,4.0),.03,'#5a6484'); rod((.28,2.0,3.6),(.28,2.0,4.0),.03,'#5a6484'); setm(cyl((0,2.0,3.86),.22,.3,GO,r2=.11,w=.012),brass)
    # big headlight on a bracket
    B((0,.12,3.62),(.5,.5,.1),'#3c4668'); setm(cyl((0,-.05,3.92),.38,.5,BL,(H,0,0),v=30,w=.02),blk); setm(tor((0,-.31,3.92),.37,.05,GO,(H,0,0),w=.01),brass); setm(cyl((0,-.31,3.92),.33,.05,'#fff6d0',(H,0,0),v=30,w=0),glow('#fff0b8',9)); [setm(ico((s*.95,-.12,1.5),.1,'#ffffff',2,1,.01,0),glow('#ffd890',4)) for s in(-1,1)]; [cyl((s*.95,.0,1.5),.12,.2,'#3c4668',(H,0,0)) for s in(-1,1)]
    # running boards, handrails, cylinders
    for s in(-1,1):
        B((s*1.18,4.2,1.72),(.56,7.2,.08),'#5a6484',w=.014); B((s*1.45,4.2,1.72),(.04,7.2,.14),GO,w=.006); rod((s*1.05,.3,3.05),(s*1.08,7.4,3.1),.03,GO); rod((s*1.1,.1,1.2),(s*1.05,1.2,2.5),.04,'#5a6484')
        cyl((s*1.18,1.15,.98),.34,1.05,'#3f66b0',(H,0,0),w=.018,v=26); [setm(tor((s*1.18,y,.98),.34,.04,GO,(H,0,0),w=.006),brass) for y in(.64,1.66)]; setm(cyl((s*1.18,.58,.98),.2,.08,GO,(H,0,0)),brass)
        for y in(.55,1.75): wheelx(s,y,.42,n=8)
        for y in(3.2,5.0,6.8): wheelx(s,y,.80,n=14)
        rod((s*1.12,3.2,.66),(s*1.12,6.8,.66),.075,'#d8dcec',w=.012); rod((s*1.2,1.7,.98),(s*1.2,5.0,.66),.06,'#d8dcec',w=.012); B((s*.6,4.2,1.25),(.2,7.4,.5),'#26304c')
        # cab
        B((s*1.42,8.75,2.75),(.12,2.0,2.2),'#3f66b0',w=.02); setm(B((s*1.45,8.7,3.2),(.12,1.0,.8),'#ffcf80'),glow('#ffb850',2)); B((s*1.49,8.7,2.76),(.06,1.2,.08),GO,w=.006); text('207',(s*1.5,8.75,2.3),.5,'#ffe08a',(H,0,s*H)); [rod((s*1.5,7.85+k*1.8,1.2),(s*1.5,7.85+k*1.8,3.0),.03,GO) for k in(0,1)]
    B((0,7.78,2.75),(2.8,.1,2.2),'#3f66b0',w=.02); [setm(B((s*1.12,7.72,3.35),(.46,.06,.6),'#ffcf80'),glow('#ffb850',2)) for s in(-1,1)]; prism([(7.4,3.85),(7.4,3.95),(10.0,3.95),(10.0,3.85)],-1.6,1.6,'#26304c',bev=.03); setm(cyl((0,8.7,3.75),1.62,2.6,BL,(H,0,0),v=40),blk) if 0 else None
    # tender and coaches
    B((0,12.1,2.1),(2.7,3.8,1.9),'#3f66b0',w=.022,bev=.06); B((0,12.1,3.05),(2.8,3.9,.12),GO,w=.01); [ico((R(-1.0,1.0),R(10.6,13.6),R(3.05,3.4)),R(.2,.38),'#26242e',1,.8,.014,.2) for _ in range(46)]
    for k in(0,1,2): coach(15.0+k*10.4)
    for s in(-1,1): [wheelx(s,y,.42,'#5a6484',8) for y in(10.9,11.9,13.0)]
    l=bpy.data.lights.new('hl','SPOT'); l.energy=5200; l.color=(1,.9,.66); l.spot_size=.62; l.spot_blend=.8; l.shadow_soft_size=.25; o=bpy.data.objects.new('hl',l); S.collection.objects.link(o); o.location=(0,-.55,3.92); o.rotation_euler=(math.radians(78),0,math.pi)
    lamp((-3.4,-1.8,3.6),260,(.55,.68,1),.6); lamp((4.2,3,4.2),420,(.55,.68,1),.8)
def coach(y,lit=1,c='#7a2432'):
    B((0,y+5,2.55),(2.8,9.8,2.3),c,w=.022,bev=.07,rough=.4); B((0,y+5,1.36),(2.85,9.8,.12),GO,w=.008); prism([(y+.1,3.7),(y+.4,4.15),(y+9.6,4.15),(y+9.9,3.7)],-1.42,1.42,'#3a3e54',bev=.12,taper=lambda a,z:.72 if z>4 else 1)
    for s in(-1,1):
        for i in range(7): setm(B((s*1.41,y+1.2+i*1.28,2.95),(.06,.82,.78),'#ffcf80',w=.012),glow('#ffb850',1.7 if lit else .15)); B((s*1.45,y+1.2+i*1.28,3.17),(.05,.82,.3),'#a8323c',w=.006)
        B((s*1.42,y+5,2.05),(.05,9.4,.08),GO,w=.004); [wheelx(s,y+q,.42,'#5a6484',8) for q in(1.4,2.5,7.4,8.5)]
def rearcar(y): # last coach seen from behind: open platform, red tail lamps
    coach(y+1.3); B((0,y+.65,1.3),(2.7,1.3,.14),'#5a4032',w=.016,noise=2); B((0,y+1.28,2.6),(2.7,.08,2.3),'#7a2432',w=.016); B((0,y+1.22,2.42),(.86,.06,1.9),'#94404a',w=.016); setm(B((0,y+1.17,2.85),(.56,.05,.72),'#ffcf80',w=.01),glow('#ffb850',2.4)); setm(ico((.32,y+1.15,2.3),.05,GO,2,1,.006,0),brass)
    for s in(-1,1): setm(B((s*.92,y+1.2,2.9),(.56,.05,.78),'#ffcf80',w=.012),glow('#ffb850',2.0)); B((s*.92,y+1.16,3.12),(.56,.04,.3),'#a8323c',w=.006); rod((s*1.25,y+.08,1.35),(s*1.25,y+.08,3.75),.045,GO); [rod((s*(.3+k*.19),y+.06,1.38),(s*(.3+k*.19),y+.06,2.2),.022,'#26304c',w=.006) for k in range(6)]; rod((s*.28,y+.06,2.22),(s*1.27,y+.06,2.22),.04,GO); setm(cyl((s*1.34,y-.02,2.75),.17,.26,'#ff3a3a',w=.014),glow('#ff2a2a',6)); cyl((s*1.34,y-.02,2.94),.12,.14,'#26304c',r2=.05); lamp((s*1.34,y-.5,2.7),45,(1,.16,.12),.12); [B((s*1.0,y-.02-k*.22,.95-k*.32),(.6,.24,.06),'#8a92a8') for k in range(2)]
    prism([(y-.05,3.75),(y+.2,4.16),(y+1.6,4.16),(y+1.6,3.75)],-1.42,1.42,'#3a3e54',bev=.1,taper=lambda a,z:.72 if z>4 else 1); B((0,y-.08,3.9),(1.9,.06,.36),'#26304c',w=.012); text('NIGHT EXPRESS',(0,y-.13,3.9),.2,'#ffe08a'); lamp((0,y+.4,3.5),60,(1,.75,.4),.2); cyl((0,y-.05,1.05),.12,.4,'#5a6484',(H,0,0))
def line(y0=-7,y1=70,far=170,fx=4.0,dawn=0,dens=1):
    if dawn: sky('#4a86d8','#f0a88a','#ffd8a0','#ffe8d0',.5,1.0,.2,2.2); sun(3.2,(70,0,30),(1,.78,.55))
    else: sky('#070c26','#142458','#2f4a90','#40589c',.22,.72,.18,2.4); sun(1.5,(50,0,32),(.55,.68,1)); setm(ico((-27,95,47),5.2,'#ffffff',4,1,0,0),glow('#fff4d8',1.7)); [setm(ico((R(-80,80),150,R(24,120)),R(.12,.34),'#ffffff',1,1,0,0),glow('#dfe8ff',2.5)) for _ in range(120)]
    G=('#1f3a44','#28484e','#33585a') if not dawn else('#5a8a50','#6a9c58','#7aae62')
    ground(lambda x,y:.0+.05*max(0,abs(x)-3)-.0,-40,40,-9,120,150,gmat(*G,.7)); v=[]; n=60
    for j in range(n):
        y=y0-2+(far-y0)*(j/(n-1))**1.6
        for x,z in((-2.3,-.02),(-1.55,.17),(1.55,.17),(2.3,-.02)): v.append((x,y,z))
    mesh('bl',v,[(j*4+i,j*4+i+1,j*4+5+i,j*4+4+i) for j in range(n-1) for i in range(3)],gmat('#4a506a','#626a86','#7a829c',3.2,0,.8),0)
    y=y0
    while y<y1: B((R(-.03,.03),y,.2),(2.5+R(-.06,.06),.26,.13),WD('#6a4c42'),noise=3,w=.012,bev=.02,rot=(0,0,R(-.015,.015))); y+=.62
    for s in(-1,1): setm(B((s*.75,(far+y0)/2,.36),(.09,far-y0,.07),ST,w=.01,bev=.015),steel); B((s*.75,(far+y0)/2,.29),(.04,far-y0,.09),'#5a6484',w=.0); B((s*.75,(far+y0)/2,.25),(.2,far-y0,.03),'#7a6a70',w=0)
    [ico((R(-2.2,2.2),y0+R(0,1)**1.7*26,R(.13,.2)),R(.04,.12),random.choice(('#5a6280','#747c98','#8a92aa','#4a4f68')),1,.7,.009,.2) for _ in range(int(330*dens))]
    FC=('#1c4450','#24525a','#183a46') if not dawn else('#2f7a5a','#3a8a60','#2a6a50')
    for i in range(int(44*dens)): x=random.choice((-1,1))*R(fx+1.6,22); fir(x,R(3+abs(x)*.2,75),R(1.3,2.5),FC)
    for i in range(int(40*dens)): grass(random.choice((-1,1))*R(2.5,7),R(-3,14),.04,6,R(.22,.5),FC)
    stones(22,-7,-2.6,-3,14,('#4a5478','#5a648a'),(.08,.26)); stones(22,2.6,7,-3,14,('#4a5478','#5a648a'),(.08,.26))
    for i in range(9): # telegraph poles
        x,y=-fx-.2,1.5+i*9; rod((x,y,0),(x,y,6.4),.11,'#5a4238',w=.016,noise=3); [B((x,y,z),(1.7,.12,.12),'#5a4238',w=.012) for z in(5.6,6.1)]; [cyl((x+q,y,z+.13),.05,.14,'#8fd0c8',w=.006,v=8) for q in(-.7,-.35,.35,.7) for z in(5.6,6.1)]
        [rod((x+q,y-9 if i==0 else y,z+.2),(x+q,y+9,z+.2),.012,'#141a34',w=0) for q in(-.7,.7) for z in(5.6,6.1)]
    [ico((x,130,-4),r,c,4,.45,.05,.05,noise=.4) for x,r,c in((-46,30,FC[0]),(12,34,FC[2]),(56,28,FC[0]))]
    lamp((0,-4.8,4.6),240,(.6,.72,1),1.8)
def ends(name): # sequence renderer without overscan
    cam.data.sensor_height=36; S.render.engine='CYCLES'; S.cycles.samples=10; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=12; S.cycles.max_bounces=3; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.07; S.render.use_persistent_data=True
    S.render.image_settings.color_mode='RGB'; S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=PC; S.view_settings.view_transform='Standard'
    S.render.filepath=D+'p/'+name+'.png'; bpy.ops.render.render(write_still=True)
def put(e,y): 
    e.location=(0,y,0)
    for w,r in WH_: w.rotation_euler=(y/r,0,0)
if W=='rk_emp': line(); look((0,-5.6,2.1),(0,4.2,2.6),29); shoot(W)
if W=='rk_hook': line(); put(grp(loco),.3); look((0,-5.6,.95),(0,4.2,3.35),27); shoot(W)
if W=='rk_mid': line(); put(grp(loco),24); look((0,-5.6,1.7),(0,4.2,2.5),29); shoot(W)
if W=='rk_rear': line(); rearcar(4.6); look((-1.2,-5.6,1.9),(.15,4.2,2.7),29); shoot(W)
if W=='rk_wide': line(); rearcar(13); coach(25); look((-4.6,-5.0,5.4),(1.0,11,1.8),29); shoot(W)
if W=='rk_whl': line(); put(grp(loco),-2.2); lamp((-3.6,1.2,2.6),190,(1,.82,.55),.6); lamp((-4.2,5,1.6),150,(.6,.72,1),.8); look((-4.6,.2,1.0),(-.9,1.9,1.05),24); shoot(W)
if W=='rk_nose': line(); put(grp(loco),.9); lamp((4.6,-2.6,2.6),260,(1,.86,.6),.8); look((5.6,-1.5,1.35),(0,-.95,2.2),25); shoot(W)
if W=='rk_ap': # thundering past beside the track
    line(); e=grp(loco)
    for i in range(_ar[0],_ar[1]+1): put(e,mix(34,-1.0,(i/29)**1.15)); look((-3.1+.02*math.sin(i*2.1),-5.4,1.0+.02*math.sin(i*2.9)),(.2,5,2.3),27); ends('ap_%02d'%i)
if W=='rk_br': # sliding to a stop, straight at us
    line(); e=grp(loco)
    for i in range(_ar[0],min(_ar[1],22)+1): k=i/29; put(e,mix(26,1.2,1-(1-k)**1.8)); look((.55+.02*math.sin(i*2.3),-5.6,1.25+.02*math.sin(i*3.1)),(-.1,4.2,2.7),27); ends('br_%02d'%i)
if W=='rk_wr': # leading wheel rolling onto the two caps on the rail
    line(); e=grp(loco)
    for y in(0,.55): setm(cyl((-.75,y,.425),.085,.045,GO,v=22,w=.01),brass); cyl((-.75,y,.45),.05,.02,RD,w=.005); [B((-.75,y+q,.402),(.13,.03,.012),'#c8a070',w=.004) for q in(-.1,.1)]
    if not _ar: e.location=(0,60,0); look((-2.05,-.95,.95),(-.72,.42,.44),30); shoot('rk_cap')
    else:
        for i in range(max(4,_ar[0]),_ar[1]+1): y=mix(1.5,-.70,i/11); put(e,y); look((-2.5,-1.05,.78),(-.8,.7,.72),24); ends('wr_%02d'%i)

if W=='rk_cab': # driver's cab, looking at the back of the boiler
    world('#1a1c34','#3a3040',.5); B((0,2.95,2.2),(7,.2,5),'#3f66b0',w=0,noise=.8); [B((-3+i*.6,2.84,2.2),(.04,.03,5),'#345592',w=0) for i in range(11)]
    setm(cyl((0,2.6,2.15),1.62,.5,BL,(H,0,0),v=44,w=.03),mat('#46527a',.45,.2)); [cyl((math.cos(a)*1.5,2.33,2.15+math.sin(a)*1.5),.055,.05,ST,(H,0,0),w=.006,v=8) for a in [i*6.283/26 for i in range(26)]]
    # fire door, glowing
    B((0,2.3,1.15),(1.3,.12,.9),'#26304c',w=.024,bev=.05); setm(B((0,2.25,1.12),(.86,.06,.52),'#ff8a2a',bev=.06),glow('#ff7a1e',4.5)); [B((x,2.2,1.12),(.05,.05,.54),'#26242e',w=.006) for x in(-.25,0,.25)]; lamp((0,1.5,1.0),190,(1,.5,.18),.35); B((.5,2.18,1.12),(.07,.12,.5),GO)
    # gauges
    for x,z,q,a in((-.62,2.95,.33,.6),(.05,3.2,.40,2.2),(.72,2.92,.30,1.3),(-.98,2.2,.22,.9),(1.02,2.2,.22,2.6)): setm(cyl((x,2.28,z),q,.12,GO,(H,0,0),v=30,w=.018),brass); cyl((x,2.21,z),q*.84,.03,'#fff8e6',(H,0,0),v=30,w=.006); [B((x+math.cos(b)*q*.66,2.18,z+math.sin(b)*q*.66),(.02,.02,.05),'#2a1b22',rot=(0,-b+H,0),w=0) for b in [k*.5+.3 for k in range(6)]]; rod((x,2.17,z),(x+math.cos(a)*q*.62,2.17,z+math.sin(a)*q*.62),.018,RD,w=0)
    setm(rod((-1.5,2.2,2.62),(1.5,2.2,2.62),.045,GO,w=.012),brass); 
    for x,z,c in((-.45,2.5,RD),(.35,2.46,RD),(-1.25,1.55,RD),(1.25,1.6,'#3a9a6a'),(1.3,2.75,RD)): tor((x,2.12,z),.15,.03,c,(H,0,0)); rod((x,2.35,z),(x,2.12,z),.025,GO); [rod((x-.14*math.cos(a),2.12,z-.14*math.sin(a)),(x+.14*math.cos(a),2.12,z+.14*math.sin(a)),.015,c,w=.004) for a in(0,1.57)]
    for a,b in(((-1.3,2.5,3.1),(-1.3,2.4,1.9)),((-1.3,2.4,1.9),(-.8,2.3,1.75)),((1.4,2.5,3.4),(1.4,2.35,1.3)),((.6,2.35,1.75),(1.4,2.35,1.3)),((-1.6,2.5,.6),(-1.6,2.5,3.6)),((-1.8,2.6,.3),(-1.8,2.6,3.9))): setm(rod(a,b,.05,'#d88a4a',w=.012),mat('#d88a4a',.3,.6))
    # brake lever
    rod((1.75,1.7,.2),(2.0,1.35,2.3),.055,'#d8dcec',w=.016); setm(ico((2.0,1.35,2.35),.13,RD,2,1,.014,0),mat(RD,.35)); B((1.75,1.75,.35),(.4,.5,.5),'#26304c'); [B((1.75,1.45+q*.1,.62),(.1,.05,.06),GO,w=.004) for q in range(4)]
    # side windows on the night, roof, floor, coal shovel, lamp
    for s in(-1,1): B((s*3.0,0,2.2),(.2,7,5),'#3f66b0',w=0,noise=.8); setm(B((s*2.88,1.0,2.9),(.06,1.5,1.3),'#24408a'),glow('#1c3274',.9)); [B((s*2.84,1.0,z),(.1,1.7,.1),GO) for z in(2.22,3.58)]; [B((s*2.84,y,2.9),(.1,.1,1.45),GO) for y in(.2,1.0,1.8)]
    [B((-2.8+i*.4,0,-.02),(.38,7,.08),WD('#6a4a3a'),w=.008,noise=3) for i in range(15)]; B((0,1,4.45),(7,7,.2),'#3a4468',w=0); [B((0,y,4.25),(6.4,.18,.24),'#5a6484') for y in(-.8,.7,2.1)]; rod((-2.3,1.9,.1),(-2.05,2.4,1.7),.04,'#c98a4a'); B((-2.34,1.85,.2),(.42,.06,.5),ST,bev=.05)
    rod((.9,.9,4.3),(.9,.9,3.95),.015,'#26242e'); setm(ico((.9,.9,3.8),.14,'#ffffff',2,1.1,.012,0),glow('#ffd890',5)); lamp((.9,.5,3.6),170,(1,.8,.5),.3); lamp((0,-4,3),260,(1,.86,.7),1.4)
    [ico((R(-2.6,2.6),R(1.2,2.4),.08),R(.06,.16),'#26242e',1,.8,.01,.2) for _ in range(30)]; look((0,-5.2,2.3),(0,3.2,2.15),30); shoot(W)
if W in('rk_car','rk_card','rk_seat'):
    dy=W=='rk_card'
    if W!='rk_seat':
        world('#1a1a30' if not dy else '#6a6a80','#40303a' if not dy else '#9a8a80',.45 if not dy else .8)
        [B((-1.9+i*.32,6,-.02),(.3,22,.08),WD('#7a4a36'),w=.007,noise=3) for i in range(13)]; B((0,6,.03),(.9,22,.03),'#a8323c',w=.01); [B((s*.4,6,.05),(.05,22,.02),GO,w=0) for s in(-1,1)]
        for s in(-1,1):
            B((s*2.35,6,1.8),(.16,22,4),'#8a4a3a',w=0,noise=1); B((s*2.25,6,.75),(.08,22,1.3),'#7a3c30',w=.012,noise=2); B((s*2.22,6,1.45),(.14,22,.1),GO,w=.01); B((s*2.2,6,3.05),(.16,22,.12),'#6a3428',w=.012)
            for i in range(7):
                y=-1.2+i*2.0; setm(B((s*2.25,y,2.25),(.08,1.25,1.25),'#24408a',w=.014),glow('#1a2f70' if not dy else '#ffdca0',.9 if not dy else 1.9)); [B((s*2.19,y+q,2.25),(.1,.1,1.4),'#6a3428') for q in(-.66,0,.66)]; B((s*2.17,y,2.92),(.12,1.5,.16),GO,w=.01); [B((s*2.14,y+q*.55,2.4),(.1,.28,1.0),'#2f7a5a',bev=.05,w=.012) for q in(-1,1)]
                rod((s*1.75,y-.7,3.3),(s*1.75,y+.9,3.3),.03,GO); [rod((s*2.2,y+q,3.15),(s*1.72,y+q,3.3),.025,GO) for q in(-.7,.9)]
                if i%2==0: B((s*1.95,y+.1,3.5),(.5,.8,.36),random.choice(('#94674a','#3a6ab8','#7a3c50')),bev=.05,w=.014,noise=2); B((s*1.95,y+.1,3.72),(.1,.24,.06),GO)
        prism([(-5,4.0),(-5,4.12),(17,4.12),(17,4.0)],-2.4,2.4,'#e8d8b8',w=0); [B((0,-2+i*2,3.95),(4.6,.2,.16),'#6a3428',w=.012) for i in range(9)]
        for i in range(4): y=.6+i*3.2; cyl((0,y,3.75),.05,.4,GO); setm(ico((0,y,3.45),.2,'#ffffff',3,.8,.014,0),glow('#ffcf80',3.4 if not dy else 1.2)); setm(tor((0,y,3.55),.2,.03,GO),brass); lamp((0,y-.3,3.1),110 if not dy else 60,(1,.74,.4),.25)
        B((0,16.6,2),(5,.2,4.4),'#7a3c30',w=0,noise=1); B((0,16.4,1.5),(1.2,.1,2.9),'#94504a',w=.02); setm(B((0,16.3,2.2),(.7,.06,.9),'#24408a'),glow('#24408a',1)); 
        if dy: sun(2.6,(60,0,64),(1,.84,.6))
        lamp((0,-4.2,3.0),170 if not dy else 300,(1,.82,.6) if not dy else(1,.94,.85),1.6); look((0,-5.2,2.35),(0,5.2,2.1),29); shoot(W)
    else: # one bench seat, seen from the front, cut out
        world('#5a5068','#8a7a80',.9); sun(2.6,(40,0,-20),(1,.86,.66)); B((0,.2,.95),(1.9,.2,1.35),'#b8343f',bev=.09,w=.022,noise=1.2); [ico((x,.08,z),.035,'#7a1c28',1,1,.004,0) for x in(-.6,-.2,.2,.6) for z in(.75,1.05,1.35)]; B((0,.2,1.68),(2.0,.26,.12),'#7a4c38',bev=.04,w=.018,noise=2); [B((s*1.0,.05,.85),(.12,.5,1.75),'#7a4c38',bev=.04,w=.018,noise=2) for s in(-1,1)]; [setm(ico((s*1.0,.05,1.78),.1,GO,2,1,.012,0),brass) for s in(-1,1)]; B((0,-.25,.45),(1.9,.8,.24),'#c84450',bev=.08,w=.02,noise=1.2)
        look((0,-6,1.35),(0,.2,.95),62); cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36; shot('v_seat',900,840)

if W=='rk_far': line(); rearcar(30); look((-.9,-5.6,1.8),(.1,4.2,2.3),29); shoot(W)
