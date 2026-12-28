exec(open(__file__.rsplit("/",1)[0]+"/base.py").read())
# side-on ground: grass, soil, clay, rock. Water and cuts are drawn over this.
world('#3f9ae8','#cfeeff',1.0); sun(3.2,(42,0,24),(1,.95,.84))
random.seed(9); z=1.0
for c,h,kk in(('#6fae3f',.22,0),('#8a5a38',.95,1),('#a8743f',.9,1),('#7a6670',1.1,2),('#5f5266',2.6,2)):
    if kk<2: P((0,0,z-h/2),(9,1.4,h),c,noise=2.2,bev=.03,w=W*1.6)
    else:
        q=z
        while q>z-h:
            x=-4.6; hh=random.uniform(.36,.52)
            while x<4.6: w_=random.uniform(.55,1.2); P((x+w_/2,0,q-hh/2),(w_*1.0,1.4,hh),c,noise=2.4,bev=.05,w=W*1.3); x+=w_
            q-=hh
    if kk==1:
        for _ in range(26): ico((random.uniform(-4,4),-.7,z-random.uniform(.12,h-.1)),random.uniform(.05,.13),random.choice(['#c8a878','#b08a60','#94808a']),2,.8,.008,.16)
    z-=h
for i in range(90): x=random.uniform(-4.4,4.4); cyl((x,-.66,1.03),.05,random.uniform(.14,.26),'#8fce4f',(random.uniform(-.2,.2),random.uniform(-.3,.3),0),r2=.0,v=5,w=.006)
shotc('earth',(0,-8,.05),(0,0,.05),30)
