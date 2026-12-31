# models for the Viking gold video and the five opening frames
import os
_e4=__file__; _x=open(_e4.rsplit('/',1)[0]+'/exp3.py').read().split("clear()\nfor n in")[0]
exec(_x.replace("def A(f): J[f.__name__]=f","def A(f): pass")); J={}
def A(f): J[f.__name__]=f
OUT=_e4.rsplit('/',1)[0]+'/../w3/a/'
BR=('#a8553f','#b8644a','#9a4a38','#b05a44'); GO,GD='#ffc42e','#e09a1a'; SV=('#d4dae6','#c0c8d8','#e4e9f2')
def bricks(x0,x1,y,z0,z1,ho=(),n=1,cs=BR,d=.06,bw=.46,bh=.17): # brick face on a plane y, looking toward -n*y
    B(((x0+x1)/2,y+n*.06,(z0+z1)/2),(x1-x0,.10,z1-z0),'#7a4436',w=0,bev=0) if not ho else None
    j=0; z=z0
    while z<z1-.02:
        x=x0-(bw/2 if j%2 else 0)
        while x<x1:
            a,b=max(x,x0),min(x+bw,x1); x+=bw
            if b-a<.04: continue
            for h in ho:
                if z+bh>h[2]+.01 and z<h[3]-.01:
                    if a>=h[0]-.01 and b<=h[1]+.01: a=b; break
                    if a<h[0]<b: b=h[0]
                    if a<h[1]<b: a=h[1]
            if b-a>.04: B(((a+b)/2,y,z+bh/2),(b-a-.012,d,bh-.012),random.choice(cs),w=0,bev=0)
        z+=bh; j+=1
def win(x,y,z,w,h,lit=1,n=-1,fr='#f4efe4',sill=1):
    setm(B((x,y,z),(w,.05,h),'#ffffff',w=0),glow('#ffd27a',1.6)) if lit else setm(B((x,y,z),(w,.05,h),'#2f4a78',w=0),mat('#3f6296',.12,.3))
    for q in(-1,1): B((x+q*w/2,y+n*.04,z),(.09,.12,h+.12),fr,w=.010); B((x,y+n*.04,z+q*h/2),(w+.16,.12,.09),fr,w=.010)
    B((x,y+n*.04,z),(.05,.09,h),fr,w=.006); B((x,y+n*.04,z),(w,.09,.05),fr,w=.006)
    if sill: B((x,y+n*.12,z-h/2-.09),(w+.34,.26,.10),'#e4dcc8',w=.012)
    if lit: [B((x+q*(w/2-.13),y+n*.03,z),(.20,.02,h),'#c84a3a',w=0) for q in(-1,1)]
def tuft(x,y,h=.3,c=('#5f9a3f','#74b04c','#4f8a3a')): 
    for i in range(5):
        a=i*1.257+R(-.3,.3); d=h*.35; cyl((x+math.cos(a)*d*.5,y+math.sin(a)*d*.5,h*.42),.035*h/.3,h*R(.8,1.1),random.choice(c),(math.sin(a)*-.45,math.cos(a)*.45,0),r2=.003,v=5,w=.006)
def fence(x0,y0,x1,y1,n):
    for i in range(n+1):
        k=i/n; x,y=x0+(x1-x0)*k,y0+(y1-y0)*k; B((x,y,.55),(.14,.14,1.25+R(-.05,.05)),'#8a6242',rot=(R(-.03,.03),R(-.03,.03),0),w=.014,noise=2)
        if i<n:
            for z in(.45,.88): a=(x,y-.09,z+R(-.03,.03)); b=(x+(x1-x0)/n,y+(y1-y0)/n-.09,z+R(-.03,.03)); rod(a,b,.052,random.choice(('#9a7048','#8a6242')),w=.012)
def coin(x,y,z,r=.075,c=None,rx=0,ry=0,rz=0,det=0):
    c=c or random.choice(SV); o=cyl((x,y,z),r,r*.18,c,(rx,ry,rz),w=.005,v=16)
    if det: tor((x,y,z+r*.09),r*.86,r*.05,shade(c,.86),w=0); B((x,y,z+r*.10),(r*1.1,r*.16,r*.03),shade(c,.80),w=0,bev=0); B((x,y,z+r*.10),(r*.16,r*1.1,r*.03),shade(c,.80),w=0,bev=0)
