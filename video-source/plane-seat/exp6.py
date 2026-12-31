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
SB,SB2='#2f62b0','#274f92'
def seat(x,y,c=SB,back=1):
    B((x,y+.26,.94),(.56,.17,.96),c,bev=.07,w=.014,rot=(-.10,0,0)); [B((x+q*.235,y+.175,.92),(.055,.05,.80),SB2,bev=.02,w=.004,rot=(-.10,0,0)) for q in(-1,1)]; [B((x,y+.168+.0*k,.66+k*.17),(.40,.02,.015),SB2,w=0,rot=(-.10,0,0)) for k in range(4)]
    B((x,y+.27,1.52),(.46,.18,.32),SB2,bev=.07,w=.012,rot=(-.10,0,0)); [B((x+q*.22,y+.20,1.52),(.07,.16,.28),SB2,bev=.03,w=.008,rot=(-.10,0,q*.35)) for q in(-1,1)]; B((x,y+.165,1.56),(.38,.02,.22),'#f4f6fa',w=.006,rot=(-.10,0,0)); B((x,y+.152,1.56),(.12,.01,.05),'#ffb02e',w=0,rot=(-.10,0,0))
    B((x,y-.10,.46),(.56,.62,.15),c,bev=.05,w=.012); B((x,y-.10,.545),(.42,.48,.02),SB2,bev=.02,w=0); B((x,y-.05,.37),(.50,.50,.06),'#4a5468',w=.006)
    [(B((x+q*.31,y-.04,.68),(.075,.56,.07),'#4a5468',bev=.025,w=.008),B((x+q*.31,y+.12,.42),(.05,.34,.5),'#5a6478',bev=.02,w=.006),rod((x+q*.2,y+.14,0),(x+q*.2,y+.10,.36),.03,'#8a94a8',w=.006),rod((x+q*.2,y-.30,0),(x+q*.2,y-.22,.36),.022,'#8a94a8',w=.005)) for q in(-1,1)]
    B((x-.31,y-.24,.722),(.045,.05,.012),'#ff5a4a' if random.random()<.3 else '#dfe6f2',w=0)
