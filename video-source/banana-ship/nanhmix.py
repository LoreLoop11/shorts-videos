# nanamix.py: banana ship sound. Held music cues that change with the scene, few effects (each one is something you can see),
# one big swell when the whole ship goes, and silence right before the loop. Shares its instruments and balance with ballmix.py
S_=open('ballmix.py').read();i0=S_.index('# ---- music, by scene');i1=S_.index('# ---- effects');j0=S_.index('burn=lambda');j1=S_.index('if os.path.exists');k0=S_.index('# ---- a small room')
exec(S_[:i0].replace("'ball'","'nana'"));exec(S_[j0:j1])
# ---- music
mu_=A(1,'mush');c2=A(2)
tense(0,c2);light(c2,A(3),(64,None,67,71,None,69,None,None,66,None,64,None))
tense(A(3),A(4),1);smug(A(4),A(5))
light(A(5),A(6),(67,None,71,None,None,72,71,None,67,None,None,None))
build(A(6),A(6,'lands'));tense(A(6,'lands'),A(7),2);build(A(7),A(7,'floor'))
M_(stg(40,.95,420,.05),A(7,'floor'),-13);M_(gls(86,.95),A(7,'floor'),-19)
sh=A(8,'ship');tense(A(8),sh,0)
for j,m in enumerate((40,52,59,64,68,71)):M_(stg(m,A(9)-sh+.2,1900,.06,.5),sh,-15-j,(j-2.5)*.2)      # the big open chord on the ship
build(A(9),A(10),0);light(A(10),A(10,'one'),(64,None,67,None,None,66,None,None,64,None,None,None))
o1=A(10,'one');wh=A(10,'whole');tense(o1,A(10,'every'),2);build(A(10,'every'),wh)
for j,m in enumerate((35,47,54,59,63,66,71)):M_(stg(m,A(11)-wh+.1,2600,.05,.3),wh,-12-j*.8,(j-3)*.2)   # the whole ship goes
build(A(11),A(11,'throw'),2);M_(stg(47,1.5,800,.1),A(11,'throw'),-17);M_(gls(88,1.3),A(11,'throw'),-20)
smug(A(12),A(12,'until'));light(A(12,'until'),A(12,'hey'),(64,None,None,67,None,None,66,None));tense(A(12,'hey'),A(12,'this'),2);t3=A(12,'this');M_(stg(71,.55,2600,.03,.1),t3,-15);M_(stg(65,.55,2600,.03,.1),t3,-16);M_(stg(41,.55,500,.03,.1),t3,-13)
# ---- effects: only what you see
rum=lambda d,f=48:sum(np.sin(6.283*f*k*np.arange(int(d*SR))/SR)/k for k in(1,2,3))*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*2,(d-np.arange(int(d*SR))/SR)*4))
Q(rum(A(4)-.05,58),0,-27)                                   # the cooler room hums
# 1 he leaves it, the wave of ripening, mush
[Q(thud(64,.25),.13+k*.661,-13) or Q(ding(64,.3),.15+k*.661,-24) for k in range(3)];[Q(pop(340+30*k,.1),.35+.16*k,-25,.4) for k in range(7)]
sv_=A(1,'seven');Q(pop(460,.15),sv_-.03,-14);q_=sv_+.05;i_=0
while q_<mu_-.03:Q(tick(1000 if i_%2 else 1300),q_,-20+6*(q_-sv_)/(mu_-sv_),.1);q_+=.11-.06*(q_-sv_)/(mu_-sv_);i_+=1
Q(leafs(.25),A(1,'in')-.02,-18);W(A(1,'seven')+.15,-15,1.0);[Q(pop(300+40*i,.12),A(1,'seven')+.15+i*.13,-20,(-1)**i*.4) for i in range(8)];Q(spl(.5),mu_+.02,-11);Q(thud(50,.4),mu_+.02,-12);Q(spl(.35),mu_+.30,-17)
# 2 sleepers, pay, flashlight, sign
W(c2+.05,-18);[Q(ding(m,.6),A(2,'asleep')+i*.12,-21) for i,m in enumerate((76,72,67))];Q(ding(91,.7),A(2,'pay'),-16);Q(tick(900),A(2,'flashlight'),-14)
Q(clank(.6,500),A(3,'nothing')-.1,-17);Q(thud(55,.4),A(3,'nothing')-.1,-12);Q(creak(.35,90),A(3,'stays'),-22)
# 3 supper, yawns, bed
W(A(4),-17,.4);Q(slurp(.7),A(4,'eat')+.1,-18);yw=lambda d,f:voicey(d,f,((620,1),(1100,.6),(2400,.15)),vib=3)*np.sin(np.pi*t_(d)/d)**.7
Q(yw(.6,210),A(4,'yawns'),-19,.3);Q(yw(.6,170),A(4,'yawn'),-19,-.3);Q(thud(70,.3),A(4,'bed')+.02,-14);Q(creak(.4,85),A(4,'bed')+.05,-19)
# 4 smell
Q(ding(79,.6),A(5,'morning'),-19);Q(whoosh(.9),A(5,'smells')-.1,-19);Q(creak(.3,95),A(5,'smells')-.6,-21)
# 5 ladder, steps, heat, the beam
q=A(6,'down')+.18;W(q,-15,.5);[Q(clank(.25,700+60*(i%2)),q+.08+i*.22,-22) for i in range(4)];[Q(wood(110+12*(i%2),.1),A(6,'getting')+i*.36,-23,(-1)**i*.2) for i in range(7)]
g1=A(6,'getting');Q(wood(260,.12),g1-.10,-16);[Q(tick(700+70*i),g1+.1+i*.30,-22) for i in range(8)]
la=A(6,'lands');W(la,-16,.35);[Q(thud(52,.4),A(6,w)+.02,-11+i) for i,w in enumerate(('one','yellow','banana'))]
Q(leafs(.2),A(7,'grab'),-20);f0=A(7,'floor');Q(creak(1.1,48),f0-.05,-11);Q(boom(1.1),f0+.05,-8);[Q(wood(150+30*(i%4),.1),f0+.25+i*.09,-20,(-1)**i*.5) for i in range(9)];Q(whoosh(.5),f0+.35,-14)
# 6 the ship
W(sh-.1,-10,.9);Q(waves(A(9)-sh+.5),sh-.55,-17);Q(horn(1.25,82),sh+.06,-12);Q(horn(1.25,123),sh+.06,-16);Q(wood(260,.15),A(8,'land'),-17)
# 7 the banana bounces off
b=A(9,'flying');[Q(twang(.25),b+o,-15,p) for o,p in((-.03,-.5),(.34,.5),(.72,-.5))];g=A(9,'green')+.18;Q(leafs(.4),g,-13);Q(thud(62,.4),g,-12);F('j_run',A(9)+.1,-25,0,d=2.0);Q(creak(.8,55),A(9,'fast')-.5,-19)
# 8 gas, yawn, waking one after another
Q(ding(84,.6),A(10,'ripe'),-18);Q(hiss(1.3),A(10,'breathes'),-22);Q(yw(.5,200),A(10,'yawn'),-18)
Q(yw(.45,300),o1+.05,-18,-.3);Q(pop(420,.15),A(10,'goes'),-14);nx=A(10,'next');Q(pop(480,.15),nx,-14);Q(pop(560,.15),A(10,'every')-.35,-13)
ev=A(10,'every');[Q(pop(300+18*i,.1),ev+3.2*(i/24)**.7,-21+i*.25,(-1)**i*.5) for i in range(24)];Q(riser(wh-ev),ev,-15);Q(rum(wh-ev,44),ev,-15)
Q(boom(1.4),wh+.38,-5);Q(whoosh(.8),wh+.3,-9);Q(waves(A(11)-wh+.1),wh,-19);[Q(pop(500-20*i,.12),wh+.45+i*.07,-18,(-1)**i*.5) for i in range(10)]
# 9 dig, grab, throw
e0=A(11);[Q(leafs(.2),e0+.1+i*.21,-16,(-1)**i*.3) for i in range(8)];[Q(wood(190+25*(i%3),.1),e0+.2+i*.21,-20,(-1)**i*.4) for i in range(8)]
gr=A(11,'grab');Q(ding(91,.9),gr+.22,-13);F('j_run',gr+.35,-24,0,d=.6);Q(creak(.3,70),A(11,'throw')-.25,-17);Q(whoosh(.5),A(11,'right')+.05,-10);Q(spl(.4),A(11,'window')+.35,-21)
# 10 saved, the cook, silence
[Q(ding(m,.9),A(12,'did')+i*.07,-16) for i,m in enumerate((79,84,88))];W(A(12,'until')-.05,-15,.5);[Q(wood(120,.1),A(12,'cook')+i*.3,-21,-.3) for i in range(4)];Q(thud(46,.5),t3,-9);W(t3+.3,-14,.35)
# 11 the props that act out the narration
def coin(t,db,p=0,f=1):  # a coin landing: bright ring with a quick flutter
    T=np.arange(int(.5*SR))/SR;Q(sum(a*np.sin(6.283*2350*f*r*T)*np.exp(-T*q) for r,a,q in((1,.7,11),(1.51,.5,14),(2.36,.35,18)))*(1+.4*np.sin(6.283*31*T)*np.exp(-T*8)),t,db,p)
