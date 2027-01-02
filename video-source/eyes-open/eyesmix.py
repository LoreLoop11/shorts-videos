import wave
import re,json,os
# eyesmix.py: eyes video sound. Alarm and dive for the crash, a cheeky tune for the calm officer, effects only for things you can see
S_=open('ballmix.py').read();i0=S_.index('# ---- music, by scene');i1=S_.index('# ---- effects');j0=S_.index('burn=lambda');j1=S_.index('if os.path.exists');ia=S_.index('def anvil');
exec(S_[:i0].replace("'ball'","'eyes'"));exec(S_[ia:j1])
WD_=json.load(open('../vo_eyes/t.json'))['words'];num=lambda n:next(t for w,t in WD_ if w.startswith(n))
rum=lambda d,f=48:sum(np.sin(6.283*f*k*np.arange(int(d*SR))/SR)/k for k in(1,2,3))*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*2,(d-np.arange(int(d*SR))/SR)*4))
def whine(d,f0,f1): # electric hoist, pitch follows the speed
    n=int(d*SR);T=np.arange(n)/SR;f=f0+(f1-f0)*np.clip(T/d,0,1)**.7;p=6.283*np.cumsum(f)/SR;return(np.sin(p)+.5*np.sin(2*p+.3*np.sin(6.283*6*T))+.25*np.sin(3.01*p))*np.minimum(1,np.minimum(T*5,(d-T)*6))
def bell(t,db,p=0): Q(ding(76,1.5),t,db,p);Q(ding(83,1.3),t+.02,db-5,p)
def screech(d): # brake shoe on steel
    n=int(d*SR);T=np.arange(n)/SR;g=np.random.default_rng(4).standard_normal(n);return(bp(g,1700,3600)*.8+.5*np.sin(6.283*(2300-500*T/d)*T+2*np.sin(6.283*31*T)))*np.minimum(1,T*40)*(1-T/d)**1.3
al=lambda d:(lambda T:np.sign(np.sin(6.283*np.where((T*2.7)%1<.5,880,700)*T))*.5*np.minimum(1,np.minimum(T*50,(d-T)*20)))(np.arange(int(d*SR))/SR)
# ---- music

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
ta=A(1,'taped');sh=A(1,'shocked');ju=A(1,'just');fa=A(1,'fall');as1=A(1,'asleep');l2=A(2);li=A(2,'lights');bl=A(2,'blasted');za=A(2,'zapped');ov=A(2,'over');ye=A(2,'yells');tu=A(2,'turn');l3=A(3);da=A(3,'dark');qu=A(3,'quiet');ro=A(3,'room');f3=A(3,'fall');l4=A(4);wi=A(4,'wired');nb=A(4,'nobody');fk=A(4,'fake');l5=A(5);mi=A(5,'minutes');la=A(5,'later');as5=A(5,'asleep');wo=A(5,'wide');op=A(5,'open');l6=A(6);be=A(6,'beat')
F1,B1,Z1,F2,B2,Z2=[next(t for i,(w,t) in enumerate(WD_) if t>=l6 and w.lower().startswith(k) and sum(1 for q,tt in WD_ if l6<=tt<t and q.lower().startswith(k))==n) for n,k in((0,'flash'),(0,'boom'),(0,'zap'),(1,'flash'),(1,'boom'),(1,'zap'))]
l7=A(7);no=A(7,'nothing');br=A(7,'brain');bo=A(7,'bored');sh7=A(7,'shuts');do=A(7,'door');l8=A(8);ro8=A(8,'road');pu=A(8,'put');sl=A(8,'sleep');l9=A(9);sa=A(9,'sat');sw=A(9,'saw');tp=A(9,'tape');wh=A(9,'what');lg=A(9,'last')
# the opening cue on sampled orchestra instruments (FluidR3 GM, MIT licence): low strings gallop, plucked strings answer,
# horns carry the tune, big drums underneath. Notes are our own
import struct,subprocess
B8=.265;NT=[]
PR=dict(cb=43,ce=48,pz=45,tr=44,ti=47,hn=60,br=61,oh=55,tk=116,xy=13,st=49,vn=40,cl=8)
def nt(i,m,t,d,v,k=0): # instrument, note, start, length, strength
    if t>=0:NT.append((t,d,list(PR).index(i),int(m),int(np.clip(v*10**(k/40),12,127))))