@A
def cab2():
    # carpet with a woven pattern, metal trim and floor lights
    B((0,2,-.03),(1.0,15,.06),'#2f4a78',w=.004); [B((q,2,-.028),(.03,15,.065),'#aab4c8',w=0) for q in(-.52,.52)]
    for j in range(46):
        y=-5.2+j*.31; [B((x+(j%2)*.12,y,.002),(.10,.10,.006),('#4a6aa0','#d8a040')[(j+i)%5==0],rot=(0,0,.785),w=0,bev=0) for i,x in enumerate((-.36,-.12,.12,.30))]
    [B((s*1.78,2,-.03),(2.5,15,.06),'#46587c',w=.004) for s in(-1,1)]; [setm(B((s*.56,-5+k*.42,.012),(.03,.20,.02),'#ffffff',w=0),glow('#ffe2a0',3)) for s in(-1,1) for k in range(34)]
    L=[(3.02*math.cos(a),.9+2.0*math.sin(a)) for a in [-.45+i*(math.pi+.9)/26 for i in range(27)]]
    for i,((x0,z0),(x1,z1)) in enumerate(zip(L,L[1:])):
        mx,mz=(x0+x1)/2,(z0+z1)/2; l=math.hypot(x1-x0,z1-z0)
        for k in range(11): y=-4.4+k*1.3; B((mx,y,mz),(l+.02,1.285,.08),('#f2f4f8' if mz>1.9 else '#e6eaf2') if mz>.95 else '#aeb8cc',rot=(0,-math.atan2(z1-z0,x1-x0),0),w=0)
    [B((s*2.90,2,.95),(.05,15,.05),'#8a96b0',w=.004) for s in(-1,1)]
    # ceiling: light coves, speakers, exit signs
    B((0,2,2.86),(1.5,15,.10),'#fbfcfe',bev=.03,w=.006); [setm(B((s*.80,2,2.80),(.10,15,.05),'#ffffff',w=0),glow('#cfe2ff',4)) for s in(-1,1)]
    for k in range(8): y=-3.6+k*1.6; [cyl((q*.07,y,2.80),.018,.02,'#5a6478',w=0,v=8) for q in(-2,-1,0,1,2)]; tor((0,y,2.80),.21,.015,'#c4ccdc',w=.003); B((0,y+.8,2.805),(1.45,.02,.01),'#c4ccdc',w=0)
    for s in(-1,1):
        # lockers with doors, handles, seat numbers, reading lamps
        B((s*2.10,2,2.40),(1.28,15,.42),'#e4e9f2',bev=.10,w=.010)
        for k in range(10):
            y=-4.4+k*1.3; B((s*1.45,y,2.42),(.05,1.26,.38),'#fafbfd',bev=.03,w=.009); B((s*1.415,y,2.29),(.03,.30,.05),'#8a94a8',bev=.01,w=.005); B((s*1.72,y,2.165),(.52,1.0,.05),'#d4dae8',bev=.02,w=.006)
            for q in(-.16,.16): cyl((s*1.62,y+q,2.13),.045,.03,'#8a94a8',w=.004,v=14); setm(cyl((s*1.62,y+q,2.112),.030,.01,'#ffffff',w=0,v=12),glow('#fff0c8',4))
            setm(B((s*1.90,y,2.135),(.16,.10,.02),'#ffffff',w=.003),glow('#ff9a3a',2))
        for k in range(9): # windows
            y=-3.9+k*1.25; o=B((s*2.93,y,1.44),(.07,.44,.60),'#f8fafd',bev=.12,w=.010); o=B((s*2.885,y,1.44),(.03,.33,.47),'#ffd08a',bev=.10,w=.006); setm(o,glow('#ffc06a',4.2)); B((s*2.875,y,1.63),(.03,.35,.10+.12*((k*7)%3)/2),'#eef1f6',bev=.02,w=.004)
        setm(B((s*1.34,2,2.625),(.06,15,.05),'#ffffff',w=0),glow('#ffe8c0',3))
    # back wall: door, curtain, exit sign, crew jump seat
    B((0,8.9,1.6),(6.2,.1,4),'#c8d0dc',w=0); B((0,8.8,1.15),(1.0,.1,2.3),'#4a6a9a',w=.014); setm(B((0,8.7,2.55),(.8,.06,.22),'#ffffff',w=.008),glow('#4aff8a',2)); text('EXIT',(0,8.66,2.55),.18,'#1a4a2a')
    for s in(-1,1): [B((s*(.60+k*.085),8.3+.03*(k%2),1.15),(.08,.07,2.3),('#8a2f3c','#a83a48')[k%2],bev=.03,w=.005) for k in range(8)]; rod((s*.5,8.3,2.32),(s*1.4,8.3,2.32),.02,'#c8ccd4',w=.004)
    for r in range(6):
        for x in(-2.05,-1.38,1.38,2.05): seat(x,.4+r*1.25)
    # bags under the seats, blankets, a teddy
    for x,y,c in((-1.40,-.28,'#c83a3a'),(2.10,-.26,'#7a4ab8')): B((x,y+.30,.15),(.36,.24,.26),c,bev=.07,w=.010); B((x,y+.17,.13),(.22,.03,.12),shade(c,.8),bev=.02,w=.006); tor((x,y+.30,.30),.06,.012,INKC,(H,0,0),w=0)
    export('cab2')
