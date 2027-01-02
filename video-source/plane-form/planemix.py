import re,json,os
# planemix.py: plane video sound. Alarm and dive for the crash, a cheeky tune for the calm officer, effects only for things you can see
S_=open('ballmix.py').read();i0=S_.index('# ---- music, by scene');i1=S_.index('# ---- effects');j0=S_.index('burn=lambda');j1=S_.index('if os.path.exists');ia=S_.index('def anvil');
exec(S_[:i0].replace("'ball'","'plane'"));exec(S_[ia:j1])
WD_=json.load(open('../vo_plane/t.json'))['words'];num=lambda n:next(t for w,t in WD_ if w.startswith(n))
rum=lambda d,f=48:sum(np.sin(6.283*f*k*np.arange(int(d*SR))/SR)/k for k in(1,2,3))*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*2,(d-np.arange(int(d*SR))/SR)*4))
def whine(d,f0,f1): # electric hoist, pitch follows the speed
    n=int(d*SR);T=np.arange(n)/SR;f=f0+(f1-f0)*np.clip(T/d,0,1)**.7;p=6.283*np.cumsum(f)/SR;return(np.sin(p)+.5*np.sin(2*p+.3*np.sin(6.283*6*T))+.25*np.sin(3.01*p))*np.minimum(1,np.minimum(T*5,(d-T)*6))
def bell(t,db,p=0): Q(ding(76,1.5),t,db,p);Q(ding(83,1.3),t+.02,db-5,p)
def screech(d): # brake shoe on steel
    n=int(d*SR);T=np.arange(n)/SR;g=np.random.default_rng(4).standard_normal(n);return(bp(g,1700,3600)*.8+.5*np.sin(6.283*(2300-500*T/d)*T+2*np.sin(6.283*31*T)))*np.minimum(1,T*40)*(1-T/d)**1.3
al=lambda d:(lambda T:np.sign(np.sin(6.283*np.where((T*2.7)%1<.5,880,700)*T))*.5*np.minimum(1,np.minimum(T*50,(d-T)*20)))(np.arange(int(d*SR))/SR)
# ---- music
pr=A(2);st=A(2,'stops');dr=A(2,'drops');ye=A(2,'yells');
def eng(d,f0=46,f1=46,sp=11): # propeller engine, pitch follows the speed
    n=int(d*SR);T=np.arange(n)/SR;f=f0+(f1-f0)*np.clip(T/d,0,1)**1.3;p=6.283*np.cumsum(f)/SR;g=np.random.default_rng(8).standard_normal(n)
    return(np.sin(p)+.7*np.sin(2*p)+.5*np.sin(3*p+.4)+.3*np.sin(5*p))*(1+.55*np.sin(p*sp/46))+.25*bp(g,120,700)
def fade(x,a=.05,b=.1): n=len(x);T=np.arange(n)/SR;return x*np.minimum(1,np.minimum(T/a,(n/SR-T)/b))
def dive(d,f0=620,f1=210): n=int(d*SR);T=np.arange(n)/SR;f=f0*(f1/f0)**(T/d);p=6.283*np.cumsum(f)/SR;return fade(np.sin(p+.4*np.sin(6.283*6*T))+.4*np.sin(2*p),.15,.2)
def scream(d,f,seed=1): # crowd voices made of buzzes, not a recording
    n=int(d*SR);T=np.arange(n)/SR;r=np.random.default_rng(seed);o=np.zeros(n)
    for k in range(4):
        fk=f*(1+.16*k)*(1+.03*np.sin(6.283*(5+r.random()*2)*T+k));p=6.283*np.cumsum(fk)/SR;b=sum(np.sin(h*p)/h for h in range(1,9));o+=bp(b,700,1250)+.5*bp(b,2300,3000)
    return fade(o,.05,.2)
