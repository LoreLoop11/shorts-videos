import sys
NM=sys.argv[1]; SRC=open('../v5/audio.py').read().replace('../vo16/','../vo_'+NM+'/').replace("open('eng.js')","open(NM+'.js')").replace("'mix.wav'","NM+'_mix.wav'").replace("'bed.wav'","NM+'_bed.wav'")
SRC=SRC.replace("assert len(cuts)==49,len(cuts)","")
i=SRC.index("P(thud(70),0,.7)"); j=SRC.index("# music:")
k=SRC.index("def mood(t):"); k2=SRC.index("while t<END:")
TUN={'bird':-2,'bus':-5,'rock':0}[NM]
SRC=SRC.replace("def pl(m,d=.5): f=440*2**((m-69)","def pl(m,d=.5): f=440*2**((m+TUN-69)").replace("def bs(m,d=.45): f=440*2**((m-69)","def bs(m,d=.45): f=440*2**((m+TUN-69)").replace("2**((m-69)/12)*(1+q)","2**((m+TUN-69)/12)*(1+q)")
i=SRC.index("P(thud(70),0,.7)"); j=SRC.index("# music:"); k=SRC.index("def mood(t):"); k2=SRC.index("while t<END:")
exec(SRC[:i])
def chirp(n=3,f=3300):
    y=np.zeros(int(.75*SR))
    for a in range(n):
        d=.1; q=t_(d); s=np.sin(6.283*np.cumsum(f*(1+.35*np.sin(np.pi*q/d)-.1*a*(a==n-1)))/SR)*np.sin(np.pi*q/d)**.7; o=int(a*.145*SR); y[o:o+len(s)]+=s
    return y*.8