@A
def tray(): B((0,0,0),(.50,.34,.025),'#dfe4ee',bev=.02,w=.008); [rod((s*.25,.16,0),(s*.25,.22,-.16),.014,'#8a94a8',w=.004) for s in(-1,1)]; tor((.17,.06,.012),.05,.006,'#a8b0c0',w=0); export('tray')
@A
def snack(): cyl((.16,.05,.07),.042,.12,'#f4f6fa',r2=.055,w=.006); cyl((.16,.05,.125),.048,.008,'#c86a2a',w=0); B((-.08,-.02,.02),(.20,.13,.03),'#c8303a',rot=(0,0,.3),bev=.015,w=.006); [tor((-.10+.07*k,.09,.022),.026,.009,'#b8702a',(0,0,0),w=.003) for k in range(2)]; export('snack')
def case_(c,s=1): B((0,0,.40),(.46,.28,.66),c,bev=.07,w=.013); [B((x,-.146,.40),(.02,.015,.56),shade(c,.8),w=0) for x in(-.14,-.05,.05,.14)]; [rod((x,.06,.7),(x,.06,1.02),.014,'#8a94a8',w=.005) for x in(-.11,.11)]; B((0,.06,1.03),(.28,.05,.05),INKC,bev=.015,w=.004); [cyl((x,y,.04),.04,.04,INKC,(0,H,0),w=0) for x in(-.17,.17) for y in(-.09,.09)]
@A
def case(): case_('#c83a3a'); B((.12,-.155,.55),(.10,.01,.08),'#ffd24a',w=.003); export('case')
@A
def bagb(): B((0,0,.20),(.62,.34,.36),'#5a4a3a',bev=.10,w=.013); [tor((q*.15,0,.40),.10,.016,'#3a2c22',(H,0,0),w=.004) for q in(-1,1)]; B((0,-.175,.20),(.30,.02,.18),'#6e5a46',bev=.02,w=.006); export('bagb')
def liner(): # airliner, nose at -y, wheels on z=0
    WH='#f6f8fb'; z0=3.55
    setm(loft([(-.0,z0-.25,.10,.10),(.5,z0-.18,.75,.72),(1.4,z0-.05,1.32,1.30),(2.8,z0,1.72,1.75),(4.5,z0,1.88,1.95),(27,z0,1.88,1.95),(31,z0+.35,1.45,1.5),(35,z0+.95,.7,.75),(37,z0+1.25,.22,.25)],WH,n=40,w=.05),mat(WH,.3,.05))
    for s in(-1,1):
        B((s*1.86,16,z0+.02),(.09,25,.16),'#2f62b0',w=0); B((s*1.80,16,z0-.45),(.16,25,.10),'#ffb02e',w=0)
        for k in range(34):
            if k in(0,16,33): B((s*1.86,5.0+k*.74,z0+.20),(.10,.62,1.35),'#dfe6f0',bev=.05,w=.012); continue
            setm(B((s*1.83,5.0+k*.74,z0+.52),(.12,.30,.40),'#ffffff',bev=.08,w=.010),glow('#ffc878',2.2))
        # wing, engine, tail plane
        v=[(s*1.4,11.5,z0-1.05),(s*1.4,18.6,z0-1.05),(s*16,21.6,z0-.05),(s*16,20.0,z0-.05)]; mesh('wg',[(a,b,c-.0) for a,b,c in v]+[(a,b,c+.38*(1 if abs(a)<5 else .35)) for a,b,c in v],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mat('#d8dee9',.4),.04)
        prism([(20.0,z0-.02),(21.6,z0-.02),(22.2,z0+1.7),(21.4,z0+1.7)],s*15.95,s*16.1,'#2f62b0',bev=.02,w=.03)
        cyl((s*5.4,12.2,z0-2.0),1.02,3.4,'#2f62b0',(H,0,0),r2=.80,w=.04,v=34); cyl((s*5.4,10.48,z0-2.0),.98,.14,'#c8d0dc',(H,0,0),w=.02,v=34); cyl((s*5.4,10.42,z0-2.0),.84,.10,'#26262c',(H,0,0),w=0,v=34); [rod((s*5.4,10.36,z0-2.0),(s*5.4+.8*math.cos(a),10.36,z0-2.0+.8*math.sin(a)),.05,'#5a6478',w=0) for a in [i*.524 for i in range(12)]]; ico((s*5.4,10.32,z0-2.0),.18,'#e8ecf2',2,1,.01,0); B((s*5.4,13.2,z0-1.0),(.3,2.4,.7),'#c8d0dc',w=.02)
        v=[(s*.5,33,z0+1.2),(s*.5,36,z0+1.2),(s*5.6,37.4,z0+1.6),(s*5.6,36.2,z0+1.6)]; mesh('tp',v+[(a,b,c+.2) for a,b,c in v],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mat('#d8dee9',.4),.03)
        rod((s*2.9,17.4,z0-1.0),(s*2.9,17.4,.5),.14,'#8a94a8',w=.02); [cyl((s*(2.9+q*.32),17.4,.55),.55,.36,'#26232e',(0,H,0),w=.02,v=30) for q in(-1,1)]; [cyl((s*2.9+s*.52,17.4,.55),.28,.06,'#c8d0dc',(0,H,0),w=.01,v=20)]
        cyl((s*.20,4.6,.40),.40,.22,'#26232e',(0,H,0),w=.02,v=28)
    rod((0,4.6,z0-1.6),(0,4.6,.4),.12,'#8a94a8',w=.02)
    prism([(29.5,z0+1.6),(36.6,z0+1.6),(38.4,z0+7.4),(35.6,z0+7.4)],-.14,.14,'#2f62b0',bev=.04,w=.05); [cyl((s*.17,36,z0+5.0),.95,.06,'#ffb02e',(0,H,0),w=.01,v=30) for s in(-1,1)]
    for q,x in((-1,-.62),(1,.62),(-1,-1.15),(1,1.15)): o=B((x*.92,1.45+abs(x)*.42,z0+.78),(.52,.08,.42),'#1c2c48',rot=(-.75,0,q*.62),bev=.06,w=.014); setm(o,mat('#1c2c48',.1,.3))