ju=A(1,'just');fo=A(1,'form');of=A(3,'officer');hd=A(3,'handing');pa=A(3,'paperwork');c4=A(4);cm=A(4,'calm');so=A(4,'so');l5=A(5);pl=A(5,'plane');mo=A(5,'more');l6=A(6);br=A(6,'brain');th=A(6,'throws');ex=A(6,'except');on=A(6,'one');ge=A(6,'get');l7=A(7);lv=A(7,'levels');la=A(7,'lands');fa=A(7,'fake');l8=A(8);p8=A(8,'propeller');s8=A(8,'stops');d8=A(8,'drops');f8=A(8,'forms');bu=A(8,'but');nb=A(8,"nobody's");l9=A(9);wa=A(9,'warning');sb=A(9,'sick');it=A(9,'it')
# the chase cue, built the way the reference opens: a bright stab, then drums, a running bass and a quick lead. Notes are our own
B8=.265
def brs(m,d,cut=3200): # bright brass and string stab
    n=int(d*SR);T=np.arange(n)/SR;x=0
    for i,c in enumerate((-.004,0,.0045)):
        ph=np.cumsum(hz(m)*(1+c)*np.ones(n))/SR+i*.31;x=x+((ph%1)-.5)
    return(bp(x,90,cut)+.35*bp(x,1200,5200)*np.exp(-T*9))*np.clip(T/.012,0,1)*np.exp(-T*1.6)*np.clip((d-T)/.05,0,1)
def bas(m,d): # running bass
    n=int(d*SR);T=np.arange(n)/SR;f=hz(m);return np.tanh(1.8*(np.sin(6.283*f*T)+.6*np.sin(12.566*f*T)+.3*np.sin(18.85*f*T)))*np.clip(T/.006,0,1)*np.exp(-T*2.2)*np.clip((d-T)/.03,0,1)
def drm(d=.34,f0=150,f1=48): # deep drum
    n=int(d*SR);T=np.arange(n)/SR;return np.sin(6.283*np.cumsum(f1+(f0-f1)*np.exp(-T*32))/SR)*np.exp(-T*9)+.25*bp(np.random.default_rng(2).standard_normal(n),900,4000)*np.exp(-T*60)
