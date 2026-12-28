exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read()); N=sys.argv[1]
WD,IR='#a8713d','#4a4552'
def nave():
    Rr=4.6; zc=5.2
    for i in range(8):
        y=5+i*3.2; P=[(Rr*math.cos(a),y,zc+Rr*math.sin(a)) for a in [math.pi*k/14 for k in range(15)]]
        for a,b in zip(P,P[1:]): rod(a,b,.13,'#f3ead2',w=.02)
        for s in(-1,1):
            rod((s*Rr,y,0),(s*Rr,y,zc),.16,'#4f86c6',w=.02); cyl((s*Rr,y,zc),.26,.25,'#d9a531',w=.02); cyl((s*Rr,y,.2),.3,.4,'#d9a531',w=.02)
            if i<7: box((s*Rr,y+1.6,3.0),(.18,3.2,.3),'#c5303a',w=.015); [rod((s*Rr,y+q*.4,3.1),(s*Rr,y+q*.4,3.75),.03,'#f3ead2',w=.008) for q in range(8)]; rod((s*Rr,y,3.78),(s*Rr,y+3.2,3.78),.05,'#f3ead2')
            if i<7: box((s*(Rr-.5),y+1.6,.8),(1.0,1.6,1.6),random.choice(('#8a5a34','#6e4a7a','#3f7d78')),w=.02); [box((s*(Rr-.55),y+.8+q*.32,1.95),(1.5,.31,.06),('#d8343c','#f7efdc')[q%2],rot=(0,s*.35,0),w=.01) for q in range(5)]
        for k in range(1,14,1):
            if i<7: rod(P[k],(P[k][0],y+3.2,P[k][2]),.045,'#dfe7ea',w=.012)
        c=('#d8343c','#2f63c0','#f0b830','#2f9a68')[i%4]
        for s in(-1,1): 
            v=[(s*1.9-.42,y,8.6),(s*1.9+.42,y,8.6),(s*1.9+.42,y,6.9),(s*1.9,y,6.5),(s*1.9-.42,y,6.9)]; mesh('fl',v,[(0,4,3,2,1)],mat(c)); mesh('fl2',[(a+(-.05 if a<s*1.9 else .05),yy+.03,z-(.07 if z<7 else 0)) for a,yy,z in v],[(0,4,3,2,1)],solidink)
    ey=5+7*3.2
    for k in range(15): a=math.pi*k/14; rod((0,ey,zc),(Rr*math.cos(a),ey,zc+Rr*math.sin(a)),.06,'#f3ead2')
    for rr in(1.5,3): 
        P=[(rr*math.cos(math.pi*k/14),ey,zc+rr*math.sin(math.pi*k/14)) for k in range(15)]; [rod(a,b,.05,'#f3ead2') for a,b in zip(P,P[1:])]
    box((0,ey+.3,2.5),(9.4,.2,5.2),'#b9c7d8',w=.02); box((0,ey+.1,1.5),(2.2,.2,3),'#7a3b2a',w=.02)
    planks(-5,5,-3,ey,-.04,'#c08a50',.42); box((0,12,.015),(2.6,30,.02),'#b8262f',w=.01)
    for x,y,s in((-3,34,2),(2.5,36,2.6)): ico((x,y,11),s*1.4,'#ffffff',3,.5,0,.02).data.shade_smooth()
def tower(h=6.0,hw=1.55):
    for s in(-1,1):
        box((s*(hw+.14),0,h/2),(.28,.34,h),WD,w=.02,noise=3); box((s*(hw-.03),-.06,h/2),(.07,.18,h),IR,w=.01,bev=.005)
        for k in range(int(h/.2)): box((s*(hw-.1),-.06,.15+k*.2),(.1,.16,.09),IR,rot=(0,s*.5,0),w=.01,bev=.005)
        for k in range(6): cyl((s*(hw+.14),-.18,.5+k*1.0),.045,.03,'#8d8794',(H,0,0),w=.006,v=12)
        rod((s*(hw+.14),.1,h-1.1),(s*(hw+1.0),.9,0),.08,WD,w=.015,noise=3)
        box((s*(hw+.14),0,.12),(.6,.7,.24),'#7d5230',w=.018,noise=3)
    box((0,0,h+.14),(2*hw+1.1,.62,.3),WD,w=.02,noise=3)
    for s in(-1,1): box((s*(hw-.3),0,h-.28),(.14,.2,.9),WD,rot=(0,s*.8,0),w=.015,noise=3)
