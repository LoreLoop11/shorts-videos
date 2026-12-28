import sys; W_=sys.argv[1]; PC=int(sys.argv[2]); sys.argv=['x','isl',str(PC)]
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read()); PCT=PC
B=lambda l,s,c,**k: box(l,s,c,**{**dict(bev=.03,w=.014),**k})
def column(x,y,h,r=.32,c='#efe6d6'):
    B((x,y,.14),(r*2.9,r*2.9,.28),c); cyl((x,y,h/2),r,h,c,r2=r*.86,w=.015); B((x,y,h-.1),(r*2.8,r*2.8,.26),c)
    for i in range(8):
        a=i*math.pi/4+.2; rod((x+math.cos(a)*r*1.0,y+math.sin(a)*r*1.0,.4),(x+math.cos(a)*r*.88,y+math.sin(a)*r*.88,h-.35),.022,'#c9bda6',w=0)
def tiles(x0,x1,y0,y1,a,b,s=1.0):
    i=0; x=x0
    while x<x1:
        y=y0;j=0
        while y<y1: B((x+s/2,y+s/2,-.05),(s*.985,s*.985,.1),(a,b)[(i+j)%2],bev=.01,w=.008,rough=.22,noise=1.4); y+=s;j+=1
        x+=s;i+=1
def bankfront(y=9):
    ST='#e6d9c0'
    for i in range(4): B((0,y-1.2+i*.38,.1+i*.2),(8.4-i*.3,.8,.2),'#d8cbb2',bev=.02,noise=2)
    B((0,y+1.6,3.2),(8.6,1.2,6.4),ST,noise=1.6)
    for x in(-3.2,-1.55,1.55,3.2): 
        o=snap(); column(x,y+.35,4.6)
        for q in set(S.objects)-o: q.location.z+=.8
    B((0,y+.35,5.65),(8.4,1.3,.7),ST,noise=2)
    v=[(-4.4,y-.35,6.0),(4.4,y-.35,6.0),(0,y-.35,7.7),(-4.4,y+1.4,6.0),(4.4,y+1.4,6.0),(0,y+1.4,7.7)]
    mesh('pd',v,[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],mat('#f1e7d2'),.016)
    text('BANK',(0,y-.33,5.66),.72,'#3a2a3a')
    cyl((0,y-.4,6.62),.36,.08,'#f7bd2a',(H,0,0)); text('$',(0,y-.46,6.62),.5,'#5a3a10')
    B((0,y+.95,2.05),(1.9,.2,2.6),'#6a3f2a'); 
    for s in(-1,1): setm(B((s*.45,y+.84,2.15),(.72,.06,2.0),'#8fd6f2'),glow('#ffe7a8',.9)); rod((s*.1,y+.74,1.7),(s*.1,y+.74,2.5),.04,'#f7bd2a')
def street(y0=-6,y1=60):
    B((0,(y0+y1)/2,-.1),(9,y1-y0,.2),'#5b5f72',bev=0,w=0,noise=1.2)
    for i in range(16): B((0,y0+2+i*3.6,.01),(.2,1.7,.02),'#ffe08a',bev=0,w=0)
    for s in(-1,1): B((s*6.2,(y0+y1)/2,.02),(3.4,y1-y0,.3),'#cfc7ba',bev=.03,noise=1.5)
