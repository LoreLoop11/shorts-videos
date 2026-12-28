import numpy as np, json, wave, re
SR=48000; END=json.load(open('../vo13/t.json'))['dur']; N=int(SR*END); rs=np.random.RandomState(3)
w=wave.open('../vo13/vo.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; r0=w.getframerate()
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
assert len(cuts)==58,len(cuts)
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
P(rush(1.5),0,.35);P(wind(3),0,.25);P(gasp(.6),.1,.3);P(ding(91),.5,.25)
P(rush(1.55,150,3000),1.41,.8);P(spl(),1.5,.7);[P(spl(.35),1.75+i*.3,.35,(-.4,.4)[i%2]) for i in range(4)];P(squeak(.3,1200),1.9,.25)
P(pop(300),3.02,.3);P(squeak(.25,600),3.35,.2);P(wind(2.6),3.0,.2);P(riser(.8),3.9,.25);P(ding(91),4.75,.5);P(thud(55),4.73,.5)
P(amb(1.6),5.78,.3);P(thud(70),6.73,.9);P(clank(.4,500),6.73,.3)
P(rush(3.0,120,900),7.53,.4);P(bub(2.6,22,130,420),7.6,.4);P(whoosh(.4),9.75,.5);P(spl(),10.18,.9)
P(whoosh(.2),10.54,.5);P(spl(.7),10.73,1.1);P(clank(.5,900),10.73,.35);P(spl(.7),11.17,1.1);P(thud(60),11.17,.6);P(bub(.6,10,120,320),11.5,.8);P(retch(.35),11.95,.5)
P(rush(1.7,120,900),12.41,.45);P(bub(1.4,14,120,360),12.6,.5);P(pop(500),12.5,.3)
P(gulp(),14.3,.8);P(gulp(),14.48,.8);P(squeak(.3,500),14.68,.3);P(growl(.7),15.0,.7);P(retch(.3),15.5,.45);P(bub(.9,10,130,360),15.1,.5)
P(thunder(),16.29,1.1);P(thunder(),17.01,.9,.3);P(rush(1.4,300,6000),16.19,.6)
P(pop(500),17.7,.3);P(wood(500),18.0,.25);P(creak(.6,130),18.9,.2);P(whoosh(.6),18.9,.5);P(ding(86),19.5,.4);P(laugh(.85),19.85,.85);P(laugh(.7),20.0,.5,.3)
P(thud(60),20.7,1.1);P(whoosh(.6),20.72,.9);P(squeak(.45,900),20.75,.4)
P(ding(93),21.4,.3);P(clank(.3,2300),21.6,.15);P(bub(.5,10,260,700),22.98,.6);P(spl(.5),23.12,.6)
P(thud(48,.8),23.51,.9);P(riser(.7),23.6,.25);[P(dig(),24.5+i*.42,.8) for i in range(3)];P(thud(55),24.35,.4)
P(wood(300),25.53,.4);P(wind(.7),25.5,.35);P(whoosh(.3),26.2,.6);P(wood(300),26.22,.6);P(wind(.9),26.25,.35);P(creak(.5,60),26.6,.15)
P(rush(1.05,120,900),27.12,.5);P(squeak(.3,420),27.3,.3);P(squeak(.3,380),27.7,.3);P(laugh(1.05),28.18,.95);P(laugh(.8),28.35,.6,-.3)
P(ding(84),29.25,.4);P(pop(),29.3,.4);P(gulp(),29.75,.7);P(gasp(.6),30.12,.6);P(rush(1.75,150,1500),30.53,.45);[P(clank(.3,800+i*90),30.8+i*.32,.2,(-.4,.4)[i%2]) for i in range(4)]
P(thud(60),32.3,.6);P(pop(420),32.72,.5);P(clank(.4,500),32.72,.25)
P(wind(6.0),33.5,.7);P(riser(1.1),33.7,.3);P(pop(300,.12),34.3,.35);P(chat(),34.9,.45);P(chat(),35.2,.4);P(squeak(.1,1500),35.8,.25);P(squeak(.1,1500),35.9,.2)
[P(wood(240+40*(i%2)),36.2+i*.24,.35,(-.3,.3)[i%2]) for i in range(8)];P(ding(76),38.1,.35);P(gasp(.5),38.5,.3)
P(whoosh(.25),39.55,.6);P(wood(330,.3),39.68,1.2);P(clank(.7,1900),39.68,.5);P(ding(96,.5),39.9,.25)
[P(wood(300+i*30,.25),40.4+i*.13,.9,(-.4,0,.4)[i%3]) for i in range(6)];[P(clank(.5,1700+i*150),40.4+i*.26,.35) for i in range(3)];P(wind(.5),41.17,.5)
P(creak(.7,80),41.55,.8);P(snap(),41.6,.6);P(snap(),41.85,.8);P(rush(.7,300,4000),41.7,.5);P(riser(.7),42.3,.6);P(thud(50),42.3,.8)
P(boom(),43.0,1.5);P(snap(),43.0,1.0);P(rush(1.0,120,4000),43.0,1.0);P(cheer(.8),43.1,.35)
P(clank(1.0,300),43.8,.5);P(creak(1.1,70),44.1,.7);[P(clank(.3,600),44.15+i*.16,.25) for i in range(6)];P(rush(1.3,120,3500),44.2,.8)
P(rush(.9,200,1600),45.39,.5);P(squeak(.4,500),45.95,.35);P(pop(260,.2),46.22,.7);P(riser(.35),46.35,.5);P(rush(1.2,150,3500),46.63,.9);P(whoosh(.7),46.68,.9);P(thud(45,1.),46.66,1.0);P(tada(),46.75,.4)
P(pop(500),47.8,.4);P(pop(620),48.0,.4);[P(dig(),48.9+i*.34,.75) for i in range(8)];P(ding(84),49.5,.35);[P(pop(420-i*70),50.63+i*.18,.5) for i in range(3)]
P(rush(1.5,150,2600),51.7,.8);P(spl(),51.75,.6);P(cheer(1.0),52.1,.3);P(thud(44,1.2),53.13,.6);P(growl(1.0),53.2,.6);P(creak(.8,60),53.4,.4);P(ding(91),54.2,.4)
P(amb(1.3),54.6,.35);P(pop(400),54.9,.3);P(wood(260,.3),56.26,1.5);P(thud(80,.5),56.26,1.2);P(thud(42,1.),56.78,.9);P(squeak(.5,420),56.95,.35)
P(tada(),57.52,.4);[P(ding(88+i*2,.6),57.7+i*.2,.2) for i in range(4)];P(spl(.4),57.9,.35);P(spl(.4),58.3,.35);P(rush(1.3,300,2500),57.5,.3)
P(whoosh(.6),58.8,.8);P(thud(70),59.3,.6);P(thud(48,.8),61.33,1.0);P(ding(88),61.35,.5)
P(clank(.8,1500),62.05,.2);P(rush(2.6,200,2200),62.0,.4);P(ding(84),62.42,.4);P(pop(300),63.3,.4);P(tada(),63.7,.25)
[P(wood(240+40*(i%2)),64.7+i*.35,.3) for i in range(6)];P(wind(3.6),64.6,.3);P(rush(1.5),66.67,.35);P(ding(91),66.75,.3)
# music: warm plucks + bass + soft kit, 120 bpm, mood by section
def pl(m,d=.5): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.35*np.sin(12.566*f*t)*np.exp(-t*9)+.15*np.sin(18.85*f*t)*np.exp(-t*16))*np.exp(-t*6)*np.minimum(1,t*300)
def bs(m,d=.45): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t))*np.exp(-t*4)*np.minimum(1,t*200)
def pad(ms,d): t=t_(d); return sum(np.sin(6.283*440*2**((m-69)/12)*(1+q)*t) for m in ms for q in(-.002,.002))/len(ms)*np.minimum(1,np.minimum(t*3,(d-t)*3))
MIN=[(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(40,(56,59,64))]; MAJ=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
bt=.5; t=0; bar=0
def mood(t):
  return 'T' if t<5.76 else 'L' if t<14.9 else 'D' if t<17.65 else 'L' if t<23.5 else 'H' if t<25.5 else 'L' if t<32.3 else 'D' if t<33.6 else 'S' if t<34.8 else 'T' if t<43.0 else 'H' if t<47.7 else 'L' if t<51.6 else 'H' if t<54.5 else 'T' if t<57.5 else 'H' if t<64.6 else 'T'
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