def snr(d=.18): n=int(d*SR);T=np.arange(n)/SR;return bp(np.random.default_rng(6).standard_normal(n),700,7000)*np.exp(-T*22)+.5*np.sin(6.283*190*T)*np.exp(-T*26)
def hat(d=.05): n=int(d*SR);T=np.arange(n)/SR;return bp(np.random.default_rng(7).standard_normal(n),5000,11000)*np.exp(-T*70)
BA=(40,40,52,40,43,40,47,46, 45,45,57,45,48,45,52,51, 41,41,53,41,45,41,48,47, 47,47,59,47,51,47,54,55)
LD=(76,None,79,78,76,None,83,None, 81,None,84,83,81,79,81,None, 77,None,81,80,77,None,84,None, 83,84,83,87,83,None,90,None)
CH=((64,67,71),(64,69,72),(65,69,72),(63,66,71))
def chase(t0,t1,k=0,lead=1,st=0):
    q=t0;i=st
    while q<t1-.06:
        d=min(B8,t1-q);M_(bas(BA[i%32],d*.96),q,-3+k)
        if i%4==0 or i%8==3 or i%16==14:M_(drm(),q,0+k)
        if i%4==2:M_(snr(),q,-6+k)
        M_(hat(),q,-15+k,.3);M_(hat(),q+B8/2,-19+k,-.3)
        c=CH[(i//8)%4]
        for h in(0,.5):M_(brs(c[(i+int(h*2))%3],B8*.42,2200),q+h*B8,-10.5+k,-.35)          # chopping strings in sixteenths
        m=LD[i%32]
        if lead and m:M_(brs(m,B8*(1.9 if LD[(i+1)%32] is None else .95)),q,-5+k,.2);M_(stg(m-12,B8*(1.9 if LD[(i+1)%32] is None else .95),2600,.01,.05),q,-9+k,.35)
        q+=B8;i+=1
    return i
def stab(t,ms=(40,52,64,67,71,76),d=.5,k=0):
    for j,m in enumerate(ms):M_(brs(m,d,4200),t,-4+k-j*.5,(j-2.5)*.2)
    M_(drm(.6,170,38),t,1+k)
def hang(t0,t1,m=82,k=0): # one long note over a low drone while everything holds its breath
    d=t1-t0;M_(stg(29,d+.1,500,.02,.1),t0,-3+k);M_(stg(41,d+.1,700,.02,.1),t0,-7+k);M_(brs(m,.3),t0,-8+k);M_(gls(m,d+.1),t0,-7+k,.2);M_(stg(m,d+.1,3800,.05,.1),t0,-10+k,-.2)
    q=t0;n=0
    while q<t1-.1:M_(stg(53+(n%2),.10,2600,.005,.03),q,-13+k+min(6,n*.35),(-1)**n*.4);q+=.1325;n+=1       # shivering strings, growing
stab(0,(40,52,64,67,71,76,83),.34);n_=chase(.30,st+.30);stab(st+.30,(29,41,53,56,60,65));hang(st+.42,dr,80);stab(dr,(28,40,58,64,70,76));hang(dr+.14,ye,83);chase(ye,A(3),1,0,n_)
stab(A(3),(40,52,64,67,71,76),.4);chase(A(3)+B8,of-.1,0);chase(of-.1,pa-.1,-6,0);smug(pa-.1,c4);light(c4,cm+.26,(64,None,67,None,71,None,69,None));light(so,l5,(67,None,71,72,None,71,67,None,66,None,64,None));smug(l5,mo);tense(mo,l6,2)
tense(l6,br,2);M_(gls(88,.8),br,-18);build(br,on,2);M_(stg(40,.9,500,.02),on,-12);tense(on+.1,ge,0);build(ge-.1,l7,3)
for j,m in enumerate((52,59,64,68,71)):M_(stg(m,la-lv+.3,2200,.25,.4),lv,-13-j*.8,(j-3)*.2)
M_(stg(40,1.0,700,.02),la,-12);light(la+.3,fa,(64,None,67,None,71,None,None,None))
for j,m in enumerate((64,68,71,76)):M_(piz(m),fa+.02+j*.06,-15)
smug(l8,p8-.1);chase(p8-.1,s8,-4);stab(s8,(29,41,53,56,60,65),.4,-3);hang(s8+.1,d8,80,-4);chase(d8,f8-.15,-3,1,8);smug(f8-.15,l9);light(l9,wa,(64,None,67,71,None,69,None,None));tense(wa,it,1);build(it,DUR-.08,2)
# ---- effects
Q(fade(eng(ju+.2,52,52),.01,.4),0,-27);rush(0,ju,.35,-31,2000);Q(scream(1.1,520,3),.0,-20,-.2);Q(pop(300,.16),.10,-15);Q(pop(300,.16),ju+.45,-15);[Q(tick(900),ju+.5+i*.22,-22) for i in range(5)];W(1.0,-13,.8);W(ju-.25,-13,.7);[Q(creak(.3,90),x,-21) for x in(.5,1.6,2.9,3.6)]
Q(fade(eng(fo+.3-ju,52,48),.3,.1),ju,-25);Q(fade(eng(st+.3-pr,50,15,9),.05,.03),pr,-13);[Q(boom(.35),x,-13) for x in(pr+.35,st,st+.16)];Q(clank(.6,300),st+.30,-7);Q(thud(46,.5),st+.30,-8);Q(hiss(.6),st+.34,-18)
Q(dive(A(3)-dr,700,260),dr,-22);rush(dr,A(3),.8,-25,2600);Q(boom(1.0),dr+.1,-9);W(dr+.5,-9,.8);Q(al(A(3)-ye),ye,-24)
t0=A(3);Q(dive(c4-t0,420,200),t0,-27);rush(t0,c4,.5,-32,1800);Q(scream(of-t0+.3,470,1),t0,-15,-.4);Q(scream(of-t0+.3,610,2),t0+.05,-17,.4);Q(scream(c4-of-.3,500,4),of+.3,-27,-.3);Q(al(c4-t0-.1),t0+.05,-26);[Q(clank(.2,700+90*i),t0+.3+.55*i,-20,(-1)**i*.5) for i in range(5)]
[Q(wood(125+18*(i%2),.1),of-.1+i*.33,-13) for i in range(int((pa-of)/.33)+1)];W(pa-.1,-11,.5);Q(ding(83,1.0),pa+.05,-13)
W(c4,-12,.4);[Q(pop(900+120*(i%3),.04),c4+.15+.19*i,-24) for i in range(6)];Q(clank(.25,1500),cm+.26,-7,.4);Q(ding(91,.5),cm+.26,-13,.4);Q(scream(.55,640,6),cm+.34,-13);W(cm+.4,-12,.3);[Q(pop(700+90*i,.05),cm+.45+.045*i,-21,(-1)**i*.5) for i in range(10)]
W(so,-11,.4);F('j_sea',so,-40,0,d=3.4,fi=.2,fo=.3);[Q(hiss(.09),so+.3+i*.21,-26,(-1)**i*.3) for i in range(15)];[Q(gls(98+i%3,.12),so+.2+i*.37,-27,.5) for i in range(7)];[Q(tick(1100),A(4,'sitting')+i*.25,-20) for i in range(6)]
Q(thud(52,.4),l5+.02,-6,-.4);Q(wood(150,.2),l5+.02,-9,-.4);[Q(ding(84+2*i,.35),l5+.14+.13*i,-16,-.4) for i in range(4)];Q(thud(48,.4),pl-.05,-6,.4);Q(wood(140,.2),pl-.05,-9,.4);Q(pop(300,.16),mo-.05,-15)
for i in range(4):Q(bp(np.sign(np.sin(6.283*(150-8*i)*np.arange(int(.12*SR))/SR)),80,1400),mo-.05+.13*i,-13,.3)
W(mo+.1,-15,.5)
Q(al(l7-l6),l6,-30);rush(l6,l7,.4,-27,1500);[Q(thud(58,.12),l6+.05+i*.31,-13) or Q(thud(50,.14),l6+.16+i*.31,-15) for i in range(int((br-l6)/.31))];Q(pop(180,.25),br,-7);Q(clank(.5,520),br+.01,-11);W(br+.1,-11,.4)
[Q(pop(360+70*(i%6),.10),th-.05+i*(ex-th+.1)/14,-14,(-1)**i*.4) for i in range(14)];Q(al(.25),th+.1,-20);W(th+.2,-12,.5);Q(hum(ge-on+.5,52),on-.12,-20);Q(boom(.8),on-.10,-9);Q(ding(64,.9),on-.1,-13);Q(scream(.55,560,9),ge,-22)
Q(dive(A(7,'out')-l7,300,620),l7,-20);rush(l7,la,.5,-18,2000);[Q(boom(.3),lv-.25+.12*i,-14) for i in range(3)];Q(fade(eng(la-lv+.6,16,50),.05,.3),lv-.2,-14);W(A(7,'out'),-11,.6)
Q(screech(.45),la+.06,-10);Q(thud(48,.4),la+.06,-7);Q(squeak(.25,900),la+.08,-16);rush(la,A(7,'the',0) if A(7,'the',0)>la else la+.5,.4,-18,1400)
Q(pop(300,.16),fa-.05,-13);[Q(ding(m,.9),fa+.04+.05*i,-15) for i,m in enumerate((76,80,83))]
Q(fade(eng(p8-l8,44,44),.1,.1),l8,-27);W(l8,-12,.4);[Q(wood(125+18*(i%2),.1),l8+.1+i*.33,-15) for i in range(5)];Q(fade(eng(s8-p8+.16,46,15,9),.05,.03),p8-.16,-14);Q(clank(.6,300),s8,-8);Q(thud(46,.5),s8,-9);Q(dive(f8-d8,640,300),d8,-18);rush(d8,f8,.7,-14,2600);W(d8+.3,-10,.6)
rush(f8,wa,.35,-28,1500);Q(al(l9-f8),f8,-34);W(f8,-12,.35);Q(hiss(.16),bu+.05,-18,.4);Q(hiss(.14),bu+.42,-20,.4);Q(squeak(.18,600),nb+.1,-18);[Q(tick(700),nb+.1+.3*i,-20) for i in range(3)];F('j_sea',nb+.3,-60,0,d=.3,fi=.05,fo=.05)
W(l9+.1,-15,.4);fi9=A(9,'first');Q(hiss(.28),fi9-.1,-14);Q(hiss(.2),fi9+.18,-17);Q(pop(420,.1),fi9+.26,-17);Q(ding(79,.9),wa+.02,-13);Q(ding(86,.8),wa+.1,-16);W(it+.25,-10,.6);rush(it+.1,DUR-.05,.6,-16,2600)
sb0=A(9,'guy')+.15;Q(pop(380,.16),sb0+.03,-13);Q(clank(.05,1900),sb0+1.25,-13);Q(pop(620,.08),sb0+1.25,-13);Q(ding(88,.9),sb0+1.30,-12);Q(ding(95,.7),sb0+1.38,-15)   # subscribe button
# ---- a small room around everything, so nothing sounds pasted on
g_=np.random.default_rng(5);rn=int(1.1*SR);T_=np.arange(rn)/SR
def verb(x,w):
    o=np.zeros_like(x);n=len(x)+rn
    for c in(0,1):
        ir=bp(g_.standard_normal(rn),250,5200)*np.exp(-T_*5.5)*np.clip(T_/.012,0,1);ir/=np.sqrt((ir**2).sum());o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],n)*np.fft.rfft(ir,n),n)[:len(x)]
    return x+w*o