steps=lambda t0,t1,dt=.14,g=.5:[P(wood(230+40*(i%2),.1),t0+i*dt,g) for i in range(int((t1-t0)/dt))]
bang=lambda t,g=1:(P(thud(48,.6),t,g),P(clank(.6,500),t,.6*g))
glass=lambda t:(P(ding(100,.5),t,.4),P(ding(103,.4),t+.03,.3))
if NM=='bird':
    P(thud(70),0,.7);P(chirp(2),.12,.45);P(squeak(.3,420),.3,.4);steps(.75,1.5,.23,.4);P(wind(.8),.75,.4)
    P(pop(420),1.65,.4);P(chirp(1,3600),2.38,.4);P(squeak(.3,1500),2.5,.4);P(thud(60),2.92,1.0);P(pop(600),3.35,.5);P(squeak(.2,500),3.4,.3);P(pop(300,.16),3.95,.6)
    P(hiss(1.5),4.4,.7);P(growl(.9),4.6,.5);P(growl(.8),5.65,1.1);P(boom(1.1),5.65,.9);P(squeak(.12,1400),6.5,.4);P(puffy(.4),6.6,.5);[P(gasp(.22),7.4+i*.26,.7) for i in range(3)]
    P(laugh(1.0),8.42,1.0);P(chirp(2),9.3,.5);P(pop(500),9.65,.4);P(cricket(.5),10.12,.6)
    P(riser(1.3),10.72,1.0);P(thud(42,.8),10.7,.8);P(chirp(3),12.05,.7);[P(tick(1800),12.5+i*.08,.3) for i in range(4)];P(squeak(.4,700),12.55,.35);P(wind(.6),12.95,.8);[P(squeak(.1,1900),13.05+i*.17,.35) for i in range(3)]
    P(squeak(.2,1700),13.68,.4);bang(13.9,1.3);P(boom(1.3),13.9,1.2);P(gasp(.4),14.3,.7);P(siren(1.0),14.7,.45);steps(14.75,15.6,.085,.7);P(cheer(.5),14.8,.3)
    P(thud(60),15.65,.6);P(whoosh(.3),16.15,.8);bang(16.46,1.7);P(snap(),16.46,.9);[P(clank(.16,1400+i*60),17.3+i*.12,.5) for i in range(7)];P(hiss(.75),18.12,1.6);P(ding(88),18.15,.4)
    P(thud(75),18.6,.5);P(skid(.3),18.62,.3);P(boom(.6),19.06,.5);[P(squeak(.1,500+80*(i%2)),19.65+i*.12,.35) for i in range(5)];P(whoosh(.3),20.2,.6);P(thud(50,.6),20.6,1.4)
    steps(20.95,22.85,.29,.6);P(rush(1.1,300,2200),20.95,.4);P(thud(60),22.15,.7);[P(creak(.35,120),22.95+i*.36,.5) for i in range(4)];[P(clank(.25,1000),23.0+i*.36,.3) for i in range(4)]
    P(boom(1.2),24.33,.9);P(whoosh(.5),24.25,.9);P(ding(84,1.2),24.35,.35);P(gasp(.5),25.2,.6);P(wind(5),25.2,.35)
    for a in(26.83,28.03,29.04): P(thud(42,.9),a,1.1);P(tick(900),a+.5,.5)
    [P(thud(50,.2),29.1+i*.18,.55) for i in range(6)];P(clank(.2,1800),29.82,.35)
    P(chirp(3),30.24,2.0);P(chirp(3,3700),30.95,.8);P(cheer(1.1),30.62,1.0);P(tada(),30.66,.5)
    P(pop(520),31.25,.6);P(ding(86),31.4,.3);P(hiss(.9),32.0,1.5);P(ding(96,.8),32.2,.4);P(growl(.7),32.95,.7);P(thud(60),33.75,.8);[P(tick(1500+300*(i%2)),34.1+i*.2,.6) for i in range(6)]
    P(squeak(.3,1600),35.35,.5);P(thud(55),35.72,1.1);steps(36.1,37.4,.1,.6);P(tada(),37.5,.45);P(chirp(2),37.7,.5);glass(38.1);P(chirp(3),38.3,.55);P(pop(400),38.12,.4)
    P(chirp(3,3000),39.45,.45);P(ding(76,1.2),39.42,.35);P(ring(),40.22,.45);steps(40.25,41.4,.26,.4);P(pop(620),41.5,.4);P(chirp(3),41.9,.6);P(squeak(.2,420),42.8,.3)
    M=[(3.7,'S'),(8.3,'D'),(10.1,'L'),(10.7,'S'),(12.05,'D'),(13.9,'S'),(18.6,'T'),(19.6,'S'),(25.1,'T'),(30.24,'S'),(32.9,'H'),(37.4,'T'),(41.8,'H'),(99,'T')]; M[0]=(3.7,'T')
