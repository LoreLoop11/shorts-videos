# hero props for the cloak video: carved throne, jewelled glasses, struck coins, treasure, and small effect props
import os
_ec=__file__; _xc=open(_ec.rsplit('/',1)[0]+'/exp12.py').read().split("clear()\nfor n in (os.environ")[0].replace('__file__','_ec')
exec(_xc); J={}
GA,GB,GC='#ffc42e','#e89c18','#ffdc6a'; RV,RV2='#b81e34','#8e1428'; RUBY,SAPH,EMER='#ff2c48','#3a8cff','#2cc868'
def gem(p,s,c,ry=0): # faceted stone in a gold setting, facing -y
    tor(p,s*1.05,s*.24,GA,(H,0,0),w=.005); o=ico((p[0],p[1]-s*.10,p[2]),1,c,4,1,0,0); o.scale=(s*.95,s*.62,s*.95); setm(o,mat(c,.30,.5)); w_=ico((p[0]+s*.22,p[1]-s*.60,p[2]-s*.30),1,'#ffb0b8' if c==RUBY else '#b8dcff',3,1,0,0); w_.scale=(s*.26,s*.08,s*.13); q=ico((p[0]-s*.28,p[1]-s*.66,p[2]+s*.30),s*.15,'#ffffff',2,1,0,0); setm(q,mat('#ffffff',.2,.4))
def volute(c,r,y,s=1,a0=0,turns=1.6,th=.03,col=GA): # a carved scroll in the x-z plane
    P_=[]
    for i in range(15):
        t=i/14; a=a0+s*t*turns*2*pi; q=r*(1-.86*t); P_.append((c[0]+cos(a)*q,y,c[1]+sin(a)*q,th*(1-.55*t)))
    tube(P_,col,.007,60,12,None,.25); ico((c[0],y-.01,c[1]),th*1.25,GC,3,1,.005,0)
def beads(a,b,n,r,c=GC):
    for i in range(n): u=i/(n-1); ico(tuple(a[k]+(b[k]-a[k])*u for k in range(3)),r,c,2,1,.003,0)
def tuftp(x0,x1,z0,z1f,y,nx,nz,bulge,c,buttons=1): # buttoned velvet panel facing -y; z1f(x) = top edge
    nu,nv=64,84; V=[]; bt=[]
    for j in range(nz+1):
        for i in range(nx+1):
            u=(i+(.5 if j%2 else 0))/nx; v=j/nz
            if 0.02<u<.98 and .03<v<.97: bt.append((u,v))
    for j in range(nv+1):
        for i in range(nu+1):
            u=i/nu; v=j/nv; x=x0+(x1-x0)*u; z=z0+(z1f(x)-z0)*v; a=abs(sin(pi*(u*nx+v*nz/2))); b=abs(sin(pi*(u*nx-v*nz/2))); k=min(a,b)**.55; ed=min(1,min(u,1-u)*12,min(v,1-v)*14)
            V.append((x,y-bulge*(.25+.75*k)*ed**.5,z))
    F_=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    o=mesh('tuft',V,F_,mat(c,.75),0,None,True); [setattr(q,'use_smooth',True) for q in o.data.polygons]
    if buttons:
        for u,v in bt: x=x0+(x1-x0)*u; ico((x,y-bulge*.42,z0+(z1f(x)-z0)*v),.019,GC,3,1,.004,0)