def snake(s=1,at=(0,0,0),rot=(0,0,0)): # a gold arm ring shaped like a snake biting its tail
    def f():
        L=[(.30*math.cos(a),.30*math.sin(a),0) for a in [.35+i*5.55/26 for i in range(27)]]
        for i,(a,b) in enumerate(zip(L,L[1:])): setm(rod(a,b,.050-.022*(1-min(1,i/9)),GO,w=.010),mat(GO,.22,.5))
        for i in range(2,26,2): tor(L[i],.050-.02*(1-min(1,i/9)),.009,GD,(H,0,.35+i*5.55/26+0),w=0)
        h=L[-1]; ico((h[0]-.0,h[1]-.0,0),.092,GO,3,.72,.010,0); ico((h[0]+.06,h[1]+.055,0),.062,GO,3,.70,.008,0); [ico((h[0]+.0,h[1]-.0,q*.055),.024,'#d8203a',2,1,.004,0) for q in(-1,1)]
    e=grp(f,at,0,s); e.rotation_euler=rot; return e
def gring(at=(0,0,0),s=1,rot=(0,0,0)):
    def f(): setm(tor((0,0,0),.12,.030,GO,w=.008),mat(GO,.2,.5)); setm(cyl((0,.14,0),.075,.06,GO,(H,0,0),w=.008,v=8),mat(GO,.2,.5)); ico((0,.185,0),.050,'#d8203a',2,1,.006,0)
    e=grp(f,at,0,s); e.rotation_euler=rot; return e
def heapc(R0,H0,n,r=.075):
    setm(ico((0,0,-.02),R0*.94,'#aab2c4',4,H0/R0*.9,0,.02),mat('#a4adc0',.4,.3))
    for i in range(n):
        a=R(0,6.283); k=R(0,1)**.55; q=R0*k; z=H0*(1-k*k)*.93; coin(math.cos(a)*q,math.sin(a)*q,max(.01,z),r,None,R(-.6,.6)-.5*k*math.sin(a),R(-.6,.6)+.5*k*math.cos(a),R(0,6))

