# search party vehicles, rendered as cut-outs: bw6.py truck|heli <samples pct>
_f6=__file__.rsplit('/',1)[0]+'/bw5.py'; _s6=open(_f6).read(); __file__=_f6; exec(_s6.split("if W in('hole','holeb')")[0])
random.seed(5)
_fin=fin
def fin(ob,m,w=.013,*a,**k): return _fin(ob,m,w*(2.1 if w>=.012 else 1.7),*a,**k)
def shot(name,rx,ry):
    S.render.engine='CYCLES'; S.cycles.samples=20; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=16; S.cycles.max_bounces=4
    S.render.film_transparent=True; S.render.image_settings.color_mode='RGBA'; S.render.resolution_x=rx; S.render.resolution_y=ry; S.render.resolution_percentage=PC; S.view_settings.view_transform='Standard'; S.render.filepath=D+'p/'+name+'.png'; bpy.ops.render.render(write_still=True)
def prism(P,x0,x1,c,bev=.06,w=.02,taper=None,**k): # side outline (y,z) pushed out across x
    n=len(P); t=taper or (lambda y,z:1); v=[(x0*t(y,z),y,z) for y,z in P]+[(x1*t(y,z),y,z) for y,z in P]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=mesh('pr',v,f,mat(c,**k),0); o.data.materials.clear(); import bmesh as bm_; b=bm_.new(); b.from_mesh(o.data); bm_.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return fin(o,mat(c,**k),w,None,False,bev)
def loft(Rg,c,n=30,w=.02,m=None,**k): # rings (y,z,rx,rz[,x][,power])
    v=[]
    for r in Rg:
        y,z,a,b=r[:4]; x=r[4] if len(r)>4 else 0; p=r[5] if len(r)>5 else 1
        for i in range(n): u=i/n*6.283; cu,su=math.cos(u),math.sin(u); v.append((x+a*math.copysign(abs(cu)**p,cu),y,z+b*math.copysign(abs(su)**p,su)))
    q=len(Rg); f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(q-1) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range((q-1)*n,q*n))]
    o=mesh('lf',v,f,mat(c,**k),0); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); fin(o,m or mat(c,**k),w,None,True); return o