@A
def thrn(): # royal throne facing -y, seat about .73 high, back to 2.7, crest to 3.2
    # stepped base on lion paws
    B((0,.10,.085),(1.34,1.10,.09),GB,bev=.025,w=.014); B((0,.10,.155),(1.24,1.02,.07),GA,bev=.02,w=.010)
    for sx in(-1,1):
        for sy in(-.43,.62):
            ico((sx*.60,sy-.01,.045),.085,GA,3,1,.010,0)
            for k in(-1,0,1): q=ico((sx*.60+k*.045,sy-.075,.030),1,GC,3,1,.006,0); q.scale=(.030,.050,.030)
    # seat box with carved apron
    B((0,.10,.40),(1.12,.90,.44),GA,bev=.03,w=.014); B((0,-.352,.40),(.94,.03,.30),RV2,bev=.01,w=.006)
    for s in(-1,1): volute((s*.27,.40),.115,-.385,s,pi/2*(1-s),1.5,.024); rod((s*.47,-.37,.26),(s*.47,-.37,.54),.018,GC,w=.005); cyl((s*.535,-.345,.40),.050,.44,GB,w=.009,v=20); [tor((s*.535,-.345,.24+k*.08),.050,.014,GC,w=.004) for k in range(5)]
    gem((0,-.375,.40),.085,RUBY); beads((-.44,-.375,.575),(.44,-.375,.575),23,.017); beads((-.44,-.375,.225),(.44,-.375,.225),23,.014)
    # seat cushion: fat, piped in gold, with tassels
    o=B((0,.03,.685),(1.0,.84,.15),RV,bev=.06,w=.012); setm(o,mat(RV,.75))
    tube([(-.50,-.39,.69,.016),(-.25,-.405,.685,.016),(0,-.41,.683,.016),(.25,-.405,.685,.016),(.50,-.39,.69,.016)],GA,.004,40,10,None,.3)
    for s in(-1,1):
        ico((s*.49,-.415,.655),.030,GA,3,1,.005,0); cyl((s*.49,-.420,.575),.026,.11,GC,w=.005,v=14,r2=.016)
    # back: arched velvet panel inside a carved frame
    top=lambda x:2.42+.24*math.sqrt(max(0,1-(x/.50)**2))
    N=28; pts=[(-.58,.55)]+[(-.58+1.16*i/N,2.42+.36*math.sqrt(max(0,1-((-.58+1.16*i/N)/.58)**2))) for i in range(N+1)]+[(.58,.55)]; n=len(pts)
    V=[(x,y,z) for y in(.43,.60) for x,z in pts]; mesh('bk',V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i)[::-1] for i in range(n)],mat(GB,.3),.014)
    tuftp(-.44,.44,.78,lambda x:top(x*.98)-.10,.425,4,8,.085,RV)
    fr=[(-.47,.395,.74,.030),(-.47,.395,1.2,.030),(-.47,.395,1.8,.030),(-.47,.395,2.30,.030)]+[(-.47*cos(a),.395,2.36+.24*sin(a),.030) for a in(.35,.8,1.2,pi/2,pi-1.2,pi-.8,pi-.35)]+[(.47,.395,2.30,.030),(.47,.395,1.8,.030),(.47,.395,1.2,.030),(.47,.395,.74,.030)]
    tube(fr,GC,.006,120,14,None,.25)
    for s in(-1,1): beads((s*.525,.415,.85),(s*.525,.415,2.28),30,.017)
    # twisted side columns with jewelled tops
    for s in(-1,1):
        x=s*.66
        cyl((x,.50,1.52),.052,1.92,GB,w=.010,v=24)
        for ph in(0,pi): tube([(x+.050*cos(ph+k*pi/3),.50+.050*sin(ph+k*pi/3),.62+k*.0745,.024) for k in range(25)],GA,.005,200,10,None,.25)
        for z,r in((.56,.085),(.60,.070),(2.46,.080),(2.51,.095)): cyl((x,.50,z),r,.05,GC,w=.008,v=28)
        ico((x,.50,2.63),.105,RUBY,3,1,.010,0); [tor((x,.50,2.63),.108,.012,GA,(H,0,k*pi/2),w=.004) for k in(0,1)]; cyl((x,.50,2.78),.030,.10,GA,r2=.002,w=.006,v=16); ico((x,.50,2.745),.030,GC,3,1,.004,0)
    # arms: padded rests on carved supports, ending in scrolls
    for s in(-1,1):
        x=s*.57
        tube([(x,.46,1.06,.040),(x,.20,1.00,.052),(x,-.10,.965,.055),(x,-.32,.965,.056),(x,-.43,.93,.050)],GA,.010,50,16,None,.28)
        q=B((x,.06,1.020),(.125,.56,.055),RV,bev=.025,w=.008); setm(q,mat(RV,.75))
        tube([(x,-.36,.56,.030),(x,-.42,.68,.050),(x,-.35,.80,.030),(x,-.41,.91,.046)],GA,.009,40,14,None,.28)
        ico((x,-.455,.935),.078,GA,3,1,.010,0); gem((x,-.525,.935),.036,SAPH); tor((x,-.44,.935),.080,.014,GC,(H,0,0),w=.004)
        volute((x,.79),.085,-.02,1,0,1.3,.016)
    # crest: rays, scrolls and a crown over one huge ruby
    for k in range(13):
        a=pi*(k+.0)/12; L_=.30+(.10 if k%2==0 else 0); c0=(0,.52,2.72); cyl((cos(a)*(.20+L_/2)*1.15,.54,2.72+sin(a)*(.20+L_/2)),.032,L_,GA if k%2 else GC,r2=.003,rot=tuple(Vector((cos(a)*1.15,0,sin(a))).to_track_quat('Z','Y').to_euler()),w=.007,v=10)
    for s in(-1,1): volute((s*.30,2.70),.125,.40,-s,pi/2+s*.4,1.5,.030); volute((s*.505,2.545),.075,.405,s,pi/2,1.4,.021)
    cyl((0,.47,2.76),.195,.12,GB,(H,0,0) if 0 else None,w=.012) if 0 else tor((0,.44,2.76),.135,.055,GB,(H,0,0),w=.010); gem((0,.375,2.76),.118,RUBY); [ico((cos(a)*.168,.375,2.76+sin(a)*.168),.019,'#fff6d8',3,1,.004,0) for a in[k*pi/7 for k in range(14)]]
    cyl((0,.44,2.985),.125,.060,GA,w=.008,v=28)
    for k in range(7):
        a=2*pi*k/7-pi/2; x,y=cos(a)*.120,.44+sin(a)*.120; cyl((x*1.08,y+(y-.44)*.08,3.075),.036,.14,GA,r2=.003,w=.006,v=8); ico((x*1.16,y+(y-.44)*.16,3.155),.020,'#fff6d8',3,1,.004,0)
    export('thrn')