def wheel(z): 
    cyl((0,-.4,z),.3,.12,'#5c5666',(H,0,0),w=.015); cyl((0,-.47,z),.07,.08,'#d9a531',(H,0,0),w=.01); tor((0,-.4,z),.3,.05,'#3a3542',(H,0,0),w=.012)
def platform(z=0,hw=1.42):
    planks(-hw,hw,-.75,.75,z,'#c98f52',.28); box((0,-.8,z-.03),(2*hw,.08,.2),'#8a5a30',w=.015,noise=3); box((0,.75,z-.03),(2*hw,.08,.2),'#8a5a30',w=.015)
    for s in(-1,1): box((s*(hw-.08),.55,z+1.35),(.13,.13,2.7),'#8a5a30',w=.015,noise=3); box((s*(hw+.0),-.06,z),(.16,.3,.24),IR,w=.012)
    box((0,.55,z+2.7),(2*hw,.2,.2),'#8a5a30',w=.015,noise=3)
    for k in range(5): cyl((-1.1+k*.55,-.85,z-.03),.03,.03,'#8d8794',(H,0,0),w=.005,v=10)
if N=='hall':
    world('#2f74e0','#a9dcff',1.3); sun(3.4,(40,-14,-30)); e0=snap(); nave(); bg=snap()-e0; tower(); wheel(5.55); tw=snap()-e0-bg; platform(2.15); pf=snap()-e0-bg-tw
    look((0,-13,3.5),(0,0,3.72),62); shoot('hall_bg',hide=tw|pf); 
    for o in bg: bpy.data.objects.remove(o)
    shoot('hall_tw',True,hide=pf); shoot('hall_pf',True,hide=tw)
if N=='top':
    world('#2f74e0','#a9dcff',1.3); sun(3.4,(40,-14,-30)); tower(); wheel(5.75); look((1.0,-6.2,6.9),(.15,0,6.75),62); shoot('top',True)
if N=='down':
    world('#8fb6e8','#d8ecff',1.2); sun(3.2,(28,18,0)); planks(-7,7,-8,8,-.04,'#c08a50',.7); box((0,0,.02),(3,18,.02),'#b8262f',w=.01); cols=['#2f63c0','#8a3f7a','#3f7d58','#c5772f','#444a66','#b8404a','#d9a531','#5a8a9a']
    wh=glow('#fffaf4',.35)
    for i in range(75):
        a=random.uniform(0,6.28); a=i*2.39996; r=1.9+.6*math.sqrt(i)*1.0; x,y=r*math.cos(a)*.8,r*math.sin(a)*1.25
        c=random.choice(cols); cyl((x,y,.5),.3,.95,c,r2=.2,w=.03,v=16); bpy.ops.mesh.primitive_uv_sphere_add(radius=.42,location=(x,y,1.3)); o=fin(bpy.context.object,wh,.035,None,True)
        k=random.random(); f=Vector((-x,-y,0)).normalized()
        if k<.45: hc=random.choice(('#2b2430','#5a4030','#33405a')); cyl((x-f.x*.12,y-f.y*.12,1.62),.42,.05,hc,w=.025,v=24); cyl((x-f.x*.12,y-f.y*.12,1.85),.27,.42,hc,w=.025,v=24)
        elif k<.7: ico((x-f.x*.12,y-f.y*.12,1.42),.44,random.choice(('#6b3a1e','#2b2430','#c08a34')),2,.8,.02,.04)
        else: cyl((x-f.x*.1,y-f.y*.1,1.6),.5,.06,random.choice(('#e8d9b8','#d88a9a')),w=.025,v=24); ico((x-f.x*.1,y-f.y*.1,1.66),.3,random.choice(('#e8d9b8','#d88a9a')),2,.8,.02,.02)
        for q in(-1,1):
            p=Vector((x,y,1.36))+f*.3+Vector((-f.y,f.x,0))*q*.12+Vector((0,0,.24)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=p); fin(bpy.context.object,solidink,0)
    look((0,-3.5,15),(0,0,0),50); shoot('down')
