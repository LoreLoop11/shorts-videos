import numpy as np, json, wave, re
SR=48000; END=json.load(open('../vo16/t.json'))['dur']; N=int(SR*END); rs=np.random.RandomState(3)
w=wave.open('../vo16/vo.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; r0=w.getframerate()
vo=np.interp(np.arange(N)/SR*r0,np.arange(len(v)),v,right=0)
fx=np.zeros((N+SR*4,2)); mu=np.zeros((N+SR*4,2))
t_=lambda d:np.arange(int(d*SR))/SR
def put(b,x,t,g=1,p=0):
    i=int(max(0,t)*SR); x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*min(1,1-p); b[i:i+len(x),1]+=x*g*min(1,1+p)
def bp(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); F*=1/(1+(lo/np.maximum(f,1))**4)*1/(1+(f/hi)**4); return np.fft.irfft(F,len(x))
nz=lambda d:rs.randn(int(d*SR))
def whoosh(d=.3):
    t=t_(d); return (bp(nz(d),300,1400)*np.sin(np.pi*t/d)**2+bp(nz(d),1200,5000)*np.sin(np.pi*np.minimum(1,t/d)**1.6)**4*.7)*.9
def thud(f=70,d=.5): t=t_(d); return np.sin(2*np.pi*(f*t+f*.05*(1-np.exp(-t*30))))*np.exp(-t*9)+bp(nz(d),60,500)*np.exp(-t*22)*.8
def wood(f=420,d=.18): t=t_(d); return (np.sin(6.283*f*t)+.5*np.sin(6.283*f*2.4*t))*np.exp(-t*38)+bp(nz(d),500,2500)*np.exp(-t*70)*.7
def clank(d=.9,f=820): t=t_(d); return sum(a*np.sin(6.283*f*k*t)*np.exp(-t*q) for k,a,q in((1,.6,7),(1.51,.5,9),(2.31,.45,12),(3.17,.35,15),(4.6,.25,22)))+bp(nz(d),2000,8000)*np.exp(-t*60)
def snap(d=.4): t=t_(d); return bp(nz(d),500,7000)*np.exp(-t*38)*1.7+np.sin(6.283*(900*np.exp(-t*20)+80)*t)*np.exp(-t*14)*.5
def creak(d=.7,f=90):
    t=t_(d); ph=np.cumsum(f*(1+.5*np.sin(5*t)+.25*np.sin(17*t)))/SR; return bp(((ph%1)<.12)*1.-.12,350,2200)*np.sin(np.pi*t/d)
def twang(d=.8): t=t_(d); f=170+60*np.exp(-t*5); ph=6.283*np.cumsum(f*(1+.06*np.sin(6.283*24*t)*np.exp(-t*4)))/SR; return sum(np.sin(ph*k)/k for k in(1,2,3,5))*np.exp(-t*5)
def pop(f=520,d=.1): t=t_(d); return np.sin(6.283*(f*t+f*3*t*t))*np.exp(-t*35)
def riser(d): t=t_(d); return bp(nz(d),400,4000)*(t/d)**3*.8+np.sin(6.283*(110*t+90*t*t/d))*(t/d)**2*.35
def voicey(d,f0,fm,gate=None,vib=5):
    t=t_(d); ph=np.cumsum(f0*(1+.03*np.sin(6.283*vib*t)))/SR; s=((ph%1)-.5); y=sum(bp(s,f*.85,f*1.15)*a for f,a in fm); return y*(gate(t) if gate else 1)
def laugh(d=1.4):
    y=np.zeros(int(d*SR))
    for i in range(9):
        r=rs.uniform(4.2,5.6);o=rs.uniform(0,1); y+=voicey(d,rs.choice([130,150,175,230,260,290])*rs.uniform(.95,1.05),((720,1),(1150,.6),(2500,.2)),lambda t:np.maximum(0,np.sin(6.283*(r*t+o)))**1.5*np.minimum(1,t*8)*np.minimum(1,(d-t)*6))
    return y*.5
def gasp(d=.7): t=t_(d); return bp(nz(d),700,3000)*np.sin(np.pi*np.minimum(1,t/d)**.6)**2+bp(nz(d),300,900)*np.exp(-((t-.2)/.12)**2)*.5
def cheer(d=1.9):
    t=t_(d); e=np.minimum(1,t*7)*np.minimum(1,(d-t)*1.6); y=sum(voicey(d,rs.uniform(180,360),((800,1),(1300,.7),(2700,.3)),vib=rs.uniform(4,7)) for _ in range(9))*.3; cl=np.zeros(len(t))
    for _ in range(130):
        i=rs.randint(0,len(t)-1500); cl[i:i+1200]+=nz(.025)*np.exp(-np.arange(1200)/170.)*rs.uniform(.3,1)
    return (y+bp(cl,700,4500)*.55+bp(nz(d),500,2500)*.12)*e
def amb(d): t=t_(d); return bp(nz(d),200,900)*(.6+.4*np.sin(6.283*3.1*t)*np.sin(6.283*1.7*t))*np.minimum(1,np.minimum(t*4,(d-t)*4))

src=open('eng.js').read(); cuts=[(float(a),b=='1') for a,b in re.findall(r'^\[([\d.]+),([01]),t=>',src,re.M)]
assert len(cuts)==49,len(cuts)
for t,wh in cuts[1:]: put(fx,whoosh(.34 if wh else .2),t-.13,.5 if wh else .18,rs.uniform(-.4,.4))
def bub(d=.5,n=9,lo=260,hi=700):
    y=np.zeros(int((d+.2)*SR))
    for k in range(n):
        i=int(rs.uniform(0,d)*SR); f=rs.uniform(lo,hi); q=t_(.09); y[i:i+len(q)]+=np.sin(6.283*(f*q+f*4*q*q))*np.exp(-q*38)*np.minimum(1,q*400)*rs.uniform(.4,1)
    return y
def slurp(d=1.1): t=t_(d); return bp(nz(d),500,2600)*(.35+.65*np.maximum(0,np.sin(6.283*19*t+3*np.sin(6.283*2*t))))*np.minimum(1,np.minimum(t*9,(d-t)*9))*.9
def gulp(): t=t_(.17); return np.sin(6.283*np.cumsum(330*np.exp(-t*9)+90)/SR)*np.sin(np.pi*t/.17)**.7
def sizz(d=.7): t=t_(d); return bp(nz(d),2600,9000)*np.exp(-t*4.5)*np.minimum(1,t*60)
def ding(m=88,d=1.0): f=440*2**((m-69)/12); t=t_(d); return sum(a*np.sin(6.283*f*k*t)*np.exp(-t*q) for k,a,q in((1,.7,5),(2.76,.3,9),(5.4,.14,15)))
def oink(d=.24,f=95): t=t_(d); ph=np.cumsum(f*(1+.6*t/d))/SR; return (bp(((ph%1)-.5),400,1800)*1.6+bp(nz(d),500,2000)*.5*(ph%1))*np.sin(np.pi*t/d)
def drill(d=1.0): t=t_(d); ph=np.cumsum(120+60*t/d+14*np.sin(6.283*21*t))/SR; return (bp((ph%1)-.5,200,3200)+bp(nz(d),1200,5000)*.35)*np.minimum(1,np.minimum(t*12,(d-t)*12))
def growl(d=.7): t=t_(d); ph=np.cumsum(62+18*np.sin(6.283*3*t))/SR; return bp((ph%1)-.5,60,520)*(.6+.4*np.sin(6.283*13*t))*np.sin(np.pi*t/d)*2
def squeak(d=.25,f=1300): t=t_(d); return np.sin(6.283*np.cumsum(f*(1+.35*np.sin(np.pi*t/d)))/SR)*np.sin(np.pi*t/d)**.6*.5
def retch(d=.42): t=t_(d); return (voicey(d,105,((480,1),(900,.6),(2200,.2)),vib=17)*.5+bp(nz(d),300,1300)*.5)*np.sin(np.pi*t/d)**.8
def tada(): y=np.zeros(int(1.7*SR)); [y.__setitem__(slice(int(o*SR),int(o*SR)+len(ding(m,1.1))),y[int(o*SR):int(o*SR)+len(ding(m,1.1))]+ding(m,1.1)*.5) for o,m in((0,72),(.1,76),(.2,79),(.32,84))]; return y
P=lambda x,t,g=1,p=0:put(fx,x,t,g,p)
def cut(t0): c=min(cuts,key=lambda q:abs(q[0]-t0)); assert abs(c[0]-t0)<.12,(t0,c); return c[0]
def rush(d,lo=180,hi=1800): t=t_(d); return bp(nz(d),lo,hi)*(.75+.25*np.sin(6.283*2.3*t)*np.sin(6.283*.9*t))*np.minimum(1,np.minimum(t*8,(d-t)*8))
def spl(d=.6): t=t_(d); return bp(nz(d),350,4500)*np.exp(-t*7)*np.minimum(1,t*90)*1.3+thud(80,d)*.4
def wind(d): t=t_(d); return bp(nz(d),250,900)*(.55+.45*np.sin(6.283*.7*t))*np.minimum(1,np.minimum(t*4,(d-t)*4))
def dig(): t=t_(.3); return bp(nz(.3),700,5000)*np.exp(-((t-.06)/.05)**2)+wood(200,.3)*.4
def thunder(d=1.2): t=t_(d); return bp(nz(d),40,320)*np.exp(-t*2.6)*(1+.6*np.sin(6.283*9*t))*2.2+bp(nz(d),800,5000)*np.exp(-t*16)*.7
def boom(d=1.4): t=t_(d); return np.sin(6.283*np.cumsum(90*np.exp(-t*5)+34)/SR)*np.exp(-t*3)*1.2+bp(nz(d),60,2400)*np.exp(-t*5)
def chat(): t=t_(.5); return bp(nz(.5),1500,5000)*(np.sin(6.283*17*t)>.5)*np.exp(-t*2)
def bellt(m,t,g): P(ding(m),t,g)
def prop_(d,f=78): t=t_(d); ph=np.cumsum(f*(1+.02*np.sin(6.283*5*t)))/SR; return (bp((ph%1)-.5,60,900)*1.3+bp(nz(d),200,1500)*.35*(.6+.4*np.sin(6.283*f/3*t)))*np.minimum(1,np.minimum(t*9,(d-t)*9))
def flyby(d,f=92): t=t_(d); k=(t/d-.5)*2; ff=f*(1-.17*np.tanh(k*3)); ph=np.cumsum(ff)/SR; return (bp((ph%1)-.5,60,1400)*1.5+bp(nz(d),200,2200)*.5)*np.exp(-(k*1.5)**2)
def leafs(d=.35): t=t_(d); return bp(nz(d),1800,8000)*(.4+.6*np.abs(np.sin(6.283*14*t)))*np.sin(np.pi*t/d)*.9
def waves(d): t=t_(d); return bp(nz(d),150,1300)*(.5+.5*np.sin(6.283*.45*t))*np.minimum(1,np.minimum(t*4,(d-t)*4))
def horn(d=.9,f=110): t=t_(d); return sum(np.sin(6.283*f*k*t)/k for k in(1,2,3,4))*np.minimum(1,np.minimum(t*14,(d-t)*9))*.6
def engine(d,f=26): t=t_(d); return (bp(nz(d),50,420)*(.35+.65*np.maximum(0,np.sin(6.283*f/2*t))**2)*1.8)*np.minimum(1,np.minimum(t*6,(d-t)*6))
def cricket(d=.6): t=t_(d); return np.sin(6.283*4300*t)*(np.sin(6.283*26*t)>.1)*(np.sin(6.283*3.3*t)>0)*.35
def puffy(d=.3): t=t_(d); return bp(nz(d),400,3000)*np.exp(-t*16)
def hiss(d): t=t_(d); return bp(nz(d),3000,11000)*(.6+.4*np.sin(6.283*11*t))*np.minimum(1,np.minimum(t*14,(d-t)*20))
def tick(f=1500): t=t_(.07); return np.sin(6.283*f*t)*np.exp(-t*70)+bp(nz(.07),2000,8000)*np.exp(-t*140)*.7
def beep(f=1250,d=.11): t=t_(d); return (np.sin(6.283*f*t)+.3*np.sign(np.sin(6.283*f*t)))*np.minimum(1,np.minimum(t*300,(d-t)*150))*.5
def ring(): t=t_(.5); return (np.sin(6.283*1400*t)+np.sin(6.283*1760*t))*(np.sin(6.283*22*t)>0)*np.minimum(1,(.5-t)*12)*.35
def siren(d): t=t_(d); return np.sin(6.283*np.cumsum(820+300*np.sin(6.283*1.6*t))/SR)*np.minimum(1,np.minimum(t*9,(d-t)*9))*.5
def skid(d=.4): t=t_(d); return bp(((np.cumsum(780+90*np.sin(6.283*31*t))/SR)%1)-.5,600,4000)*np.sin(np.pi*t/d)**.5
def kiss(): t=t_(.16); return np.sin(6.283*np.cumsum(700+2600*t/.16)/SR)*np.exp(-((t-.09)/.03)**2)+bp(nz(.16),2000,7000)*np.exp(-((t-.12)/.012)**2)*.8
P(thud(70),0,.7);P(gasp(.4),.1,.3);P(squeak(.18,1000),.87,.6);P(pop(420),.9,.7);P(thud(60),.9,.5)
[P(beep(1100+i*40,.06),1.4+i*.116,.35) for i in range(10)];[P(wood(260+30*(i%2),.1),1.45+i*.143,.5) for i in range(8)];P(laugh(.8),1.55,.4)
P(engine(.5,30),2.55,.8);P(riser(.45),2.55,.8);P(boom(1.2),3.0,1.5);P(spl(.7),3.02,.9);P(gasp(.4),3.15,.5)
[P(wood(300+30*(i%2),.1),3.8+i*.24,.45) for i in range(3)];[P(whoosh(.16),4.55+i*.18,.35) for i in range(3)]
P(thud(70),5.2,.6);P(squeak(.15,900),5.5,.35);P(pop(300,.14),6.25,.5);P(wood(700,.06),6.42,.6);P(squeak(.14,1200),6.5,.3)
P(thud(55),6.78,.8);P(leafs(.4),6.85,.7);[P(leafs(.14),7.6+i*.1,.8) for i in range(4)];[P(pop(360+60*i),7.64+i*.1,.3) for i in range(4)]
P(cricket(.7),8.02,.6);P(slurp(.35),8.3,.35);P(thud(80),8.75,.5);P(wind(.6),8.75,.6);P(cricket(.5),8.85,.5)
P(ding(91),9.72,.7);P(ding(96,.6),9.86,.4);P(pop(500),10.52,.3);P(ding(84),10.9,.3);P(squeak(.12,1100),10.8,.25)
P(laugh(1.2),11.62,1.0);P(laugh(.8),11.75,.5,-.3);P(creak(.4,70),12.98,.3);P(thud(50,.6),13.28,.9);P(ding(70,1.0),13.3,.35)
P(thud(46,.7),13.87,1.0);[P(beep(900,.07),13.95+i*.28,.6) for i in range(3)]
[P(wood(300+30*(i%2),.1),14.8+i*.26,.45) for i in range(5)];P(squeak(.5,500),14.9,.2);P(whoosh(.9),15.95,.7);P(leafs(.5),16.5,.4)
P(riser(.75),17.22,.5);P(clank(.4,2200),18.0,1.1);P(tick(2200),18.0,1.6);P(beep(1300,.16),18.0+.04,.9)
for k in range(1,10): P(beep(1250 if k<7 else 1600,.1),18.0+k,.55 if k<7 else 1.0); P(tick(),18.0+k-.5,.4 if k<7 else .8)
[P(tick(1900),18.0+7+i*.25,.6) for i in range(12)]
P(thud(65),18.68,.9);P(squeak(.2,500),18.7,.4);P(skid(.4),18.78,.6);P(engine(1.4,32),18.8,.9)
P(pop(420),19.32,.6);P(ding(88),19.36,.4);P(waves(.75),20.1,.7);P(horn(.4,150),20.2,.4)
P(kiss(),21.05,1.2);[P(pop(500+90*i),21.22+i*.12,.4) for i in range(3)];P(engine(.9,32),20.8,.5)
P(ring(),21.74,.6);P(cheer(.5),22.2,.25);P(gasp(.4),22.98,.6)
P(wind(1.7),23.3,.7);[P(leafs(.16),23.55+i*.2,.6) for i in range(3)];P(thud(48,.6),23.32,.8);P(squeak(.3,380),24.45,.4);P(gulp(),24.7,.8)
P(hiss(3.0),25.0,1.1);P(riser(3.0),25.0,1.5);P(growl(.8),26.0,.5);P(gasp(.5),27.0,.7);[P(thud(52,.22),27.0+i*.17,.7+i*.08) for i in range(6)]
P(boom(1.9),28.0,2.4);P(thunder(),28.0,1.0);P(spl(.9),28.02,1.3);P(snap(),28.0,1.0);P(leafs(.9),28.25,.5)
P(spl(.3),28.64,.6);P(ding(60,1.0),28.68,.3);P(engine(.8,18),29.22,.8);P(puffy(),29.4,.6);P(puffy(),29.75,.6);P(cricket(.6),30.1,.4);P(squeak(.1,1500),30.95,.6);P(squeak(.1,1500),31.0,.3);P(thud(55),30.72,.8)
P(whoosh(.4),31.75,.6);P(pop(420),31.85,.5);[P(beep(1500,.06),32.5+i*.2,.5) for i in range(5)];P(pop(560),32.55,.6)
[P(wood(300+30*(i%2),.1),33.6+i*.26,.4) for i in range(5)];P(chat(),33.6,.5);P(ding(96,.5),33.95,.5)
[P(beep(1000+i*70,.06),34.82+i*.091,.6) for i in range(11)];P(riser(1.0),34.85,.7)
P(boom(1.2),35.88,1.6);P(spl(.7),35.9,1.1);[P(spl(.2),36.7+i*.1,.7,(-.4,.4)[i%2]) for i in range(5)]
P(leafs(.2),37.55,.6);P(thud(60),37.86,1.0);P(horn(.3,90),37.87,.5);[P(rush(.09,1500,7000),38.42+i*.1,1.0,(-.3,.3)[i%2]) for i in range(10)];P(bub(.9,14,400,1200),38.4,.6)
P(clank(.4,1900),39.55,.6);P(clank(.4,2100),39.85,.5);P(siren(1.7),39.6,.45);[P(wood(260+30*(i%2),.1),40.08+i*.1,.55) for i in range(7)]
P(pop(300,.16),40.85,.9);P(tada(),40.85,.4);P(spl(.3),40.85,.5)
P(whoosh(.5),41.6,.5);P(squeak(.16,1000),42.7,.4)

# music: warm plucks + bass + soft kit, 120 bpm, mood by section
def pl(m,d=.5): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.35*np.sin(12.566*f*t)*np.exp(-t*9)+.15*np.sin(18.85*f*t)*np.exp(-t*16))*np.exp(-t*6)*np.minimum(1,t*300)
def bs(m,d=.45): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t))*np.exp(-t*4)*np.minimum(1,t*200)
def pad(ms,d): t=t_(d); return sum(np.sin(6.283*440*2**((m-69)/12)*(1+q)*t) for m in ms for q in(-.002,.002))/len(ms)*np.minimum(1,np.minimum(t*3,(d-t)*3))
MIN=[(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(40,(56,59,64))]; MAJ=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
bt=.5; t=0; bar=0
def mood(t):
  return 'T' if t<2.95 else 'S' if t<3.7 else 'L' if t<8 else 'S' if t<9.3 else 'L' if t<12.9 else 'D' if t<14.7 else 'L' if t<15.9 else 'D' if t<18 else 'H' if t<23.2 else 'D' if t<25 else 'S' if t<28.6 else 'L' if t<31.6 else 'T' if t<34.8 else 'D' if t<35.8 else 'H' if t<41.5 else 'T'
while t<END:
    m=mood(t); root,ch=(MAJ if m in'LH' else MIN)[(bar)%4]
    if m!='S':
        put(mu,pad(ch,2.1),t,.16 if m in 'LH' else .24)
        for k in range(8):
            q=t+k*bt/2
            if q>=END or mood(q)!=m: continue
            if m in'LH': put(mu,pl(ch[(0,2,1,2,0,1,2,1)[k]]+12),q,.2 if k%2 else .28,(-.3,.3)[k%2])
            else: put(mu,pl(root+12,.2),q,.26)
            if k%4==0: put(mu,bs(root-0),q,.5); put(mu,thud(62,.25),q,.35 if m!='L' else .22)
            if k%4==2: put(mu,bp(nz(.12),1200,5000)*np.exp(-t_(.12)*45),q,.25 if m=='H' else .13)
            put(mu,bp(nz(.04),5000,10000)*np.exp(-t_(.04)*120),q,.12)
    t+=2; bar+=1
fx=fx[:N];mu=mu[:N]
mu=np.stack([bp(mu[:,i],50,4200) for i in(0,1)],1)
def rms(x): x=x[np.abs(x)>1e-4]; return np.sqrt((x**2).mean())
vo=vo/rms(vo)*10**(-17/20); mu=mu/rms(mu)*10**(-30.5/20)
k=int(.03*SR); env=np.sqrt(np.convolve(vo**2,np.ones(k)/k,'same')); duck=1-.5*np.clip(env/.08,0,1)
fx=fx*10**(-17/20)*.8*duck[:,None]
mix=vo[:,None]+mu*(1-.2*np.clip(env/.08,0,1))[:,None]+fx; mix=np.tanh(mix*1.15)/1.15
f=int(.01*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]
def out(n,x): o=wave.open(n,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());o.close()
out('mix.wav',mix);out('bed.wav',mu+fx); print(len(cuts),'cuts')
