import numpy as np, json, wave, re
SR=48000; WP=json.load(open('warp.json')); END=WP['end']; fw=lambda t:float(np.interp(t,[q[0] for q in WP['a']],[q[1] for q in WP['a']])) if t>0 else t; N=int(SR*END); rs=np.random.RandomState(3)
w=wave.open('../vo/vo.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; r0=w.getframerate()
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
src=open('engine.js').read(); cuts=[(float(a),b=='1') for a,b in re.findall(r'^\[([\d.]+),([01]),t=>',src,re.M)]
assert len(cuts)>=33,len(cuts)
for t,wh in cuts[1:]: put(fx,whoosh(.34 if wh else .2),fw(t)-.13,.5 if wh else .2,rs.uniform(-.4,.4))
P=lambda x,t,g=1,p=0:put(fx,x,fw(t),g,p)
P(thud(60),0,.5);P(amb(4),0,.25);P(whoosh(.35),1.35,.5);P(clank(.8,1500),2.3,.22);P(creak(.8),2.4,.4);P(thud(50),3.2,.5)
P(creak(1.1,70),4.7,.35);P(creak(.5,120),5.95,.4);P(snap(),6.5,.8);P(riser(.9),7.05,.35);P(thud(48,.9),7.97,1.1);P(wood(260),7.97,.8);P(gasp(),6.98,.3)
[P(wood(300+30*(i%2)),8.4+i*.242,.28) for i in range(5)];P(pop(300),9.98,.3)
[P(wood(700),10.85+i*.39,.35) for i in range(4)];P(pop(),12.42,.45);P(wood(200),12.52,.6);P(thud(80,.3),12.52,.5);P(pop(700),13.95,.25)
P(creak(1.1,60),16.2,.5);P(whoosh(.7),17.45,.4);P(thud(46,.8),18.11,1.);P(wood(230),18.11,.7)
P(amb(5.8),18.7,.55);P(creak(1.4,75),20.6,.35);P(gasp(),23.3,.3);P(thud(44,.9),24.95,.7);P(riser(1.4),24.9,.28);P(clank(1.0,1900),26.93,.3)
P(thud(60),27.42,.45);P(laugh(.85),28.62,.75);P(gasp(),29.4,.5);P(gasp(),30.1,.35);P(riser(1.35),31.2,.6);P(whoosh(.4),31.75,.9)
P(wood(330),32.62,1.1);P(snap(.5),32.62,1.25);P(thud(55),32.62,.9);P(whoosh(.8),33.2,.6);P(gasp(.8),33.25,.55);P(clank(1.1,620),34.1,.65);P(thud(42,1.),34.1,1.25);P(creak(.6),34.6,.3);P(pop(640),34.65,.4)
P(whoosh(.3),37.1,.4);P(pop(760),37.35,.3);P(cheer(2.1),38.4,.75)
P(creak(.9,60),41.85,.4);P(creak(1.2,95),43.4,.4);P(snap(),45.47,1.);P(twang(),46.1,.7);P(clank(1.2,560),46.28,.9);P(thud(55),46.28,.9);P(clank(.9,900),46.95,.4,-.4);P(clank(.9,980),48.5,.4,.4)
P(riser(1.6),49.8,.3);P(thud(48,.8),51.45,.6);P(creak(.9,70),51.7,.4)
P(clank(.9,2100),54.0,.2);P(amb(3),53.42,.35);[P(thud(50+i*5,.6),56.6+i*.13,.6) for i in range(3)];[P(thud(50+i*4,.6),57.55+i*.11,.5) for i in range(6)];P(riser(1.0),58.15,.4);P(whoosh(.5),59.0,.6)
# music: warm plucks + bass + soft kit, 120 bpm, mood by section
def pl(m,d=.5): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.35*np.sin(12.566*f*t)*np.exp(-t*9)+.15*np.sin(18.85*f*t)*np.exp(-t*16))*np.exp(-t*6)*np.minimum(1,t*300)
def bs(m,d=.45): f=440*2**((m-69)/12); t=t_(d); return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t))*np.exp(-t*4)*np.minimum(1,t*200)
def pad(ms,d): t=t_(d); return sum(np.sin(6.283*440*2**((m-69)/12)*(1+q)*t) for m in ms for q in(-.002,.002))/len(ms)*np.minimum(1,np.minimum(t*3,(d-t)*3))
MIN=[(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62)),(40,(56,59,64))]; MAJ=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
bt=.5; t=0; bar=0
def mood(t):
  t=float(np.interp(t,[q[1] for q in WP['a']],[q[0] for q in WP['a']])); return 'T' if t<4 else 'L' if t<24.6 else 'D' if t<34.1 else 'S' if t<36.9 else 'H' if t<39.6 else 'L' if t<49.5 else 'H' if t<59.1 else 'T'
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
