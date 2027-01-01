import re,json,os
# nanamix.py: banana ship sound. Held music cues that change with the scene, few effects (each one is something you can see),
# one big swell when the whole ship goes, and silence right before the loop. Shares its instruments and balance with ballmix.py
S_=open('ballmix.py').read();i0=S_.index('# ---- music, by scene');i1=S_.index('# ---- effects');j0=S_.index('burn=lambda');j1=S_.index('if os.path.exists');k0=S_.index('# ---- a small room')
exec(S_[:i0].replace("'ball'","'cloak'"));exec(S_[j0:j1])
if os.environ.get('NV'):vo=vo*0
def coin(t,db,p=0,f=1):  # a coin landing: bright ring with a quick flutter
    T=np.arange(int(.5*SR))/SR;Q(sum(a*np.sin(6.283*2350*f*r*T)*np.exp(-T*q) for r,a,q in((1,.7,11),(1.51,.5,14),(2.36,.35,18)))*(1+.4*np.sin(6.283*31*T)*np.exp(-T*8)),t,db,p)
rum=lambda d,f=48:sum(np.sin(6.283*f*k*np.arange(int(d*SR))/SR)/k for k in(1,2,3))*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*2,(d-np.arange(int(d*SR))/SR)*4))

# ---- music: a sly, tiptoe tune for the sale, tense holds for the stare, a big chord when he wins
W0=WD_=json.load(open('../vo_cloak/t.json'))['words'];aw=W0[-3][1];nx=lambda w,a:next(t for q,t in W0 if t>=a-.01 and re.sub(r"[^a-z']","",q.lower())==w)
smug(0,A(2));light(A(2),A(2,'now'),(64,67,None,71,None,67,None,69,66,None,64,None));smug(A(2,'now'),A(3))
tense(A(3),A(3,'does'),0);light(A(3,'does'),A(4,'one'),(64,None,None,67,None,None,66,None));tense(A(4,'one'),A(4,'out')+.1,1)
light(A(5),A(6),(67,None,71,None,72,71,None,67,None,69,None,None));tense(A(6),A(6,'king'),1);smug(A(6,'king'),A(7))
light(A(7),A(7,'right'),(67,71,None,72,None,71,67,None,69,None,71,None));build(A(7,'right'),A(8))
M_(stg(40,.95,420,.05),A(8)+.25,-13);M_(gls(86,.95),A(8)+.25,-19);tense(A(8)+.25,A(9),2);tense(A(9),A(10)-.05,3);
ju=A(10,'jumps');build(A(10),A(10,'they'),2);wk=A(10,'work')
for j,m in enumerate((40,52,59,64,68,71,76)):M_(stg(m,A(11)-wk+.1,2200,.04,.4),wk-.04,-12-j*.8,(j-3)*.2)
re_=A(11,'real');light(A(11),A(11,"can't"),(64,None,67,None,None,66,None,None,64,None,None,None));tense(A(11,"can't"),re_+.3,2)
so=nx('so',re_+.1);smug(so,A(12));light(A(12),A(12,'invisible'),(64,None,None,None,67,None,None,None));smug(A(12,'invisible'),A(13))
tense(A(13),A(13,'and'),1);smug(A(13,'and'),aw)

