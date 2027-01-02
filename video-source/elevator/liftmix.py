import re,json,os
# liftmix.py: elevator video sound. Tense holds, one big build for the fall, a cheeky tune for the seesaw, and effects only for things you can see
S_=open('ballmix.py').read();i0=S_.index('# ---- music, by scene');i1=S_.index('# ---- effects');j0=S_.index('burn=lambda');j1=S_.index('if os.path.exists');ia=S_.index('def anvil');
exec(S_[:i0].replace("'ball'","'lift'"));exec(S_[ia:j1])
WD_=json.load(open('../vo_lift/t.json'))['words'];num=lambda n:next(t for w,t in WD_ if w.startswith(n))
rum=lambda d,f=48:sum(np.sin(6.283*f*k*np.arange(int(d*SR))/SR)/k for k in(1,2,3))*np.minimum(1,np.minimum(np.arange(int(d*SR))/SR*2,(d-np.arange(int(d*SR))/SR)*4))
def whine(d,f0,f1): # electric hoist, pitch follows the speed
    n=int(d*SR);T=np.arange(n)/SR;f=f0+(f1-f0)*np.clip(T/d,0,1)**.7;p=6.283*np.cumsum(f)/SR;return(np.sin(p)+.5*np.sin(2*p+.3*np.sin(6.283*6*T))+.25*np.sin(3.01*p))*np.minimum(1,np.minimum(T*5,(d-T)*6))
def bell(t,db,p=0): Q(ding(76,1.5),t,db,p);Q(ding(83,1.3),t+.02,db-5,p)
def screech(d): # brake shoe on steel
    n=int(d*SR);T=np.arange(n)/SR;g=np.random.default_rng(4).standard_normal(n);return(bp(g,1700,3600)*.8+.5*np.sin(6.283*(2300-500*T/d)*T+2*np.sin(6.283*31*T)))*np.minimum(1,T*40)*(1-T/d)**1.3