# four bars of eight: E minor, C, A minor, B
LO=((40,47,40,40,43,40,47,42),(36,43,36,36,40,36,43,38),(33,40,33,33,36,33,40,38),(35,42,35,35,39,35,42,39))
CH=((64,67,71),(64,67,72),(64,69,72),(63,66,71))
TU=((76,1),(71,1),(76,1),(79,2),(78,1),(76,2), (79,2),(76,1),(72,2),(79,1),(81,2), (84,2),(83,1),(81,2),(76,1),(81,2), (83,1),(78,1),(83,1),(87,2),(86,1),(83,2))
TN=[None]*32;_q=0
for m,l in TU:TN[_q]=(m,l);_q+=l
def chase(t0,t1,k=0,lead=1,st=0):
    q=t0;i=st
    while q<t1-.06:
        b=(i//8)%4;e=i%8;m=LO[b][e];a=112 if e in(0,3,6) else 84
        nt('ce',m+12,q,B8*.62,a,k);nt('cb',m,q,B8*.8,a,k)
        for h in(0,.5):nt('ce',m+(24 if h else 12),q+h*B8,B8*.34,a-22,k)                 # the gallop between the beats
        nt('pz',CH[b][(e*2)%3]+(12 if e%2 else 0),q,B8,92 if e%2 else 70,k);nt('xy',CH[b][(e+1)%3]+12,q+B8/2,.1,44,k)
        if e in(0,3,6):nt('tk',45 if e else 40,q,.4,118 if e==0 else 98,k)
        if e==0:nt('ti',m+(12 if m<36 else 0),q,.6,112,k)
        if e in(2,6):[nt('br',c,q,B8*.55,80,k) for c in CH[b]]
        n=TN[i%32]
        if lead and n:
            d=min(n[1]*B8*.94,t1-q);nt('hn',n[0]-12,q,d,112,k);nt('br',n[0]-12,q,d,74,k);nt('vn',n[0],q,d,104,k);nt('ce',n[0],q,d,96,k)
        q+=B8;i+=1
    return i
def stab(t,ms=(38,50,62,65,69,74),d=.5,k=0):
    for m in ms:nt('br' if m>52 else 'ce',m,t,d,120,k);nt('ce',m,t,d,112,k)
    nt('oh',ms[-1]-12,t,d,104,k);nt('tk',36,t,.8,127,k);nt('ti',ms[0]+(12 if ms[0]<36 else 0),t,.9,120,k)
def hang(t0,t1,m=81,k=0): # shivering strings hold their breath, a drum roll grows
    d=t1-t0
    for x in(m,m-1,m-12,45,33):nt('tr',x,t0,d+.05,104,k)
    nt('cb',33,t0,d+.05,100,k);q=t0;n=0
    while q<t1-.05:nt('ti',45,q,.2,46+68*(q-t0)/max(d,.2),k);q+=.088;n+=1
def play(fn='/tmp/claude-0/s/444843484569/scratchpad/au/eyes_cue'):
    def vl(n):
        o=[n&127];n>>=7
        while n:o.insert(0,(n&127)|128);n>>=7
        return bytes(o)
    ev=[]
    for c,p in enumerate(PR.values()):ev+=[(0,0,bytes([0xC0|(c if c<9 else c+1),p])),(0,0,bytes([0xB0|(c if c<9 else c+1),91,46])),(0,0,bytes([0xB0|(c if c<9 else c+1),10,(64,50,80,64,64,46,82,64,64,92,40,72,64)[c]]))]
    for t,d,c,m,v in NT:
        h=c if c<9 else c+1;ev+=[(round(t*1000),2,bytes([0x90|h,m,v])),(round((t+d)*1000),1,bytes([0x80|h,m,0]))]
    ev.sort(key=lambda e:e[:2]);b=b'\x00\xff\x51\x03'+(500000).to_bytes(3,'big');l=0
    for t,_,x in ev:b+=vl(t-l)+x;l=t
    b+=vl(1500)+b'\xff\x2f\x00';open(fn+'.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,500)+b'MTrk'+struct.pack('>I',len(b))+b)
    subprocess.run(['fluidsynth','-ni','-g','0.5','-r',str(SR),'-o','synth.polyphony=512','-F',fn+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',fn+'.mid'],check=True,capture_output=True)
    w=wave.open(fn+'.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768.;x=x+.55*np.stack([bp(x[:,i],38,130) for i in(0,1)],1);n=min(len(x),len(mu));mu[:n]+=x[:n]*.9/np.abs(x).max()
EM=(40,52,64,67,71,76);B7=(35,47,59,63,66,69)
stab(0,(40,52,64,67,71,76,83),.30);n_=chase(.27,sh);stab(sh,B7,.35);hang(sh+.25,ju+.1,83);chase(ju+.1,fa,-5,0,8);hang(fa,as1,83,-3)
for i,m in enumerate((83,79,76,71)):nt('cl',m,as1+i*.11,.6,100)
stab(l2,EM,.35);chase(l2+B8,ye-.05,0,1,8);stab(ye-.05,B7,.3);hang(ye+.15,tu,82);stab(tu,EM+(83,),.4);hang(tu+.2,l3-.05,83,-2)
# a little lullaby of our own, in three
def lull(t0,t1,k=0):
    q=t0;i=0;T=(76,79,83,81,79,76,74,78,81,79,78,74)
    while q<t1-.2:
        nt('cl',T[i%12],q,.7,92,k);nt('hn',(52,50)[(i//6)%2],q,.5,50,k) if i%3==0 else nt('pz',(59,57)[(i//6)%2]+5*(i%3),q,.4,56,k);q+=.34;i+=1
lull(l3+.1,l4-.15)
for j,m in enumerate((52,59,64,67)):M_(stg(m,l4-l3+.1,900,.4),l3,-24,(j-1.5)*.2)
light(l4,nb,(64,None,67,71,None,70,67,None,64,None,63,None));tense(nb,l5-.05,1)
build(l5,as5-.02,2);stab(as5-.02,EM,.35,-6);lull(as5+.35,wo,-2);hang(wo,l6-.05,88,-6)
light(l6,be,(64,None,67,None));
# the whole band only plays on the beat, twice
for a,b,c in((F1,B1,Z1),(F2,B2,Z2)):
    for m in(64,71,76,83):nt('xy',m+12,a,.2,118);nt('pz',m,a,.3,118)
    nt('tr',83,a,.25,110);nt('tk',36,b,.8,127);nt('ti',40,b,.8,125)
    for m in(40,47,52,59,64):nt('br',m,b,.24,118);nt('ce',m,b,.24,110)
    for m in(75,78,81,87):nt('st',m,c,.16,120);nt('vn',m,c,.16,118)
    for i in range(3):nt('xy',83+i*5,c+.05*i,.1,110)
q=F1
while q<l7-.1:nt('cb',40,q,.14,84);nt('pz',52,q+(B1-F1)/2,.1,70);q+=(B1-F1)
light(l7+.05,br-.1,(64,None,63,None,64,None,63,None));lull(br,sh7-.25,-3);build(sh7-.25,do,3)
M_(stg(40,1.0,500,.02),do,-12);lull(do+.12,l8,-3)
for j,m in enumerate((45,52,57,61,64)):M_(stg(m,sl-l8+.2,1700,.3),l8,-20-j*.6,(j-2)*.2)
for i in range(int((sl-l8)/.32)):nt('pz',(57,64,69,73,69,64)[i%6],l8+.05+i*.32,.5,90)
lull(pu,sl-.05,-4);stab(sl,B7,.3,-5)
light(l9+.1,sw-.1,(64,None,67,71,None,69,None,67));tense(sw-.1,wh-.05,2);light(wh,lg-.05,(71,None,67,None));build(lg-.05,DUR-.08,3)
# ---- effects: what you can see
def zap(d,sd=1): # crackle plus a mains buzz
    n=int(d*SR);T=np.arange(n)/SR;r=np.random.default_rng(sd);g=r.standard_normal(n);e=np.repeat(r.random(n//300+1),300)[:n]**2;return fade(bp(g,1500,9000)*e*1.6+.55*np.sign(np.sin(6.283*110*T))*np.repeat(r.random(n//900+1),900)[:n],.004,.05)
def tape(d=.28): # tape pulled off the roll: a rising rip
    n=int(d*SR);T=np.arange(n)/SR;g=np.random.default_rng(6).standard_normal(n);return fade(bp(g,1400,6000)*(.5+.5*np.sign(np.sin(6.283*(90+160*T/d)*T)))*(.5+T/d),.01,.03)
def blast(d,f=233): # brassy horn note
    n=int(d*SR);T=np.arange(n)/SR;return fade(bp(sum(np.sin(6.283*f*k*(1+.004*np.sin(6.283*6*T))*T)/k**.6 for k in range(1,12)),250,4200),.02,.06)
def snore(d,sd=1,dn=0): # soft breath in, or out with a flutter
    n=int(d*SR);T=np.arange(n)/SR;g=np.random.default_rng(sd).standard_normal(n);x=bp(g,180,900)*(1 if dn else (.45+.55*np.abs(np.sin(6.283*13*T)))**2);return x*np.sin(np.pi*T/d)**1.3
def yawn(d): # a falling sigh, made from a buzz
    n=int(d*SR);T=np.arange(n)/SR;f=330*(.55)**(T/d)*(1+.12*np.sin(np.pi*T/d));p=6.283*np.cumsum(f)/SR;b=sum(np.sin(h*p)/h**1.3 for h in range(1,10));return(bp(b,300,1100)+.25*bp(np.random.default_rng(3).standard_normal(n),500,2500))*np.sin(np.pi*T/d)
bulb=lambda:fade(np.sin(6.283*3100*np.arange(int(.10*SR))/SR),.001,.09)
def flash(t,db=-11,p=-.4):Q(pop(240,.10),t,db,p);Q(bulb(),t,db-10,p);Q(hiss(.16),t,db-5,p);Q(ding(91,.35),t+.01,db-7,p)
# 1 the lab
Q(tape(.30),.02,-13,.2);Q(hum(sh,58),0,-26);Q(tape(.16),ta-.16,-14,.1);Q(pop(190,.16),ta+.05,-6);Q(pop(300,.10),ta+.14,-10);W(A(1,'open')+.1,-12,.6);[Q(wood(130+15*(i%2),.1),A(1,'and')-.2+i*.17,-14,.4) for i in range(3)]
Q(creak(.2,120),sh-.14,-14,.5);Q(clank(.5,420),sh+.01,-6,.5);Q(thud(52,.4),sh+.02,-7,.4);Q(zap(ju-sh+.06,2),sh+.04,-8);Q(boom(.7),sh+.04,-10);[Q(pop(900+200*i,.05),sh+.10+.07*i,-16) for i in range(4)]
Q(hiss(.7),ju+.10,-20);W(ju+.25,-12,.6);W(fa,-13,.3);Q(pop(260,.14),as1+.12,-9);Q(squeak(.14,800),as1+.14,-16)
# 2 lights, music, shocks
W(l2,-12,.5);Q(hum(.4,70),li-.3,-18,-.5);[flash(li-.03+i/1.7,-9 if i<1 else -14) for i in range(2)];W(A(2,'face')-.15,-12,.5)
for i in range(7):
    t=bl+i*.19
    if t<za-.1:Q(blast(.17,(233,233,311,233,349,311,233)[i]),t,-11,.5);Q(thud(58,.12),t,-13,.4)
[Q(ding((88,91,93,95,98)[i],.3),bl+.15+.19*i,-20,(-1)**i*.5) for i in range(5)]
W(za-.15,-11,.5);Q(zap(ov-za,4),za,-8,-.3);Q(boom(.5),za,-10)
for i in range(3):flash(ov+i*.5,-15);Q(blast(.14),ov+.17+i*.5,-15,.5);Q(zap(.13,7+i),ov+.33+i*.5,-13,-.3)
W(ye+.2,-12,.4);Q(boom(.5),tu,-12)
# 3 dark and quiet
Q(tick(700),da,-9);Q(pop(200,.06),da,-13);W(l3+.05,-16,.6);Q(blast(.34,196),qu-.10,-13,.3);Q(wood(90,.2),qu+.12,-7,.3);Q(thud(60,.2),qu+.12,-9,.3);[Q(gls(103+i%2,.05),ro+.1+i*.16,-32,.6) for i in range(5)];Q(snore(.55,2),f3-.1,-15,-.3);Q(snore(.5,3,1),f3+.42,-19,-.3)
# 4 three men and a machine
W(l4,-12,.4);[Q(wood(120+10*i,.14),A(4,'three')-.35+i*.22,-12,(i-1)*.5) for i in range(3)]
for i in range(3):Q(pop(420+80*i,.10),wi-.02+i*.12,-9,(i-1)*.5);Q(ding(81+3*i,.4),wi+.03+i*.12,-16,(i-1)*.5);Q(zap(.07,20+i),wi+.05+i*.12,-22,(i-1)*.5)
W(nb-.1,-12,.5);[Q(hiss(.05),nb-.2+i*.068,-24,.4) or Q(tick(1500+300*(i%3)),nb-.2+i*.068,-28,.4) for i in range(int((l5-nb+.15)/.068))];Q(ding(83,.9),fk-.02,-14)
# 5 twelve minutes
[Q(tick(1000 if i%2 else 800),l5+i*.10,-14) for i in range(int((la-l5)/.10))];Q(ding(95,.8),la-.02,-12);Q(ding(95,.8),la+.09,-13);rush(la-.05,A(5,'all'),.4,-15,2200)
for i in range(3):Q(pop(300-50*i,.14),as5+.05+i*.10,-10,(i-1)*.5);Q(snore(.55,30+i),as5+.25+i*.16,-16,(i-1)*.5);Q(snore(.5,40+i,1),as5+.95+i*.16,-20,(i-1)*.5)
W(wo-.1,-12,.6);Q(ding(64,.8),wo,-14);Q(pop(300,.1),op,-11)
# 6 flash, boom, zap
q=be-.1;i=0
while q<F1-.05:Q(wood(520 if i%2 else 640,.05),q,-10);q+=(B1-F1)/2;i+=1
q=F1
while q<l7-.05:Q(wood(520,.05),q,-13);q+=B1-F1
for f,b,z,u in((F1,B1,Z1,11),(F2,B2,Z2,12)):W(f-.12,-14,.3);flash(f,-6);Q(boom(.5),b,-6,.3);Q(blast(.26,117),b,-9,.4);Q(zap(.26,u),z,-6,-.3);Q(pop(1200,.05),z,-12,-.3)
Q(snore(.6,50),Z2+.22,-17)
# 7 in his head: the same noises, far away through the door
W(l7,-12,.5)
q=l7;i=0
while q<do-.05:
    k=i%3
    if k==0:Q(pop(240,.08),q,-17,-.3);Q(hiss(.1),q,-22,-.3)
    elif k==1:Q(boom(.25),q,-17,-.2);Q(blast(.14,117),q,-21,-.2)
    else:Q(zap(.13,60+i),q,-19,-.3)
    q+=.36;i+=1
Q(pop(520,.12),no,-12,.2);Q(yawn(.72),br+.06,-9,.3);Q(creak(do-sh7+.1,80),sh7-.05,-11);rush(sh7,do,.7,-14,1500);Q(boom(.9),do,-4);Q(thud(44,.6),do,-4);Q(wood(70,.3),do,-6);Q(clank(.25,260),do+.03,-12);Q(wood(200,.1),do+.14,-11);Q(squeak(.14,500),do+.24,-20);Q(wood(190,.1),do+.30,-16)
# 8 the road
Q(fade(hum(sl-l8+.3,44),.2,.1),l8,-17);rush(l8,l9,.3,-22,1400);[Q(thud(64,.06),l8+.1+i*(5/15),-15) for i in range(int((sl-l8)/.333))];W(l8+.5,-14,.6);Q(snore(.5,70),pu-.05,-15,.2)
Q(blast(l9-sl-.02,330),sl-.01,-8);Q(blast(l9-sl-.02,415),sl-.01,-10);Q(thud(60,.2),sl-.02,-8)
# 9 next
W(l9+.03,-11,.5);[Q(wood(125+18*(i%2),.1),l9+.12+i*.25,-13,-.4) for i in range(4)];Q(squeak(.2,420),sa+.12,-14);Q(thud(70,.2),sa+.10,-12);Q(tape(.24),tp-.12,-9,.4);Q(ding(64,.8),tp,-16);W(lg-.3,-12,.4);Q(pop(700,.05),lg-.02,-11);W(lg+.15,-12,.5);rush(lg+.1,DUR-.05,.6,-16,2600)
sb0=A(9,'next')+.05;Q(pop(380,.16),sb0+.03,-15);Q(clank(.05,1900),sb0+1.25,-15);Q(pop(620,.08),sb0+1.25,-15);Q(ding(88,.9),sb0+1.30,-14);Q(ding(95,.7),sb0+1.38,-17)   # subscribe button
# ---- a small room around everything, so nothing sounds pasted on
g_=np.random.default_rng(5);rn=int(1.1*SR);T_=np.arange(rn)/SR
def verb(x,w):
    o=np.zeros_like(x);n=len(x)+rn
    for c in(0,1):
        ir=bp(g_.standard_normal(rn),250,5200)*np.exp(-T_*5.5)*np.clip(T_/.012,0,1);ir/=np.sqrt((ir**2).sum());o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],n)*np.fft.rfft(ir,n),n)[:len(x)]
    return x+w*o
fx=verb(fx,.28);mu=verb(mu,.45)
play()
# ---- balance
fx=fx[:N];mu=mu[:N];cut=int((DUR-.10)*SR);e=np.ones(N);f_=int(.12*SR);e[cut-f_:cut]=np.linspace(1,0,f_);e[cut:]=0;fx=fx*e[:,None];mu=mu*e[:,None]
Q2=whoosh(.32);fx2=np.zeros_like(fx)
k=min(len(Q2),N-int((DUR-.34)*SR));fx2[-k:]+=(Q2[:k]/np.abs(Q2).max()*10**(-24/20))[:,None];fx=fx+fx2       # the last camera rush back into the first frame
mu=np.stack([bp(mu[:,i],38,6500) for i in(0,1)],1)
rms=lambda x:np.sqrt((x[np.abs(x)>1e-4]**2).mean())
voN=np.abs(vo).max()>1e-4
# the chase parts sit about ten decibels under the voice, as in the reference; the rest stays where it was
ms=np.zeros(N)
for x0,x1 in((0,l3-.05),(F1-.05,l7-.05)):ms[int(x0*SR):int(x1*SR)]=1
on_=ms>0;g1=10**(-34.5/20)/rms(mu[~on_]);g2=10**(-25.5/20)/rms(mu[:int(4*SR)]);lv_=np.where(np.arange(N)/SR<ju,1.1,-3.5);g2=g2*10**(-(2.0-lv_)/20);fx=fx*np.where(on_&(np.arange(N)/SR>ju),.66,1)[:,None];ww=int(.06*SR);gw=np.convolve(np.where(on_,g2,g1),np.ones(ww)/ww,'same');gw[:ww]=g2[0];gw[-ww:]=g1;MU=mu*gw[:,None]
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
out('eyes_mix.wav',mix);out('eyes_bed.wav',bed)
D=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('bed per 2s',' '.join('%d:%d'%(t,D(bed[t*SR:(t+2)*SR])) for t in range(0,int(DUR)-1,2)),'peak',np.abs(mix).max())
