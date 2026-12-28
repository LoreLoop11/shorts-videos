const w0=(e='look',o={})=>man('wait',e,338,1530,.7,{h:-.02,L:[[-250,-760],[-236,-560]],R:[[250,-860],[60,-690]],front:1,ns:1,prop:()=>{spr('q_case',-238,-372,.92,.03);ball(-236,-545);watch()},...o});
const watch=()=>{g.fillStyle='#ffc93a';ink(9);g.beginPath();g.roundRect(70,-722,44,60,12);g.fill();g.stroke();ball(56,-690);g.fillStyle='#fffefa';g.beginPath();g.arc(104,-706,25,0,7);g.fill();g.stroke();ink(6);g.beginPath();g.moveTo(104,-720);g.lineTo(104,-705);g.lineTo(114,-700);g.stroke()};
const mug=(x,y,s=.72,dx=58,dy=30)=>()=>{spr('q_mug',x-dx,y-dy,s);ball(x,y)};
const careM=(e,x,y,s,o={})=>man('care',e,x,y,s,{L:A.hip,R:[[230,-860],[178,-770]],front:1,prop:mug(178,-770),...o});
const caseH=()=>{spr('q_case',-238,-372,.92,.03);ball(-236,-545)};
const Lc=[[-250,-760],[-236,-560]];
function hook(k,t){const s1=lsh('a',()=>{cam(0,0,0);careM('side',800,1330,.47,{ns:1})},1324,.34,.6,.34),s2=lsh('b',()=>{cam(0,0,0);w0('look')},1520,.36,.5,.36);cam(mix(0,-40,k),mix(0,-60,k),mix(0,230,k),0);plate('stop');s1();careM('side',800,1330,.47,{ns:1});s2();const tp=.03*sin(T*9)*(T>.2&&T<END-.6?1:0);w0('look',{h:-.02+tp})}
// seated on the bench, seen from the front
const sit=(c,e,x,y,s,o={})=>man(c,e,x,y,s,{legs:[[-84,-250],[88,-250]],ns:1,...o});
const busDream=(x,y,s,t)=>{at();spr('q_bus',x,y+6*sin(T*20),s,0)};
const wind=(n,a=.6)=>{at();for(let i=0;i<n;i++){const u=(T*1.1+i/n)%1,y=700+i*190;ink(9,`rgba(255,255,255,${a*sin(u*3.14)})`);g.beginPath();g.moveTo(-200+1500*u,y);g.quadraticCurveTo(-60+1500*u,y-34,90+1500*u,y+6);g.stroke()}};
const face=(e,z,o={},c='wait')=>{cam(0,-230,z,o.r||0);};
const S=[
[0,0,t=>hook(P(t,0,.9),t)],
[.72,1,t=>{cam(0,0,90+80*t,0);rays('#2a4a8a','#33569c');clock(540,900,1.45,t*2.2,t*26)}],
[1.21,1,t=>{cam(30,-40,120+90*t,sway());plate('stop');man('wait','joy',330,1570,.7,{L:Lc,R:[[250,-870],[330,-1060]],front:1,prop:()=>{caseH();ball(330,-1060)}});const b=BK(P(t,.02,.22));at();g.save();g.translate(720,540);g.scale(b,b);g.translate(-720,-540);bub(720,540,250,150,()=>spr('q_bus',720,545,.62,.03*sin(t*30)));g.restore()}],
[1.8,1,t=>{cam(0,-30,150+90*t,0);plate('stop0');man('lady','flat',215,1480,.56,{...HIP,h:.05});man('res','flat',868,1480,.56,{...HIP,h:-.05});careM('slyL',540,1560,.66)}],
[2.62,1,t=>{cam(150,-130,mix(260,520,E(t/1.1)),.01*sin(t*3));plate('stop');wind(5,.8);at();for(let i=0;i<5;i++){const u=(t*.7+i/5)%1;g.save();g.translate(-100+1300*u,500+i*160+60*sin(u*9+i));g.rotate(u*12+i);g.fillStyle=['#d98a2e','#c2582c','#e8b53a'][i%3];ink(7);g.beginPath();g.ellipse(0,0,30,14,0,0,7);g.fill();g.stroke();g.restore()}}],
[3.75,1,t=>{cam(-20,-90,250+100*t,sway());plate('stop');man('lady','shut',760,1500,.62,{L:A.hip,R:[[260,-900],[120,-1050]],front:1,h:-.05});sit('wait','smug',300,1540,.62,{noleg:0,legs:[[-74,0],[76,0]],...HIP})}],
[4.2,0,t=>{cam(0,-215,mix(420,560,t/.6),0);plate('stop');careM('slyL',540,1600,.78,{h:.03*sin(t*8)})}],
[4.82,1,t=>{cam(0,-20,110+90*t,sway());plate('stop');const tap=abs(sin(t*18));man('wait','flat',540,1570,.72,{L:Lc,R:A.hipR,front:1,prop:caseH,legs:[[-74,0],[86,-26*tap]],h:.03})}],
[5.5,0,t=>{cam(0,-20,60+120*t,0);rays('#ffb45a','#ffc474',540,960);const b=BK(P(t,0,.2));at();spr('q_dream',540,960,1.35*b,0);heart(540,640+14*sin(t*12),1.6*b)}],
[5.95,1,t=>{cam(-40,-30,140+90*t,sway());plate('kit');man('mom','grin',560,1570,.72,{L:A.hip,R:[[280,-830],[390,-900+26*sin(t*16)]],front:1,h:.05*sin(t*8),prop:()=>{g.save();g.translate(390+18*sin(t*16),-900+26*sin(t*16));g.rotate(.4);for(const[w,c]of[[30,K],[13,'#c98a4a']]){ink(w,c);g.beginPath();g.moveTo(0,90);g.lineTo(0,-170);g.stroke()}g.fillStyle='#c98a4a';ink(9);g.beginPath();g.ellipse(0,-200,34,50,0,0,7);g.fill();g.stroke();g.restore();ball(390+18*sin(t*16),-880+26*sin(t*16))}})}],
[6.95,0,t=>{cam(125,-100,mix(500,680,t/.5),0);plate('kit');at();for(let i=0;i<6;i++){const u=(t*1.3+i/6)%1;ink(20,`rgba(255,255,255,${.75*(1-u)})`);g.beginPath();const x=745+i*17-40,y=830-300*u;g.moveTo(x,y);g.quadraticCurveTo(x+40*sin(u*9),y-50,x,y-100);g.stroke()}}],
[7.35,1,t=>{cam(10,-160,mix(330,480,EO(t/.5)),.01*sin(t*20));plate('kit');man('mom','mad',540,1590,.76,{L:[[-280,-800],[40,-690]],R:[[280,-800],[-40,-720]],front:1,h:.03})}],
[8.12,1,t=>{cam(0,-150,mix(330,440,t/.8),0);plate('stop');w0('worry',{h:.05});clock(815,520,.7*BK(P(t,.05,.25)),-.9,t*9);}],
[8.93,1,t=>{const k=EO(P(t,.05,.42));cam(0,0,130+70*t,sway());plate('stop');sit('care','kind',mix(1250,745,k),1445-60*sin(k*3.14),.6,{L:A.hip,R:[[230,-860],[178,-770]],front:1,prop:mug(178,-770)});sit('wait',t>.45?'wat':'flat',330,1440,.6,{L:[[-240,-800],[-120,-640]],R:[[240,-800],[120,-640]],front:1})}],
[9.9,1,t=>{cam(-30,-170,mix(360,470,t),0);plate('stop');careM('stalk',560,1580,.76,{h:.05*sin(t*17)})}],
[10.75,0,t=>{cam(0,-120,280+90*t,0);plate('stop');sit('care','side',770,1480,.64,{L:A.hip,R:A.hipR});sit('wait','smug',300,1480,.64,{L:[[-240,-800],[-120,-640]],R:[[240,-800],[120,-640]],front:1,h:-.04})}],
[11.26,1,t=>{const k=EO(P(t,0,.3));cam(0,-60,170+120*t,0);plate('stop');careM('kind',250,1590,.72,{R:[[260,-820],[mix(300,560,k),-860]],prop:()=>{spr('q_mug',mix(240,560,k),-880,mix(.8,1.7,k));ball(mix(300,640,k),-840)}})}],
[12.31,1,t=>{cam(0,-170,mix(360,440,t),0);plate('stop');man('wait','flat',540,1590,.76,{L:Lc,R:[[270,-880],[250,-1060]],front:1,h:.14*sin(t*26),prop:()=>{caseH();ball(250,-1060,44)}})}],
[12.74,0,t=>{cam(10,-20,130+110*t,sway());plate('stop');man('wait','smug',500,1570,.72,{L:[[-280,-780],[-110,-560]],R:[[280,-780],[110,-560]],front:1,back:0,prop:()=>{spr('q_case',0,-520,.98,.03*sin(t*30));ball(-215,-520);ball(215,-520)}})}],
[13.71,1,t=>{cam(0,-225,mix(240,800,E(t/1.3)),.01*sin(t*6));plate('stop');tint('#4a4aa0',.25*P(t,.3,1));man('wait',t>.8?'shock':'lookdn',540,1590,.76,{...HIP,h:.05*E(t)})}],
[15.05,1,t=>{cam(mix(-40,70,E(t)),470,mix(520,650,t),0);plate('stop');tint('#4a4aa0',.15);wind(2,.4)}],
[15.95,1,t=>{cam(215,mix(230,-330,E(t/.75)),mix(560,440,t),0);plate('stop');tint('#4a4aa0',.15)}],
[16.65,0,t=>{cam(-60,-40,170+60*t,0);plate('stop');tint('#4a4aa0',.12);man('wait','oh',420,1570,.72,{L:Lc,R:A.dnR,front:1,prop:caseH,h:.08*sin(t*14)})}],
[17.21,1,t=>{cam(60,-120,mix(180,430,E(t/.55)),0);plate('stop');tint('#4a4aa0',.18);careM('flat',700,1500,.62,{h:.02})}],
[17.7,0,t=>{cam(0,-170,330+60*t,0);plate('stop');tint('#4a4aa0',.12);careM('soft',430,1620,.76,{h:.05});const b=BK(P(t,.18,.38));at();g.save();g.translate(740,520);g.scale(b,b);rrect(-190,-95,380,190,52,'#fff',14);g.fillStyle='#fff';ink(14);g.beginPath();g.moveTo(-120,88);g.lineTo(-170,170);g.lineTo(-40,88);g.stroke();g.fill();txt('Gary?',0,6,108);g.restore()}],
[18.32,0,t=>{cam(0,-225,mix(560,740,EO(t/.35)),0,3);plate('stop');tint('#4a4aa0',.2);man('wait','shock',540,1590,.76,{...HIP,h:-.05})}],
[18.83,1,t=>{cam(0,mix(-200,110,E(t/.6)),mix(420,520,t),0);plate('stop');man('wait','lookdn',540,1590,.76,{L:[[-300,-800],[-120,-700]],R:[[300,-800],[120,-700]],front:1,h:.07})}],
[19.68,1,t=>{cam(0,0,50+130*t,.008*sin(t*30));flat('#6a6f8c','#454a68');hands(t,P(t,.35,.95))}],
[20.72,0,t=>{cam(0,-225,mix(600,700,t/.35),0);plate('stop');const k=P(t,.05,.22);tint('#4a4aa0',.2);man(k<.5?'wait':'wo',k<.5?'lookdn':'lookdn',540,1590,.76,{...HIP,h:.03});flash(P(t,.1,.3),.85)}],
[21.02,1,t=>{cam(0,-120,mix(420,240,E(t/.7)),0);plate('stop');tint('#4a4aa0',.18);man('wo','sad',540,1590,.76,{L:[[-280,-820],[-110,-740]],R:[[280,-820],[110,-740]],front:1,h:.02*sin(t*3)});spot(540,860,700,.5)}],
[21.71,1,t=>{cam(-40,-30,140+60*t,0);plate('kit');const a=1-E(P(t,.25,.95));if(a>.02){const m=bakeG(()=>{cam(0,0,0);man('mom','kind',540,1500,.68,{...HIP,ns:1})});at();g.globalAlpha=a;g.drawImage(m,0,0);g.globalAlpha=1}tint('#4a5a9a',.6*P(t,.1,.8))}],
[22.72,0,t=>{cam(0,0,60+120*t,0);flat('#3a3a5e','#241f3e');spot(540,860,700,.4);at();spr('q_frame',540,860,1.5,.01*sin(t*3));}],
[23.79,1,t=>{cam(mix(60,-30,E(t)),-40,mix(330,190,E(t/1.2)),0);plate('stop');tint('#4a4aa0',.1);man('wo','lookdn',mix(420,250,E(t)),1590,.72,{...HIP,h:-.05})}],
[24.85,1,t=>{cam(0,mix(60,-170,E(t/1)),mix(20,330,E(t/1.2)),0);plate('home');}],
[26.12,1,t=>{cam(0,-60,160+80*t,sway());plate('home');man('res','lookdn',300,1530,.64,{L:A.hip,R:[[260,-880],[190,-1070]],front:1,h:.08*sin(t*4)});man('lady','worry',780,1530,.64,{L:[[-260,-880],[-190,-1070]],R:A.hipR,front:1,h:-.08*sin(t*4)});qm(300,560,190,P(t,.3,.55));qm(790,560,190,P(t,.6,.85),'#8fe0ff')}],
[27.6,1,t=>{const f=T*8;cam(0,0,60+60*t,sway());plate('home');const q=(c,e,x,a,s,p)=>man(c,e,x,a-12*abs(sin(f+p)),s,{legs:run(f+p,60,24),L:A.dn,R:A.dnR});q('lady','flat',620,mix(1130,1290,t),mix(.27,.42,t),1);q('res','worry',470,mix(1200,1480,t),mix(.38,.6,t),0)}],
[28.53,0,t=>{const f=T*9;cam(0,-20,130+60*t,sway());plate('stop0');man('res','worry',mix(300,640,t),1560-14*abs(sin(f)),.68,{L:Lc,R:[[250,-820],[230,-700]],front:1,prop:caseH,legs:run(f,70,26)});const b=BK(P(t,.1,.3));at();g.save();g.translate(780,520);g.scale(b,b);g.translate(-780,-520);bub(780,520,170,125,()=>spr('q_dream',780,520,.5));g.restore()}],
[29.64,1,t=>{cam(0,-60,mix(60,330,E(t/1.2)),0);plate('home');at();const w=T*7;const fx=745,fy=1090;for(const[wd,cc]of[[30,K],[14,'#dfe5f0']]){ink(wd,cc);g.beginPath();g.moveTo(fx,fy);g.lineTo(fx,fy-500);g.stroke()}g.save();g.translate(fx+8,fy-490);for(let k=0;k<3;k++){g.fillStyle=['#2a2632','#e8303e','#ffc93a'][k];ink(10);g.beginPath();g.moveTo(0,k*56);for(let x=0;x<=220;x+=20)g.lineTo(x,k*56+12*sin(x*.03+w)*x/220);for(let x=220;x>=0;x-=20)g.lineTo(x,k*56+56+12*sin(x*.03+w)*x/220);g.closePath();g.stroke();g.fill()}g.restore()}],
[30.78,1,t=>{const k=EI(P(t,.12,.42));cam(40,-40,130+70*t,0,t>.42&&t<.62?14:0);plate('stop0');plate('sign',F,0,mix(-1400,0,k));if(k>=1)puff(722,1390,8,40,250,P(t,.42,.85),4,'#cfc6ba','#fff');man('care',k<1?'side':'smug',330,1570,.7,{L:A.hip,R:[[270,-880],[380,-1010]],front:1,h:-.05,prop:()=>{g.save();g.translate(380,-1010);g.rotate(-.2+.5*k);spr('q_chisel',-110,-160,.8,0);g.restore();ball(380,-1010)}})}],
[32.05,1,t=>{cam(0,-10,mix(260,40,EO(t/.6)),0);plate('stop0');plate('sign');careM('kind',330,1570,.66);glint(790,480,P(t,.25,.75))}],
[32.99,1,t=>{cam(0,-60,150+60*t,0);rays('#4a4a86','#545494',540,980);man('wo','lookdn',540,1680,.8,{noleg:1,ns:1,...HIP,h:.05*sin(t*4)});const I=[['q_bell',-1],['q_dream',1],['q_frame',-1],['q_clock',1],['q_mug',-1]];I.forEach(([n,d],i)=>{const u=P(t,i*.09,.6+i*.09);at();g.globalAlpha=1-u*u;spr(n,540+d*(120+520*u),700-420*u+60*i*u,.42,d*u*2);g.globalAlpha=1})}],
[34.1,1,t=>{cam(0,-40,mix(130,200,t),0);rays('#ffc04a','#ffd070',540,900);at();const b=BK(P(t,.12,.36));man('wo','soft',300,1650,.7,{noleg:1,ns:1,...HIP,h:.05});g.save();at();g.translate(735,680);g.scale(b,b);g.translate(-735,-680);bub(735,680,215,240,()=>{at();g.save();g.beginPath();g.ellipse(735,680,230,285,0,0,7);g.clip();im('sign',735-182*.92-180,680+330*.92,.92);g.restore()});g.restore()}],
[35.1,0,t=>{cam(150,-330,mix(420,560,t),0);plate('stop')}],
[36.17,1,t=>{const k=EO(P(t,0,.2));cam(0,-20,170+50*t,0);plate('stop');sit('wo','flat',500,mix(1390,1440,k),.62,{L:[[-240,-800],[-120,-640]],R:[[240,-800],[120,-640]],front:1})}],
[36.54,1,t=>{cam(0,-30,110+70*t,0);plate('stop');const m=(c,e,x,p)=>sit(c,e,x,1440,.5,{L:[[-240,-800],[-120,-640]],R:[[240,-800],[120,-640]],front:1,h:.04*sin(T*2+p)});m('lady','flat',235,0);m('wo','flat',515,1);m('res','flat',795,2)}],
[37.02,1,t=>{cam(0,-210,mix(420,520,t/1.4),0);plate('stop');sit('wo',t<.45?'worry':t<.75?'soft':'kind',540,1590,.76,{L:[[-240,-800],[-120,-640]],R:[[240,-800],[120,-640]],front:1,h:.02});tint('#3a4aa0',.5*(1-E(P(t,.2,.8))));rad('rgba(255,214,130,.8)',.55*E(P(t,.3,.9)),300,500,800)}],
[38.44,1,t=>{const k=EO(P(t,0,.3));cam(0,-60,170+70*t,0);plate('stop');careM('stalk',240,1580,.7,{R:[[260,-820],[mix(300,440,k),-850]],prop:()=>{spr('q_mug',mix(240,400,k),-880,1);ball(mix(300,450,k),-850)}});sit('wo','soft',800,1540,.64,{flip:1,...HIP})}],
[39.3,0,t=>{cam(0,-200,mix(380,470,t),0);plate('stop');man('wo',t>.35?'kind':'soft',540,1590,.76,{L:A.hip,R:[[260,-840],[150,-790]],front:1,h:.05*sin(t*11),prop:mug(178,-770,.95,70,30)})}],
[40.22,1,t=>{const f=T*7;cam(0,-10,mix(150,60,t),0);plate('home');const s=mix(.62,.44,t/1.5),y=mix(1560,1330,t/1.5);man('care','kind',650+0*t,y-8*abs(sin(f)),s,{L:[[-240,-800],[-300,-690]],R:A.hipR,legs:run(f,50,20)});man('wo','grin',400,y-8*abs(sin(f+1)),s,{L:A.dn,R:[[240,-800],[300,-690]],legs:run(f+1,50,20),h:.05*sin(t*5)})}],
[41.2,0,t=>{cam(0,-200,mix(330,420,t/.5),0);plate('home');man('wo','soft',540,1590,.76,{L:A.hip,R:[[260,-880],[200,-1080]],front:1,h:.08})}],
[41.7,1,t=>{const e=END-41.7;hook(1-E(t/(e-.05)),t);const k=1-P(t,.05,.45);if(k>0){tint('#2a2a7a',.75*k)}}],
];
// two hands held up to look at, ageing as we watch
function hands(t,k){for(const d of[-1,1]){at();g.save();g.translate(540+d*235,1010+10*sin(T*2+d));g.scale(d,1);g.rotate(.1+k*.012*sin(T*42+d));
 const skin=k>.02?`rgb(${255-14*k},${252-24*k},${246-32*k})`:'#fffcf6',f=(a,b,c,e,w)=>{for(const[q,m]of[[w+26,K],[w,skin]]){ink(q,m);g.beginPath();g.moveTo(a,b);g.quadraticCurveTo((a+c)/2+(k*12),(b+e)/2,c,e);g.stroke()}};
 for(const[q,m]of[[214,K],[186,'#e8b53a']]){ink(q,m);g.lineCap='butt';g.beginPath();g.moveTo(20,330);g.lineTo(130,1300);g.stroke()}
 const F=[[-92,-30,-128,-250],[-32,-60,-44,-318],[34,-60,48,-306],[96,-30,134,-226]];
 F.forEach(q=>f(...q,62-6*k));f(-96,120,-218,-10,66-6*k);
 g.fillStyle=skin;ink(15);g.beginPath();g.moveTo(-124,-40);g.quadraticCurveTo(0,-84,126,-40);g.quadraticCurveTo(150,110,104,240);g.lineTo(-84,240);g.quadraticCurveTo(-146,130,-124,-40);g.closePath();g.stroke();g.fill();F.forEach(([a,b,c,e])=>{ink(62-6*k,skin);g.beginPath();g.moveTo(a,b+50);g.lineTo(mix(a,c,.25),mix(b,e,.25));g.stroke()});ink(66-6*k,skin);g.beginPath();g.moveTo(-60,140);g.lineTo(-130,88);g.stroke();
 g.fillStyle='rgba(255,141,141,.28)';for(const[a,b,c,e]of F){g.beginPath();g.arc(c,e,24,0,7);g.fill()}
 for(const[w,m]of[[0,0]]){g.fillStyle='#fff';ink(15);g.beginPath();g.roundRect(-112,226,242,92,20);g.fill();g.stroke()}
 g.globalAlpha=k;ink(8,'#a98f98');for(const[a,b,c,e]of F)for(const u of[.35,.62]){const x=mix(a,c,u),y=mix(b,e,u);for(const o of[-9,9]){g.beginPath();g.moveTo(x-22,y+o);g.quadraticCurveTo(x,y+o-9,x+22,y+o);g.stroke()}}
 for(const[a,b,c,e,h]of[[-80,60,70,44,-22],[-70,110,86,96,-22],[-56,160,80,150,-20],[-160,48,-128,78,-6]]){g.beginPath();g.moveTo(a,b);g.quadraticCurveTo((a+c)/2,(b+e)/2+h,c,e);g.stroke()}
 ink(9,'rgba(120,140,190,.55)');for(const[a,b,c,e]of[[-40,200,-30,10],[20,206,30,0],[70,196,84,20]]){g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(a+22,(b+e)/2,c,e);g.stroke()}
 g.fillStyle='rgba(190,130,90,.6)';for(const[a,b,r]of[[-70,20,13],[60,70,15],[100,130,10],[-20,120,11],[10,40,8],[50,180,12]]){g.beginPath();g.arc(a,b,r,0,7);g.fill()}
 g.globalAlpha=1;g.restore()}}
const bakeG=f=>{const c0=C;const keep=document.createElement('canvas');keep.width=1080;keep.height=1920;keep.getContext('2d').drawImage(cv,0,0);const r=bakeM(f);S0();g.globalAlpha=1;g.drawImage(keep,0,0);C=c0;return r};
