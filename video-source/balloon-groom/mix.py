# mix.py <pit|jet>: voice + recorded-style effects + quiet tension music, balanced like the reference (music about 16 dB under the voice, big effects only on the story beats)
import sys,re
NM=sys.argv[1];SRC=open('../v5/audio.py').read().replace('../vo16/','../vo_'+NM+'/')
a=SRC.index("src=open('eng.js')");b=SRC.index("def bub(");c=SRC.index("P(thud(70),0,.7)")
exec(SRC[:a]+SRC[b:c])
def rd(n):
    w=wave.open(f'fx/{n}.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.
def F(n,t,db,at=0,s0=0,d=None,fi=.02,fo=.12,p=0,lp=None,sp=1):
    """place effect n so that its moment `at` lands on t, loudest 0.1 s at db"""
    x=rd(n);x=x[int(s0*SR):];x=x[:int(d*SR)] if d else x
    if sp!=1:x=np.interp(np.arange(0,len(x)-1,sp),np.arange(len(x)),x);at=at/sp
    if lp:x=bp(x,30,lp)
    H=4800;m=max(np.sqrt((x[i:i+H]**2).mean()) for i in range(0,max(1,len(x)-H//2),H//2));x=x/m*10**(db/20)
    i,o=int(fi*SR),int(fo*SR);x=x.copy();x[:i]*=np.linspace(0,1,i);x[-o:]*=np.linspace(1,0,o)
    t0=t-(at-s0);
    if t0<0:x=x[int(-t0*SR):];t0=0
    put(fx,x,t0,1,p)
def loop(n,t0,t1,db,fi=.25,fo=.35,lp=None):
    x=rd(n);L=int(.4*SR);r=np.linspace(0,1,L);need=int((t1-t0)*SR);y=x.copy()
    while len(y)<need:y=np.concatenate([y[:-L],y[-L:]*(1-r)+x[:L]*r,x[L:]])
    y=y[:need]
    if lp:y=bp(y,30,lp)
    y=y/np.sqrt((y**2).mean())*10**(db/20);i,o=int(fi*SR),int(fo*SR);y[:i]*=np.linspace(0,1,i);y[-o:]*=np.linspace(1,0,o);put(fx,y,t0)
Q=lambda x,t,db,p=0:put(fx,x/(np.abs(x).max()+1e-6)*10**(db/20),t,1,p) # synth accent by peak
def rush(t0,t1,tail,db,hi):
    """wind noise from t0, swelling to t1, then fading over `tail`; gusty, slightly different left and right"""
    n=int((t1-t0+tail)*SR);g=np.random.default_rng(int(t0*100));T_=np.arange(n)/SR;D_=t1-t0
    e=np.where(T_<D_,.45+.55*(T_/D_)**1.5,np.clip(1-(T_-D_)/tail,0,1)**2)*np.clip(T_/.08,0,1)
    gust=1+.28*np.sin(T_*2*np.pi*3.1+1)*np.sin(T_*2*np.pi*1.3)+.14*np.sin(T_*2*np.pi*7.3)
    for p in(-.6,.6):
        x=bp(g.standard_normal(n),160,900)*1.0+bp(g.standard_normal(n),900,hi)*(.35+.5*e);x=x*e*gust;H=4800
        m_=max(np.sqrt((x[i:i+H]**2).mean()) for i in range(0,n-H,H));put(fx,x/m_*10**(db/20),t0,1,p)
J=json.load(open(f'../vo_{NM}/t.json'));LN,WD=J['lines'],J['words'];DUR=J['dur']
def a_(l,w=None,d=0):
    s,e=LN[l-1][:2]
    return s+d if not w else next(x[1] for x in WD if s-.02<=x[1]<=e+.02 and re.sub("[^a-z']","",x[0].lower())==w)+d
if NM=='pit':
    # 1 cars rip past, one brakes for him, crew, jack
    F('p_pass',.45,-15,.56,p=-.4);F('p_pass',1.15,-18,.56,p=.4,sp=1.08);F('p_stop',2.35,-14,.85)
    F('p_gun',3.95,-21,.29,p=-.4);F('p_gun',4.75,-23,.29,p=.3,sp=1.06);loop('p_onb',2.8,7.5,-36,lp=500)
    F('p_jack',6.1,-20,.21);Q(thud(55),6.62,-13);F('p_jack',6.95,-18,.21,sp=.9);Q(creak(.5,80),6.6,-22)
    # 2 onboard
    F('p_onb',7.54,-21,0,s0=.2,d=3.5,fo=.3);F('p_stop',11.3,-19,.7,d=1.3,fo=.3)
    # 3 stops on the line, lift
    F('p_stop',a_(4,'line')-.1,-18,.95);sl=a_(4,'slide');F('p_jack',sl+.35,-20,.21);up=a_(4,'up');Q(creak(.6,80),a_(4,'whole'),-22);F('p_jack',up-.3,-17,.21,sp=.9);loop('p_onb',sl,a_(5,'gone')-.3,-37,lp=500)
    # 4 guns, drop, gone
    for i,o in enumerate((.12,.72,1.35)):F('p_gun',a_(5)+o,-19-i%2,.0,d=.55,fo=.1,p=(-.4,.4,-.2)[i],sp=1+.04*i)
    dr=a_(5,'drop');Q(thud(48,.6),dr+.13,-9);F('p_jack',dr+.13,-19,.21);Q(whoosh(.3),a_(5,'jump')+.1,-15);Q(thud(70,.2),a_(5,'jump')+.62,-15);F('p_go',a_(5,'gone')-.35,-14,0,d=2.0,fo=.7,p=.2)
    # 5-6 rain
    F('p_pass',a_(6)+.8,-25,.56,p=.4);Q(thunder(1.6),a_(6,'rain')-.1,-12);loop('p_rain',a_(6,'starts'),a_(17),-33,fi=.6)
    F('p_onb',a_(7),-20,0,s0=.5,d=2.9,fi=.4,fo=.2)
    # 7 locks and slides, everybody jumps
    F('p_stop',a_(8,'brakes')+.05,-17,.9,d=1.5,fo=.3);F('p_slide',a_(8,'lock')+.1,-15,.5,fo=.3);Q(whoosh(.3),a_(9,'jumps'),-14,-.4);Q(whoosh(.3),a_(9,'jumps')+.09,-15,.4)
    for k in(0,.55,1.05,1.5):Q(thud(52,.3),a_(10,'because')+k,-14)
    # 8 held breath, tink
    F('p_slide',a_(11)+.9,-24,.5,sp=.8,lp=2500);Q(riser(1.9),a_(11,'close')-.3,-19);tk=a_(12,'tink');F('p_tink',tk,-24,0);Q(ding(98,.9),tk,-9)
    # 9 he screams, you lift
    loop('p_onb',tk+.4,a_(16)+.1,-36,lp=450);up=a_(15,'lift')-.05;F('p_jack',up+.05,-17,.21,sp=.9);Q(creak(.5,80),up-.15,-22);F('p_gun',a_(16)+.1,-20,0,d=.5,fo=.1)
    # 10 the win
    F('p_go',a_(16,'seconds')+.35,-16,0,d=2.2,fo=.8);F('p_pass',a_(16,'passes')+.3,-17,.56,p=-.4);F('p_pass',a_(16,'everybody')+.3,-18,.56,p=.4,sp=1.07);F('p_crowd',a_(16,'whole'),-19,1.0,fo=.6)
    F('p_crowd',a_(17)+.7,-24,1.2,fo=.7);Q(pop(520),a_(17,'dog')-.4,-16);Q(cricket(.7),a_(17,'thank')-.1,-23)
    # 11 interview
    for k in(.05,.5,1.1,1.9):Q(tick(2300),a_(18)+k,-18,.3)
    Q(pop(420),a_(19,'that'),-14);Q(whoosh(.3),a_(19,'that')-.15,-18)
    F('p_pass',DUR-.55,-16,.56,p=-.4)
    M=[(a_(2),'T'),(a_(4),'D'),(a_(5),'L'),(a_(6),'L'),(a_(7),'G'),(a_(9),'D'),(a_(11),'T'),(a_(12)-.05,'G'),(a_(13),'S'),(a_(14),'G'),(a_(15),'D'),(a_(16),'S'),(a_(17),'H'),(a_(17,'does'),'L'),(a_(18),'S'),(a_(20),'L'),(99,'T')];TUN=-1
elif NM=='ball':
    def bleat(d=.7,f=330):
        n=int(d*SR);T_=np.arange(n)/SR;fr=f*(1+.05*np.sin(2*np.pi*8.5*T_))*(1-.12*T_/d);ph=2*np.pi*np.cumsum(fr)/SR;x=sum(np.sin(k*ph)/k**.8*np.exp(-((k*f-1100)/900)**2) for k in range(1,11));return x*(.55+.45*np.sin(2*np.pi*8.5*T_+1))*np.clip(T_/.04,0,1)*np.clip((d-T_)/.15,0,1)
    def burner(d=1.0):
        n=int(d*SR);g=np.random.default_rng(3);T_=np.arange(n)/SR;return bp(g.standard_normal(n),90,1500)*np.clip(T_/.08,0,1)*np.clip((d-T_)/.35,0,1)
    w3=lambda l,w,k:[x[1] for x in WD if LN[l-1][0]<=x[1]<LN[l-1][1] and x[0].lower().startswith(w)][k]
    W=lambda t,d=-15:Q(whoosh(.38),t-.17,d)
    # the shoe comes down, everybody yells
    rush(0,a_(2)-.3,.4,-33,1500);Q(creak(.5,70),.25,-20);Q(whoosh(.5),.5,-20);Q(creak(.4,85),1.5,-22);Q(gasp(.4),a_(1,'bride'),-19);W(a_(2),-12);Q(gasp(.5),a_(2)+.02,-13);Q(cheer(.5),a_(2)+.03,-20)
    h=a_(2,'his');W(h,-13);Q(thud(48,.5),h+.1,-11);[Q(tick(1500),h+.25+i*.28,-22) for i in range(5)];Q(ding(84,.7),a_(2,'grass'),-17)
    # the balloon
    Q(whoosh(.9),a_(3)+.5,-17);Q(burner(1.5),a_(3,'full')-.3,-15);Q(riser(1.5),a_(3,'still')+.1,-21);[Q(pop(420+60*i,.09),a_(3,'pulling')+i*.13,-18) for i in range(5)];Q(whoosh(.9),a_(3,'weight')-.5,-17);Q(thud(46,.5),a_(3,'two')-.02,-9);Q(clank(.3,420),a_(3,'two'),-19)
    Q(cricket(.7),a_(4)+.25,-20)
    # Doug
    e=a_(4,'except');W(e,-14);[Q(wood(250+30*(i%2),.08),e+.1+i*.14,-18) for i in range(9)];i_=a_(4,'i');Q(whoosh(.25),i_-.28,-15);Q(ding(79,.8),i_-.02,-15);Q(ding(83,.9),i_+.06,-15);z=a_(4,"it's");Q(whoosh(.5),z-.25,-12)
    [Q(twang(.3),z+.15+i*.22,-21) for i in range(3)];Q(twang(.5),a_(4,'six'),-20);Q(cricket(.9),a_(4,'nobody')+.1,-20);Q(pop(300,.15),a_(4,'needed'),-18)
    # pilot, drag
    [Q(creak(.3,90),a_(5)+.35+i*.72,-18) for i in range(5)];Q(twang(.6),a_(5,'stuck'),-15);d=a_(5,'and');W(d,-14);rush(d,a_(5,'cake'),.5,-22,2000);[Q(wood(140+20*(i%3),.1),d+.15+i*.17,-21) for i in range(11)];Q(riser(1.3),a_(5,'dragging'),-20);Q(thud(55,.5),a_(5,'cake'),-11)
    # party balloon, cupcake
    W(a_(6),-15);W(a_(6,'look'),-14);Q(ding(83,.8),a_(6,'balloon'),-17);Q(pop(500),a_(6,'tied'),-15);Q(pop(620),a_(6,'sits'),-17);b=a_(6,'eats');[Q(wood(420,.05),b+.05+i*.10,-16) for i in range(3)];Q(whoosh(.9),b+.15,-13);Q(ding(91,.8),b+.45,-18)
    Q(thud(60,.3),a_(7)+.35,-14);g=a_(7,'gets');Q(whoosh(.25),g-.05,-15);Q(thud(80,.2),g+.45,-14);Q(whoosh(.9),a_(7,'up')-.05,-12);Q(gasp(.4),a_(7,'go'),-18)
    # the rule
    s_=a_(7,'somebody');W(s_,-15);Q(ding(88,.7),s_+.15,-14);Q(whoosh(.35),a_(7,'get')+.0,-18);Q(whoosh(.3),a_(7,'get')+.5,-17);o=w3(7,'gets',1);Q(thud(80,.2),o,-15);Q(ding(91,.9),o+.15,-13);n_=a_(7,'never');Q(whoosh(.3),n_-.1,-16);Q(beep(220,.35),n_+.35,-15);Q(whoosh(.8),n_+.45,-16)
    # the goat
    W(a_(8),-15);[Q(tick(1300),a_(8)+.3+i*.3,-22) for i in range(5)];Q(thud(60,.25),a_(8,'no'),-15);Q(cricket(.9),a_(8,'way')+.25,-20);y=a_(8,'yep');W(y,-13);Q(thud(44,.6),y+.05,-9);Q(bleat(.8),a_(8,'goat')+.25,-12);Q(clank(.3,420),a_(8,'goat')+.02,-18)
    a=a_(9);W(a,-15);[Q(wood(190+40*(i%2),.07),a+.05+i*.085,-16) for i in range(7)];Q(whoosh(.45),a+.66,-13);Q(thud(50,.5),a+1.28,-9);Q(creak(.6,65),a+1.32,-17);Q(bleat(.35,360),a+1.5,-19)
    o=a_(9,'one')-.12;W(o,-15);Q(leafs(.25),a_(9,'shoe'),-17);Q(thud(70,.25),a_(9,'shoe')+.03,-12);Q(leafs(.25),a_(9,'shoes'),-17);Q(thud(66,.3),a_(9,'shoes')+.03,-12);Q(riser(1.3),a_(9,'the'),-22)
    c=a_(10);Q(cheer(1.3),c-.02,-13);[Q(ding(m,.9),c+i*.07,-15) for i,m in enumerate((79,83,86,91))];[Q(wood(260,.07),c+.55+i*.2,-20) for i in range(4)];Q(ding(95,.7),a_(10,'genius')+.1,-16)
    n_=a_(10,'and');Q(cricket(.4),n_+.1,-22);Q(ding(50,1.2),a_(10,'sees'),-13);Q(bleat(.5,380),a_(10,'cake')-.05,-13);j=a_(10,'cake')+.1;Q(whoosh(.45),j,-12);Q(thud(70,.25),j+.5,-12);Q(whoosh(.3),j+.52,-16);Q(thud(52,.45),j+.92,-10);Q(pop(260,.15),j+.95,-13);Q(gasp(.4),j+.35,-17)
    # rescue
    W(a_(11),-12);Q(gasp(.5),a_(11)+.02,-13);x=a_(11,'six');W(x,-14);rush(x,a_(11,'so'),.6,-27,1800);tw=a_(11,'this')-.25;Q(whoosh(.4),tw-.08,-12);Q(twang(.5),tw+.34,-12);Q(pop(300,.2),tw+.34,-12);Q(twang(.4),tw+1.0,-19);[Q(wood(330,.05),tw+1.1+i*.11,-18) for i in range(4)];Q(bleat(.35,350),tw+1.3,-19)
    r=a_(11,'so');W(r,-13);[Q(wood(200+40*(i%2),.08),r+.03+i*.09,-15) for i in range(4)];Q(whoosh(.3),r+.36,-13);Q(creak(.5,70),r+.8,-15);Q(thud(50,.5),r+1.3,-10);Q(whoosh(.4),DUR-.45,-15)
    M=[(a_(2),'T'),(a_(2,'his'),'S'),(a_(3),'T'),(a_(4),'L'),(a_(4,'except'),'S'),(a_(4,"it's"),'H'),(a_(5),'G'),(a_(5,'and'),'L'),(a_(6),'D'),(a_(6,'look'),'L'),(a_(7,'up'),'L'),(a_(7,'somebody'),'S'),(a_(8),'L'),(a_(8,'yep'),'S'),(a_(9),'H'),(a_(9,'one')-.12,'L'),(a_(10),'T'),(a_(10,'and'),'H'),(a_(11),'S'),(99,'D')];TUN=-2
elif NM=='seat':
    # hook: cash changes hands, he jumps up
    Q(whoosh(.3),.68,-17);Q(thud(80,.2),1.02,-14);Q(ding(88,1.0),1.05,-14);Q(whoosh(.35),1.22,-15);[Q(ding(m,.8),1.35+i*.07,-18) for i,m in enumerate((76,80,83,88))];[Q(leafs(.2),1.4+i*.2,-24,.3*(-1)**i) for i in range(4)]
    Q(whoosh(.5),a_(2)-.05,-17);Q(gasp(.4),a_(2,'eight'),-22);[Q(wood(300,.08),a_(2,'so')+.1+i*.2,-26) for i in range(6)];f=a_(2,'five');Q(whoosh(.25),f-.2,-18);Q(ding(84,.8),f-.03,-13);Q(cricket(.7),a_(2,'nobody')+.05,-20)
    # hand up, hand down
    Q(whoosh(.25),a_(3)+.18,-15);Q(pop(620),a_(3)+.3,-14);p=a_(3,'pulls');Q(whoosh(.3),p-.02,-16);Q(thud(75,.25),p+.3,-13)
    Q(whoosh(.4),a_(4)-.03,-13);Q(laugh(1.5),a_(4)+.4,-16)
    for w,m,l in(('one',79,-14),('two',83,-13),('five',88,-11)):Q(thud(60,.3),a_(5,w)+.02,l);Q(ding(m,.9),a_(5,w)+.04,l-1)
    Q(cricket(.4),a_(5,'nobody')+.05,-22);d=a_(5,'dad');[Q(pop(380+40*(i%3),.08),d+i*.27,-19) for i in range(5)];Q(whoosh(.9),a_(5,'now')-.05,-18);Q(riser(1.3),a_(5,'now')+.2,-22)
    st=a_(6,'stops');[Q(wood(260,.1),a_(6)+.08+i*.26,-19) for i in range(int((st-a_(6))/.26))];Q(thud(50,.4),st-.02,-13);[Q(thud(46,.22),a_(6,'sir')+.1+i*.42,-15) for i in range(4)]
    Q(gasp(.5),a_(6,'everyone')-.03,-14);Q(whoosh(.3),a_(6,'everyone')-.05,-16);u=a_(6,'up');Q(whoosh(.2),u,-18);Q(clank(.3,420),u+.2,-17)
    # speaker
    Q(chat(),a_(7)+.05,-23);Q(beep(880,.18),a_(7,'clicks')-.05,-17);Q(beep(660,.28),a_(7,'clicks')+.14,-17)
    for w,l in(('ten',-11),('thousand',-10),('dollars',-7)):Q(thud(48,.5),a_(7,w)+.0,l)
    [Q(ding(m,1.0),a_(7,'dollars')+.02+i*.06,-14) for i,m in enumerate((79,83,86,91))];Q(gasp(.5),a_(7,'dollars')+.1,-19)
    g=a_(8,'gone');Q(pop(420),a_(8,'lets'),-17);Q(whoosh(.35),g-.28,-11);[Q(thud(95,.09),a_(8,'and')+i*.115,-18,.2*(-1)**i) for i in range(int((a_(9)-a_(8,'and'))/.115))]
    # the one who laughed
    Q(laugh(1.2),a_(9)+.05,-17);Q(whoosh(.35),a_(9,"they're")-.3,-17);l=a_(9,'last')-.6;Q(whoosh(.2),l,-18);Q(thud(55,.5),l+.1,-10);Q(ding(50,1.0),a_(9,'last'),-14)
    # the rule
    Q(whoosh(.4),a_(10)-.05,-18);b=a_(10,'tickets');e=a_(10,'seats');[Q(tick(1500+60*i),b+(e-b)*(i+.5)/8,-19) for i in range(8)];Q(thud(60,.3),e,-13);Q(whoosh(.3),a_(10,'but')-.05,-18);Q(cheer(.7),a_(10,'volunteers')-.05,-22)
    n=a_(10,'no');[Q(pop(330+12*i,.06),n+(a_(11)-.2-n)*i/22,-20) for i in range(22)];Q(riser(1.6),n,-20)
    Q(whoosh(.3),a_(11)-.05,-18);p=a_(11,'pick');Q(whoosh(.25),p-.15,-17);Q(thud(55,.4),p+.02,-11);Q(clank(.4,300),a_(11,'and')+.15,-18);Q(ding(84,.8),a_(11,'up')+.1,-15);Q(thud(80,.2),a_(11,'up')+.12,-16)
    # it happened
    Q(whoosh(.5),a_(12)-.05,-17);Q(ding(48,1.4),a_(12,'twenty')-.05,-14);o=a_(12,'offered')-.1;[Q(pop(420+45*i,.09),o+.05*i+.02,-16) for i in range(8)];Q(cheer(1.3),o+.3,-20)
    Q(whoosh(.4),a_(13)-.05,-18);F('j_fly',a_(13)+.5,-23,.3,d=2.4,fo=.9,lp=2200);Q(ding(91,.9),a_(13,'paid'),-15);Q(whoosh(.3),DUR-.40,-15);Q(ding(88,.25),DUR-.24,-15)
    M=[(6,'H'),(8,'L'),(12,'G'),(16,'H'),(22,'L'),(24,'T'),(28,'S'),(30,'T'),(36,'H'),(44,'L'),(48,'D'),(54,'L'),(99,'H')];TUN=-2
elif NM=='dig':
    # hook: gold in the box, blue lights
    Q(ding(88,1.2),.06,-13);F('p_tink',.2,-24,0);Q(siren(1.9),.1,-25,-.4);Q(whoosh(.35),1.95,-17)
    # sneaking, the detector goes off, digging
    [Q(leafs(.25),2.2+i*.34,-25,.2*(-1)**i) for i in range(5)];b=a_(2,'metal')+.05;[Q(beep(1250+180*(i%2),.09),b+i*.13,-19) for i in range(int((a_(3)-b)/.13))]
    [Q(dig(),4.72+i*.385,-14) for i in range(4)]
    r=a_(3,'ring')-.2;Q(pop(520),r,-13);Q(ding(86,.8),r+.03,-14);r=a_(3,'snake')-.15;Q(pop(600),r,-13);Q(ding(91,.9),r+.03,-13);c=a_(3,'three')
    [F('p_tink',c+.05+i*.075+.03*(i%3),-27+i%3,0,sp=.85+.05*(i%6),p=(-.4,.1,.4)[i%3]) for i in range(16)]
    w=a_(4,'worth');Q(whoosh(.4),w-.3,-14);[Q(ding(m,.9),w+.05+i*.07,-18) for i,m in enumerate((76,80,83,88))];[F('p_tink',w+.45+i*.08,-28+i%3,0,sp=.85+.05*(i%6),p=(-.4,.1,.4)[i%3]) for i in range(12)]
    # the rule
    Q(whoosh(.3),a_(5)-.05,-18);p=a_(5,'pays');Q(thud(75,.3),p+.12,-14);Q(ding(84,.8),p+.15,-14);Q(ding(91,.8),p+.24,-15);[Q(wood(300,.1),a_(5,'split')-.55+i*.17,-22,.4) for i in range(4)];Q(whoosh(.3),a_(5,'split')+.05,-17);Q(cheer(1.0),a_(5,'farmer')-.05,-22)
    s_=a_(6,'split');Q(thud(50,.5),s_,-10)
    t=a_(7,'three');[F('p_tink',t+.03+i*.14,-22,0,sp=.95+.05*i) for i in range(3)];Q(pop(380),a_(7,'swear')-.05,-17)
    Q(pop(330),a_(8)+.05,-19);Q(pad([57,60,64],2.5),a_(8)-.05,-25);Q(whoosh(.35),a_(8,'and')-.05,-19);k=a_(8,'clink');F('p_tink',k,-15,0);F('p_tink',k+.34,-20,0,sp=1.1);F('p_tink',k+.51,-24,0,sp=1.2);Q(cricket(.5),k+.2,-25)
    # weeks
    [Q(thud(60,.35),x,-11) or Q(pop(440),x+.02,-17) for x in(a_(9)+.03,a_(9,'nobody')+.65,a_(9,'by')+.03)];Q(whoosh(.3),a_(9,'nobody')+1.0,-15);[F('p_tink',a_(9,'nobody')+1.15+i*.06,-27,0,sp=.9+.06*i) for i in range(5)];Q(bub(.7,14),a_(9,'by')+.15,-17);Q(bub(.6,12),a_(9,'by')+.85,-19)
    # the knock
    n=a_(10,'knocks');[Q(wood(170,.2),n+i*.349-.06,-9) or Q(thud(80,.2),n+i*.349-.06,-12) for i in range(3)];Q(whoosh(.35),n+.55,-14);Q(gasp(.5),a_(10,'stops')-.05,-16);[Q(thud(48,.25),a_(10,'stops')+.35+i*.4,-14) for i in range(2)]
    Q(creak(.5,90),a_(11)+.0,-19);Q(whoosh(.4),a_(11,'van')-.1,-16);Q(horn(.35,196),a_(11,'blocking')-.1,-19,.3);Q(horn(.5,196),a_(11,'blocking')+.4,-18,.3)
    Q(laugh(1.4),a_(12)+.25,-15);f=a_(12,'falls')+.18;F('p_tink',f,-15,0);F('p_tink',f+.34,-19,0,sp=1.1);F('p_tink',f+.51,-23,0,sp=1.2);Q(ding(50,1.0),a_(12,'sleeve')-.05,-13)
    # the phone
    d=a_(13,'deleted')-.05;[Q(tick(1500-40*i),d+.05+i*.055,-20) for i in range(15)];Q(whoosh(.5),d+.1,-19);y=a_(13,'kept')-.15;[Q(pop(420+28*i,.08),y+.06+i*.05,-18) for i in range(15)];Q(thud(50,.5),y+.05,-11)
    Q(ding(48,1.6),a_(14)+.02,-12);F('p_tink',a_(14)+.05,-25,0);Q(whoosh(.35),a_(14,'smiling')-.25,-17);Q(cricket(.6),a_(14,'smiling')+.15,-24)
    # the judge
    [Q(wood(230,.3),x,-7) or Q(thud(65,.3),x,-10) for x in(a_(15,'eight'),a_(15,'eight')+.28,a_(15,'five'),a_(15,'five')+.24,a_(15,'five')+.48)];Q(clank(.9,240),a_(15,'he'),-14)
    # what one call was worth
    Q(clank(.9,240),a_(16),-13);Q(whoosh(.35),a_(16,'if')-.1,-17);Q(ring(),a_(16,'phone')-.4,-19);h=a_(16,'share');Q(cheer(1.6),h-.05,-18);[Q(ding(m,.9),h-.05+i*.07,-16) for i,m in enumerate((79,83,86,91))];Q(clank(1.0,220),a_(16,'legally')-.02,-10)
    # still out there
    F('p_tink',a_(17)+.1,-23,0);g=a_(17,'somebody')+.55;[Q(beep(1250+180*(i%2),.09),g+i*.13,-19) for i in range(int((DUR-.25-g)/.13))];Q(whoosh(.3),DUR-.38,-15);Q(ding(88,.25),DUR-.22,-14)
    M=[(a_(2),'T'),(a_(3),'S'),(a_(4),'H'),(a_(5),'H'),(a_(6),'L'),(a_(7),'G'),(a_(8),'S'),(a_(9),'L'),(a_(10),'H'),(a_(11),'D'),(a_(12),'L'),(a_(13),'L'),(a_(14),'D'),(a_(15),'G'),(a_(16),'D'),(a_(16,'if'),'S'),(a_(16,'legally'),'H'),(a_(17),'G'),(99,'T')];TUN=-2
else:
    # 1 jets land beside him, ride one up
    F('j_fly',.42,-14,.5,d=1.5,fo=.4,p=.3);F('j_land',1.55,-13,.85,d=1.5,fo=.3,p=.3);F('j_fly',2.75,-15,.5,fo=.8,sp=.92,p=-.2);Q(wind(2.2),3.2,-18);Q(chat(),5.72,-23);loop('j_sea',4.9,a_(4),-35)
    # 2 red button
    hit=a_(3,'hit')+.22;Q(thud(60,.4),hit,-9);F('j_alarm',hit+.05,-19,1.2,s0=1.18,d=.62,fo=.05);F('j_alarm',hit+.75,-22,1.2,s0=1.18,d=.62,fo=.05);F('j_fly',a_(3)+3.44,-15,.6,fo=.8);Q(pop(300),a_(3,'matter'),-18)
    # 3 the hook grabs
    F('j_fly',a_(4)+.1,-24,.4,d=1.2,fo=.4,lp=1500);F('j_land',a_(4,'hook')+.75,-13,.9,fo=.5);Q(clank(.8,260),a_(4,'grabs')+.45,-14);Q(ding(84,.6),a_(4,'seconds')+.1,-19)
    # riding in: air tearing past, buffeting, dies away as the wire stops him
    rush(a_(4)-.05,a_(4,'hook')+.05,1.7,-17,3200)
    loop('j_sea',a_(5),a_(7),-34);Q(pop(520),a_(5,'score')-.05,-12);Q(ding(88,.8),a_(5,'score'),-17)
    F('j_fly',a_(6)+.35,-18,.5,d=1.2,fo=.4,sp=1.2);Q(ding(48,1.4),a_(6,'dark'),-15)
    # 4 the best pilot
    loop('j_cock',a_(7),a_(8),-33,fi=.05,fo=.08);Q(pop(480),a_(7,'wants')+.1,-14);Q(ding(84,.6),a_(7,'wants')+.12,-20)
    loop('j_sea',a_(8),a_(9,'he'),-33);F('j_fly',a_(8,'wrong')+.5,-25,.7,fi=1.0 if 0 else .3,sp=.6,lp=900);Q(riser(2.4),a_(8)+.6,-21);Q(chat(),a_(9)-.02,-22)
    loop('j_cock',a_(9,'he'),a_(10),-33,fi=.05,fo=.08)
    # 5 slam, run, jump, net, over
    hit=a_(10,'hit')+.18;Q(thud(55,.5),hit,-8)
    for k in range(3):F('j_alarm',hit+.05+k*.8,-20-2*k,1.2,s0=1.18,d=.62,fo=.05)
    lp=a_(10,'off')+.02;[Q(wood(170+30*(i%2),.12),a_(10,'and')+i*.105,-15) for i in range(4)];Q(whoosh(.55),lp+.02,-13);F('j_net',lp+.80,-15,.15);Q(twang(.7),lp+.82,-19)
    ov=a_(11,'over')+.12;F('j_fly',ov,-12,.55,fo=1.0,sp=.95);F('j_fly',ov-.75,-27,.9,s0=.1,d=.9,sp=.5,lp=700)
    # 6 net, yelling, wheels
    loop('j_sea',a_(12),a_(12,'i'),-31);Q(creak(.6,70),a_(12)+.3,-24);Q(creak(.5,80),a_(12)+1.7,-25);[Q(chat(),a_(12,"he's")+.1+i*.45,-23) for i in range(2)]
    loop('j_cock',a_(12,'i'),a_(13),-31,fi=.03,fo=.05);loop('j_sea',a_(13),a_(14),-33);[Q(thud(80,.15),a_(13)+.15+i*.2,-17) for i in range(3)];Q(clank(.15,1500),a_(13,'pick')+.1,-20);Q(chat(),a_(13,'radio')+.35,-21)
    Q(ding(50,1.6),a_(13,'wheels')+.1,-13)
    loop('j_cock',a_(14),a_(15),-36,fi=.05);[Q(cricket(.7),a_(14)+.55+i*.75,-25) for i in range(2)]
    # 7 round again, wheels down
    rush(a_(15)-.05,a_(15,'lands')+.30,1.0,-23,1800)
    F('j_fly',a_(15)+.5,-21,.6,d=1.6,fo=.5,sp=.8,lp=3000);F('j_gear',a_(15,'come')+.1,-17,0);F('j_land',a_(15,'lands')+.42,-14,.85,fo=.3)
    # 8 he walks up
    loop('j_sea',a_(16),a_(18),-34);Q(thud(60,.3),a_(16)+.5,-12);w0=a_(16,'he')+.55;n=int((a_(16,'you')+.2-w0)/.24);[Q(thud(95+12*(i%2),.12),w0+.1+i*.24,-16) for i in range(n)];Q(whoosh(.2),a_(16,'salutes')-.15,-17);Q(thud(80,.15),a_(16,'salutes')+.06,-15)
    Q(pop(480),a_(17,'give'),-12);Q(ding(76,.5),a_(17,'give')+.05,-18);Q(ding(72,.6),a_(17,'give')+.22,-18);F('j_fly',DUR-.1,-15,.5,d=1.1)
    M=[(a_(2),'T'),(a_(3),'L'),(a_(4),'D'),(a_(6),'L'),(a_(7),'T'),(a_(8),'L'),(a_(9),'D'),(a_(10),'L'),(a_(11),'D'),(a_(12),'S'),(a_(13),'L'),(a_(13,'sir')-.02,'L'),(a_(15),'N'),(a_(16),'L'),(a_(16,'he')+.4,'S'),(a_(17),'G'),(a_(18),'L'),(99,'T')];TUN=-3
def mood(t):return next(m for e,m in M if t<e)
i=SRC.index('# music:');k=SRC.index('def mood(t):');k2=SRC.index('while t<END:');R=SRC[i:k]+SRC[k2:SRC.index('fx=fx[:N]')]
R=R.replace("(m-69)","(m+TUN-69)").replace("m in'LH' else MIN","m in'LHG' and m!='G' else MIN").replace("            if m in'LH': put","            if m=='N': continue\n            if m=='G':\n                if k in(0,3,6): put(mu,pl(ch[k//3]+12,1.1),q,.3)\n                if k==0: put(mu,bs(root,.9),q,.35)\n                continue\n            if m in'LH': put")
exec(R)
fx=fx[:N];mu=mu[:N];mu=np.stack([bp(mu[:,i],50,4200) for i in(0,1)],1)
rms=lambda x:np.sqrt((x[np.abs(x)>1e-4]**2).mean())
SIL=np.abs(vo).max()<1e-4
vo=vo*0 if SIL else vo/rms(vo)*10**(-17/20);mu=mu/rms(mu)*10**(-34/20)
k=int(.03*SR);env=np.sqrt(np.convolve(vo**2,np.ones(k)/k,'same'));g=np.clip(env/.08,0,1);kk=int(.09*SR);g=np.convolve(g,np.ones(kk)/kk,'same')
fx=.76*fx*(1-.45*g)[:,None];mu=mu*(1-.2*g)[:,None];mix=(vo[:,None]+mu+fx) if not SIL else np.tanh((mu*(6.6 if NM in('seat','ball') else 5.4)+fx*(2.6 if NM in('seat','ball') else 2.1))*.95);mix=np.tanh(mix*1.1)/1.1
f=int(.01*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
def out(n,x):
    o=wave.open(n,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());o.close()
out(NM+'_mix.wav',mix);out(NM+'_bed.wav',mu+fx)
d=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);H=SR//2;print(NM,'peak %.2f'%np.abs(mix).max(),'bed-minus-voice per 0.5s:',' '.join('%d'%(d((mu+fx)[i:i+H])-d(vo[i:i+H])) for i in range(0,N-H,H)))