fx=verb(fx,.28);mu=verb(mu,.45)
# ---- balance
fx=fx[:N];mu=mu[:N];cut=int((DUR-.10)*SR);e=np.ones(N);f_=int(.12*SR);e[cut-f_:cut]=np.linspace(1,0,f_);e[cut:]=0;fx=fx*e[:,None];mu=mu*e[:,None]
Q2=whoosh(.32);fx2=np.zeros_like(fx)
k=min(len(Q2),N-int((DUR-.34)*SR));fx2[-k:]+=(Q2[:k]/np.abs(Q2).max()*10**(-24/20))[:,None];fx=fx+fx2       # the last camera rush back into the first frame
mu=np.stack([bp(mu[:,i],38,6500) for i in(0,1)],1)
rms=lambda x:np.sqrt((x[np.abs(x)>1e-4]**2).mean())
voN=np.abs(vo).max()>1e-4
# the chase parts sit about ten decibels under the voice, as in the reference; the rest stays where it was
ms=np.zeros(N)
for x0,x1 in((0,of),(p8-.1,f8-.15)):ms[int(x0*SR):int(x1*SR)]=1
on_=ms>0;g1=10**(-34.5/20)/rms(mu[~on_]);g2=10**(-25.5/20)/rms(mu[:int(4*SR)]);lv_=np.where(np.arange(N)/SR<pr,1.1,-3.5);g2=g2*10**(-(2.0-lv_)/20);fx=fx*np.where(on_&(np.arange(N)/SR>pr),.66,1)[:,None];ww=int(.06*SR);gw=np.convolve(np.where(on_,g2,g1),np.ones(ww)/ww,'same');gw[:ww]=g2[0];gw[-ww:]=g1;MU=mu*gw[:,None]
bed=MU+fx*.50
if voN:
    v=vo/rms(vo)*10**(-17/20);v=v[:N]
    # effects step back while he talks, come forward in the pauses
    k=int(.03*SR);ev=np.sqrt(np.convolve(v**2,np.ones(k)/k,'same'));g=np.clip(ev/.07,0,1);kk=int(.10*SR);g=np.convolve(g,np.ones(kk)/kk,'same')
    bed=MU*(1-.15*g)[:,None]+fx*.50*(1-.50*g)[:,None];mix=v[:,None]+bed
else:mix=bed*10**(13/20)
# limiter: smooth gain, no crushed hits
L_=10**(-3.6/20);k=int(.008*SR);pk=np.abs(mix).max(1);pk=np.array([pk[i:i+k].max() for i in range(0,N,k)]);pk=np.maximum(pk,np.maximum(np.roll(pk,1),np.roll(pk,-1)));gn=np.minimum(1,L_/np.maximum(pk,1e-6))
for i in range(1,len(gn)):gn[i]=min(gn[i],gn[i-1]+.02)
for i in range(len(gn)-2,-1,-1):gn[i]=min(gn[i],gn[i+1]+.12)
mix=mix*np.interp(np.arange(N),np.arange(len(gn))*k+k/2,gn)[:,None];f=int(.01*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
def out(n,x):
    o=wave.open(n,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());o.close()
out('plane_mix.wav',mix);out('plane_bed.wav',bed)
D=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('bed per 2s',' '.join('%d:%d'%(t,D(bed[t*SR:(t+2)*SR])) for t in range(0,int(DUR)-1,2)),'peak',np.abs(mix).max())