glass=mat('#22406a',.08,.35); chrome=mat('#c4cce0',.25,.6)
if W=='truck':
    world('#22306a','#4a5ca0',.9); sun(3.9,(50,0,-40),(.78,.85,1)); sun(1.6,(62,0,60),(.5,.62,1))
    N,WH,YL='#4468c8','#e6eaf6','#ffc83a'
    # chassis, wheels, arches
    B((0,.9,.62),(1.5,6.2,.24),'#2a2836'); 
    def whl(x,y,r=.55):
        cyl((x,y,r),r,.40,'#24212c',(0,H,0),w=.02,v=36,noise=3); s=1 if x>0 else -1; [B((x,y+math.cos(a)*r*.99,r+math.sin(a)*r*.99),(.38,.09,.09),'#1a1822',rot=(a,0,0),w=0,bev=.01) for a in [i*6.283/20 for i in range(20)]]
        cyl((x+s*.17,y,r),r*.60,.1,'#aab4cc',(0,H,0),w=.012,v=30); cyl((x+s*.2,y,r),r*.44,.1,'#5a6484',(0,H,0),w=.01,v=30); cyl((x+s*.24,y,r),r*.18,.12,'#c8d0e4',(0,H,0),w=.01); [cyl((x+s*.25,y+math.cos(a)*r*.32,r+math.sin(a)*r*.32),.03,.05,'#e6eaf6',(0,H,0),w=.004,v=8) for a in [i*6.283/6 for i in range(6)]]
    for s in(-1,1):
        whl(s*.92,-1.65); whl(s*.92,2.35); whl(s*.92,3.45)
        arch=[(-2.35,.62),(-2.25,1.05),(-1.98,1.28),(-1.32,1.28),(-1.05,1.05),(-.95,.62),(-1.08,.62),(-1.2,.95),(-1.42,1.14),(-1.88,1.14),(-2.1,.95),(-2.22,.62)]
        prism(arch,s*.72,s*1.14,shade(N,.8),bev=.02,w=.016); B((s*.93,2.9,1.2),(.46,2.6,.08),'#2a2836'); B((s*.95,.1,.55),(.36,1.6,.1),'#8a92a8',noise=2); [B((s*1.13,-.6+i*.25,.56),(.02,.16,.05),'#5a6484',w=0) for i in range(6)]
    # hood and cab
    hood=[(-2.62,.72),(-2.62,1.38),(-2.5,1.55),(-1.35,1.74),(-1.3,.72)]; prism(hood,-.86,.86,N,bev=.09,w=.022,taper=lambda y,z:.93 if y<-2 else 1,rough=.35)
    cab=[(-1.36,.70),(-1.36,1.72),(-.92,2.60),(-.72,2.72),(.42,2.72),(.52,2.62),(.52,.70)]; prism(cab,-1.0,1.0,N,bev=.08,w=.022,taper=lambda y,z:.92 if z>2 else 1,rough=.35)
    q=math.atan2(.44,.88); w_=B((0,-1.16,2.16),(1.62,.05,.80),'#22406a',rot=(-q,0,0),bev=.05); setm(w_,glass); B((0,-1.19,2.17),(.06,.05,.82),N,rot=(-q,0,0),w=.008)
    [B((x,-1.20+.0,2.12),(.09,.02,.95),'#7fa8e0',rot=(-q,.45,0),w=0) for x in(-.5,-.3)]
    for x in(-.35,.4): rod((x,-1.36,1.76),(x+.3,-1.12,2.2),.018,'#14121c',w=.004)
    for s in(-1,1):
        z=B((s*.965,-.32,2.16),(.05,1.12,.62),'#22406a',bev=.05); setm(z,glass); [rod((s*1.0,-.75+k*.28,1.86),(s*1.0,-.75+k*.28,2.46),.018,'#c4cce0',w=.004) for k in range(4)]
        B((s*1.0,-.32,1.28),(.04,1.3,1.0),N,bev=.04,w=.012); B((s*1.04,.12,1.55),(.05,.2,.05),'#c4cce0',w=.006); B((s*1.045,-.32,1.18),(.03,1.86,.26),WH,w=.006); B((s*1.27,-1.02,2.05),(.1,.12,.5),'#24212c',bev=.04); rod((s*1.0,-1.05,1.85),(s*1.26,-1.02,1.9),.022,'#24212c'); rod((s*1.0,-1.05,2.3),(s*1.26,-1.02,2.25),.022,'#24212c')
    # face of the truck: grille, lamps, bull bar
    B((0,-2.64,1.12),(1.0,.08,.56),'#14121c',bev=.05); [setm(B((0,-2.69,.92+k*.1),(.92,.05,.045),'#c4cce0',w=.005,bev=.01),chrome) for k in range(5)]
    for s in(-1,1):
        cyl((s*.66,-2.64,1.16),.2,.12,'#c4cce0',(H,0,0),w=.012,v=28); setm(cyl((s*.66,-2.71,1.16),.155,.06,'#fff6d0',(H,0,0),w=.006,v=28),glow('#fff0b8',5)); setm(B((s*.66,-2.66,.88),(.24,.05,.08),'#ff9a2a',w=.006),glow('#ff9a2a',2)); lamp((s*.66,-3.2,1.1),18,(1,.9,.6),.1)
    prism([(-2.95,.42),(-2.95,.74),(-2.72,.78),(-2.62,.74),(-2.62,.42)],-1.05,1.05,'#8a92a8',bev=.04,noise=1.5); [rod((s*.45,-2.98,.5),(s*.45,-2.92,1.42),.045,'#3a3e54',w=.012) for s in(-1,1)]; [rod((-.62,-2.96,z),(.62,-2.96,z),.04,'#3a3e54',w=.012) for z in(1.0,1.42)]; [setm(cyl((s*.8,-2.99,.58),.075,.05,'#fff0b8',(H,0,0),w=.006),glow('#fff0b8',3)) for s in(-1,1)]; B((0,-2.98,.58),(.5,.03,.17),WH,w=.006)
    # light bar on the roof
    B((0,-.35,2.80),(1.3,.36,.08),'#24212c'); setm(B((-.38,-.35,2.93),(.5,.32,.2),'#ff4a4a',bev=.05),glow('#ff3a3a',2.6)); setm(B((.38,-.35,2.93),(.5,.32,.2),'#4a8aff',bev=.05),glow('#3a7aff',2.6)); B((0,-.35,2.92),(.22,.3,.18),WH); lamp((-.5,-1.2,3.4),40,(1,.25,.25),.2); lamp((.5,-1.2,3.4),40,(.3,.5,1),.2)
    # armoured cell on the back
    prism([(.62,.86),(.62,2.78),(.78,2.94),(4.15,2.94),(4.25,2.84),(4.25,.86)],-1.12,1.12,WH,bev=.06,w=.024,rough=.5); 
    for s in(-1,1):
        B((s*1.13,2.42,1.42),(.03,3.5,.34),N,w=.006); [B((s*1.135,.86+k*1.05,1.9),(.04,.07,1.95),'#b8c0d8',w=.006) for k in range(4)]
        for y in(1.38,2.43,3.48): setm(B((s*1.13,y,2.34),(.05,.72,.34),'#22406a'),glass); [rod((s*1.17,y-.27+k*.18,2.15),(s*1.17,y-.27+k*.18,2.53),.017,'#5a6484',w=.004) for k in range(4)]
        [cyl((s*1.15,y,z),.022,.02,'#8a92a8',(0,H,0),w=0,v=8) for y in(.75,1.25,1.8,2.3,2.85,3.35,3.9) for z in(1.06,2.74)]; text('PRISON',(s*1.16,2.42,1.42),.34,'#ffffff',(H,0,s*H)); [setm(B((s*1.14,y,.98),(.03,.12,.05),'#ff9a2a',w=.004),glow('#ff9a2a',1.5)) for y in(.8,2.4,4.1)]
    text('PRISON',(0,.60,2.72),.2,N); [B((0,1.2+k*.75,2.97),(1.7,.08,.05),'#b8c0d8',w=.008) for k in range(4)]; cyl((.6,3.3,3.05),.2,.18,'#8a92a8'); cyl((1.02,.55,2.2),.06,1.6,'#8a92a8',w=.01); rod((-.85,.3,2.7),(-.95,.6,4.0),.012,'#24212c',w=.004)
    look((-5.2,-9.6,2.5),(.18,.2,1.72),68); cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36; shot('v_truck',1500,1350)