def leg(x,y,z,yk,h=.02): rod((x,y,z),(x,yk,z+h),.045,INKC,w=0); rod((x,yk,z+h),(x,yk-.03,.07),.045,INKC,w=0); ico((x,yk,z+h),.047,INKC,2,1,0,0); o=ico((x,yk-.09,.05),.10,INKC,3,.5,0,0); o.scale=(.75,1.25,1)
INKC='#291a24'
@A
def f1():
    OR='#ff8a2e'
    # sea in big swells, foam on the tops
    n=130; hh=lambda x,y:1.5*math.sin(y*.21+x*.05)+.9*math.sin(x*.24-y*.10+1)+.5*math.sin(y*.55+x*.42)+.25*math.sin(x*1.1+y*.8)
    v=[]
    for j in range(n):
        for i in range(n): x=-70+140*i/(n-1); y=3+130*(j/(n-1))**1.5; v.append((x+.4*math.sin(y),y,hh(x,y)*min(1,.35+y/40)-2.2))
    f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; T=[[],[],[],[]]
    for q in f: z=sum(v[k][2] for k in q)/4+2.2+R(-.18,.18); T[3 if z>1.75 else 2 if z>.7 else 1 if z>-.7 else 0].append(q)
    for t,c in zip(T,('#123a52','#1a4c66','#25627e','#cfe6ee')): mesh('sea',v,t,mat(c,.35),0,None,False)
    for i in range(170): x,y=R(-20,24),R(6,45); ico((x,y,hh(x,y)*min(1,.35+y/40)-2.1),R(.12,.45),'#e4f2f6',2,.45,.004,.15)
    # the tank on its barge, rolling
    global tk
    def tk():
        B((0,0,-1.3),(44,11,2.6),'#3a4252',w=.05,bev=.3); B((0,0,.1),(44.4,11.4,.35),'#6a4a3a',w=.04); [B((x,-5.75,-1.0),(.5,.5,1.8),'#26262c',w=.03) for x in range(-20,21,4)]
        P=[(-19.5,3.9),(-17,4.15),(8,4.15),(12,4.0),(15,3.5),(17.5,2.75),(19.6,1.75),(21,.7),(21.4,.12)]; m=36; vv=[]
        for x,r in P: vv+=[(x,r*math.cos(i*6.283/m),4.7+r*math.sin(i*6.283/m)) for i in range(m)]
        fs=[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for j in range(len(P)-1) for i in range(m)]; o=mesh('tk',vv,fs,mat(OR,.8),.06,None,True)
        [tor((x,0,4.7),4.17,.05,'#e06a1c',(0,H,0),w=.0) for x in(-14,-11,-8,-5,-2,1,4,7)]; o=ico((-19.3,0,4.7),3.9,'#f07a24',4,1,.05,0); o.scale=(.55,1,1)
        for x in(-13,0,11): [B((x,q*3.4,1.2),(1.4,1.0,2.4),'#5a6274',w=.04) for q in(-1,1)]; tor((x,0,4.7),4.24,.10,'#3a3d46',(0,H,0),w=.02)
        text('NASA',(-1.5,-4.32,5.0),4.0,'#f4efe4'); rod((-16,-3.4,7.3),(9,-3.4,7.3),.16,'#c8ccd4',w=.03)
        for x in(-21,21): rod((x,-4.6,.2),(x,-4.6,1.8),.1,'#ffc42e',w=.02)
    # our deck: rail, bollard, lamp, coil of rope
    [B((-3.2+k*.32,0,-.03),(.31,7,.08),random.choice(('#8a5e3e','#7a5236','#946644')),w=.006,bev=.01,noise=2) for k in range(21)]; B((0,3.0,-.6),(7.2,.3,1.4),'#c8382f',w=.02); B((0,3.0,.10),(7.2,.34,.14),'#f4efe4',w=.012)
    for x in(-3,-1.9,-.8,1.1,2.2,3.2): rod((x,3.0,.1),(x,3.0,1.05),.035,'#e8e4dc',w=.010)
    for a,b in((-3.4,-.8),(1.1,3.4)): [rod((a,3.0,z),(b,3.0,z),.03,'#e8e4dc',w=.010) for z in(.55,1.05)]
    cyl((1.25,1.6,.25),.17,.5,'#4a5168',w=.014); cyl((1.25,1.6,.53),.25,.10,'#4a5168',w=.012); [tor((1.25,1.6,.12+k*.07),.20,.035,'#d8b878',w=.006) for k in range(5)]; [tor((-1.35,1.4,.05+k*.07),.42-.02*k,.036,'#d8b878',w=.006) for k in range(5)]
    tor((-2.0,2.80,.62),.27,.075,'#f0ece2',(H,0,0),w=.012); [tor((-2.0,2.79,.62),.27,.078,'#d8382f',(H,0,0),w=0) for _ in range(0)]
    export('f1',lambda o:max(o.dimensions)>1000)
@A
def tnk(): random.seed(3); tk(); export('tnk')
@A
def junk1(): # tired red saloon: nose at y=0, back along +y
    C='#a83a2e'; low=[(.0,.40),(-.03,.74),(.08,.86),(1.45,.98),(1.55,1.0),(3.75,1.0),(4.9,.94),(5.0,.74),(4.98,.40)]; prism(low,-.93,.93,C,bev=.05,w=.020,rough=.7,noise=1.5)
    prism([(1.60,.98),(2.30,1.48),(3.35,1.50),(3.95,.98)],-.80,.80,C,bev=.05,w=.018,taper=lambda y,z:.84 if z>1.3 else 1,rough=.7)
    for s in(-1,1):
        for P in([(1.82,1.02),(2.36,1.42),(2.76,1.43),(2.76,1.02)],[(2.86,1.02),(2.86,1.43),(3.30,1.42),(3.70,1.02)]): o=prism(P,s*.785,s*.85,'#22406a',bev=.02,w=.010,taper=lambda y,z:.87 if z>1.3 else 1); setm(o,glass)
        [rod((s*.945,y,.46),(s*.945,y,.97),.007,INKC,w=0) for y in(1.75,2.81,3.7)]; [B((s*.955,y,.88),(.04,.17,.04),'#c8d0e4',w=.005) for y in(2.62,3.52)]; B((s*.945,2.6,.66),(.03,4.4,.05),'#c8c0b0',w=.004)
        for y in(.98,4.02): cyl((s*.80,y,.38),.45,.30,'#24212c',(0,H,0),w=.005,v=34); wheel(s*.83,y,.34,.20,'#a8a49c')
        [B((s*.935,R(.3,4.7),R(.46,.62)),(.012,R(.12,.4),R(.06,.16)),random.choice(('#8a5a34','#6e4426')),bev=.0,w=0) for _ in range(9)]; B((s*.62,-.03,.72),(.30,.08,.16),'#fff6d0',bev=.03,w=.010); B((s*.7,5.0,.76),(.30,.06,.14),'#d83a2a',bev=.02,w=.010)
    B((0,-.05,.70),(.72,.06,.16),'#3a3d46',w=.010); B((0,-.08,.46),(1.84,.14,.14),'#aab0bc',bev=.04,w=.012,rot=(0,.05,0)); B((0,5.03,.46),(1.84,.14,.14),'#aab0bc',bev=.04,w=.012); B((.35,.75,.955),(.5,.55,.02),'#c8a070',rot=(.08,0,.2),w=.006); o=prism([(1.66,1.0),(2.28,1.44),(2.25,1.46),(1.62,1.02)],-.70,.70,'#22406a',bev=.01,w=.008); setm(o,glass)
    o=prism([(3.40,1.46),(3.92,1.0),(3.96,1.02),(3.44,1.48)],-.68,.68,'#22406a',bev=.01,w=.008); setm(o,glass); B((0,-.16,.46),(.44,.02,.11),'#ffd24a',w=.005); text('RUSTY',(0,-.175,.46),.09,INKC); export('junk1')