rn_=np.random.default_rng(4);pw=A(2,'pay')-.16;[coin(pw+.055*i+.42,-14-.2*i,(-1)**i*.5,.85+.3*rn_.random()) for i in range(18)];[coin(pw+.055*i+.79,-22,(-1)**i*.4,.9+.3*rn_.random()) for i in range(0,18,2)]
mb=A(4,'easiest')+.10;W(mb-.10,-17,.3);Q(boom(.9),mb,-8);Q(thud(58,.5),mb,-9);[coin(mb+.05+.045*i,-16,(-1)**i*.4,.85+.05*i) for i in range(7)];Q(creak(.35,80),mb+.05,-20);[coin(mb+.55+.07*i,-20,(-1)**i*.5,1+.04*i) for i in range(6)]
bw=A(5,'banana')-.06;W(bw+.05,-18,.25);[Q(ding(m,.7),bw+.16+i*.07,-13) for i,m in enumerate((76,80,83))];Q(hiss(1.0),bw+.2,-20)
sw=A(9,'got');W(sw+.05,-18,.25);Q(clank(.3,1500),sw+.22,-20);q=sw+.28;i=0
while q<A(10)-.05:Q(tick(1500 if i%2 else 1150),q,-13,.1);q+=.12;i+=1
te=A(10,'gas');wk=A(10,'wake');W(te+.02,-18,.25);[Q(tick(1000 if i%2 else 1300),te+.3+i*.2,-20) for i in range(int((wk-te-.4)/.2))]
d_=.72;T=np.arange(int(d_*SR))/SR;Q(sum(a*np.sin(6.283*f*T) for f,a in((2050,.6),(2590,.5),(3980,.25)))*(.35+.65*(np.sin(6.283*24*T)>0))*np.clip((d_-T)*9,0,1),wk-.12,-12)
c0=A(10,'every')+.30;c1=c0+1.2;e9=A(10,'heat')-.05
W(c0-.10,-18,.3);q=c0
while q<e9-.1:u=(q-c0)/(e9-c0);Q(tick(900+900*u),q,-21+5*u,.2);q+=.085-.04*u
Q(ding(91,.5),e9,-14);Q(thud(60,.4),e9,-12)
tc=A(12,'saved')+.02;W(tc-.06,-17,.3);Q(clank(.5,900),tc,-17);Q(thud(70,.3),tc,-13);[Q(ding(m,1.0),tc+.03+i*.08,-15) for i,m in enumerate((72,76,79,84))];W(A(12,'until')-.35,-19,.3)
# ---- a small room around everything, so nothing sounds pasted on
g_=np.random.default_rng(5);rn=int(1.1*SR);T_=np.arange(rn)/SR
def verb(x,w):
    o=np.zeros_like(x);n=len(x)+rn
    for c in(0,1):
        ir=bp(g_.standard_normal(rn),250,5200)*np.exp(-T_*5.5)*np.clip(T_/.012,0,1);ir/=np.sqrt((ir**2).sum());o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],n)*np.fft.rfft(ir,n),n)[:len(x)]
    return x+w*o