if N=='under':
    world('#2f74e0','#a9dcff',1.3); sun(2.6,(40,-14,-30)); nave_=0
    for i in range(9):
        y=-10+i*2.6; P=[(6*math.cos(a),y,8+5*math.sin(a)) for a in [math.pi*k/12 for k in range(13)]]; [rod(a,b,.12,'#f3ead2',w=.03) for a,b in zip(P,P[1:])]
        if i<8: [rod(P[k],(P[k][0],y+2.6,P[k][2]),.05,'#dfe7ea',w=.02) for k in range(13)]
    e0=snap(); tower(9,1.55); planks(-1.42,1.42,-.9,.9,5,'#a8713d',.28); [box((x,0,4.88),(.16,1.8,.16),'#7d5230',w=.02,noise=3) for x in(-.9,.9)]; box((0,-.95,4.98),(2.9,.1,.22),'#8a5a30',w=.02); box((0,.95,4.98),(2.9,.1,.22),'#8a5a30',w=.02)
    lamp((0,-3,1.2),260,(1,.85,.65),1); look((.0,-2.6,.4),(0,-.25,5),30); shoot('under')
if N=='shaft':
    world('#3b4a78','#8c9ac0',.7); sun(2.6,(50,0,-25)); e0=snap(); b=brick('#a34f3a'); setm(box((0,1.0,4),(9,.3,18),RED,bev=0,w=0) if 0 else box((0,1.0,4),(9,.3,18),'#a34f3a',bev=0,w=0),b)
    for s in(-1,1): setm(box((s*2.2,.0,4),(.7,2.2,18),'#a34f3a',bev=.01,w=.03),brick('#8a4434')); box((s*1.78,-.3,4),(.12,.2,18),WD,w=.015,noise=3)
    for z in(-1.3,1.9,5.1): box((0,.82,z),(3.4,.14,.24),'#7d5230',w=.02,noise=3); box((-.0,.82,z+1.25),(1.5,.1,2.0),'#4f3524',w=.02,noise=3); cyl((.55,.72,z+1.2),.06,.08,'#d9a531',(H,0,0),w=.01); box((0,.8,z+2.6),(.55,.06,.3),'#f3ead2',w=.012); text(str({-1.3:1,1.9:2,5.1:3}[z]),(0,.75,z+2.6),.28,'#2a1b22')
    bg=snap()-e0; lamp((0,-1.5,6),160); lamp((0,-2,0),120)
    z=1.2; planks(-1.35,1.35,-.75,.6,z,'#c98f52',.27); box((0,-.8,z),(2.7,.08,.22),'#8a5a30',w=.015,noise=3)
    for s in(-1,1): box((s*1.28,.5,z+1.3),(.12,.12,2.6),'#8a5a30',w=.015,noise=3); box((s*1.28,-.72,z+.55),(.12,.12,1.1),'#8a5a30',w=.015,noise=3)
    box((0,-.74,z+1.05),(2.6,.09,.13),'#a8713d',w=.015,noise=3); box((0,.5,z+2.6),(2.7,.2,.2),'#8a5a30',w=.015,noise=3); tor((0,.45,z+2.85),.14,.04,IR,(H,0,0))
    bx=snap()-e0-bg; look((0,-12,2.6),(0,0,2.7),62); shoot('shaft_bg',hide=bx); shoot('shaft_box',True,hide=bg)