@A
def met():
    ico((0,0,0),.40,'#4a3630',3,.95,.02,.26); [ico((math.cos(a)*math.cos(b)*.36,math.sin(a)*math.cos(b)*.36,math.sin(b)*.36),R(.07,.13),'#ff9a2e',2,.7,0,.2) and None for a,b in [(R(0,6.28),R(-1.4,1.4)) for _ in range(1)]]
    for _ in range(16): a,b=R(0,6.28),R(-1.5,1.5); setm(ico((math.cos(a)*math.cos(b)*.37,math.sin(a)*math.cos(b)*.37,math.sin(b)*.37),R(.05,.11),'#ff8a1e',2,.6,0,.1),glow('#ff7a14',5))
    export('met')
@A
def cab():
    B((0,2,-.03),(1.0,14,.06),'#3a5a8a',w=.006); [B((s*1.75,2,-.03),(2.5,14,.06),'#4a5a78',w=.006) for s in(-1,1)]
    L=[(3.02*math.cos(a),.9+2.0*math.sin(a)) for a in [-.45+i*(math.pi+.9)/22 for i in range(23)]]
    for (x0,z0),(x1,z1) in zip(L,L[1:]):
        for k in range(8): y=-4+k*1.6; mx,mz=(x0+x1)/2,(z0+z1)/2; l=math.hypot(x1-x0,z1-z0); B((mx,y,mz),(l+.02,1.585,.08),'#eef1f6' if mz>1.0 else '#d8dee8',rot=(0,-math.atan2(z1-z0,x1-x0),0),w=0)
    for s in(-1,1):
        B((s*2.05,2,2.38),(1.35,13,.42),'#f6f8fb',bev=.12,w=.014); [B((s*1.36,-3.2+k*1.6,2.38),(.03,.02+1.5,.34),'#e4e9f2',bev=.02,w=.008) for k in range(8)]; [B((s*1.33,-3.2+k*1.6,2.24),(.05,.3,.04),'#8a94a8',w=.004) for k in range(8)]
        for k in range(8):
            o=B((s*2.92,-3.0+k*1.0,1.42),(.08,.40,.56),'#a8d4ff',bev=.12,w=.012); setm(o,glow('#9accff',1.6)); 
        setm(B((s*1.30,2,2.62),(.10,13,.05),'#ffffff',w=0),glow('#fff2d8',3))
    B((0,8.6,1.6),(6.2,.1,4),'#c8d0dc',w=0); B((0,8.5,1.15),(1.0,.1,2.3),'#4a6a9a',w=.014); setm(B((0,8.45,2.55),(.8,.06,.22),'#ffffff',w=.008),glow('#4aff8a',2)); text('EXIT',(0,8.41,2.55),.18,'#1a4a2a')
    def seat(x,y,c='#2f62b0'):
        B((x,y+.26,.92),(.54,.16,.92),c,bev=.06,w=.014,rot=(-.10,0,0)); B((x,y+.27,1.50),(.44,.17,.30),shade(c,.86),bev=.07,w=.012,rot=(-.10,0,0)); B((x,y+.165,1.52),(.36,.02,.22),'#f4f6fa',w=.006,rot=(-.10,0,0)); B((x,y-.10,.46),(.54,.60,.15),c,bev=.05,w=.012); [B((x+q*.30,y-.02,.66),(.07,.52,.06),'#4a5468',bev=.02,w=.008) for q in(-1,1)]; [B((x+q*.30,y+.12,.42),(.05,.3,.5),'#5a6478',w=.006) for q in(-1,1)]; [rod((x+q*.2,y+.1,0),(x+q*.2,y+.1,.4),.03,'#5a6478',w=.006) for q in(-1,1)]
    for r in range(5):
        for x in(-2.05,-1.38,1.38,2.05) if r else (-2.05,-1.38,1.38,2.05): seat(x,.4+r*1.25)
    export('cab')