def shopblock(x,y,w,h,c,r=0,aw=None):
    B((x,y,h/2),(w,3.0,h),c,noise=1.4); B((x,y,h+.1),(w*1.06,3.2,.28),'#f3ead8')
    s=-1 if x>0 else 1; fx=x+s*w/2
    for k in range(int(h//1.7)):
        for q in(-.85,.85): setm(B((fx+s*.02,y+q,1.0+k*1.7+(.5 if k else .1)),(.08,.8,.95),'#bfe6fa'),glow('#a8dcff',.35)) 
        for q in(-.85,.85): B((fx+s*.05,y+q,.5+k*1.7+(.5 if k else .1)),(.16,1.0,.1),'#fff8ea')
    if aw: 
        for i in range(6): B((fx+s*.4,y-1.2+i*.48,1.95),(.95,.46,.09),aw if i%2 else '#ffffff',rot=(0,s*.38,0),bev=.01)
def lampost(x,y): cyl((x,y,1.7),.06,3.4,'#2e3350'); setm(ico((x,y,3.55),.2,'#ffffff',2,1,.012,0),glow('#fff2c0',2)); B((x,y,.12),(.3,.3,.24),'#2e3350')
def tree(x,y,s=1):
    cyl((x,y,.7*s),.12*s,1.5*s,'#7a4c32',noise=5)
    for a,b,c,r,h in((0,0,1.95,.75,'#58b34a'),(.45,.1,1.6,.52,'#4aa03f'),(-.45,.05,1.65,.55,'#6ac455'),(.05,-.2,2.45,.5,'#79d060')): ico((x+a*s,y+b*s,c*s),r*s,h,3,.92,.016,.07)
if W_=='bank':
    world('#ffe9c8','#fff4e0',.62); sun(2.4,(38,14,-24),(1,.92,.8)); 
    for x in(-2.4,0,2.4): lamp((x,3.6,5.2),150,(1,.86,.62),.5)
    lamp((0,-3.8,3.8),260,(1,.94,.86),1.6)
    tiles(-6,6,-6,9,'#f4ead9','#b9566a',1.2)
    B((0,9,4.6),(14,.3,9.4),'#3f9c93',bev=0,w=0); B((0,8.8,.7),(14,.2,1.4),'#7a4630',noise=3); B((0,8.72,1.42),(14,.2,.12),'#f7bd2a')
    for s in(-1,1): B((s*6,2,4.6),(.3,15,9.4),'#4aa89e',bev=0,w=0); B((s*5.85,2,.7),(.2,15,1.4),'#7a4630',noise=3)
    # vault in the back wall
    cyl((2.9,8.6,3.0),1.55,.3,'#8b98b4',(H,0,0),w=.02); cyl((2.9,8.4,3.0),1.28,.3,'#c3cede',(H,0,0),w=.018); tor((2.9,8.15,3.0),.55,.07,'#f7bd2a',(H,0,0))
    for i in range(3): a=i*math.pi/3; rod((2.9-math.cos(a)*.75,8.12,3-math.sin(a)*.75),(2.9+math.cos(a)*.75,8.12,3+math.sin(a)*.75),.05,'#f7bd2a')
    for i in range(10): a=i*math.pi/5; cyl((2.9+math.cos(a)*1.4,8.4,3+math.sin(a)*1.4),.08,.1,'#5a6480',(H,0,0))
    # clock and sign
    cyl((-2.9,8.7,4.3),.72,.16,'#5a3424',(H,0,0)); cyl((-2.9,8.6,4.3),.58,.12,'#fffaf0',(H,0,0)); rod((-2.9,8.5,4.3),(-2.9,8.5,4.72),.03,'#2a2030',w=0); rod((-2.9,8.5,4.3),(-2.62,8.5,4.2),.035,'#2a2030',w=0)
    B((0,8.6,5.7),(3.4,.14,.95),'#5a3424'); text('BANK',(0,8.48,5.7),.74,'#ffd75a')
    column(-4.6,5.6,7,.36); column(4.6,5.6,7,.36)
    # rope posts
    for s in(-1,1):
        for y in(-.4,2.2): cyl((s*3.2,y,.6),.055,1.2,'#f7bd2a'); ico((s*3.2,y,1.24),.1,'#f7bd2a',2,1,.01,0); cyl((s*3.2,y,.05),.24,.1,'#f7bd2a')
        P=[(s*3.2,-.4+2.6*i/10,1.08-.42*math.sin(math.pi*i/10)) for i in range(11)]
        for a,b in zip(P,P[1:]): rod(a,b,.055,'#c22a3c')
    look((0,-5.4,2.5),(0,3.2,1.55),30); shoot('bank')
    # counter as its own layer, in front of the teller
    n0=snap(); B((0,3.9,.72),(5.2,.95,1.44),'#8a4e32',noise=3); B((0,3.85,1.5),(5.5,1.2,.14),'#f6eee0',rough=.2)
    for i in range(5): B((-2+i,3.4,.72),(.78,.05,1.0),'#a8643e',noise=3); B((-2+i,3.37,.72),(.5,.04,.7),'#c07c4c',noise=3)
    for x in(-2.55,-.95,.95,2.55): rod((x,3.9,1.5),(x,3.9,3.5),.05,'#f7bd2a')
    B((0,3.9,3.55),(5.4,.22,.36),'#f7bd2a'); text('TELLER',(0,3.73,3.55),.3,'#4a2a10')
    ct=snap()-n0; hide=[o for o in n0 if o.type not in('LIGHT','CAMERA')]
    shoot('counter',True,hide)
if W_=='front':
    world('#1a6cf0','#a8e2ff',1.1); sun(4.6,(50,0,38),(1,.94,.82))
    B((0,2,-.1),(40,30,.2),'#e0d6c4',bev=0,w=0,noise=.9)
    for i in range(9): B((-8+i*2,2,.005),(.04,14,.01),'#a89c88',bev=0,w=0)
    for i in range(6): B((0,-4+i*2,.005),(30,.04,.01),'#a89c88',bev=0,w=0)
    bankfront(8); tree(-5.2,5.4,1.15); tree(5.3,5.6,1.25); lampost(-3.9,3.6); lampost(3.9,3.6)
    for x,h,c in((-9.2,8,'#d9705a'),(9.4,9,'#6a88c8')): B((x,13,h/2),(6,3,h),c,noise=1.4); [setm(B((x+q,11.45,1.8+k*1.7),(.8,.08,1.0),'#ffffff'),glow('#bfe6ff',.4)) for q in(-1.8,-.3,1.2) for k in range(3)]
    for a,b,c,r in((-6,60,26,3.4),(-2.5,62,25,2.6),(9,58,30,3.2),(12,60,29,2.4)): setm(ico((a,b,c),r,'#ffffff',3,.55,0,.05),glow('#ffffff',.75))
    look((0,-5.6,2.3),(0,4,1.9),29); shoot('front')
if W_=='road':
    world('#1a6cf0','#b4e6ff',1.1); sun(4.4,(50,0,-32),(1,.94,.82)); street()
    CC=['#e2705a','#f2c14e','#5a94d8','#8fc36a','#d98ac0','#f0955a','#6ab8b0','#c86a6a']; AW=['#e8424e','#2f8a6a','#3a62c0','#e2703a']
    for i in range(9):
        for s in(-1,1): random.seed(i*2+(s>0)); shopblock(s*9.4,1+i*3.6,3.6,random.uniform(4.2,8.2),CC[(i*3+(s>0)*2)%8],0,AW[(i+(s>0))%4])
    random.seed(1)
    for y in(1.6,8.8,16): lampost(-4.9,y); lampost(4.9,y+2)
    tree(-5.7,5.0,.9); tree(5.7,7.4,.95); tree(-5.7,12.4,.95); tree(5.7,14.5,.9)
    for a,b,c,r in((-6,80,26,4),(-1,82,24,3),(9,78,34,4)): setm(ico((a,b,c),r,'#ffffff',3,.55,0,.05),glow('#ffffff',.75))
    look((0,-5.2,2.7),(0,6,2.0),29); shoot('road')
def wheel(x,y,r=.42,ax='x'):
    R_=(0,H,0) if ax=='x' else (H,0,0); cyl((x,y,r),r,.3,'#2a2632',R_,bev=.05); d=.16
    for s in(-1,1): p=(x+s*d,y,r) if ax=='x' else (x,y+s*d,r); cyl(p,r*.55,.04,'#dfe5f0',R_); 
if W_ in('cside','cfront'):
    world('#8fc4ff','#dff2ff',1.0); sun(3.6,(42,0,-30) if W_=='cside' else (48,0,-24),(1,.95,.85)); Y='#ffcf2e'; YD='#e8a81e'
    for x in(-1.35,1.35):
        for y in(-.78,.78): wheel(x,y,.42,'y')
    B((0,0,.72),(4.3,1.75,.55),Y,bev=.2,w=.022); B((1.45,0,.98),(1.35,1.62,.2),Y,bev=.1,w=.02); B((-1.6,0,1.0),(1.0,1.62,.24),Y,bev=.1,w=.02)
    B((0,0,.5),(4.5,1.82,.16),'#c3cede',bev=.06); 
    for y in(-.55,.55): setm(ico((2.12,y,.86),.17,'#ffffff',2,1,.014,0),glow('#fff6cf',1.6)); setm(B((-2.14,y,.86),(.08,.34,.18),'#e8424e'),glow('#ff3a48',.8))
    B((2.16,0,.66),(.08,.8,.22),'#3a3448'); [B((2.21,-.3+i*.15,.66),(.03,.04,.2),'#dfe5f0',w=0) for i in range(5)]
    B((-.95,0,1.2),(.25,1.4,.75),'#b8463c',bev=.1,w=.018)
    B((.1,0,1.02),(1.7,1.4,.12),'#5a2c30',w=0)
    for y in(-.72,.72): rod((.78,y,1.02),(.42,y,1.72),.04,'#dfe5f0')
    rod((.42,-.72,1.72),(.42,.72,1.72),.045,'#dfe5f0')
    if W_=='cside':
        B((-.2,-.89,.78),(1.2,.02,.44),YD,bev=.05,w=.008); rod((-.05,-.92,.92),(.2,-.92,.92),.03,'#dfe5f0')
        look((0,-8,1.35),(0,0,1.0),40); shoot('cside',True)
    else:
        rod((.62,.3,1.15),(.3,.3,1.42),.05,'#2a2632'); tor((.3,.0,1.38),.3,.045,'#2a2632',(0,-1.05,0)); 
        look((8,0,2.15),(0,0,1.25),62); shoot('cfront',True)