if N=='stairs':
    world('#4a4468','#a8a0c0',.8); sun(2.4,(50,10,-40)); setm(box((0,2.2,4),(14,.3,20),'#7f94a8',bev=0,w=0),brick('#6f8aa0','#3b4452',2.2))
    for k in range(16): box((-3.4+k*.46,.8,-.9+k*.4),(.5,1.9,.12),'#c98f52',w=.015,noise=3); box((-3.4+k*.46+.0,.8,-1.1+k*.4),(.46,1.8,.36),'#e4d5b8',w=.01); rod((-3.4+k*.46,-.1,-.85+k*.4),(-3.4+k*.46,-.1,.15+k*.4),.035,IR)
    rod((-3.6,-.1,.0),(3.7,-.1,6.35),.07,'#7a3b2a',w=.02); box((.2,-.12,1.95),(8.6,.12,.35),'#7a3b2a',rot=(0,-math.atan2(.4,.46),0),w=.02,noise=3)
    box((-1.2,2.0,5.4),(1.5,.1,1.9),'#fff0c0',w=.02); lamp((1.5,-.5,5.5),150); 
    for x in(-1.95,-1.2,-.45): box((x,1.93,5.4),(.09,.1,1.9),'#f3ead2',w=.012)
    look((0,-11,2.5),(0,0,2.55),56); shoot('stairs')
def bld(x,y,w,h,c,fl,cols,store=None,trim='#e8dcc0',d=2.0):
    setm(box((x,y+d/2,h/2),(w,d,h),c,bev=.01,w=.03),brick(c,'#2a1b22',2.2)); box((x,y-.08,h-.05),(w+.3,.4,.28),trim,w=.02); [box((x-w/2+.2+q*.4,y-.14,h-.3),(.14,.22,.22),trim,w=.01) for q in range(int(w/.4))]
    f0=1.7 if store else .5; fh=(h-f0-.5)/fl
    for i in range(fl):
        for j in range(cols):
            wx=x-w/2+w*(j+.5)/cols; wz=f0+fh*(i+.5); ww=min(.62,w/cols*.6); wh=fh*.62; box((wx,y-.02,wz),(ww+.16,.1,wh+.16),trim,w=.014); o=box((wx,y-.08,wz),(ww,.05,wh),'#4a6f9a',w=.008,bev=0,rough=.15)
            if random.random()<.3: setm(o,glow('#ffd98a',.8))
            box((wx,y-.12,wz),(.04,.04,wh),trim,w=.005,bev=0); box((wx,y-.12,wz),(ww,.04,.04),trim,w=.005,bev=0); box((wx,y-.12,wz-wh/2-.08),(ww+.26,.16,.08),trim,w=.01)
    if store:
        box((x,y-.12,1.62),(w,.24,.34),store[1],w=.02); text(store[0],(x,y-.27,1.62),.22,'#fbf0d6'); box((x-w*.26,y-.08,.75),(w*.4,.08,1.1),'#8fc6dc',w=.02,rough=.1); box((x+w*.26,y-.08,.75),(w*.3,.08,1.4),'#5a3324',w=.02,noise=3); cyl((x+w*.16,y-.16,.75),.05,.06,'#d9a531',(H,0,0),w=.008)
        for q in range(int(w/.25)): box((x-w/2+.125+q*.25,y-.5,1.33),(.25,.85,.05),(store[1],'#f7efdc')[q%2],rot=(.45,0,0),w=.008,bev=0)
def ground():
    planks(-8,8,-.9,.0,-.03,'#b9b0a8',1.1) ; v=[]
    for i in range(38):
        for j in range(15): box((-6+i*.33+(j%2)*.16,-1.2-j*.3,-.12),(.31,.28,.14),random.choice(('#8d8590','#a39aa0','#7a7380','#96897f')),w=.012,bev=.05) if abs(-6+i*.33)<4.2 else None
    box((0,-3,-.2),(16,8,.1),'#3a3038',w=0)
    for x in(-2.6,2.9): rod((x,-.7,0),(x,-.7,2.5),.05,'#2a2a34',w=.012); cyl((x,-.7,2.65),.14,.36,'#ffe7a0',r2=.2,w=.02); cyl((x,-.7,2.92),.24,.18,'#2a2a34',r2=.04,w=.015)
if N=='street':
    world(); sun(3.8); ground(); bld(-2.9,.0,2.4,4.3,'#b5533f',3,3,('BAKERY','#2f7d58')); bld(-.45,.0,2.3,3.5,'#d9b27a',2,3,('HATS','#a81f2a')); bld(2.0,.0,2.4,4.6,'#8a5a78',3,3,('BOOKS','#2f63c0')); bld(4.4,0,2.2,3.7,'#b5533f',2,2,('TEA','#7a3b2a')); bld(-5.3,0,2.2,3.7,'#d9b27a',2,2)
    look((0,-12,2.4),(0,0,3.0),56); shoot('street',True)
