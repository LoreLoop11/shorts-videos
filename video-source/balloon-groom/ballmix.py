# ballmix.py: balloon video sound, laid out like the reference: held music cues with no drum beat that change with the scene,
# few effects (each one is something you can see), one big swell at the climax, and silence right before the loop
import sys,os
sys.argv=['mix.py','ball'];P0=open('mix.py').read();exec(P0[:P0.index("if NM=='pit'")])
END=DUR;N=int(DUR*SR);fx=np.zeros((N+SR*6,2));mu=np.zeros((N+SR*6,2));A=a_
hz=lambda m:440*2**((m-69)/12)
def stg(m,d,cut=1500,att=.25,rel=.35):
    """bowed strings: four slightly detuned saws, dark"""
    n=int(d*SR);T=np.arange(n)/SR;x=0
    for i,c in enumerate((-.0045,-.0015,.002,.005)):
        ph=np.cumsum(hz(m)*(1+c)*(1+.0025*np.sin(6.283*(4.6+.3*i)*T+i)))/SR+i*.27;x=x+((ph%1)-.5)
    x=bp(x,45,cut);return x/(np.abs(x).max()+1e-6)*np.clip(T/att,0,1)*np.clip((d-T)/rel,0,1)
def gls(m,d):
    """thin glassy high note"""
    n=int(d*SR);T=np.arange(n)/SR;f=hz(m);return(np.sin(6.283*f*T+.5*np.sin(6.283*5*T))+.3*np.sin(6.283*2*f*T)+.12*np.sin(6.283*3*f*T))*np.clip(T/.12,0,1)*np.clip((d-T)/.3,0,1)
def piz(m,d=.5):
    n=int(d*SR);T=np.arange(n)/SR;f=hz(m);return sum(np.sin(6.283*f*k*T)*np.exp(-T*(7+4*k))/k for k in range(1,7))*np.clip(T/.004,0,1)
def M_(x,t,db,p=0):put(mu,x/(np.abs(x).max()+1e-6)*10**(db/20),t,1,p)
def tense(t0,t1,hi=0):
    """held low note, held middle, one high note leaning up a half step and back"""
    d=t1-t0+.25;M_(stg(40,d,500,.3),t0,-15);M_(stg(47,d,900,.4),t0,-21,-.3);M_(stg(55,d,1200,.5),t0,-23,.3)
    q=t0;i=0;L_=(1.25,.7,1.05,.55,1.4)
    while q<t1-.2:
        l=min(L_[i%5],t1-q);M_(gls((83,84,83,86,84)[i%5]+hi,l+.25),q,-21,.15);M_(stg((71,72,71,74,72)[i%5]+hi,l+.25,2400,.1),q,-25,-.2);q+=l;i+=1
def light(t0,t1,seq=(64,None,67,71,None,69,None,None,66,None,64,None)):
    """sneaky comedy: a thin held note and a few plucks, lots of room"""
    d=t1-t0+.2;M_(gls(76,d),t0,-24,.3);M_(stg(52,d,700,.5),t0,-19.5,-.2);M_(stg(59,d,1000,.6),t0,-22,.2);q=t0+.1;i=0
    while q<t1-.25:
        m=seq[i%len(seq)]
        if m:M_(piz(m),q,-13.5,.3*(-1)**i)
        if i%6==0:M_(piz(40,.8),q,-13)
        q+=.36;i+=1
def build(t0,t1,hi=0):
    """the same bow stroke again and again, a step higher each time, getting louder"""
    n=max(4,int((t1-t0)/.5));s=(t1-t0)/n
    M_(stg(40,t1-t0+.2,600,.4),t0,-16)
    for i in range(n):
        u=i/(n-1);M_(stg(59+(0,0,1,1,3,3,5,5,6,7)[int(u*9)],s*.95,1300+1500*u,.05,.15),t0+i*s,-22+8*u,-.2);M_(stg(52+(0,0,1,1,3,3,5,5,6,7)[int(u*9)],s*.95,900+900*u,.05,.15),t0+i*s,-21+7*u,.2)
