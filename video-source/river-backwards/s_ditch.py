exec(open(__file__.rsplit("/",1)[0]+"/base.py").read())
# the big dig: rock-walled canal, steam shovel, rails, cranes
world('#2f86d8','#ffe2a8',.9); sun(3.6,(50,0,40),(1,.9,.72))
sd=lambda h: mat(h,.95,0,1.6)
panel((0,14,-.05),(9,40,.1),sd('#b98a56'))
random.seed(6)
LAY=['#8f6a4a','#a87e54','#7d6a6a','#94808a','#a8926a','#7a9a4a']
for s in(-1,1):
    z=0
    for i,c in enumerate(LAY):
        h=(.75,.6,.8,.7,.6,.14)[i]; y=-3.5
        while y<30:
            d=random.uniform(1.0,2.2); ob=P((s*(4.2-(-.18)*i+random.uniform(-.1,.1)),y+d/2,z+h/2),(1.8,d*1.01,h),c,bev=.07,noise=1.7,w=W*1.5); y+=d
        z+=h
    for i in range(16): ico((s*random.uniform(2.6,3.3),random.uniform(.5,18),.08),random.uniform(.12,.34),random.choice(['#94808a','#a88a68','#7d6a6a']),2,.8,.012,.16)
    for i in range(9): ico((s*random.uniform(4.0,5.4),2+i*2.8,3.75),random.uniform(.35,.6),'#5f9a3f',2,.9,.014,.2)
# rails
for x in(-.95,-.35): rod((x,-3,.08),(x,30,.08),.035,'#6a6f7c',w=.008,metal=.5,rough=.4)
for i in range(44): P((-.65,-2.8+i*.62,.03),(.95,.2,.07),'#6a4430',noise=4)
def cart(y,c):
    P((-.65,y,.55),(.95,1.2,.6),c,noise=3,bev=.03,w=W*1.4); [cyl((-.65+a,y+b,.2),.17,.08,'#3a3448',(0,H,0),w=W) for a in(-.4,.4) for b in(-.35,.35)]; [ico((-.65+random.uniform(-.3,.3),y+random.uniform(-.4,.4),.92),random.uniform(.14,.24),random.choice(['#94808a','#8f6a4a']),2,.8,.01,.14) for _ in range(8)]
cart(8.6,'#c5563a'); cart(10.2,'#4f7fb0')
# steam shovel
X,Y=1.35,9.2
P((X,Y,.35),(1.7,2.0,.4),'#3a3448',w=W*1.6); [cyl((X+a,Y+b,.22),.26,.2,'#2a2440',(0,H,0),w=W) for a in(-.8,.8) for b in(-.7,0,.7)]
P((X+.1,Y+.2,1.35),(1.5,1.5,1.6),'#c8463a',bev=.05,w=W*1.8); P((X+.1,Y+.2,2.22),(1.75,1.75,.14),'#7a2f34',w=W*1.4); setm(P((X+.1,Y-.56,1.6),(.7,.04,.6),'#ffffff'),mat('#8fc0dc',.1)); cyl((X+.5,Y+.6,2.8),.16,1.1,'#2a2440',w=W*1.3); cyl((X+.5,Y+.6,3.4),.24,.18,'#2a2440',w=W)
rod((X-.3,Y-.6,.9),(X-1.3,Y-1.7,3.5),.1,'#e8b03a',w=W*1.5); rod((X-.9,Y-1.2,2.4),(X-1.9,Y-1.9,1.35),.075,'#e8b03a',w=W*1.4); rod((X-1.3,Y-1.7,3.5),(X-1.9,Y-1.9,1.5),.02,'#2a2440',w=.004); rod((X+.1,Y,2.3),(X-1.3,Y-1.7,3.5),.02,'#2a2440',w=.004)
P((X-1.95,Y-1.95,1.1),(.62,.56,.55),'#6a6f7c',rot=(.2,.2,.3),bev=.05,w=W*1.6); [cyl((X-2.15+i*.2,Y-2.25,.86),.05,.24,'#d8dde6',(2.6,0,0),r2=.01,w=.006,v=8) for i in range(3)]
[ico((X-1.95+random.uniform(-.2,.2),Y-1.95,1.42),.15,'#8f6a4a',2,.8,.01,.14) for _ in range(4)]
# distant derricks
for x,y in((-3.6,17),(3.4,21)): rod((x,y,3),(x,y,7.4),.09,'#7a4a30',w=W*1.6); rod((x,y,3.6),(x*.35,y-1,6.9),.07,'#7a4a30',w=W*1.6); rod((x,y,7.3),(x*.35,y-1,6.9),.02,'#2a2440',w=.004); rod((x*.35,y-1,6.9),(x*.35,y-1,4.4),.02,'#2a2440',w=.004); P((x*.35,y-1,4.2),(.6,.6,.45),'#94808a',noise=2)
shotc('ditch',(0,-3.4,1.7),(0,8,1.75),25)