@A
def jet(): liner(); export('jet')
@A
def term():
    # gate hall. the shiny floor itself is drawn live
    for i in range(-9,10): B((i*1.2,-1,.003),(.02,18,.006),'#8a93a4',w=0,bev=0)
    for j in range(-8,8): B((0,j*1.2-1,.003),(24,.02,.006),'#8a93a4',w=0,bev=0)
    # window wall, tall panes between slanted mullions
    for i in range(-7,8): B((i*1.75,8,2.9),(.14,.30,5.8),'#3a4358',bev=.02,w=.014)
    for z,h in((.12,.24),(1.5,.10),(4.0,.10),(5.7,.3)): B((0,8,z),(24.5,.24,h),'#3a4358',w=.012)
    [B((i*3.5,7.2,2.9),(.42,.42,5.8),'#d8dce6',bev=.08,w=.014) for i in(-2,2)]; [tor((i*3.5,7.2,.3),.33,.05,'#8a94a8',w=.005) for i in(-2,2)]
    # ceiling of slats with light strips
    [B((0,-7+k*.62,5.75-.0*k),(24,.30,.16),('#c89a6a','#b98a5c')[k%2],w=.007,bev=.02) for k in range(25)]; [setm(B((q*3.4,0,5.60),(.26,15.5,.06),'#ffffff',w=.004),glow('#fff2dc',3)) for q in(-2,-1,0,1,2)]
    for s in(-1,1): B((s*12,0,2.9),(.2,17,5.8),'#dfe4ee',w=0); [B((s*11.86,-6+k*3,2.3),(.08,2.0,2.8),('#2f62b0','#ffb02e','#2f9a7a','#e0506a','#7a4ab8')[k],w=.012) for k in range(5)]; 
    # gate desk and door
    B((-3.9,5.0,.55),(2.6,.75,1.1),'#2f62b0',bev=.05,w=.014); B((-3.9,4.95,1.13),(2.8,.95,.08),'#f4f6fa',bev=.02,w=.010); B((-3.9,4.60,.55),(2.3,.04,.5),'#274f92',w=.006); text('GATE 12',(-3.9,4.57,.56),.34,'#ffffff'); setm(B((-3.9,4.62,.12),(2.5,.04,.05),'#ffffff',w=0),glow('#ffb02e',3)); [ (B((x,5.05,1.42),(.46,.05,.32),INKC,bev=.02,w=.008),rod((x,5.1,1.16),(x,5.1,1.32),.025,INKC,w=0)) for x in(-4.6,-3.4)]
    B((-3.9,5.6,3.35),(3.0,.18,.72),'#1e2a44',bev=.03,w=.012); text('12',(-4.95,5.49,3.35),.52,'#ffb02e'); text('NOW BOARDING',(-3.55,5.49,3.35),.25,'#ffffff'); [rod((x,5.6,3.7),(x,5.6,5.7),.025,'#5a6478',w=.004) for x in(-5.2,-2.6)]
    B((-.9,7.6,1.35),(1.9,.35,2.7),'#c8d0dc',bev=.03,w=.014); B((-.9,7.42,1.2),(1.4,.06,2.4),'#26304a',w=.010); setm(B((-.9,7.40,2.52),(1.2,.05,.20),'#ffffff',w=.005),glow('#ffe2a0',3)); [rod((x,6.2,0),(x,6.2,.95),.04,'#8a94a8',w=.008) or cyl((x,6.2,.03),.17,.05,'#5a6478',w=.006) for x in(-1.9,.1)]
    # rows of seats
    def rowx(x0,y,n):
        rod((x0-.3,y+.08,.36),(x0+(n-1)*.66+.3,y+.08,.36),.045,'#5a6478',w=.008)
        for k in range(n): x=x0+k*.66; B((x,y-.05,.44),(.56,.54,.09),'#26304a',bev=.04,w=.010); B((x,y+.25,.82),(.56,.08,.62),'#26304a',bev=.04,w=.010,rot=(-.16,0,0)); B((x,y+.19,.86),(.40,.02,.40),'#34426a',bev=.02,w=0,rot=(-.16,0,0))
        for k in range(n+1): x=x0-.33+k*.66; rod((x,y-.26,.63),(x,y+.18,.63),.025,'#8a94a8',w=.006); rod((x,y+.0,.36),(x,y+.0,.62),.02,'#8a94a8',w=.004)
        [ (rod((x,y+.08,0),(x,y+.08,.36),.04,'#5a6478',w=.006),B((x,y+.05,.02),(.08,.6,.04),'#5a6478',w=.005)) for x in(x0,x0+(n-1)*.66)]
    rowx(1.2,3.4,4); rowx(5.6,3.4,5); rowx(5.6,.2,5); rowx(-9.6,1.6,5); rowx(-9.6,-1.6,5)
    # plants, bin, vending machine, charging post, wet floor sign
    for x,y in((4.55,5.6),(-6.8,5.9),(-6.9,-3)): cyl((x,y,.30),.30,.60,'#e8ecf2',r2=.36,w=.012); [rod((x,y,.6),(x+math.cos(a)*.45,y+math.sin(a)*.35,1.25+.25*math.sin(a*3)),.035,random.choice(('#3f9a5a','#4fae68','#2f8248')),w=.007) for a in [i*.7 for i in range(9)]]; [ico((x+math.cos(a)*.42,y+math.sin(a)*.34,1.2+.25*math.sin(a*3)),.17,random.choice(('#3f9a5a','#4fae68','#2f8248')),2,1.5,.008,.12) for a in [i*.7 for i in range(9)]]
    cyl((4.55,2.2,.45),.24,.9,'#8a94a8',w=.012); cyl((4.55,2.2,.92),.26,.06,INKC,w=0)
    B((9.6,6.6,1.1),(1.2,.9,2.2),'#c8303a',bev=.05,w=.016); setm(B((9.45,6.12,1.35),(.75,.04,1.2),'#ffffff',w=.008),glow('#cfe6ff',1.5)); [B((9.15+c*.2,6.08,.9+r*.28),(.12,.04,.18),random.choice(('#ffb02e','#3f9a5a','#2f62b0','#e0506a')),w=.003) for c in range(4) for r in range(4)]
    export('term')