def rim(cx,R_): # one carved lens rim, front -y
    tor((cx,0,0),R_,.024,GA,(H,0,0),w=.007); tor((cx,-.018,0),R_*1.06,.010,GC,(H,0,0),w=.003); tor((cx,-.016,0),R_*.89,.007,GC,(H,0,0),w=.002)
    for k in range(20): a=2*pi*k/20; ico((cx+cos(a)*R_,-.024,sin(a)*R_),.0085,GC,2,1,.0025,0)
@A
def gls(): # the king's all-seeing glasses, 3D, front -y, about .62 wide
    for s in(-1,1):
        rim(s*.165,.135)
        # arched brow with a scroll, a sapphire at the hinge, and a folding arm with a curled end
        tube([(s*.06,-.012,.135,.006),(s*.13,-.016,.170,.013),(s*.21,-.014,.168,.014),(s*.29,-.010,.115,.010),(s*.318,-.004,.055,.007)],GB,.004,30,10,None,.25)
        volute((s*.300,.130),.026,-.012,s,pi/2,1.2,.007); gem((s*.318,-.020,.030),.019,SAPH); cyl((s*.325,.010,.030),.013,.050,GB,w=.004,v=14)
        tube([(s*.325,.01,.03,.011),(s*.327,.16,.045,.011),(s*.325,.30,.045,.012),(s*.318,.37,.010,.013),(s*.312,.385,-.045,.015)],GA,.005,30,12,None,.25)
        tube([(s*.050,.004,-.030,.007),(s*.036,.030,-.055,.011),(s*.030,.040,-.085,.009)],GC,.003,16,10,None,.3)
    tube([(-.045,-.008,.035,.010),(-.022,-.014,.062,.013),(0,-.018,.070,.015),(.022,-.014,.062,.013),(.045,-.008,.035,.010)],GA,.005,24,12,None,.25); gem((0,-.036,.078),.022,RUBY)
    [cyl((x,-.014,.112+h_/2),.010,h_,GC,r2=.002,w=.003,v=8) for x,h_ in((-.024,.030),(0,.046),(.024,.030))]
    export('gls')