if N=='store':
    world(); sun(3.8); ground(); bld(0,0,4.6,6.6,'#e6d9bd',4,5,('NEW!  PASSENGER ELEVATOR','#a81f2a'),'#c9a45a'); bld(-3.6,.2,2.4,4.2,'#b5533f',3,3); bld(3.7,.2,2.5,4.5,'#8a5a78',3,3)
    look((0,-11,2.0),(0,0,2.9),50); shoot('store',True)
if N=='tall':
    world(); sun(3.8); e0=snap()
    for i,(c,t,w,fl,cl) in enumerate((('#c9b08a','#f3ead2',2.3,11,4),('#7f9ab8','#dfe7ea',2.0,13,4),('#b86a4a','#f0d9b0',2.5,10,5))):
        b0=snap(); bld(0,0,w,10.5,c,fl,cl,trim=t); 
        if i==1: box((0,1,11.2),(1.4,1.4,1.3),c,w=.03); cyl((0,1,12.7),.6,1.8,'#4a6f8a',r2=.02,w=.03,v=4)
        if i==0: box((0,1,11),(1.6,1.6,.9),c,w=.03); rod((0,1,11.4),(0,1,13),.05,IR,w=.02)
        look((0,-20,6.6),(0,0,6.6),66); shoot('tall%d'%i,True); [bpy.data.objects.remove(o) for o in snap()-b0]
if N=='work':
    world('#4a4468','#c8b8a0',.75); sun(3.2,(55,12,-50)); planks(-6,6,-4,3,-.04,'#9a6a3e',.4)
    for k in range(24): box((-5.6+k*.48,3,3.5),(.47,.12,7),random.choice(('#b5804a','#a87440','#c08c54')),w=.012,bev=.01,noise=2.5)
    for x in(-2.3,2.0): box((x,2.92,3.6),(1.5,.08,1.9),'#fff0c0',w=.02).data.materials.__setitem__(0,glow('#cfeaff',.9)); [box((x+q,2.84,3.6),(.08,.08,1.9),'#f3ead2',w=.01) for q in(-.72,0,.72)]; [box((x,2.84,3.6+q),(1.5,.08,.08),'#f3ead2',w=.01) for q in(-.92,0,.92)]
    def bed(x,y,r,h=1.7):
        q=math.radians(r); f=lambda a,b,z:(x+a*math.cos(q)-b*math.sin(q),y+a*math.sin(q)+b*math.cos(q),z)
        for b,hh in((0,h),(-1.6,h*.65)):
            rod(f(-.65,b,0),f(-.65,b,hh),.055,'#3f4a5c',w=.012); rod(f(.65,b,0),f(.65,b,hh),.055,'#3f4a5c',w=.012)
            P=[f(.65*math.cos(math.pi*k/8),b,hh+.32*math.sin(math.pi*k/8)) for k in range(9)]; [rod(a,c,.045,'#3f4a5c',w=.012) for a,c in zip(P,P[1:])]; rod(f(-.65,b,.5),f(.65,b,.5),.04,'#3f4a5c')
            for k in range(-2,3): rod(f(k*.22,b,.5),f(k*.22,b,hh+.28),.022,'#d9a531',w=.008)
            for s in(-1,1): cyl(f(s*.65,b,hh+.05),.085,.12,'#d9a531',w=.01)
        for s in(-1,1): rod(f(s*.65,0,.5),f(s*.65,-1.6,.5),.045,'#3f4a5c')
    bed(-2.0,2.1,12); bed(2.4,2.0,-18); bed(-2.6,.3,28,1.4)
    box((1.6,.9,1.0),(2.6,.9,.12),'#8a5a30',w=.02,noise=3); [box((x,y,.5),(.14,.14,1),'#7d5230',w=.015,noise=3) for x in(.45,2.7) for y in(.6,1.25)]
    cyl((1.0,.8,1.15),.12,.16,IR,w=.012); rod((1.5,.7,1.1),(2.1,.85,1.1),.03,'#8a5a30'); box((2.15,.86,1.13),(.16,.3,.14),IR,w=.012); [tor((2.4+q*.05,.9,1.1+q*.05),.13,.025,'#d9a531') for q in range(3)]
    for k in range(40): a,b=random.uniform(-3,3),random.uniform(-3.4,1.5); box((a,b,.03),(.12,.05,.02),'#e0b070',rot=(0,0,random.uniform(0,3)),w=.006,bev=0)
    lamp((0,-1,4.5),220); look((0,-9,2.2),(0,0,2.35),52); shoot('work')