# ---- effects: only what you see
coins=lambda t,n,db,d=.05:[coin(t+d*i,db-.3*i,(-1)**i*.4,.85+.06*(i%6)) for i in range(n)]
ck=A(1,'cloak');lb=.84;Q(boom(.8),.0,-11);Q(thud(70,.3),.0,-11);coins(.10,10,-18,.11);[W(.18+i*.48,-20,.22) for i in range(3)]
popH=lambda t:(Q(wood(420,.07),t,-11),Q(ding(88,.35),t+.02,-19));popH(ck+.06);popH(A(1,'glasses')+.06);coins(2.2,6,-22,.16);W(A(1,'everything')-.02,-11,.35);Q(boom(.7),A(1,'everything')+.06,-10);Q(thud(58,.4),A(1,'everything')+.06,-11)
W(ck-.08,-12,.55);Q(ding(84,.8),A(1,'nobody')+.1,-15);Q(ding(91,.6),A(1,'nobody')+.18,-18)
W(A(1,'king')-.3,-15,.4);Q(tick(900),A(1,'glasses')-.02,-14);Q(ding(88,1.1),A(1,'everything'),-12);Q(ding(95,.9),A(1,'everything')+.07,-16)
W(A(2)-.15,-15,.5);q=A(2,'robbed')-.1;e9=A(2,'years')+.15
while q<e9:u=(q-A(2,'robbed'))/(e9-A(2,'robbed'));Q(tick(850+700*max(0,u)),q,-15+3*u,-.3);q+=.11-.055*max(0,u)
Q(clank(.3,900),e9,-15);Q(ding(79,.5),e9,-16);[Q(wood(150+20*(i%2),.08),A(2)+.25+i*.19,-21,.3) for i in range(13)];coins(A(2)+.5,4,-22,.5);W(A(2,'now'),-15,.5);[Q(ding(m,.7),A(2,'win')+i*.07,-16) for i,m in enumerate((76,79,84))]
# night, two pairs of sneaky feet
n0=A(3);Q(rum(A(5)-n0,50),n0,-29);[Q(wood(95+14*(i%2),.1),n0+.15+i*.27,-17,(-1)**i*.5) for i in range(8)];Q(creak(.45,85),A(3,'same')-.25,-15);W(A(3,'same')-.1,-16,.35)
Q(ding(76,.5),A(4)+.15,-19);Q(tick(700),A(4,'one'),-15);ou=A(4,'out');Q(hiss(.45),ou-.04,-11);Q(whoosh(.3),ou-.02,-14);Q(thud(44,.5),ou+.14,-12)
# daylight, blanket, stroll
p=A(5,'puts');W(p-.35,-15,.45);W(A(5,'cloak')-.15,-11,.35);Q(ding(84,.7),A(5,'cloak')+.05,-16);[Q(wood(170+25*(i%2),.08),A(5,'strolls')+i*.235,-19,(-1)**i*.2) for i in range(6)]
Q(clank(.25,1200),A(6)+.05,-19,-.5);Q(clank(.25,1350),A(6)+.16,-20,.5);Q(creak(.4,110),A(6,'stare')-.1,-18);W(A(6,'king')+.05,-15,.4);iv=A(6,'invisible');Q(thud(60,.35),iv,-12);Q(wood(240,.1),iv+.02,-15);Q(ding(70,.7),iv+.05,-18);W(A(6,'so')-.05,-17,.35);Q(clank(.25,1100),A(6,"can't"),-19,-.4);Q(clank(.25,1250),A(6,"can't")+.08,-19,.4)
W(A(7)-.1,-13,.45);[Q(wood(165+25*(i%2),.08),A(7)+.1+i*.235,-18,(-1)**i*.2) for i in range(11)]
wf=lambda f:voicey(.16,f,((500,1),(1100,.7),(2300,.3)),vib=0);dg=A(7,'dogs');Q(wf(170),dg+.12,-14,-.5);Q(wf(210),dg+.34,-15,.5);[Q(clank(.12,1700+90*i),dg-.1+.07*i,-24,(-1)**i*.5) for i in range(5)]
gd=A(7,'right');W(gd-.1,-13,.35);[coins(gd+.18+k*.35,4,-15,.045) for k in range(3)]
# the stare
k8=A(8)+.22;Q(twang(.3),k8,-13);[Q(thud(50,.28),k8+.5+i*.62,-12+i*.5) for i in range(9) if k8+.5+i*.62<A(10)-.1];Q(ding(90,1.2),A(8,'straight'),-13);mv=A(9,'moves')-.10;coin(mv,-13,.2,1.1);coin(mv+.45,-11,.3,.95);[coin(mv+.58+.09*i,-20,.35,.9) for i in range(7)];coin(mv+1.3,-15,.4,.8)
Q(creak(.3,70),ju-.3,-16);W(ju-.12,-11,.5);Q(boom(.7),ju+.42,-9);Q(thud(60,.3),ju+.42,-9);th=A(10,'they')
[Q(ding(m,1.3),wk+i*.05,-13) for i,m in enumerate((76,80,83,88))];Q(pop(420,.2),wk,-10);Q(pop(620,.2),wk+.06,-12);F('p_crowd',wk+.05,-21,0,d=1.6);[Q(clank(.18,1000+120*(i%3)),wk+.15+i*.12,-18,(-1)**i*.5) for i in range(7)];g2=nx('glasses',wk);Q(thud(62,.35),g2+.28,-10);Q(clank(.3,800),g2+.28,-14)
# blue paper
W(A(11)-.1,-13,.4);sc=lambda d:bp(np.random.default_rng(3).standard_normal(int(d*SR)),2200,6000)*(.5+.5*np.sin(6.283*7*np.arange(int(d*SR))/SR))*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*20,(d-np.arange(int(d*SR))/SR)*20))
Q(sc(1.0),A(11,'cloak')-.3,-21,-.3);Q(pop(360,.14),A(11,'nobody'),-15,-.3);Q(sc(1.0),A(11,'glasses')-.25,-21,.3);Q(pop(440,.14),A(11,'everything'),-15,.3);bo=A(11,'both');W(bo-.18,-16,.2);Q(boom(1.0),bo,-6);Q(wood(120,.2),bo,-8);Q(hiss(.55),re_,-10);Q(sc(.5),re_,-12);W(re_+.35,-14,.3)
# grandma
gm=nx("grandma's",so);W(gm,-11,.5);Q(pop(300,.15),gm+.1,-16,-.4);[Q(tick(1800),nx('blanket',so)+.15+i*.055,-25,-.5) for i in range(14)];gs=nx('glasses',so);W(gs-.27,-14,.4);Q(pop(700,.1),gs+.05,-14,.4);Q(pop(780,.1),gs+.15,-14,.5);Q(ding(86,.6),gs+.5,-16,.2);Q(ding(90,.6),gs+.6,-16,.2);Q(whoosh(1.3),gs+.35,-16,.5);Q(ding(95,1.0),nx('piece',so),-15)
# hiding, then not hiding at all
W(A(12)-.1,-14,.4);[Q(thud(52,.22),A(12)+.25+i*.34,-16,-.4) for i in range(3)];iv=A(12,'invisible');W(iv-.28,-11,.45);Q(ding(84,.7),iv+.1,-15);[Q(wood(170+30*(i%2),.08),iv+.3+i*.20,-17,(-1)**i*.3) for i in range(8)]
j0=A(13);Q(clank(1.0,420),j0-.04,-9);Q(boom(.9),j0-.02,-10);Q(rum(A(13,'and')-j0,54),j0,-28);ten=A(13,'ten');W(ten-.2,-15,.2);Q(thud(58,.4),ten,-9);Q(clank(.4,700),ten,-13)
an=A(13,'and');W(an-.1,-14,.35);ta=A(13,'tailor')+.16;pd=A(13,'paid')+.12;t3=A(13,'three')+.06
for i,t in enumerate((ta,pd,t3)):Q(thud(60,.35),t,-10+i);coins(t+.02,4+2*i,-14);Q(ding((79,83,88)[i],.9),t,-13)
W(aw-.1,-14,.6)