elif NM=='bus':
    P(thud(70),0,.6);[P(tick(1300+250*(i%2)),.15+i*.14,.5) for i in range(9)];P(pop(420),1.28,.5);P(horn(.4,220),1.35,.45)
    P(cricket(.6),1.95,.6);P(wind(1.2),2.6,1.0);P(leafs(.4),2.9,.4);P(kiss(),3.85,.4);P(pop(300,.15),4.25,.4);[P(wood(420,.1),4.85+i*.17,.5) for i in range(4)];P(ding(84),5.55,.45);P(pop(520),5.52,.5)
    [P(clank(.15,1500),6.05+i*.2,.3) for i in range(4)];P(bub(.5,10),6.9,.7);P(sizz(.5),6.95,.5);P(thud(50),7.36,1.0);P(growl(.6),7.4,.5);[P(tick(1700),8.14+i*.11,.6) for i in range(7)];P(gasp(.3),8.15,.4)
    P(whoosh(.3),8.93,.5);P(thud(75),9.34,.7);P(squeak(.2,420),9.36,.4);P(pop(480),9.95,.4);P(cricket(.45),10.76,.5);P(whoosh(.2),11.28,.5);P(ding(91,.7),11.5,.4);P(bub(.3,5),11.6,.4)
    P(thud(60),12.33,.9);P(squeak(.12,300),12.36,.4);P(creak(.4,90),12.8,.4);P(leafs(.25),12.8,.4)
    P(riser(1.25),13.72,1.0);P(thud(42,.8),13.7,.8);P(wind(2.2),15.0,.9);P(leafs(.35),15.3,.5);P(creak(.6,60),16.0,.7);P(gasp(.4),16.68,.6)
    P(thud(42,.9),17.2,1.0);P(ding(63,1.2),17.7,.5);P(pop(420),17.9,.5);P(boom(.9),18.32,.9);[P(thud(50,.2),18.85+i*.22,.7) for i in range(8)];P(riser(.85),19.68,.8);P(ding(58,1.4),20.1,.6)
    P(whoosh(.3),20.72,.8);P(ding(70,1.2),20.85,.5);P(ding(65,1.4),21.05,.5);P(clank(.3,1500),21.75,.15);P(ding(60,1.6),22.72,.6);P(ding(67,1.4),23.05,.35);P(wind(1.1),23.8,.4);P(boom(.9),24.9,.5);P(ding(72,1.2),24.95,.4)
    P(pop(420),26.45,.5);P(pop(500),26.75,.5);steps(27.6,29.6,.33,.4);P(pop(560),28.65,.45);P(leafs(.9),29.7,.4);P(ding(79),29.72,.3)
    P(whoosh(.35),30.85,.8);bang(31.2,1.5);[P(wood(500,.12),31.35+i*.17,.7) for i in range(3)];P(ding(91,1),32.25,.5);P(tada(),32.05,.35)
    [P(whoosh(.25),33.05+i*.13,.4) for i in range(5)];[P(pop(700-70*i),33.1+i*.13,.4) for i in range(5)];P(pop(420),34.25,.5);P(ding(84,1),34.3,.5);P(horn(.5,220),35.15,.35)
    P(thud(75),36.25,.6);P(squeak(.2,420),36.27,.3);P(chirp(2),36.6,.4);P(ding(72,1.4),37.05,.35);P(ding(76,1.4),37.35,.35);P(ding(79,1.6),37.65,.4);P(ding(91,.7),38.6,.35);P(slurp(.45),39.75,.5)
    steps(40.25,41.2,.3,.35);P(chirp(2),40.5,.35);P(pop(420),41.25,.35);P(ding(67,1.2),41.72,.5);[P(tick(1300+250*(i%2)),41.8+i*.14,.45) for i in range(4)]
    M=[(3.7,'T'),(8.1,'L'),(13.7,'L'),(15.0,'S'),(18.8,'D'),(20.7,'S'),(26.0,'G'),(29.6,'T'),(36.1,'L'),(41.7,'G'),(99,'T')]