fx=verb(fx,.28);mu=verb(mu,.45)
# ---- balance
fx=fx[:N];mu=mu[:N];cut=int((A(12,'and')-.05)*SR);e=np.ones(N);f_=int(.12*SR);e[cut-f_:cut]=np.linspace(1,0,f_);e[cut:]=0;fx=fx*e[:,None];mu=mu*e[:,None]
Q2=whoosh(.32);fx2=np.zeros_like(fx)
k=min(len(Q2),N-int((DUR-.34)*SR));fx2[-k:]+=(Q2[:k]/np.abs(Q2).max()*10**(-24/20))[:,None];fx=fx+fx2       # the last camera rush back into the first frame
mu=np.stack([bp(mu[:,i],38,6500) for i in(0,1)],1)
rms=lambda x:np.sqrt((x[np.abs(x)>1e-4]**2).mean())
voN=np.abs(vo).max()>1e-4
bed=mu/rms(mu)*10**(-34.5/20)+fx*.50
if voN:
    v=vo/rms(vo)*10**(-17/20);v=v[:N]
    # effects step back while he talks, come forward in the pauses
    k=int(.03*SR);ev=np.sqrt(np.convolve(v**2,np.ones(k)/k,'same'));g=np.clip(ev/.07,0,1);kk=int(.10*SR);g=np.convolve(g,np.ones(kk)/kk,'same')
    bed=mu/rms(mu)*10**(-34.5/20)*(1-.15*g)[:,None]+fx*.50*(1-.50*g)[:,None];mix=v[:,None]+bed
else:mix=bed*10**(13/20)
# limiter: smooth gain, no crushed hits
L_=10**(-3.6/20);k=int(.008*SR);pk=np.abs(mix).max(1);pk=np.array([pk[i:i+k].max() for i in range(0,N,k)]);pk=np.maximum(pk,np.maximum(np.roll(pk,1),np.roll(pk,-1)));gn=np.minimum(1,L_/np.maximum(pk,1e-6))
for i in range(1,len(gn)):gn[i]=min(gn[i],gn[i-1]+.02)
for i in range(len(gn)-2,-1,-1):gn[i]=min(gn[i],gn[i+1]+.12)
mix=mix*np.interp(np.arange(N),np.arange(len(gn))*k+k/2,gn)[:,None];f=int(.01*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
def out(n,x):
    o=wave.open(n,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());o.close()
out('nanh_mix.wav',mix)
D=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('bed per 2s',' '.join('%d:%d'%(t,D(bed[t*SR:(t+2)*SR])) for t in range(0,int(DUR)-1,2)),'peak',np.abs(mix).max())