if N=='mech':
    world('#33405e','#a8b4cc',.8); sun(2.6,(48,-8,-35)); lamp((0,-3,2.6),240,(1,.78,.45),.6); e0=snap()
    setm(box((0,1.6,2),(9,.2,12),'#5a6478',bev=0,w=0),brick('#59657c','#262a38',1.6))
    for s in(-1,1):
        box((s*1.95,.1,2),(.5,.5,12),WD,w=.022,noise=3); box((s*1.66,-.02,2),(.1,.3,12),IR,w=.012,bev=.01)
        for k in range(28): mesh('tt',[(s*1.61,-.16,-2+k*.3),(s*1.61,.12,-2+k*.3),(s*1.61,.12,-1.72+k*.3),(s*1.61,-.16,-1.72+k*.3),(s*1.36,-.16,-2+k*.3),(s*1.36,.12,-2+k*.3)],[(0,1,5,4),(4,5,2,3),(0,4,3),(1,2,5),(0,3,2,1)],mat('#7d7888',.4,.3),.012)
        for k in range(6): cyl((s*1.95,-.18,-.6+k*1.0),.07,.05,'#a59fae',(H,0,0),w=.01,v=6)
    box((0,.0,.55),(2.5,.55,.42),'#c98f52',w=.025,noise=3); [box((s*1.12,.0,-1.2),(.26,.5,3.3),'#a8713d',w=.02,noise=3) for s in(-1,1)]; [cyl((s*.9,-.3,.55),.07,.05,'#a59fae',(H,0,0),w=.01,v=6) for s in(-1,-.33,.33,1)]
    base=snap(); T=[0,.35,.75,1.08,1] if PCT>50 else [0,1]
    look((0,-8,1.5),(0,0,1.35),48)
    for idx,t in enumerate(T):
        c=1.95-.85*t; ex=.98+.2*t; ez=1.12+.0*t   # spring centre height, end x
        for L_ in range(3):
            P=[]; n=14; k_=1-.22*L_
            for i in range(n+1):
                u=-1+2*i/n; P.append((u*ex*k_,ez+(c-ez)*(1-(u*k_)**2)+.075*L_-.02))
            v=[];f=[]
            for (x,z) in P:
                v+=[(x,-.17,z),(x,.17,z),(x,.17,z+.07),(x,-.17,z+.07)]
            for i in range(n): f+=[tuple(q+4*i for q in a) for a in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
            f+=[(3,2,1,0),tuple(4*n+q for q in range(4))]
            o=mesh('sp',v,f,mat('#b9bfd4' if L_%2==0 else '#8d95b2',.3,.35),.016); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
        for s in(-1,1): 
            x=s*(ex+.13); cyl((s*ex,-.0,ez+.03),.1,.44,'#d9a531',(H,0,0),w=.012); g=.16*t; box((s*(ex+.14+g/2),-.02,ez-.03),(.36+g,.26,.2),'#e2483a',w=.018,bev=.02,rough=.35); mesh('pw',[(s*(ex+.3+g),-.15,ez-.13),(s*(ex+.3+g),.11,ez-.13),(s*(ex+.3+g),.11,ez+.07),(s*(ex+.3+g),-.15,ez+.07),(s*(ex+.35+g),-.15,ez-.12),(s*(ex+.35+g),.11,ez-.12)],[(0,1,5,4),(4,5,2,3),(0,4,3),(1,2,5)],mat('#e2483a',.35),.015)
        cyl((0,0,c+.12),.13,.2,IR,w=.012); tor((0,0,c+.3),.13,.04,IR,(H,0,0),w=.012)
        shoot('mech%d'%idx)
        for o in snap()-base: bpy.data.objects.remove(o)