if W=='heli':
    world('#2a3878','#5a6cb0',1.0); sun(4.0,(42,0,-46),(.8,.87,1)); sun(1.5,(70,0,60),(.5,.62,1)); N,WH,YL='#4468c8','#e6eaf6','#ffc83a'
    # nose at -y. cabin, engine housing, tail
    loft([(-2.35,-.12,.06,.06),(-2.25,-.1,.34,.30),(-2.0,-.05,.60,.55),(-1.55,.05,.80,.78),(-.9,.12,.92,.93),(-.1,.14,.95,.97),(.7,.18,.90,.90),(1.3,.30,.68,.66),(1.9,.44,.42,.42),(2.4,.52,.28,.29)],N,w=.024,rough=.32)
    loft([(2.2,.50,.31,.31),(3.4,.62,.22,.23),(4.6,.76,.15,.16),(5.5,.86,.10,.11)],N,w=.02,rough=.32); loft([(2.55,.53,.30,.30),(2.9,.565,.27,.275)],YL,w=.01); loft([(3.02,.578,.262,.265),(3.12,.588,.255,.26)],WH,w=.01)
    # bubble windscreen with frames
    gl=loft([(-2.3,.02,.12,.10),(-2.15,.10,.42,.33),(-1.9,.20,.62,.50),(-1.5,.30,.79,.63),(-1.05,.36,.89,.72)],'#22406a',w=.014,m=glass); 
    def rib(y,z,a,b): 
        P_=[(a*math.cos(u),y,z+b*math.sin(u)) for u in [-.25+i*(3.64/16) for i in range(17)]]; [rod(P_[i],P_[i+1],.028,WH,w=.006) for i in range(16)]
    rib(-1.05,.36,.90,.73); P_=[(0,-2.3,.13),(0,-2.13,.45),(0,-1.88,.72),(0,-1.5,.95),(0,-1.05,1.10)]; [rod(P_[i],P_[i+1],.026,WH,w=.006) for i in range(4)]
    for s in(-1,1): 
        [rod(a,b,.03,'#9cc4f4',w=0) for a,b in(((s*.45,-2.0,.52),(s*.62,-1.5,.80)),((s*.55,-1.98,.40),(s*.7,-1.55,.62)))]
        z=B((s*.945,-.45,.36),(.05,.74,.66),'#22406a',bev=.1); setm(z,glass); z=B((s*.93,.42,.40),(.05,.62,.56),'#22406a',bev=.1); setm(z,glass); [rod((s*.985,-.72+k*.09,.12+k*.02),(s*.985,-.5+k*.09,.60),.014,'#9cc4f4',w=0) for k in range(2)]
        B((s*.95,-.45,-.36),(.04,.8,.62),N,bev=.05,w=.012); B((s*.98,-.16,-.18),(.05,.16,.05),'#c4cce0',w=.005); 
    [text('POLICE',(s*.975,.42,-.22),.36,'#ffffff',(H,0,s*H)) for s in(-1,1)]
    # engine deck, exhausts, mast
    loft([(-.75,1.02,.30,.10,0,.7),(-.55,1.10,.46,.26,0,.7),(.4,1.14,.50,.32,0,.7),(1.2,1.0,.40,.30,0,.7),(1.9,.76,.2,.2,0,.7)],'#5a6484',w=.02,noise=1); [cyl((s*.36,1.45,1.05),.11,.5,'#3a3e54',(H*.85,0,s*.4),w=.012) for s in(-1,1)]; [B((s*.47,.1+k*.14,1.18),(.06,.07,.24),'#24212c',w=0) for s in(-1,1) for k in range(5)]
    cyl((0,.05,1.62),.10,.6,'#8a92a8',w=.012); cyl((0,.05,1.90),.24,.16,'#3a3e54',w=.014); [rod((math.cos(a)*.2,.05+math.sin(a)*.2,1.5),(math.cos(a)*.2,.05+math.sin(a)*.2,1.84),.022,'#c4cce0',w=.005) for a in(0,1.57,3.14,4.71)]
    # fin, stabiliser, tail rotor
    prism([(5.1,.78),(5.55,1.75),(5.95,1.80),(5.85,.86),(5.95,.18),(5.68,.16)],-.05,.05,N,bev=.03,w=.02); B((0,4.55,.78),(1.7,.36,.06),N,w=.016); [B((s*.86,4.55,.80),(.05,.46,.36),WH,w=.012) for s in(-1,1)]; cyl((-.14,5.72,1.16),.07,.2,'#8a92a8',(0,H,0)); [B((-.24,5.72,1.16),(.03,.09,1.35),'#c4cce0',rot=(a,0,0),w=.008) for a in(.5,.5+H)]; setm(ico((0,5.98,1.75),.06,'#ff4a4a',2,1,.008,0),glow('#ff3a3a',5))
    # skids
    for s in(-1,1):
        P_=[(s*.98,-2.05,-1.02),(s*.98,-1.8,-1.22),(s*.98,1.35,-1.22)]; [rod(P_[i],P_[i+1],.055,'#3a3e54',w=.014) for i in(0,1)]; [rod((s*.98,y,-1.2),(s*.55,y,-.62),.045,'#3a3e54',w=.012) for y in(-1.0,.7)]; [B((s*.98,y,-1.14),(.16,.3,.05),'#8a92a8',w=.008) for y in(-.6,.2)]
    # search light under the nose, nav lights
    cyl((0,-1.45,-.86),.09,.24,'#3a3e54'); cyl((0,-1.5,-1.02),.23,.26,'#3a3e54',(.5,0,0),w=.014); setm(cyl((0,-1.57,-1.15),.20,.04,'#fff6d0',(.5,0,0),w=.006),glow('#fff2c0',7)); lamp((0,-1.6,-1.6),30,(1,.92,.7),.2); setm(ico((-.0,-.3,-.88),.08,'#ff4a4a',2,1,.008,0),glow('#ff3a3a',5))
    look((-10.6,-9.4,-1.6),(-.05,1.55,.42),66); cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36; shot('v_heli',1700,1200)