def smug(t0,t1):
    """warm cue with one soft deep hit every two seconds"""
    q=t0;i=0
    while q<t1-.2:
        l=min(2.0,t1-q);ch=((60,64,67,71),(57,60,64,67))[i%2]
        for j,m in enumerate(ch):M_(stg(m,l+.3,1500,.3),q,-24,(j-1.5)*.25)
        M_(boom(.9),q+.02,-17);M_(piz(ch[i%3]+12,.7),q+.5,-19,.2);M_(piz(ch[(i+1)%3]+12,.7),q+1.25,-21,-.2);q+=2.0;i+=1
# ---- music, by scene
c1=A(4);c2=A(5,'and');c3=A(6);c4=A(7,'somebody');c5=A(8);c6=A(9);c7=A(10);c8=A(11)
tense(0,c1);light(c1,c2);tense(c3,A(6,'look'),0);light(A(6,'look'),A(6,'eats'),(67,None,71,None,None,72,71,None,67,None,None,None))
tense(A(7),c4,1);light(c4,c5,(64,67,None,71,None,None,69,66,None,None,None,None))
yp=A(8,'yep');build(c5,yp);tense(yp,c6,3)
# climax: run, jump, two shoes, and the wait
L0=A(9);ho=A(10)
build(L0,L0+1.3);M_(stg(40,ho-L0-1.2,420,.2),L0+1.25,-13);M_(stg(47,ho-L0-1.2,700,.3),L0+1.25,-18)
for i,(w,k) in enumerate((('one',0),('two',0),('the',0))):
    q=(A(9,'basket')-.28 if w=='the' else A(9,w)-.1);e=(A(9,'two')-.1,A(9,'basket')-.28,ho)[i];M_(stg(71+(0,1,4)[i],e-q+.1,2600,.1),q,-18+2*i,.2);M_(gls(83+(0,1,4)[i],e-q+.1),q,-20+2*i,-.2)
smug(ho,A(10,'and'));tense(A(10,'and'),c8,2)
sx=A(11,'six');so=A(11,'so');build(sx,A(11,'for')+.06,2);M_(stg(47,.9,800,.05),A(11,'for')+.45,-19);build(so,A(11,'on')+.05)
# ---- effects: only what you see
def anvil(t,db=-7,p=0):
    # a very heavy thing landing: falling whistle, deep hit, iron ring that dies slowly
    d=1.7;T=np.arange(int(d*SR))/SR;x=sum(a*np.sin(6.283*f*T+i)*np.exp(-T*q) for i,(f,a,q) in enumerate(((196,.8,4.2),(523,.55,3.6),(791,.5,4.4),(1243,.42,5.2),(1987,.30,7),(2890,.22,10))))+bp(np.random.default_rng(9).standard_normal(len(T)),1500,7000)*np.exp(-T*70)*.9
    f_=np.arange(int(.34*SR))/SR;Q(np.sin(6.283*np.cumsum(1150-1900*f_)/SR)*(f_/.34)**1.5*np.minimum(1,(.34-f_)*60),t-.34,-21,p)
    Q(boom(1.2),t,db,p);Q(thud(42,.7),t,db,p);Q(x,t,db-5,p);Q(x[:int(.5*SR)]*np.linspace(1,0,int(.5*SR)),t+.21,db-17,p)
