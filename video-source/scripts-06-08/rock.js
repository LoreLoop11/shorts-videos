const chairB=()=>spr('q_chair',-205,-560,1.05,.08);
const bm=(e,x,y,s,o={})=>man('beach',e,x,y,s,{L:[[-250,-770],[-200,-640]],R:A.hipR,propb:chairB,front:1,...o});
const bh=(e,x,y,s,o={})=>man('beach',e,x,y,s,{L:A.hip,R:A.hipR,...o});
function hook(k,t){const s1=lsh('a',()=>{cam(0,0,0);bm('skep',345,1560,.7,{ns:1,h:.03})},1550,.36,.5,.36);cam(mix(0,40,k),mix(0,-60,k),mix(0,220,k),0);plate('rock');s1();bm('skep',345,1560,.7,{ns:1,h:.03})}
// a wall of water. y0 = foot, h = height, travelling left to right in its crest shape
const wave_=(y0,h,t,o={})=>{at();const c=o.c||['#0f5f9e','#1f8fd0','#58c4ee'],pts=(k,off)=>{const r=[];for(let x=-700;x<=1800;x+=50)r.push([x,y0-h*k+off+(26*sin(x*.008+t*5)+15*sin(x*.021-t*7))*Math.min(1,h/300)]);return r};
 const poly=(p,f,lw=16)=>{g.fillStyle=f;ink(lw);g.beginPath();g.moveTo(-800,2700);p.forEach(q=>g.lineTo(...q));g.lineTo(1900,2700);g.closePath();g.fill();if(lw)g.stroke()};at();g.save();if(o.base){g.beginPath();g.rect(-900,-900,2900,y0+o.base+900);g.clip()}
 poly(pts(1,0),c[1]);poly(pts(.72,20),c[0],0);
 for(let i=0;i<15;i++){const x=-600+i*165+30*sin(t*3+i);ink(15,'rgba(150,226,255,.55)');g.beginPath();g.moveTo(x,y0-h*.86);g.quadraticCurveTo(x+60,y0-h*.45,x-10,y0+60);g.stroke()}
 g.restore();const row=(yy,sd,fs)=>{const D=[];for(let i=0;i<30;i++){const x=-650+i*85;D.push([x+18*sin(t*6+i*2),yy+26*sin(x*.008+t*5)+12*sin(t*9+i),(34+34*rnd(i+sd))*fs])}for(const[e2,cc]of[[9,K],[0,'#f4fdff']]){g.fillStyle=cc;D.forEach(([X,Y,R])=>{g.beginPath();g.arc(X,Y,R+e2,0,7);g.fill()})}g.fillStyle='#cfeefc';D.forEach(([X,Y,R],i)=>{if(i%2){g.beginPath();g.arc(X+R*.2,Y+R*.3,R*.45,0,7);g.fill()}})};row(y0-h,3,o.fs||1);if(o.base)row(y0+o.base,8,(o.fs||1)*1.05)};