@A
def stl(): seat_=0; [leg(q*.12,-.10,.60,-.52) for q in(-1,1)]; export('stl')
@A
def nyc():
    B((0,-1.8,.07),(60,5.4,.16),'#b8b2a8',w=.010); [B((x*1.5,-1.8,.152),(.02,5.4,.01),'#948e84',w=0) for x in range(-14,15)]; B((0,.92,.08),(60,.18,.19),'#d8c23a',w=.010)
    [B((x,6.2,.012),(1.7,.12,.012),'#f2efe8',w=0,bev=0) for x in range(-24,25,3)]; B((0,12.6,.07),(80,3.0,.16),'#b8b2a8',w=.010)
    def bl(x,w_,h,cs,fl,shop=None,sg=None):
        y=14.2; B((x,y+3,h/2),(w_,6,h),cs,w=.03,bev=0); nx=max(2,int(w_/1.7))
        for i in range(nx):
            for j in range(1,fl): wx=x-w_/2+(i+.5)*w_/nx; win(wx,y-.03,1.0+j*(h-1.6)/fl,.95,1.35,lit=(i*7+j*3+int(x))%3==0)
        B((x,y-.05,h),(w_+.2,.5,.35),shade(cs,.8),w=.02)
        if shop: B((x,y-.10,1.3),(w_-.4,.12,2.3),'#22406a',w=.014); B((x,y-.5,2.75),(w_-.2,1.0,.12),shop,rot=(.35,0,0),w=.014); text(sg,(x,y-.72,3.25),.55,'#f4efe4') ; B((x,y-.10,3.25),(w_-.3,.12,.7),shade(shop,.7),w=.012)
    for a in((-14.5,6.6,13,'#a8553f',4,'#2f7a5a','BAGELS'),(-7.8,6.4,17,'#b89a78',5,'#c83a3a','PIZZA'),(-1.2,6.6,14,'#8a4a3e',4,'#2f62b0','DELI'),(5.6,6.8,19,'#9a8a80',6,'#ffb02e','DONUTS'),(12.4,6.4,13,'#a8553f',4,'#7a4ab8','LAUNDRY'),(19,6.4,16,'#c8b090',5,None,None)): bl(*a)
    for x,y,w_,h,c in((-22,50,9,40,'#7a9ac0'),(-10,60,8,62,'#8aa8cc'),(0,70,10,48,'#7a9ac0'),(9,58,7,78,'#93b0d2'),(19,64,10,54,'#7a9ac0'),(30,55,9,44,'#8aa8cc')): B((x,y,h/2),(w_,w_,h),c,w=.04); [B((x-w_/2+(i+.5)*w_/5,y-w_/2-.03,3+j*2.2),(w_/9,.05,1.2),'#c4dcf4' if (i*3+j)%4 else '#ffe2a0',w=0) for i in range(5) for j in range(int(h/2.3))]
    cyl((9,58,82),.5,12,'#93b0d2',r2=.05,w=.04)
    for x in(-9.5,): cyl((x,17,19.4),1.2,2.2,'#8a5e3e',w=.03); cyl((x,17,21),1.3,1.1,'#6a4630',r2=.1,w=.03); [rod((x+a,17+b,17),(x+a,17+b,18.4),.09,'#3a3d46',w=.012) for a in(-.8,.8) for b in(-.8,.8)]
    cyl((-1.65,.35,.42),.15,.60,'#d8382f',w=.012); ico((-1.65,.35,.75),.17,'#d8382f',3,.8,.012,0); cyl((-1.65,.35,.55),.07,.52,'#d8382f',(0,H,0),w=.010)
    rod((-2.5,.55,0),(-2.5,.55,3.3),.05,'#5a6468',w=.012); B((-2.5,.48,2.85),(.62,.05,.86),'#f4f0e6',w=.012,bev=.03); text('NO',(-2.5,.44,3.08),.28,'#d8382f'); text('IDLING',(-2.5,.44,2.84),.155,'#d8382f'); text('3 MIN',(-2.5,.44,2.62),.16,INKC)
    export('nyc')