else:
    P(thud(70),0,.7);P(waves(1.4),0,.5);P(tada(),.5,.4);P(pop(480),.55,.5);P(boom(1.0),1.38,1.3);P(clank(.3,300),1.38,.4);P(pop(280,.18),2.35,.7)
    P(chirp(2),2.9,.35);P(whoosh(.8),3.95,.5);P(waves(1.2),5.2,.7);P(cricket(.4),5.85,.5);[P(wood(900,.05),5.85+i*.07,.4) for i in range(7)]
    P(thud(60),6.4,.6);[P(clank(.2,1500),7.45+i*.2417,.7) for i in range(4)];[P(thud(80,.2),7.45+i*.2417,.6) for i in range(4)]
    P(boom(1.2),8.43,1.0);[P(ding(50+i,.7),a,.5) for i,a in enumerate((8.43,8.74,9.2))];[P(thud(60),a,.9) for a in(9.51,)];P(pop(300),9.8,.5);P(tick(900),9.85,.5)
    P(laugh(.7),10.5,1.0);P(laugh(.9),11.0,.3);P(pop(420),11.2,.4);P(cricket(.55),12.05,.7);P(pop(250,.2),12.3,.5);P(whoosh(.2),12.72,.6);bang(12.98,.9);P(dig(),12.98,.8)
    P(ring(),13.55,.4);P(ding(91),13.6,.6);P(creak(.3,120),14.32,.5);P(slurp(.4),14.45,.4)
    P(riser(1.3),14.92,1.0);P(thud(42,.8),14.9,.8);P(thunder(1.4),16.25,1.5);P(growl(1.0),16.25,1.4);[P(clank(.12,900+90*(i%3)),16.3+i*.11,.3) for i in range(9)]
    P(rush(.9,200,2500),17.2,1.2);P(gulp(),17.95,.8);[P(squeak(.1,900+150*i),18.02+i*.14,.5) for i in range(4)];P(spl(.2),18.05,.6)
    P(cricket(.7),18.75,.5);P(whoosh(.2),19.85,.6);P(pop(520),19.98,.7);P(pop(440),20.6,.5);P(ding(76),20.62,.3)
    P(rush(3.2,120,1500),21.2,1.5);steps(21.27,23.4,.087,.65);P(squeak(.2,900),21.95,.4);P(thud(60),22.42,.6);P(gasp(.35),23.45,.7)
    P(boom(1.4),24.1,1.5);P(spl(.9),24.12,1.1);P(bub(.6,10),24.78,.6);P(rush(4.2,120,1700),25.2,1.4);P(growl(1.0),26.5,.8);P(riser(1.1),25.4,.5);[P(spl(.3),25.5+i*.31,.5) for i in range(7)]
    [P(thud(50,.2),27.4+i*.2,.7) for i in range(9)];P(pop(520),28.6,.5);P(waves(1.2),29.1,.7);P(ding(72,1.4),29.25,.6);P(drip() if 0 else gulp(),29.75,.4)
    P(clank(.5,300),30.18,.4);P(boom(.8),30.48,.8);P(rush(1.9,100,1500),31.4,1.8);P(boom(1.4),32.2,1.7);P(snap(),32.22,.9);P(creak(.6,70),32.3,.6)
    [P(clank(.2,1500),33.42+i*.262,.7) for i in range(4)];[P(thud(80,.2),33.42+i*.262,.6) for i in range(4)];P(ding(62,1.4),34.35,.4);P(whoosh(.6),35.1,.7);P(ding(79,1),35.5,.4)
    P(boom(.9),36.4,.9);P(rush(1.8,110,1500),36.15,1.8);P(boom(1.4),37.1,1.6);P(spl(.7),37.12,.9);P(waves(1.6),38.0,.5);P(tada(),39.15,.5);P(ding(91,1),39.2,.4);P(cheer(.9),39.7,.4)
    P(pop(620),40.65,.5);P(pop(480),41.36,.6);P(ding(84),41.38,.4);P(squeak(.2,500),41.75,.4);P(waves(.7),41.7,.4)
    M=[(2.8,'T'),(8.4,'L'),(10.45,'D'),(14.9,'L'),(16.25,'S'),(21.2,'D'),(29.2,'H'),(31.4,'G'),(33.3,'D'),(36.1,'G'),(37.9,'D'),(41.7,'L'),(99,'T')]
def mood(t): return next(m for e,m in M if t<e)
R=SRC[j:k]+SRC[k2:]
# G: gentle and slow, pads with sparse plucks
R=R.replace("m in'LH' else MIN","m in'LHG' else MIN").replace(".16 if m in 'LH' else .24",".16 if m in 'LH' else .3").replace("            if m in'LH': put","            if m=='G':\n                if k in(0,3,6): put(mu,pl(ch[k//3]+12,1.1),q,.3)\n                if k==0: put(mu,bs(root,.9),q,.35)\n                continue\n            if m in'LH': put")
exec(R)