const spray=(n,y,t,sd=0)=>{at();for(let i=0;i<n;i++){const u=(t*1.3+rnd(i+sd))%1;drop(rnd(i*3+sd)*1300-110,y-420*u+500*u*u,.5+.8*rnd(i+5),0)}};
const bd=(e,x,y,s,f,o={})=>man('beach',e,x,y-34*abs(sin(f)),s,{L:UP,R:UPR,legs:run(f,130,60),...o});
const stake=(x,y,s,r=0)=>{at();spr('q_stake',x,y-330*s,s,r)};
const dream=(x,y,s,a=1,r=0)=>{at();g.globalAlpha=a;spr('q_dream',x,y-230*s,s,r);g.globalAlpha=1};
const seaRock=(y,t)=>{plate('rock');at();wave_(1150,1150-y,t,{fs:.55});plate('rockfg')};
const S=[
[0,0,t=>hook(P(t,0,.7),t)],
[.49,1,t=>{cam(0,-20,60+130*t,sway());plate('beach');const b=BK(P(t,.02,.24));dream(730,1190,1.15*b,1,.02*sin(t*9));bh('joy',290,1530,.6,{L:UP,R:PT,front:1})}],
[1.37,1,t=>{cam(180,mix(-40,10,E(t/.7)),mix(140,460,E(t/.7)),0,t<.15?8:0);plate('rock');lines(12,.6)}],
[2.0,0,t=>{cam(0,-215,mix(420,560,EO(t/.5)),0);plate('beach');bh(t>.3?'mad':'skep',540,1590,.76,{h:.03})}],
[2.81,1,t=>{cam(0,-20,mix(80,190,t/1.2),0);plate('vill');man('mason','flat',190,1390,.44,HIP);man('kid','grin',385,1420,.34,{L:A.dn,R:UPR,front:1});man('gran','flat',840,1400,.46,HIP);bh('smug',590,1540,.6)}],
[3.94,1,t=>{cam(0,mix(330,-60,E(t/1.1)),mix(40,260,E(t/1.2)),0);plate('up')}],
[5.2,1,t=>{cam(mix(-160,120,t/.7),-20,150,0);plate('beach')}],
[5.8,0,t=>{cam(0,20,mix(150,60,t/.6),0);plate('beach');at();const x=380+420*t;g.save();g.translate(x,1240-26*abs(sin(t*30)));ink(12);for(const d of[-1,1])for(let i=0;i<3;i++){g.beginPath();g.moveTo(d*40,10);g.lineTo(d*(82+i*8),30+i*16+8*sin(t*40+i));g.stroke()}for(const d of[-1,1]){g.fillStyle='#ff6a4a';ink(9);g.beginPath();g.arc(d*88,-30,24,0,7);g.fill();g.stroke()}g.beginPath();g.ellipse(0,0,66,42,0,0,7);g.fill();g.stroke();g.fillStyle='#fff';for(const d of[-18,18]){g.beginPath();g.arc(d,-46,15,0,7);g.fill();ink(6);g.stroke()}g.fillStyle=K;for(const d of[-15,21]){g.beginPath();g.arc(d,-46,6,0,7);g.fill()}g.restore()}],
[6.38,1,t=>{cam(60,-40,mix(80,240,t),sway());plate('rock');bh('flat',250,1560,.6)}],
[7.35,1,t=>{const h=abs(sin(t*13));cam(170,0,mix(400,470,t),0,h>.95?6:0);plate('rock');at();for(let i=0;i<9;i++){const u=(t*1.8+i/9)%1;g.fillStyle='#8f8ba6';ink(6);g.beginPath();g.arc(720+150*(rnd(i)-.5)+200*(rnd(i+4)-.5)*u,900+520*u*u-100*u,8+9*rnd(i+2),0,7);g.fill();g.stroke()}g.save();g.translate(790,960);g.rotate(-.5+.55*h);spr('q_chisel',40,-150,.72,.5);g.restore()}],
[8.43,1,t=>{const z=[[8.43,690],[8.74,835],[9.2,975],[9.51,1115]];let y=690;cam(178,10,430+40*t,0,t%.32<.06?5:0);plate('rock');spot(540,mix(480,1130,E(P(t,.0,1.0))),430,.62)}],
[9.5,0,t=>{cam(0,0,mix(60,150,t),0);plate('beach');const k=EO(P(t,.05,.3));at();ink(38);g.setLineDash([70,48]);g.beginPath();g.moveTo(-100,860);g.lineTo(-100+1300*k,860);g.stroke();ink(20,'#ff4a58');g.beginPath();g.moveTo(-100,860);g.lineTo(-100+1300*k,860);g.stroke();g.setLineDash([]);const b=BK(P(t,.28,.5));for(const x of[250,540,830])arrow(x,1190+18*sin(t*14),0,1.15*b)}],
[10.49,1,t=>{cam(0,-60,170+110*t,.02*sin(t*10));plate('rock');bh('laugh',360,1590-24*abs(sin(t*14)),.74,{r:-.05,L:[[-260,-760],[-70,-600]],R:[[270,-760],[70,-600]],front:1,h:.1*sin(t*15)})}],
[11.08,1,t=>{cam(20,-60,180+100*t,sway());plate('rock');bh('talk',330,1580,.74,{L:A.hip,R:[[270,-880],[440,-960+22*sin(t*19)]],front:1,h:.05*sin(t*16)})}],
[12.0,0,t=>{cam(178,10,mix(380,460,t/.6),0);plate('rock');const b=t>.28;if(b){S0();txt('...',540,420,190,'#fff',K)}}],
[12.68,1,t=>{const k=EI(P(t,.1,.3));cam(0,0,110+70*t,0,t>.3&&t<.48?14:0);plate('beach');bh('grin',300,1550,.66,{L:A.hip,R:[[260,-900],[mix(300,420,k),mix(-1150,-860,k)]],front:1});stake(700,mix(1150,1480,k),1.0,.03*sin(t*40)*(1-P(t,.3,.7)));if(k>=1)puff(700,1470,7,36,230,P(t,.3,.75),3,'#e0c48a','#fff3d0')}],
[13.53,1,t=>{cam(0,0,60+130*t,0);rays('#38b0d8','#4cc0e4',540,900);const b=BK(P(t,0,.24));at();spr('q_chair',560,900,1.35*b,.05*sin(t*8));g.save();g.translate(800,560);g.rotate(.2);g.scale(b,b);g.fillStyle='#ffc93a';ink(13);g.beginPath();g.roundRect(-125,-62,250,124,22);g.fill();g.stroke();txt('SOLD',0,6,78,'#7a2a1a');g.restore()}],
[14.3,1,t=>{cam(0,-30,150+90*t,0);plate('beach');stake(860,1390,.62);sitB('smug',500,1480,.66,t)}],
[14.89,1,t=>{cam(0,-215,mix(260,820,E(t/1.3)),.01*sin(t*6),t>1.0?3:0);plate('beach');tint('#3a4aa0',.25*P(t,.3,1.1));bh(t>.86?'shock':'smug',540,1590,.76,{h:.04*E(t)})}],
[16.28,1,t=>{cam(0,0,110+40*t,.03*sin(t*33),30);plate('beach');stake(860,1390,.62,.2*sin(t*40));bh('shock',430,1560,.7,{L:UP,R:UPR,r:.07*sin(t*31),legs:[[-120,0],[122,0]]});puff(540,1560,9,34,520,(t*1.5)%1,5,'#e0c48a','#fff3d0')}],
[17.28,1,t=>{const k=E(P(t,.05,.75));cam(0,0,90+60*t,0,4*(1-k));if(k<1)plate('beach');g.save();S0();g.globalAlpha=k;plate('dry',F,0,0,1,k);g.restore();at();const y=mix(1090,905,k);if(k<.98){g.fillStyle='#bfeeff';ink(12);for(let i=0;i<26;i++){g.beginPath();g.arc(-300+i*66,y+10*sin(t*20+i),(30+16*rnd(i))*(1-k*.7),0,7);g.fill();g.stroke()}}}],
[17.98,0,t=>{cam(20,-20,170+90*t,0);plate('dry');bh('oh',330,1570,.7,{...HIP});for(let i=0;i<3;i++){at();spr('q_fish',640+i*130,1200+i*110-110*abs(sin(t*14+i*2)),.34,.5*sin(t*17+i*2),i%2)}}],
[18.58,1,t=>{cam(0,-200,mix(300,470,t/1.3),0);plate('vill');tint('#3a4aa0',.18);man('gran',t>.62&&t<.74?'shut':'flat',540,1590,.76,HIP)}],
[19.87,1,t=>{const k=BK(P(t,.02,.3));cam(0,-70,160+90*t,0);plate('vill');tint('#3a4aa0',.15);man('gran','mad',430,1580,.74,{L:A.hip,R:[[270,mix(-740,-930,k)],[mix(210,360,k),mix(-570,-1230,k)]],front:1,prop:()=>{if(k>.9){ink(30);g.beginPath();g.moveTo(360,-1230);g.lineTo(385,-1310);g.stroke()}}})}],
[20.55,0,t=>{cam(0,mix(200,-120,E(t/.65)),mix(80,300,E(t/.7)),0,2);plate('up');const b=BK(P(t,.05,.25));arrow(400,650-20*sin(t*16),Math.PI,1.4*b)}],
[21.27,1,t=>{const f=T*22;cam(0,0,40+90*t,.014*sin(f),5);plate('dry');wave_(1000,60+420*t,t,{fs:.6,base:70});bd('shock',540,mix(1330,1560,t/.6),mix(.5,.76,t/.6),f)}],
[21.88,1,t=>{const f=T*22;cam(mix(-60,60,t/.6),10,120,0,4);plate('dry');wave_(1060,420+300*t,t+1,{fs:.8,base:140});at();spr('q_chair',300,1300,.9,.2*t);bd('shock',mix(520,800,t/.6),1580,.7,f,{r:.1})}],
[22.41,1,t=>{const f=T*22;cam(20,-10,110+110*t,0,4);seaRock(mix(1080,1000,t),t);bd('shock',mix(120,430,t/.65),1580,.68,f,{r:.1})}],
[23.05,1,t=>{cam(0,-200,mix(330,430,t),0);plate('up');const tn=EO(P(t,.35,.55));man('beach',t<.45?'worry':'oh',540,1590,.76,{flip:t<.42?1:0,...HIP,h:.05*sin(t*22)*(1-tn)});for(let i=0;i<2;i++)drop(320+i*450,mix(740,930,(t*1.2+i*.5)%1),.9)}],
[24.1,1,t=>{cam(-20,-30,mix(260,90,EO(t/.8)),0,3);seaRock(mix(990,940,t),t);at();spray(8,1060,t,3)}],
[24.75,0,t=>{cam(0,-20,130+90*t,.02*sin(t*4));plate('dry');wave_(1420,560,t,{fs:.8});at();const y=1000+24*sin(t*7);spr('q_chair',560,y-70,.95,.5+.15*sin(t*6));g.save();spr('q_stake',840,y+30,.5,-.6+.1*sin(t*5));g.restore();const pt=1130;wave_(1980,1980-pt,t+2,{fs:.8})}],
[25.34,1,t=>{cam(0,20,60+70*t,0,3);plate('up');wave_(2100,mix(300,520,t),t,{});spray(12,1700,t,1)}],
[26.0,0,t=>{const f=T*21;cam(0,0,120+80*t,.01*sin(f),4);plate('up');bd('worry',500,mix(1480,1430,t),.6,f,{flip:0});wave_(2150,mix(560,700,t),t+1,{});spray(12,1500,t,6)}],
[26.56,1,t=>{cam(0,20,mix(200,320,t),0,7);plate('up');wave_(2200,mix(700,880,t),t+2,{fs:1.25});spray(18,1420,t,9);tint('#1a2a6a',.15)}],
[27.35,1,t=>{cam(60,0,80+110*t,0,3);plate('up');wave_(2200,mix(700,800,EO(t/1.5)),t,{});spray(9,1460,t,2)}],
[28.45,1,t=>{cam(110,-20,mix(170,300,t/.8),0);plate('up');wave_(2200,mix(800,816,E(t/.7)),t*(1-.3*t),{fs:.9});at();const b=BK(P(t,.1,.35));ink(26);g.beginPath();const X=640,y1=1140,y2=mix(1140,1350,b);g.moveTo(X,y1);g.lineTo(X,y2);g.stroke();ink(12,'#ffd75a');g.stroke();for(const y of[y1,y2]){ink(26);g.beginPath();g.moveTo(X-46,y);g.lineTo(X+46,y);g.stroke();ink(12,'#ffd75a');g.stroke()}}],
[29.2,0,t=>{cam(150,40,mix(330,430,E(t/.9)),0);plate('up');wave_(2200,816-36*E(t/.9),t*.35,{fs:.9*(1-.45*E(t/.9))})}],
[30.17,1,t=>{cam(0,-20,120+70*t,0);plate('beach');for(const[x,y,s,i]of[[250,1210,.62,0],[560,1190,.56,1],[850,1215,.62,2]])dream(x,y,s);man('mason','flat',300,1520,.52,HIP);man('gran','flat',760,1520,.5,HIP);S0();g.save();g.translate(540,470);sepia();g.restore();const b=BK(P(t,.3,.5));S0();g.save();g.translate(540,430);g.scale(b,b);txt('1933',0,0,230,'#fff',K);g.restore()}],
[31.44,1,t=>{cam(0,-20,mix(40,150,t),0,5);plate('beach');for(const[x,y,s]of[[250,1210,.62],[560,1190,.56],[850,1215,.62]])dream(x,y,s);const c0=1;at();waveBack(t);sepia()}],
[32.2,0,t=>{cam(0,0,110+60*t,.02*sin(t*9),10*(1-t));plate('beach');wave_(1500,mix(800,640,t),t+1,{fs:1.2});at();for(let i=0;i<3;i++)dream(230+i*310+60*t,1010+i%2*70+30*sin(t*8+i),.62,1,.5*sin(t*4+i*2));wave_(2100,mix(860,820,t),t+3,{fs:1});spray(14,1250,t,4);sepia()}],
[33.3,1,t=>{const h=abs(sin(t*12));cam(60,-40,150+80*t,0,h>.96?5:0);plate('rock');man('mason','flat',330,1580,.7,{L:A.hip,R:[[280,-900],[mix(340,420,h),mix(-1120,-920,h)]],front:1,prop:()=>{g.save();g.translate(mix(340,420,h),mix(-1120,-920,h));g.rotate(-.4+.7*h);spr('q_chisel',-100,-150,.8,0);g.restore();ball(mix(340,420,h),mix(-1120,-920,h))}});sepia()}],
[34.3,1,t=>{cam(0,-200,mix(330,440,t),0);plate('rock');man('mason','sad',400,1610,.76,{...HIP,h:.05});sepia()}],
[35.1,1,t=>{const k=E(P(t,.0,.55));cam(0,-20,110+50*t,0);plate('rock');man('mason','shut',250,1570,.62,{...HIP,h:.04});sepia(1);S0();g.save();g.beginPath();g.moveTo(mix(1200,560,k),0);g.lineTo(1080,0);g.lineTo(1080,1920);g.lineTo(mix(1200,480,k),1920);g.closePath();g.clip();cam(0,-20,110+50*t,0);plate('rock');at();bh('oh',850,1570,.62,{flip:1,...HIP});g.restore()}],
[36.15,1,t=>{cam(0,-20,mix(60,170,t),0,3);plate('dry');wave_(1000,mix(120,440,E(t/.95)),t,{fs:.8,base:mix(20,190,E(t/.95))});const b=BK(P(t,.12,.32));S0();g.save();g.translate(540,430);g.scale(b,b);txt('2011',0,0,230,'#fff',K);g.restore()}],
[37.1,0,t=>{cam(0,0,mix(120,260,t),0,7);plate('dry');wave_(1500,mix(720,1050,EI(t/.85)),t+1,{fs:1.4});spray(16,900,t,8);tint('#1a2a6a',.15)}],
[37.95,1,t=>{cam(mix(-60,60,t/1.2),mix(80,-110,E(t/1.2)),mix(120,460,E(t/1.2)),0);plate('up');wave_(2200,790,t*.5,{fs:.7})}],
[39.15,0,t=>{cam(200,mix(0,-20,t),mix(420,330,t/.6),0);plate('up');wave_(2200,790,t*.5,{fs:.7});glint(700,860,P(t,.05,.5))}],
[39.7,1,t=>{cam(0,-20,mix(200,90,t),0);plate('vill');rad('rgba(255,220,140,.7)',.45,540,500,900);man('mason','flat',180,1410,.44,{...HIP});man('gran','shut',800,1420,.48,{L:[[-240,-800],[-330,-760]],R:A.hipR,h:-.05});bh('flat',540,1500,.56,{...HIP,h:.06})}],
[40.61,1,t=>{cam(20,-20,140+90*t,sway());plate('vill');bh('flat',250,1520,.62,{...HIP});man('kid','joy',700,1560,.56,{L:A.hip,R:[[270,-900],[330,-1130+26*sin(t*18)]],front:1,h:.05*sin(t*15)})}],
[41.34,0,t=>{cam(0,0,70+130*t,0);rays('#ffb45a','#ffc474',540,960);const b=BK(P(t,0,.16));dream(540,1200,1.3*b,1,.03*sin(t*12))}],
[41.7,1,t=>{const e=END-41.7;hook(1-E(t/(e-.05)),t)}],
];
const waveBack=t=>{wave_(1060,mix(200,760,E(t/.76)),t,{fs:1,base:mix(20,330,E(t/.76))})};
const sitB=(e,x,y,s,t)=>{at();spr('q_chair',x-40,y-420,1.35,0);man('beach',e,x,y,s,{legs:[[-20,-210],[150,-190]],ns:1,r:-.1,L:A.dn,R:[[270,-850],[250,-1010]],front:1,prop:()=>{spr('q_mug',250,-1070,.6,.05*sin(t*9));ball(262,-1010)}})};