# ---- sounds for the on-screen extras
wh=lambda m,d,sl=0:(lambda T:np.sin(6.283*np.cumsum(hz(m+sl*T/d)*(1+.012*np.sin(6.283*5.5*T)))/SR)*np.clip(T/.03,0,1)*np.clip((d-T)/.06,0,1))(np.arange(int(d*SR))/SR)
def tune(t0,t1,db=-23):
    t=t0;i=0
    while t<t1-.12:
        m,d=((84,.16),(88,.16),(91,.30),(88,.16),(91,.16),(93,.34),(91,.16),(88,.30))[i%8];Q(wh(m,d),t,db,.15);t+=d+.03;i+=1
cu=A(2,'finally')-.05;Q(pop(520,.14),cu,-14,-.3);Q(ding(84,.9),cu+.05,-16,-.3);Q(pop(640,.14),cu+.02,-15,.3);Q(ding(91,.9),cu+.12,-17,.3)
qa=A(3,'question')-.10;Q(pop(430,.13),qa,-14,-.4);Q(pop(560,.13),qa+.10,-14,.4);Q(wh(72,.16,5),qa+.02,-22,-.3);Q(wh(75,.16,5),qa+.14,-22,.3)
ow=A(4,'one')-.18;W(ow-.05,-15,.25);Q(clank(.45,520),ow+.22,-11);Q(thud(70,.25),ow+.22,-11);[Q(clank(.10,1900+120*i),ow+.03+.05*i,-22) for i in range(5)];Q(creak(.3,130),ow+.45,-22)
tune(A(5,'strolls')-.05,A(6)+.05)
sa=A(6,'stare')-.12;Q(pop(430,.13),sa,-14,-.4);Q(pop(560,.13),sa+.12,-14,.4);xq=A(6,"can't")-.05;Q(voicey(.20,105,((500,1),(1100,.5)),vib=0),xq,-15);Q(thud(70,.2),xq,-14)
dq=dg-.25;Q(pop(480,.13),dq,-15,.4);Q(pop(600,.13),dq+.12,-15,-.4)
n9=A(9);b9=A(9,'blinks');Q(rum(A(10)-n9-.25,220),n9+.25,-34);Q(whoosh(1.5),b9-.55,-17,.2);[Q(bp(np.random.default_rng(i).standard_normal(int(.07*SR)),1500,5200)*np.linspace(1,0,int(.07*SR))**2,b9-.45+.17*i,-20,-.6+.14*i) for i in range(9)]
bk=nx('blanket',so);[Q(ding(96+(0,3,7,5,10,8)[i],.6),bk+.06+i*.11,-23,-.4) for i in range(6)]
tune(A(12,'invisible')+.30,A(13)-.05,-22)
[Q(tick(900+60*i),ten+i*.055,-15) for i in range(9)];Q(ding(72,.5),ten+.5,-15)

# ---- a small room around everything, so nothing sounds pasted on
g_=np.random.default_rng(5);rn=int(1.1*SR);T_=np.arange(rn)/SR
def verb(x,w):
    o=np.zeros_like(x);n=len(x)+rn
    for c in(0,1):
        ir=bp(g_.standard_normal(rn),250,5200)*np.exp(-T_*5.5)*np.clip(T_/.012,0,1);ir/=np.sqrt((ir**2).sum());o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],n)*np.fft.rfft(ir,n),n)[:len(x)]
    return x+w*o
fx=verb(fx,.28);mu=verb(mu,.45)
# ---- balance
fx=fx[:N];mu=mu[:N];cut=int((aw-.05)*SR);e=np.ones(N);f_=int(.12*SR);e[cut-f_:cut]=np.linspace(1,0,f_);e[cut:]=0;fx=fx*e[:,None];mu=mu*e[:,None]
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
out('hook_mix.wav',mix)
D=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('bed per 2s',' '.join('%d:%d'%(t,D(bed[t*SR:(t+2)*SR])) for t in range(0,int(DUR)-1,2)),'peak',np.abs(mix).max())