def lathe(pr,n,c,at=(0,0,0),rot=(0,0,0),w=.006,rough=.25,reed=0):
    V=[(r*(1+(reed if (k%2 and 0<i<len(pr)-1 and abs(z)<.6*max(abs(q[1]) for q in pr)) else 0))*cos(k*2*pi/n),r*(1+0)*sin(k*2*pi/n),z) for i,(r,z) in enumerate(pr) for k in range(n)]
    F_=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(pr)-1) for k in range(n)]; o=fixn(mesh('lt',V,F_,mat(c,rough),w)); o.location=at; o.rotation_euler=rot; return o
def crownrel(s,z,up): # struck crown, raised off the coin face
    P_=[(-.50,-.34),(.50,-.34),(.62,.34),(.28,.02),(0,.52),(-.28,.02),(-.62,.34)]; n=len(P_); V=[(x*s*up,y*s,z) for x,y in P_]+[(x*s*.92*up,y*s*.92,z+up*.0065) for x,y in P_]
    mesh('cr',V,[tuple(range(n,2*n))[::(1 if up>0 else 1)]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat('#ffd75a',.25),0); fixn(bpy.context.scene.objects[-1]) if 0 else None; [ico((x*s*up,(y+.07)*s,z+up*.004),s*.11,'#ffd75a',2,1,0,0) for x,y in((.62,.34),(0,.52),(-.62,.34))]; B((0,-.45*s,z+up*.003),(1.0*s,.12*s,.008),'#ffd75a',bev=.002,w=0)
@A
def coin(): # a struck gold coin lying flat: raised rim, milled edge, beaded ring, crown on both faces
    R_,T_=.125,.021; pr=[(.0005,T_*.55),(R_*.80,T_*.55),(R_*.83,T_),(R_*.95,T_),(R_,T_*.72),(R_,-T_*.72),(R_*.95,-T_),(R_*.83,-T_),(R_*.80,-T_*.55),(.0005,-T_*.55)]
    lathe(pr,56,GA,w=.0045); 
    for k in range(56): a=2*pi*k/56; B((cos(a)*R_*1.0,sin(a)*R_*1.0,0),(.006,.0055,.027),GB,rot=(0,0,a),bev=0,w=0)
    for u in(1,-1):
        fixn(lathe([(.0005,u*T_*.57),(R_*.795,u*T_*.57)],48,'#dc8e14',w=0)) if 0 else cyl((0,0,u*T_*.50),R_*.80,T_*.16,'#e09a1c',w=0,v=48)
        for k in range(22): a=2*pi*k/22; ico((cos(a)*R_*.71,sin(a)*R_*.71,u*T_*.58),.0042,GC,1,1,0,0)
        crownrel(.074,u*T_*.55,u)
    export('coin')
@A
def gold(): # a heap of struck coins with goblets, bars, a crown and stones, about 2.4 wide
    random.seed(4); R0,H0=1.15,.78
    setm(ico((0,0,-.02),R0*.93,GB,4,H0/R0*.90,0,.02),mat('#e8a01c',.5))
    r,t=.098,.0155; pr=[(.0005,t*.5),(r*.78,t*.5),(r*.82,t),(r*.95,t),(r,t*.6),(r,-t*.8)]
    pts=[]
    for _ in range(9000):
        a=R(0,6.283); k=math.sqrt(R(0,1.0)); p=(R0*k*cos(a),R0*k*sin(a),H0*(1-k*k)*.95)
        if all((p[0]-q[0])**2+(p[1]-q[1])**2+(p[2]-q[2])**2>.108**2 for q in pts): pts.append((*p,a,k))
    print('coins',len(pts))
    for i,(X_,Y_,z,a,k) in enumerate(pts):
        q=R0*k; z=max(.018,z+R(.0,.022)); c=random.choice((GA,GA,GC)); th=math.atan(1.36*k)-.16*(k>.15); rx=R(-.10,.10)-th*sin(a); ry=R(-.10,.10)+th*cos(a)
        lathe(pr,20,c,(cos(a)*q,sin(a)*q,z),(rx,ry,R(0,6)),.006)
        if sin(a)<.35:
            P_=[(-.50,-.34),(.50,-.34),(.62,.34),(.28,.02),(0,.52),(-.28,.02),(-.62,.34)]; cyl((cos(a)*q,sin(a)*q,z),r*.78,t*1.12,'#e09a1c',rot=(rx,ry,0),w=0,v=18); o=mesh('cm',[(x*.062,y*.062,t*.64) for x,y in P_],[tuple(range(7))],mat(GC,.3),0); o.location=(cos(a)*q,sin(a)*q,z); o.rotation_euler=(rx,ry,R(0,6))
    # goblet, lying on the slope
    gb=[(.0005,.0),(.085,.0),(.088,.018),(.030,.040),(.022,.10),(.030,.13),(.075,.16),(.108,.22),(.116,.30),(.106,.30),(.095,.22),(.0005,.17)]
    for p,rt in(((.50,-.60,.44),(.35,.25,0)),((-.30,-.25,.73),(.1,-.2,0))): o=lathe(gb,28,GA,p,rt,.008); M_=Matrix.Translation(p)@Euler(rt).to_matrix().to_4x4(); [setm(ico(tuple(M_@Vector((cos(k*pi/3)*.110,sin(k*pi/3)*.110,.24))),.020,(RUBY,SAPH,EMER)[k%3],2,1,.004,0),mat((RUBY,SAPH,EMER)[k%3],.1,.3)) for k in range(6)]
    for x,y,z,a in((-.62,-.55,.36,.4),(-.50,-.66,.33,.2),(.18,-.80,.27,-.5)): o=B((x,y,z),(.30,.13,.085),GC,rot=(R(-.2,.2)-.3,R(-.2,.2),a),bev=.022,w=.008); setm(o,mat(GC,.2))
    for x,y,z,c,s in((.40,-.86,.24,SAPH,.085),(-.10,-.72,.47,RUBY,.10),(.08,-.50,.70,EMER,.085),(-.24,-.98,.16,'#b85ae8',.075),(.72,-.66,.20,RUBY,.07),(-.86,-.52,.17,EMER,.07)): o=ico((x,y,z),s,c,3,1,.008,0); setm(o,mat(c,.06,.25))
    # a string of pearls over the front
    for k in range(26): u=k/25; ico((-.45+.70*u,-.80-.16*sin(u*pi),.36-.13*sin(u*pi)),.024,'#fff4e0',2,1,.004,0)
    export('gold')
def bigt(s,c,sz,d=.10,w=.018):
    o=text(s,(0,0,0),sz,c,(H,0,0),d/2); o.data.bevel_depth=.018; o.data.bevel_resolution=2; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q=bpy.data.objects.new('bt',me); S.collection.objects.link(q); q.rotation_euler=(H,0,0); bpy.data.objects.remove(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(mat(c,.35)); md=q.modifiers.new('s','SOLIDIFY'); md.thickness=w; return q
@A
def qmk(): bigt('?','#ffd23a',.55); export('qmk')
@A
def xmk():
    for s in(-1,1): B((0,0,0),(.62,.12,.15),'#e8283c',rot=(0,s*pi/4,0),bev=.035,w=.016)
    export('xmk')
@A
def note(): # a pair of joined notes, front -y
    for x in(-.10,.12): q=ico((x-.045,0,-.14+.03*(x>0)),1,'#ffd23a',4,1,.010,0); q.scale=(.065,.035,.048); q.rotation_euler=(0,-.4,0); rod((x,0,-.13+.03*(x>0)),(x,0,.155+.03*(x>0)),.014,'#ffd23a',w=.007)
    B((.01,0,.165),(.245,.035,.060),'#ffd23a',rot=(0,-.13,0),bev=.008,w=.008); export('note')
@A
def cup(): # winner's cup, base at z=0, .62 high
    lathe([(.0005,0),(.13,0),(.13,.07),(.115,.08),(.0005,.08)],32,'#5a3424',w=.010,rough=.6); lathe([(.0005,.08),(.09,.08),(.085,.10),(.030,.13),(.024,.19),(.045,.22),(.10,.25),(.155,.33),(.178,.45),(.185,.56),(.196,.575),(.186,.59),(.170,.58),(.155,.45),(.0005,.34)],40,GA,w=.010)
    for s in(-1,1): tube([(s*.172,0,.52,.018),(s*.27,0,.53,.018),(s*.29,0,.43,.018),(s*.22,0,.34,.016),(s*.145,0,.325,.014)],GC,.007,36,12,None,.25)
    st=[]; [st.append((cos(pi/2+k*pi/5)*(.075 if k%2==0 else .032),sin(pi/2+k*pi/5)*(.075 if k%2==0 else .032))) for k in range(10)]; mesh('st',[(x,-.172-.10*0,.43+z) for x,z in st]+[(x,-.195,.43+z) for x,z in st],[tuple(range(10,20))]+[(i,(i+1)%10,10+(i+1)%10,10+i) for i in range(10)],mat('#ffffff',.3),.005); export('cup')
@A
def onew(): # ONE WAY arrow sign on two chains, middle at the origin
    def arw(k,y,c,w,d=.05):
        P_=[(-.72*k-.0,-.17*k),(.40,-.17*k),(.40,-.30*k),(.40+.38*k,0),(.40,.30*k),(.40,.17*k),(-.72*k,.17*k)]; n=7; mesh('ar',[(x,y,z) for x,z in P_]+[(x,y+d,z) for x,z in P_],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],mat(c,.5),w)
    arw(1.0,0,'#fff6e0',.014); arw(.90,-.012,'#1e2a44',0,.02); text('ONE WAY',(-.10,-.018,0),.215,'#ffd23a',(H,0,0),.006)
    for x in(-.5,.28):
        for k in range(16): tor((x,.025,.20+k*.085),.030,.009,'#9aa2b8',(H if k%2 else 0,pi/2,0) if k%2 else (H,0,0),w=.003)
    export('onew')
@A
def tmbl(): # dry tumbleweed, radius .24
    random.seed(9)
    for i in range(46):
        q=Euler((R(0,6.3),R(0,6.3),R(0,6.3))).to_matrix(); r=R(.13,.24); n=R(2.2,5.0); a0=R(0,6); P_=[tuple(q@Vector((cos(a0+n*k/7)*r,sin(a0+n*k/7)*r,R(-.05,.05))))+(.0075*(1-.5*k/7),) for k in range(8)]; tube(P_,random.choice(('#d0a058','#e0b46c','#b88844')),.0014,16,5,None,.9)
    export('tmbl')
@A
def pncl(): # white pencil, tip at the origin, leaning up
    d=Vector((.45,-.30,.84)).normalized(); e=tuple(d.to_track_quat('Z','Y').to_euler()); cyl(tuple(d*.045),.002,.09,'#f0d0a0',r2=.030,rot=e,w=.006,v=6); cyl(tuple(d*.012),.001,.024,'#ffffff',r2=.008,rot=e,w=.003,v=8); cyl(tuple(d*.34),.030,.50,'#ffc42e',rot=e,w=.007,v=6); cyl(tuple(d*.615),.032,.05,'#c8d0e0',rot=e,w=.006,v=18); cyl(tuple(d*.67),.030,.06,'#f08aa0',rot=e,w=.006,v=18); export('pncl')
@A
def flak(): # snowflake in the x-z plane, .2 across
    for k in range(6):
        a=k*pi/3; rod((0,0,0),(cos(a)*.10,0,sin(a)*.10),.008,'#f4fbff',w=.0012)
        for s in(-1,1): rod((cos(a)*.06,0,sin(a)*.06),(cos(a)*.06+cos(a+s*.9)*.035,0,sin(a)*.06+sin(a+s*.9)*.035),.006,'#f4fbff',w=.0012)
    export('flak')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n](); print('made',n)
