import numpy as np, json, wave, re
SR=48000; END=json.load(open('../vo15/t.json'))['dur']; N=int(SR*END); rs=np.random.RandomState(3)
w=wave.open('../vo15/vo.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; r0=w.getframerate()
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
assert len(cuts)==65,len(cuts)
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
P(waves(1.9),0,.3);P(ding(91),.45,.25);P(leafs(),.1,.4);[P(wood(240,.12),.25+i*.4,.25) for i in range(4)];P(leafs(),1.35,.4)
P(pop(420),1.95,.3);P(amb(.7),1.9,.2);P(flyby(1.0),2.6,1.0);P(gasp(.5),2.75,.35)
P(leafs(.4),3.5,.9);P(pop(300,.14),3.62,.5);P(thud(55),3.62,.5);P(ding(88),4.1,.35)
P(squeak(.25,600),4.6,.2);[P(pop(360+90*(i%3)),5.17+i*.13,.3) for i in range(6)];P(leafs(.7),5.13,.5)
P(prop_(1.2),5.95,.7);P(thunder(),6.45,.7);P(prop_(1.15,95),7.12,.9);P(growl(.6),7.4,.3)
P(prop_(1.6,70),8.26,.3);P(squeak(.1,1500),8.45,.25);P(squeak(.1,1500),8.7,.25);P(ding(96,.4),9.2,.6);P(clank(.3,1500),9.2,.3)
P(engine(.85,14),9.87,.6);P(waves(.9),9.85,.35);P(bub(.5,9,300,800),10.05,.5)
P(squeak(.16,900),10.85,.3);P(pop(700,.12),11.1,1.0);P(puffy(),11.1,.4);P(pop(260,.2),11.42,.4)
P(waves(1.8),11.68,.35);P(squeak(.15,700),12.2,.25);P(squeak(.15,800),12.78,.25);P(cricket(.7),13.52,.5);P(bub(.4,4,200,400),13.7,.4);P(waves(.8),13.45,.3)
P(whoosh(.5),14.2,.6);P(ding(84),15.2,.4);P(pop(500),15.24,.4);[P(wood(500+i*24,.1),15.95+i*.06,.4) for i in range(10)];P(gulp(),16.8,.9)
P(pop(420),17.4,.25);P(leafs(.4),18.6,.9);P(ding(91),18.72,.4)
P(laugh(1.2),19.36,.95);P(laugh(.9),19.4,.6,-.3);P(laugh(.6),20.05,.7,.3)
P(thud(60),20.72,.8);P(clank(.5,500),20.72,.25);P(gulp(),21.95,.6)
P(whoosh(.6),22.3,.8);[P(wood(300+30*(i%2),.1),22.3+i*.08,.5) for i in range(10)];P(squeak(.4,1000),22.33,.3)
P(clank(.6,1900),23.62,.6);P(clank(.5,2100),23.7,.4,.3);P(cheer(.6),23.7,.3)
[P(wood(210,.25),24.46+i*.37,1.2) for i in range(2)];P(creak(.5,80),24.85,.7);P(leafs(.5),25.0,.8);P(thud(48,.6),25.33,1.1)
P(creak(.4,160),25.45,.4);P(leafs(.5),25.45,.6);P(squeak(.2,700),25.95,.3);[P(rush(.24,900,5000),26.42+i*.25,.6,(-.4,.4)[i%2]) for i in range(4)]
P(tada(),27.41,.45);P(leafs(.5),27.41,.7);P(waves(.9),27.41,.3)
P(thud(70),28.4,.9);P(leafs(.2),28.4,.4);P(flyby(1.36),28.72,1.3);P(gasp(.4),29.0,.3)
P(cricket(.7),30.12,.4);P(leafs(.25),30.15,.4);P(gasp(.5),30.88,.5);P(squeak(.6,300),31.1,.2);[P(thud(52,.25),30.95+i*.28,.7) for i in range(3)]
P(flyby(1.05,86),31.6,.9);P(ding(84),32.4,.3)
P(thud(70),32.85,.9);P(leafs(.2),32.85,.4);P(flyby(.8,100),33.18,1.1);P(ding(91),34.0,.35)
P(cheer(.95),34.24,.55);P(tada(),34.24,.3);[P(pop(360+90*(i%3)),34.3+i*.14,.25) for i in range(6)]
P(leafs(.9),35.2,.4);P(wind(1.2),35.16,.6);P(pop(200,.2),36.05,.6);P(ding(70,1.2),36.05,.3)
P(creak(.8,60),36.4,.5);P(leafs(.9),36.4,.6);P(riser(.9),36.4,.35);P(gasp(.5),36.9,.4);P(creak(.4,50),37.5,.5);P(squeak(.4,380),37.6,.25)
P(creak(.5,70),38.1,.5);P(snap(),38.42,.8);P(leafs(.4),38.45,.6);P(prop_(1.1,75),38.84,.5);P(squeak(.1,1500),39.3,.3);P(squeak(.1,1500),39.5,.3)
P(prop_(1.1,95),39.9,.6);P(pop(320,.2),40.2,.5)
[P(wood(230+30*(i%2),.12),41.05+i*.1,.45) for i in range(11)];P(leafs(1.1),41.02,.5);P(leafs(.4),42.35,.9);P(ding(88),42.45,.5)
P(thud(48,.8),43.26,.9);P(ding(69,1.2),43.3,.3);P(waves(1.2),44.49,.5);P(engine(1.1,18),44.49,.5);P(prop_(1.1,85),44.5,.4);P(ding(96,.4),45.0,.6)
P(whoosh(.6),45.7,.6);[P(wood(500+i*24,.1),46.27+i*.08,.35) for i in range(9)];P(pop(300,.2),46.75,.5)
P(waves(1.5),47.45,.5);P(engine(.8,18),47.45,.5);P(leafs(.3),48.4,.5);P(pop(260,.16),48.45,.4)
P(squeak(.35,500),49.2,.25);P(snap(),49.66,1.0);P(squeak(.2,1200),49.72,.4)
P(whoosh(.9),50.55,.5);P(ding(76,1.3),51.0,.3);P(cricket(.6),51.0,.35)
P(clank(.5,900),51.86,.8);P(ding(96,.5),51.95,.6);P(ding(96,.5),52.08,.5);P(engine(1.0,20),52.0,1.1);P(waves(.7),52.3,.4)
P(ding(84),52.96,.4);P(ding(88),53.08,.4);P(prop_(1.5,80),53.0,.5);P(waves(1.4),53.0,.3)
P(prop_(1.2,95),54.47,.6);P(pop(400),55.22,.35)
P(engine(1.3,18),55.69,.7);P(cricket(1.1),55.7,.4);[P(ding(76+i*3,.5),55.8+i*.35,.25) for i in range(3)]
P(whoosh(.7),56.95,.5);P(wind(1.8),56.95,.8);P(prop_(.7,80),58.05,.6)
P(clank(.5,900),59.1,.5);P(horn(.5),59.0,.4);P(engine(.75,30),59.25,1.5);P(rush(.75,200,4000),59.25,.9)
P(squeak(.2,800),60.0,.25);P(gasp(.4),60.48,.5);P(cheer(1.0),60.86,.7);P(tada(),60.86,.5);P(leafs(.4),60.8,.3)
P(horn(1.0),61.8,.6);P(waves(1.3),61.8,.4);P(cheer(1.0),63.12,.35);[P(ding(88+i*3,.6),63.2+i*.13,.3) for i in range(3)]
P(amb(1.3),64.28,.35);P(pop(400),64.65,.5);P(wood(300,.2),64.65,.7);P(chat(),65.0,.3)
P(waves(2.2),65.72,.3);P(leafs(),66.4,.4);[P(wood(240,.12),65.95+i*.4,.25) for i in range(5)];P(ding(91),67.6,.3)

# music: warm plucks + bass + soft kit, 120 bpm, mood by section
def pl(m,d=.5): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.35*np.sin(12.566*f*t)*np.exp(-t*9)+.15*np.sin(18.85*f*t)*np.exp(-t*16))*np.exp(-t*6)*np.minimum(1,t*300)
def bs(m,d=.45): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t))*np.exp(-t*4)*np.minimum(1,t*200)
def pad(ms,d): t=t_(d); return sum(np.sin(6.283*440*2**((m-69)/12)*(1+q)*t) for m in ms for q in(-.002,.002))/len(ms)*np.minimum(1,np.minimum(t*3,(d-t)*3))
MIN=[(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(40,(56,59,64))]; MAJ=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
bt=.5; t=0; bar=0
def mood(t):
  return 'T' if t<4.48 else 'L' if t<5.97 else 'T' if t<9.87 else 'L' if t<13.5 else 'S' if t<14.2 else 'L' if t<20.6 else 'T' if t<23.3 else 'H' if t<28.3 else 'D' if t<30.1 else 'S' if t<31.7 else 'L' if t<32.8 else 'D' if t<34.2 else 'H' if t<35.1 else 'S' if t<36.3 else 'D' if t<41 else 'H' if t<43.2 else 'T' if t<47.4 else 'L' if t<49 else 'S' if t<50.5 else 'T' if t<52.9 else 'L' if t<55.6 else 'T' if t<59.2 else 'H' if t<59.95 else 'S' if t<60.8 else 'H' if t<65.7 else 'T'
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