al=lambda d:(lambda T:np.sign(np.sin(6.283*np.where((T*2.7)%1<.5,880,700)*T))*.5*np.minimum(1,np.minimum(T*50,(d-T)*20)))(np.arange(int(d*SR))/SR)
# ---- music
lt=A(1,'let');pu=A(3,'pulls');sf=A(3,'starts');bu=A(3,'but');up=A(3,'up');n1,n2,n3=num('41'),num('42'),num('43');sm=A(6,'seconds');dg=A(6,'ding');mo=A(7,'more');hp=A(8,'hippo');an=A(8,'and');lg=A(9,'let');dn=A(9,'down');b2=A(9,'brake')
tense(0,lt,0);M_(stg(40,1.0,500,.03),lt,-13);M_(gls(86,.8),lt,-19);tense(lt+.3,A(2),2)
light(A(2),A(2,'climbs'),(64,67,None,66,None,69,None,None));build(A(2,'climbs'),A(2,'only'));tense(A(2,'only'),pu,1)
M_(stg(40,1.3,700,.02),pu,-11);M_(stg(47,1.2,1400,.05),pu,-15);tense(pu+.6,sf,3);build(sf,up,2);M_(stg(40,1.1,900,.02),up,-10);M_(stg(52,1.0,2000,.03),up,-14);M_(stg(59,1.0,2400,.03),up,-15)
build(A(4),n1,1)
for i,(t,e) in enumerate(((n1,n2),(n2,n3),(n3,A(5)))):M_(stg(64+2*i,e-t+.05,2400,.03),t,-15+i,.2);M_(stg(40+2*i,e-t+.05,600,.03),t,-13);M_(gls(83+2*i,e-t),t,-20)
tense(A(5),A(5,'says'),3);smug(A(5,'says'),A(6));tense(A(6),dg,1)
for j,m in enumerate((52,59,64,68,71,76)):M_(stg(m,1.9,2200,.04,.5),dg+.02,-13-j*.8,(j-3)*.2)
light(A(6,'perfect'),A(7),(64,None,68,None,71,None,68,None));tense(A(7),A(7,'giant'),0);M_(stg(28+12,1.2,500,.02),A(7,'giant')+.05,-11)
smug(A(7,'steel'),mo);light(mo+.1,A(8),(64,None,None,67,None,None));light(A(8),hp,(67,71,None,72,None,71,67,None));smug(hp+.1,an);tense(an,A(9),1);build(A(9),lg,2);build(lg,b2,3)
for j,m in enumerate((40,52,59,64,68,71,76)):M_(stg(m,DUR-b2-.1,2400,.03,.25),b2,-12-j*.8,(j-3)*.2)
# ---- effects
F('j_sea',0.05,-36,0,d=4.8,fi=.2,fo=.5)
Q(squeak(.22,760),.06,-20);Q(thud(70,.2),.02,-17);W(.62,-11,.6);Q(pop(300,.16),.42,-14);Q(creak(.5,80),1.0,-20);W(A(1,'guy')+.35,-12,.9)
def release(t,k=0): Q(clank(.5,380),t,-8+k);Q(thud(52,.4),t,-9+k);Q(creak(.3,95),t-.14,-17)
release(lt,1);Q(whine(A(2)-lt-.05,90,210),lt+.05,-17);Q(pop(260,.18),lt-.02,-13)
a2=A(2,'alarm');Q(thud(80,.2),a2,-11);Q(pop(200,.12),a2,-13);Q(al(A(2,'climbs')-a2),a2+.02,-21);Q(rum(A(2,'climbs')-a2,60),a2,-30)
[Q(wood(120+18*(i%2),.1),A(2,'runs')+i*.17,-15+(i-3)*-.5,-.5+.17*i) for i in range(7)];W(A(2,'past'),-15,.4)
c=A(2,'climbs');F('j_sea',c,-36,0,d=4.5,fi=.2,fo=.5);Q(clank(.3,620),c+.02,-15,.4);[Q(wood(135+18*(i%2),.1),c+.45+i*.165,-16,.5-.07*i) for i in range(int((A(2,'straight')-c-.35)/.165))];Q(clank(.3,700),A(2,'straight')+.2,-14)
o=A(2,'only');W(o+.45,-13,.7);M_(gls(95,.9),o+.6,-22);W(o+1.25,-16,.5)
release(pu,2);Q(whine(A(3,'much')-pu,90,260),pu+.05,-15);W(A(3,'worse')-.1,-8,.9);Q(whoosh(.7),A(3,'worse')-.25,-12)
Q(clank(.6,300),sf-.02,-9);Q(boom(.9),sf,-9);rush(sf,bu,.5,-19,1800);Q(creak(.6,70),sf+.1,-14);rush(bu+.1,up+.1,.8,-16,2600);Q(whine(A(4)-bu,110,330),bu,-18);Q(boom(1.0),up,-7);W(up+.05,-9,.6);[Q(pop(340+120*i,.12),bu+.25+.13*i,-17) for i in range(4)]
s4=A(4);Q(thud(55,.35),s4,-10);Q(squeak(.25,640),s4+.05,-15);Q(whine(A(6,'seconds')-s4,250,300),s4,-26);loop('p_onb',s4,A(6),-38,lp=400)
[Q(squeak(.12,700+40*(i%3)),s4+.35+i*.42,-24) for i in range(6)]
for i,t in enumerate((n1,n2,n3)):Q(ding(79+2*i,.8),t,-9);Q(tick(1000),t,-13);Q(thud(60,.2),t,-13)
ph=A(5,'phone');W(A(5)+.1,-13,.5);Q(clank(.2,1100),ph,-14,-.3);Q(pop(420,.1),ph+.02,-15);[Q(ding(91,.15),A(5,'beg')+.35+i*.12,-25) for i in range(4)];[Q(ding(83,.5),s4+0+t-s4,-20) for t in((A(5,'even')+.1),(A(5,'him')+.1))]
sy=A(5,'says')-.12;F('j_sea',sy,-35,0,d=3.2,fi=.05,fo=.4);Q(whine(sm-sy,230,230),sy,-24);hg=A(5,'hangs');Q(clank(.18,1300),hg,-14);W(hg+.18,-10,.45);[Q(whoosh(.14),hg+.25+.13*i,-19+(-1.5*i),.3+.1*i) for i in range(4)];Q(clank(.4,900),hg+.98,-19,.7);Q(clank(.3,1150),hg+1.12,-22,.7)
Q(clank(.7,330),sm,-6);Q(thud(46,.5),sm,-7);Q(screech(.55),sm+.02,-13);Q(hiss(.5),sm+.15,-19)
bell(dg,-6);Q(hiss(.55),dg+.15,-19);Q(whoosh(.6),dg+.15,-18);wk=A(6,'floor')-.25;[Q(wood(110+20*(i%2),.1),wk+.1+i*.30,-16) for i in range(6)];[Q(squeak(.12,820-60*(i%2)),wk+.2+i*.30,-22) for i in range(5)]
W(A(7)+.1,-14,.5);Q(rum(1.2,70),A(7)+.1,-26);cb=A(7,'cable');W(cb+.1,-10,.8);rush(cb+.1,A(7,'giant')-.2,.35,-16,2400);gi=A(7,'giant');anvil(gi+.05,-8);Q(creak(.6,60),gi+.35,-17)
W(A(7,'weighs')-.1,-12,.4);anvil(mo+.08,-7,.3);Q(creak(.4,90),mo-.2,-16);W(A(8)-.05,-15,.5)
T=np.arange(int(.42*SR))/SR;Q(np.sin(6.283*np.cumsum(1500-2300*T)/SR)*(T/.42)**1.5*np.minimum(1,(.42-T)*50),hp-.44,-14,.3)
Q(boom(1.1),hp,-5,.2);Q(thud(44,.6),hp,-6,.2);Q(squeak(.35,420),hp+.02,-8,.2);Q(squeak(.2,520),hp+.36,-14,.2);Q(clank(.6,420),hp+.03,-12,.4);Q(whoosh(.5),hp+.05,-14,.6);anvil(hp+1.15,-20,.8)
bk=A(8,'brake');Q(creak(.6,75),an,-13);W(an+.1,-13,.5);Q(clank(.6,330),bk,-7);Q(thud(50,.4),bk,-8);Q(creak(.7,55),A(8,'holding'),-16,.4)
release(lg,1);W(lg+.2,-9,.6);Q(np.flip(np.sin(6.283*np.cumsum(500+900*(1-T/.42))/SR)*np.minimum(1,(.42-T)*20)),lg+.12,-17,-.3);Q(boom(1.1),dn,-5,.3);Q(thud(42,.6),dn,-6,.3);Q(squeak(.3,440),dn+.02,-9,.3);W(A(9,'up'),-11,.5)
Q(clank(.7,330),b2,-7);Q(screech(.35),b2,-15);bell(A(9,'floor')+.02,-7)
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
out('lift_mix.wav',mix);out('lift_bed.wav',bed)
D=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('bed per 2s',' '.join('%d:%d'%(t,D(bed[t*SR:(t+2)*SR])) for t in range(0,int(DUR)-1,2)),'peak',np.abs(mix).max())