@A
def trk(): # box truck, tail at x=0, nose toward +x, driver side to -y
    B((2.4,0,1.85),(4.8,2.2,2.5),'#f4f1ea',bev=.04,w=.022); [B((x,-1.11,1.85),(.05,.03,2.4),'#c8c4ba',w=.004) for x in(.05,1.2,2.4,3.6,4.75)]; B((2.4,-1.12,1.15),(4.75,.03,.34),'#2f62b0',w=0); text('FRESH FISH',(2.4,-1.135,2.15),.62,'#2f62b0'); 
    B((-.02,0,1.85),(.05,2.05,2.3),'#d8d4ca',w=.012); [B((-.06,0,.95+k*.36),(.03,2.0,.03),'#a8a49a',w=.003) for k in range(6)]; B((-.10,0,.80),(.10,.5,.08),'#5a5e68',w=.008)
    B((3.3,0,.52),(6.8,1.0,.22),'#3a3d46',w=.012); e=[(4.95,.5),(4.95,2.15),(5.2,2.35),(5.95,2.32),(6.35,1.45),(7.15,1.28),(7.25,.95),(7.25,.5)]; o=prism([(x,z) for x,z in e],-1.0,1.0,'#2f62b0',bev=.07,w=.022,rough=.35); o.rotation_euler=(0,0,-H)
    o=B((5.70,-1.015,1.75),(.85,.03,.70),'#22406a',bev=.05,w=.012); setm(o,glass); B((5.45,-1.02,1.10),(1.05,.02,1.0),'#2a5a9e',w=.010); B((5.75,-1.05,1.22),(.2,.04,.05),'#c8d0e4',w=.005); B((6.25,-1.25,1.75),(.10,.24,.42),'#26262c',bev=.03,w=.010)
    for x in(1.2,6.2): 
        for s in(-1,1): cyl((x,s*.92,.48),.58,.30,'#24212c',(H,0,0),w=.006,v=34); cyl((x,s*.96,.46),.46,.28,'#26232e',(H,0,0),w=.016,v=36,bev=.04); cyl((x,s*1.09,.46),.27,.06,'#c8d0e4',(H,0,0),w=.010); [cyl((x+.16*math.cos(a),s*1.13,.46+.16*math.sin(a)),.025,.03,'#5a6478',(H,0,0),w=.003) for a in [i*1.257 for i in range(5)]]
    setm(B((7.24,-.72,.95),(.08,.34,.22),'#fff6d0',bev=.04,w=.010),glow('#fff0b8',2)); setm(B((-.06,-.95,.80),(.05,.2,.12),'#ff4a3a',w=.008),glow('#ff2a1a',2))
    rod((1.9,-.95,.36),(-.12,-.95,.36),.075,'#8a8e98',w=.012); rod((-.10,-.95,.36),(-.34,-.98,.40),.085,'#6a6e78',w=.012); cyl((-.345,-.982,.401),.07,.02,'#14121a',(0,H,0),w=0); export('trk')
@A
def lawn(): # folding chair, faces -y
    for s in(-1,1): rod((s*.34,-.30,0),(s*.34,.38,.62),.022,'#d8dde6',w=.008); rod((s*.34,.40,0),(s*.34,-.26,.62),.022,'#d8dde6',w=.008); rod((s*.34,-.30,.62),(s*.34,.36,.66),.026,'#d8dde6',w=.008); rod((s*.34,.20,.36),(s*.34,.52,1.18),.022,'#d8dde6',w=.008); B((s*.34,.02,.67),(.07,.6,.05),'#f4efe4',bev=.02,w=.008)
    rod((-.34,.52,1.18),(.34,.52,1.18),.022,'#d8dde6',w=.008); [B((-.25+k*.125,0,.42),(.10,.62,.02),('#2f9a5a','#f4f4ee')[k%2],w=.005) for k in range(5)]; [B((-.25+k*.125,.37,.78),(.10,.02,.86),('#2f9a5a','#f4f4ee')[k%2],rot=(-.37,0,0),w=.005) for k in range(5)]; [B((0,-.24+k*.13,.425),(.66,.09,.02),('#f4f4ee','#2f9a5a')[k%2],w=.005) for k in range(5)]; export('lawn')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
