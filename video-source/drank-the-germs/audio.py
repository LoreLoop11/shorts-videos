import numpy as np, json, wave, re
SR=48000; END=json.load(open('../vo2/t.json'))['dur']; N=int(SR*END); rs=np.random.RandomState(3)
w=wave.open('../vo3/vo.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; r0=w.getframerate()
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
assert len(cuts)==53,len(cuts)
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
P(thud(60),0,.5);P(slurp(1.3),.05,.75);P(bub(1.2,14),.1,.4);P(gulp(),1.3,.6);P(gasp(),1.55,.55);P(pop(),1.6,.3);P(riser(.8),2.95,.3);P(ding(91),3.78,.5);P(thud(55),3.73,.5)
P(pop(300),4.4,.3);P(squeak(.3,700),5.2,.25);P(squeak(.3,900),5.6,.25)
P(clank(.8,1500),6.25,.14);P(growl(),6.5,.6);P(sizz(1.2),7.5,.6);P(thud(48,.8),7.5,.9);P(riser(.8),7.6,.25);P(pop(600),8.85,.25);P(wood(500),9.78,.4)
P(whoosh(.35),10.17,.6);P(clank(.5,2300),10.4,.3);P(thud(70,.3),10.42,.6);[P(wood(240),10.98+i*.285,.4) for i in range(3)]
P(pop(700),12.35,.35);P(bub(1.3,12),12.85,.4);P(ding(86),13.5,.4);[P(pop(420+i*90),14.39+i*.26,.6,(-.4,.4)[i%2]) for i in range(4)]
P(pop(),15.9,.3);P(ding(84),17.08,.4);P(thud(60,.4),17.05,.5);P(laugh(.9),17.85,.8);P(laugh(.8),18.3,.6,.3);P(whoosh(.5),18.78,.9);P(squeak(.4,900),18.8,.5);[P(thud(110,.2),18.9+i*.09,.5) for i in range(4)]
P(pop(300),19.4,.3);P(bub(1.1,16,150,480),20.9,.6);P(whoosh(.5),20.95,.5);P(sizz(.8),21.5,1.1);P(thud(55,.6),21.5,.7);P(bub(.5,12),21.55,.5)
P(oink(),22.3,.6);P(oink(.2,120),22.75,.5,.3);P(oink(),23.1,.7,-.3);P(oink(.2,130),23.55,.6,.3);[P(wood(620 if i%2 else 380),23.05+i*.3,.4) for i in range(4)];P(tada(),23.05,.35)
P(thud(48,.8),24.3,.9);P(thud(60,.5),24.88,1.);P(clank(.5,500),24.88,.4);P(pop(500),25.8,.25);P(pop(640),26.18,.25);P(riser(1.0),26.6,.4);P(thud(42,1.),27.65,1.2);P(ding(91),27.68,.4)
P(bub(1.2,10),28.6,.3);[P(squeak(.16,900+100*(i%2)),28.75+i*.26,.22) for i in range(4)];[P(clank(.35,1700+i*140),29.95+i*.24,.22) for i in range(5)];P(bub(1.1,12),29.95,.5)
[P(gulp(),31.35+i*.2,.95) for i in range(5)];P(slurp(.8),31.3,.3)
P(wood(300),32.3,.25);P(creak(.5,60),32.8,.12);P(whoosh(.3),33.1,.6);P(wood(300),33.12,.6);P(squeak(.3,500),33.7,.2);P(laugh(1.4),33.98,.95);P(laugh(1.1),34.3,.6,-.3)
P(riser(1.0),35.6,.35);P(growl(.9),36.2,1.1);P(bub(.7,9,120,320),36.3,.6);P(sizz(1.1),37.1,.3);P(gasp(),37.6,.6);P(squeak(.3,1100),37.62,.3)
[P(wood(280+30*(i%2)),38.42+i*.185,.4) for i in range(6)];P(retch(.3),38.9,.5);[P(retch(),39.55+i*.35,.95) for i in range(4)];P(bub(1.3,16,140,420),39.6,.7);P(thud(60),41.05,.7);P(tada(),41.1,.6);P(cheer(.95),41.1,.5)
P(squeak(.3,600),42.1,.3);P(creak(.8,130),42.2,.3);P(whoosh(.6),43.0,.9);P(bub(.6,9,120,300),43.0,.6);P(bub(.9,10),43.6,.4);P(thud(42,1.1),44.48,1.2);P(clank(.9,430),44.48,.45);P(growl(.9),44.5,.7);[P(squeak(.18,rs.uniform(900,1700)),45.35+i*.13,.28,rs.uniform(-.5,.5)) for i in range(10)]
P(bub(1.2,18,150,500),46.85,.6);P(sizz(1.0),46.9,.5);P(squeak(.3,1500),47.1,.4);P(riser(.7),48.0,.3);P(pop(260,.25),48.45,.7);P(ding(88),48.75,.35);[P(sizz(.25),49.9+i*.14,.5,rs.uniform(-.5,.5)) for i in range(9)];P(bub(1.2,10),49.8,.3);P(ding(93),51.2,.35);P(tada(),51.2,.25)
P(drill(1.0),52.15,.75);P(thud(55),52.15,.7);P(drill(1.2),53.1,.6);P(thud(46),53.1,.6);P(growl(),53.9,.5);P(sizz(1.4),54.5,1.2);P(bub(1.3,20,130,420),54.5,.7);P(whoosh(.9),54.5,.7);P(thud(42,1.1),55.3,.9)
P(whoosh(.4),56.45,.8);P(clank(.6,2300),56.85,.45);P(bp(nz(.4),2500,9000)*np.exp(-t_(.4)*12),56.85,.6);P(thud(46,.9),57.2,1.);P(riser(.8),57.3,.3);[P(thud(58,.6),58.55+i*.2,1.) for i in range(3)];[P(pop(300,.2),58.56+i*.2,.6) for i in range(3)];[P(squeak(.2,1500),58.5+i*.2,.35) for i in range(3)];P(tada(),59.4,.45)
[P(wood(300+30*(i%2)),60.1+i*.24,.3) for i in range(4)];P(ding(84),60.05,.4);P(gasp(.8),61.42,.6);P(cheer(2.3),62.1,.95);P(clank(1.1,1900),62.42,.35);P(tada(),62.4,.7);P(thud(55),62.4,.6)
P(whoosh(.5),63.4,.5);P(slurp(1.5),63.95,.55);P(bub(1.5,14),64.0,.35)
# music: warm plucks + bass + soft kit, 120 bpm, mood by section
def pl(m,d=.5): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.35*np.sin(12.566*f*t)*np.exp(-t*9)+.15*np.sin(18.85*f*t)*np.exp(-t*16))*np.exp(-t*6)*np.minimum(1,t*300)
def bs(m,d=.45): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t))*np.exp(-t*4)*np.minimum(1,t*200)
def pad(ms,d): t=t_(d); return sum(np.sin(6.283*440*2**((m-69)/12)*(1+q)*t) for m in ms for q in(-.002,.002))/len(ms)*np.minimum(1,np.minimum(t*3,(d-t)*3))
MIN=[(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(40,(56,59,64))]; MAJ=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
bt=.5; t=0; bar=0
def mood(t):
  return 'T' if t<6.2 else 'L' if t<27.4 else 'H' if t<32.3 else 'L' if t<35.6 else 'S' if t<36.9 else 'D' if t<41.0 else 'H' if t<42.0 else 'D' if t<48.0 else 'L' if t<52.0 else 'D' if t<56.0 else 'H'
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
out('mix3.wav',mix);out('bed3.wav',mu+fx); print(len(cuts),'cuts')