burn=lambda d:bp(np.random.default_rng(3).standard_normal(int(d*SR)),60,900)*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*6,(d-np.arange(int(d*SR))/SR)*2.5))*(.8+.2*np.sin(6.283*9*np.arange(int(d*SR))/SR))
hum=lambda d,m:sum(np.sin(6.283*hz(m)*k*np.arange(int(d*SR))/SR+.3*np.sin(6.283*3*np.arange(int(d*SR))/SR))/k**1.3 for k in(1,2,3,4))*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*5,(d-np.arange(int(d*SR))/SR)*6))
W=lambda t,d=-19,l=.35:Q(whoosh(l),t-l*.45,d)
if os.path.exists('fx/goat1.wav'):goat=lambda t,db,k=1,sp=1:F('goat%d'%k,t,db,.1,sp=sp)
else:raise SystemExit('no goat')
F('j_sea',0.05,-37,0,d=5.9,fi=.3,fo=.5)                                   # a little outdoor air, first scene only
# 1-2 hook: the basket takes his weight, one whip to the crowd, the shoe stops
Q(creak(.5,70),.28,-23);W(A(2),-18);W(A(2,'his'),-19);Q(thud(48,.45),A(2,'stops')-.02,-13)
# 3 the balloon: blip on "see that", hot air hum while we look inside it, a hit on each label
Q(ding(83,.5),A(3)+.05,-17);h0=A(3,'but');h1=A(3,'basket')+.35;Q(burn(h1-h0),h0,-24);Q(hum(h1-h0,40),h0,-17);Q(hum(h1-h0,47),h0,-23)
Q(ding(88,.7),A(3,'pulling')+.04,-15);Q(thud(70,.3),A(3,'pulling')+.03,-14);anvil(A(3,'two')+.10,-6);[Q(creak(.28,80+12*i),A(3,'two')+.55+i*.3,-22+i) for i in range(3)]
# 4 Doug and the anchor
Q(twang(.35),A(4,'moves')-.05,-17);W(A(4,'except'),-14);F('j_run',A(4,'except')+.05,-28,0,d=.9);a=A(4,'anchor');Q(squeak(.3,620),a-.03,-15);Q(pop(260,.18),a,-12);W(A(4,"it's"),-15,.5);Q(squeak(.18,820),A(4,'inflatable')+.1,-18);Q(squeak(.22,700),A(4,'six')+.05,-19);Q(thud(80,.25),A(4,'needed'),-16)
# 5 the rope, then wind and dragging
Q(creak(.35,95),A(5,'trying')-.05,-17);Q(twang(.5),A(5,'stuck'),-15);d=A(5,'and')
rush(d,A(5,'cake')-.12,.75,-18,2200);[Q(wood(130+15*(i%3),.1),d+.2+i*.23,-23) for i in range(8)];Q(hum(A(5,'cake')-d+.05,28),d,-16)
# 6 party balloon
la=A(6,'landed')+.06;W(la-.10,-17,.25);Q(wood(150,.25),la,-9);Q(thud(58,.5),la,-9);Q(creak(.3,90),la+.10,-20);tk=A(6,'take')-.10;W(A(6,'why')+.25,-16,.5);Q(ding(83,.6),tk+.05,-15);Q(hum(A(6,'look')-tk,44),tk,-17);Q(burn(A(6,'look')-tk),tk,-21);Q(wood(330,.1),A(6,'look'),-13);b=A(6,'eats');Q(snap(.3),b+.02,-14);Q(puffy(.25),b+.04,-13);Q(burn(1.2),b+.25,-17);Q(whoosh(1.1),b+.2,-13)
# 7 giant cupcake, shelf
Q(thud(60,.3),A(7)+.05,-15);Q(thud(70,.3),A(7,'if'),-16);o=A(7,'off');Q(thud(52,.5),o+.23,-10);Q(whoosh(1.0),A(7,'up')-.1,-12);Q(hum(1.0,44),A(7,'up')-.05,-15)
W(c4,-18,.5);Q(tick(1100),c4+.75,-20);z=A(7,"on");Q(ding(91,.8),z+.1,-14);n=A(7,'first')-.05;Q(boom(1.1),n,-8);Q(beep(147,.45),n,-16)
# 8 who weighs 200
W(c5,-19);Q(pop(300,.15),A(8,'no')-.02,-16);W(yp,-16);anvil(A(8,'goat')+.12,-6,-.15);goat(A(8,'goat')+.50,-17)
# 9 climax
F('j_run',L0+.05,-20,0,d=.75);rush(L0,L0+1.25,.5,-20,1800);Q(whoosh(.55),L0+.62,-12);Q(boom(1.0),L0+1.28,-7);F('j_net',L0+1.28,-19,.1)
Q(leafs(.25),A(9,'shoe')-.06,-18);Q(thud(70,.3),A(9,'shoe')+.02,-11);Q(leafs(.25),A(9,'shoes')-.06,-18);Q(thud(62,.35),A(9,'shoes')+.02,-9);Q(creak(.8,60),A(9,'basket')+.1,-19)
# 10 relief
F('p_crowd',ho+.02,-18,.5,d=1.7,fo=.8);Q(leafs(.2),A(10,'tie')-.15,-21);g=A(10,'genius');[Q(ding(m,.9),g+.05+i*.07,-17) for i,m in enumerate((79,84,88))]
j=A(10,'cake')+.1;Q(boom(.8),A(10,'sees'),-13);goat(j+.27,-17,2);Q(whoosh(.4),j+.24,-14);Q(thud(62,.3),j+.46,-13);Q(thud(52,.5),j+.86,-11)
# 11 stop, Doug's moment, back on, silence
W(c8,-17);M_(gls(88,sx-c8+.3),c8+.05,-25);M_(stg(40,sx-c8+.2,300,.1),c8+.02,-22);Q(thud(48,.5),c8+.04,-11);tw=A(11,'for')+.06;ht=tw+.36
# he whirls it: wind that swells, one swish each time it comes round, faster and faster
d_=tw-sx;T=np.arange(int((d_+.35)*SR))/SR;suw=np.clip((T-.10)/(d_-.10),0,1);nzw=np.random.default_rng(8).standard_normal(len(T));Q(bp(nzw,180,1500)*suw**1.3*(.45+.55*np.cos(6.283*3*suw**1.7-6.283*3)**2)*np.clip((d_+.35-T)/.3,0,1),sx,-13)
[W(sx+.10+(d_-.10)*(k/6)**(1/1.7),-21+1.3*k,.34-.03*k) for k in range(1,6)];Q(leafs(.5),tw-.45,-20,-.2);Q(creak(.25,120),sx+.25,-22)
Q(whoosh(.55),tw-.10,-7);Q(whoosh(.35),tw+.06,-11,.2)
Q(boom(.8),ht,-9);Q(squeak(.28,560),ht,-10);Q(pop(200,.25),ht+.02,-9);Q(twang(.3),ht+.05,-16);Q(creak(.35,75),ht+.08,-18,.2)
# the leak: a rubbery raspberry of air that climbs as it flies off
d_=so-ht-.02;T=np.arange(int(d_*SR))/SR;f_=150+170*T/d_+18*np.sin(6.283*9*T);ph=np.cumsum(f_)/SR;Q((bp(((ph%1)<.22)*1.-.22,140,2600)+.5*bp(np.random.default_rng(6).standard_normal(len(T)),1500,6000))*np.clip(T/.03,0,1)*np.clip((d_-T)*8,0,1),ht+.10,-14,-.3)
F('j_run',so+.03,-22,0,d=.4);Q(whoosh(.35),so+.36,-13);Q(thud(58,.3),so+.68,-13);Q(creak(.45,70),so+.78,-17)
# ---- a small room around everything, so nothing sounds pasted on
g_=np.random.default_rng(5);rn=int(1.1*SR);T_=np.arange(rn)/SR
def verb(x,w):
    o=np.zeros_like(x);n=len(x)+rn
    for c in(0,1):
        ir=bp(g_.standard_normal(rn),250,5200)*np.exp(-T_*5.5)*np.clip(T_/.012,0,1);ir/=np.sqrt((ir**2).sum());o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],n)*np.fft.rfft(ir,n),n)[:len(x)]
    return x+w*o
fx=verb(fx,.28);mu=verb(mu,.45)
# ---- balance
fx=fx[:N];mu=mu[:N];cut=int((A(11,'and')-.06)*SR);e=np.ones(N);f_=int(.12*SR);e[cut-f_:cut]=np.linspace(1,0,f_);e[cut:]=0;fx=fx*e[:,None];mu=mu*e[:,None]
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
out('ball_mix.wav',mix);out('ball_bed.wav',bed)
D=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('bed per 2s',' '.join('%d:%d'%(t,D(bed[t*SR:(t+2)*SR])) for t in range(0,int(DUR)-1,2)),'peak',np.abs(mix).max())
