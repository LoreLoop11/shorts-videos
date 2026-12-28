exec(open(__file__.rsplit('/',1)[0]+'/base.py').read())
NM='nobel'

GOLD=NM=='nobel'
cur=('#a81c2c','#c92a38') if not GOLD else ('#143a86','#1f4fae')
pl=mat('#b8763a',.35,0,5); panel((0,2.5,-.05),(9,9,.1),pl); [P((x,2.5,.002),(.012,9,.004),'#5a3018',w=0,bev=0) for x in[i*.34-4.2 for i in range(26)]]
def drape(x0,x1,y,z0,z1,c,n,amp):
    v=[];f=[];m=n*12
    for i in range(m+1):
        t=i/m; x=x0+(x1-x0)*t; yy=y-amp*math.sin(t*n*2*math.pi)
        for k in range(9): v.append((x,yy*1+.0,z0+(z1-z0)*k/8))
    for i in range(m):
        for k in range(8): a=i*9+k; f.append((a,a+9,a+10,a+1))
    return mesh('d',v,f,mat(c,.75),0,None,True)
drape(-4,4,5.6,0,5,cur[0],16,.12); drape(-3.2,-1.55,4.4,0,5,cur[1],6,.13); drape(1.55,3.2,4.4,0,5,cur[1],6,.13); drape(-3.4,3.4,4.0,3.55,5,cur[1],13,.12)
for i in range(13): tor((-3.2+i*.53,3.95,3.5),.2,.025,'#f0c75a',(H,0,0),w=.008,metal=.6,rough=.25)
P((0,3.93,3.6),(6.6,.05,.07),'#f0c75a'); P((0,.75,-.12),(9,.12,.3),'#6d3f1d'); 
if not GOLD:
    P((0,5.0,2.25),(2.5,.06,1.75),'#2a2430',bev=.02); setm(P((0,4.96,2.25),(2.36,.03,1.62),'#ffffff',w=0),glow('#f2f6ff',1.15)); rod((-1.25,5,3.2),(1.25,5,3.2),.05,'#8f98a0')
    P((-1.1,3.0,.55),(.62,.5,1.1),'#8a4f28',bev=.03); P((-1.1,2.98,1.14),(.78,.62,.08),'#a8642f',bev=.02); P((-1.1,2.73,.6),(.42,.03,.7),'#b5733a'); rod((-1.1,2.95,1.18),(-1.02,2.85,1.5),.012,'#2a2430'); ico((-1.02,2.84,1.53),.045,'#2a2430',jit=0)
else:
    cyl((0,5.2,2.5),.95,.08,'#f0c75a',(H,0,0),metal=.7,rough=.22); tor((0,5.15,2.5),.95,.06,'#ffdf80',(H,0,0),metal=.7,rough=.2); cyl((0,5.14,2.5),.78,.03,'#d9a531',(H,0,0),metal=.7,rough=.25)
    [rod((.62*math.cos(a),5.1,2.5+.62*math.sin(a)),(.72*math.cos(a),5.1,2.5+.72*math.sin(a)),.02,'#ffe9a0',w=.004) for a in[i*math.pi/12 for i in range(24)]]
    text('N',(0,5.08,2.5),.8,'#7a4a10')
    P((0,3.2,.07),(2.6,1.8,.14),'#c5303a',bev=.03); 
    for sx in(-1,1):
        cyl((sx*1.35,3.1,.35),.24,.7,'#fbf4e2',r2=.3); 
        for i in range(26):
            a=random.uniform(0,6.28); r=random.uniform(0,.36); ico((sx*1.35+r*math.cos(a),3.1+r*math.sin(a)*.7,.82+random.uniform(0,.38)*(1.1-r)),.1,random.choice(['#ffffff','#ffd23a','#fff2b0','#ff9db0']),jit=.1,w=.006)
        for i in range(14): a=random.uniform(0,6.28); ico((sx*1.35+.33*math.cos(a),3.1+.25*math.sin(a),.72+random.uniform(0,.12)),.1,'#3f8a4a',jit=.15,w=.006)
world('#1a1430','#3a2a50',.5)
c1=(1,.93,.78) if GOLD else (1,.96,.88)
def spot(l,t,e,c,sz=.7):
    p=bpy.data.objects.new('s',bpy.data.lights.new('s','SPOT')); S.collection.objects.link(p); p.location=l; p.data.energy=e; p.data.spot_size=sz; p.data.spot_blend=.35; p.data.color=c; p.data.shadow_soft_size=.08; p.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
spot((-2.6,-1.5,4.8),(0,3.4,0),900,c1); spot((2.6,-1.5,4.8),(0,3.4,0),900,c1); area((0,-2,3.5),(0,4,1.6),150,2.5,c1); spot((0,2.4,4.9),(0,5.4,2.4),260,c1,1.3)
shotc(NM,(0,-1.2,1.3),(0,5,1.62),20)