@A
def brd(): # hanging board, face is drawn live
    B((0,0,0),(3.1,.20,1.86),'#1a2236',bev=.05,w=.016); [rod((x,0,.9),(x,0,2.6),.03,'#5a6478',w=.006) for x in(-1.2,1.2)]; export('sbd')
@A
def tarm(): # outside: taxiway lines, carts, cones, terminal wall and bridge
    [B((x,30,.012),(.22,120,.012),'#ffc42e',w=0,bev=0) for x in(0,)]; [B((x*6-30,-4,.012),(3,.2,.012),'#f2efe8',w=0,bev=0) for x in range(11)]
    for k in range(4):
        x=8.5+k*2.7; y=2+k*.5; B((x,y,.42),(2.2,1.3,.14),'#5a6478',w=.014); [cyl((x+a,y+b,.22),.22,.14,INKC,(H,0,0),w=.004,v=20) for a in(-.8,.8) for b in(-.6,.6)]; [rod((x+a,y+b,.45),(x+a,y+b,1.75),.03,'#8a94a8',w=.006) for a in(-1,1) for b in(-.6,.6)]; B((x,y,1.78),(2.3,1.4,.06),'#ffb02e',w=.010); [B((x-.7+q*.46,y+R(-.2,.2),.72+.42*(q%2)),(.44,.7,.40),random.choice(('#c83a3a','#2f62b0','#3f9a5a','#5a4a3a','#7a4ab8')),bev=.05,w=.010) for q in range(4)]
    for x,y in((-3.2,.5),(3.2,.5),(-7.6,10.5),(7.6,10.5)): cyl((x,y,.28),.16,.5,'#ff7a1e',r2=.03,w=.010); B((x,y,.02),(.42,.42,.05),'#ff7a1e',w=.008); cyl((x,y,.30),.115,.10,'#ffffff',r2=.09,w=0)
    # stairs to the front door
    for k in range(13): B((-2.55-k*.30,5.05,3.0-k*.24),(.32,1.1,.08),'#c8d0dc',w=.008)
    for s in(-1,1): rod((-2.3,5.05+s*.55,3.1),(-6.3,5.05+s*.55,-.0),.05,'#ffb02e',w=.010); rod((-2.3,5.05+s*.55,4.0),(-6.3,5.05+s*.55,.9),.04,'#ffb02e',w=.010); [rod((-2.5-k*.95,5.05+s*.55,2.95-k*.76),(-2.5-k*.95,5.05+s*.55,3.88-k*.76),.03,'#ffb02e',w=.006) for k in range(5)]
    B((-2.15,5.05,2.98),(.9,1.3,.10),'#c8d0dc',w=.010); rod((-2.2,5.05,0),(-2.2,5.05,2.95),.12,'#8a94a8',w=.012)
    for x,h,c in((-46,9,'#8a94b8'),(-30,6,'#9aa4c4'),(34,7,'#8a94b8'),(52,11,'#9aa4c4')): B((x,95,h/2),(15,8,h),c,w=.05); [setm(B((x-6+i*2,90.9,2+j*2.4),(1.2,.1,1.2),'#ffffff',w=0),glow('#ffd890',2)) for i in range(7) for j in range(int(h/2.6))]
    cyl((18,100,9),1.6,18,'#c8d0e0',w=.05); cyl((18,100,19.5),3.4,3.0,'#26304a',r2=4.0,w=.05); cyl((18,100,21.4),4.2,.7,'#e8ecf2',w=.04); export('tarm')
@A
def spk(): # one ceiling speaker panel, seen from below
    B((0,0,.05),(1.5,1.1,.10),'#eef1f6',bev=.05,w=.012); tor((0,0,0),.30,.035,'#aab4c8',w=.006); cyl((0,0,.0),.28,.03,'#c8d0de',w=0,v=36)
    [cyl((.055*r*math.cos(a),.055*r*math.sin(a),-.018),.013,.01,'#3a4358',w=0,v=8) for r in range(1,5) for a in [i*6.283/(6*r) for i in range(6*r)]]; [cyl((x,y,-.005),.02,.02,'#8a94a8',w=0,v=8) for x in(-.62,.62) for y in(-.42,.42)]
    setm(B((.50,.0,-.01),(.10,.10,.02),'#ffffff',bev=.02,w=.004),glow('#ff5a3a',4)); export('spk')
@A
def leg1(): leg(0,-.10,.60,-.52); export('leg1')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
