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

const say=(a,b)=>Math.floor(T*9)%2?a:b;
const signW=(x,y,s,n,r=0)=>{at();g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);for(const[w,c]of[[60,K],[26,'#ffcf3a']]){g.lineJoin='round';ink(w,c);g.fillStyle=c;g.beginPath();g.moveTo(0,-190);g.lineTo(215,170);g.lineTo(-215,170);g.closePath();g.stroke();g.fill()}txt(n,0,60,210,K,'#ffcf3a');g.restore()};
const card=(n,t)=>{cam(0,0,60+140*t,0,t<.12?14:0);rays('#c8323e','#d8444e',540,900);const b=BK(P(t,0,.18));signW(540,900,1.7*b,String(n),.03*sin(t*22)*(1-P(t,0,.6)))};
const post=(x,y,s,a,b,c='#fffefa')=>{at();g.save();g.translate(x,y);g.scale(s,s);for(const[w,k]of[[52,K],[26,'#c98a4a']]){ink(w,k);g.beginPath();g.moveTo(0,0);g.lineTo(0,-420);g.stroke()}g.fillStyle=c;ink(16);g.beginPath();g.roundRect(-230,-660,460,290,26);g.fill();g.stroke();txt(a,0,-585,66,'#e8303e',c);txt(b,0,-470,120,K,c);g.restore()};
const shoe=(x,y,s,r=0,fl=1)=>{at();shoe0(x,y,s,r,fl)};
const shoe0=(x,y,s,r=0,fl=1)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s*fl,s);g.fillStyle='#e8303e';ink(16);g.beginPath();g.moveTo(-150,-130);g.quadraticCurveTo(-110,-100,-60,-140);g.quadraticCurveTo(20,-60,130,-40);g.quadraticCurveTo(190,-20,180,40);g.lineTo(-160,40);g.quadraticCurveTo(-180,-50,-150,-130);g.closePath();g.fill();g.stroke();g.fillStyle='#fffefa';g.beginPath();g.roundRect(-172,30,362,46,22);g.fill();g.stroke();ink(13,'#fffefa');for(const i of[0,1,2]){g.beginPath();g.moveTo(-34+i*42,-112+i*26);g.lineTo(-62+i*42,-66+i*24);g.stroke()}ink(20,'#ffd24a');g.beginPath();g.moveTo(-120,0);g.quadraticCurveTo(-20,20,60,-30);g.stroke();g.restore()};
const towel=(y0=560,s=1,w=0)=>{at();g.save();g.translate(795,y0);g.scale(s,s);const h=600,L=-185,Rr=185,wv=x=>14*sin(x*.03+T*2)*w;g.beginPath();g.moveTo(L+34,-26);g.quadraticCurveTo(0,-70,Rr-34,-26);g.lineTo(Rr,h);for(let x=Rr;x>=L;x-=20)g.lineTo(x,h+wv(x)+10*sin(x*.05));g.closePath();ink(18);g.stroke();g.save();g.clip();for(let i=0;i<9;i++){g.fillStyle=i%2?'#ff5a78':'#fff6ea';g.fillRect(-260,-90+i*82,520,84)}for(const x of[-110,20,130]){const q=g.createLinearGradient(x-46,0,x+46,0);q.addColorStop(0,'rgba(60,10,60,0)');q.addColorStop(.5,'rgba(60,10,60,.18)');q.addColorStop(1,'rgba(60,10,60,0)');g.fillStyle=q;g.fillRect(x-46,-90,92,800)}g.restore();ink(9,'#fff6ea');for(let x=L+14;x<Rr;x+=26){g.beginPath();g.moveTo(x,h+wv(x)+8);g.lineTo(x,h+wv(x)+34);g.stroke()}g.restore()};
const alarmB=(x,y,s,on)=>{at();g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#f4f2fa';ink(18);g.beginPath();g.arc(0,0,300,0,7);g.fill();g.stroke();g.fillStyle='#d8d4e6';g.beginPath();g.arc(0,0,232,0,7);g.fill();ink(9);g.stroke();for(let i=0;i<24;i++){const a=i/24*6.283;ink(12);g.beginPath();g.moveTo(250*Math.cos(a),250*sin(a));g.lineTo(280*Math.cos(a),280*sin(a));g.stroke()}g.restore();spr('q_bird'+(on?'s':''),x-10,y+16,.92*s);g.fillStyle=on?'#ff3a48':'#8a2030';ink(10);g.beginPath();g.arc(x+200*s,y-200*s,30*s,0,7);g.fill();g.stroke();if(on)for(let i=0;i<3;i++){ink(14,'#ffd24a');g.beginPath();g.arc(x,y,(350+i*56)*s,-.5,.5);g.stroke();g.beginPath();g.arc(x,y,(350+i*56)*s,2.64,3.64);g.stroke()}};
const machine=(x,y,s,on,r=0)=>{at();g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);g.fillStyle='#f2b632';ink(18);g.beginPath();g.roundRect(-190,-290,380,580,44);g.fill();g.stroke();g.fillStyle='#c98a1a';g.fillRect(-181,190,362,40);g.fillStyle='#1e2a34';ink(12);g.beginPath();g.roundRect(-140,-230,280,170,18);g.fill();g.stroke();txt('0.00',0,-140,100,on?'#6aff8a':'#3a8a54','#1e2a34');for(let i=0;i<4;i++){ink(14);g.beginPath();g.moveTo(-90,0+i*34);g.lineTo(90,0+i*34);g.stroke()}g.fillStyle=on?'#ff3a48':'#7a2430';ink(11);g.beginPath();g.arc(0,-330,34,0,7);g.fill();g.stroke();g.restore()};
const pay=(x,y,s,k)=>{at();g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#fff6ea';ink(16);g.beginPath();g.roundRect(-270,-170,540,340,20);g.fill();g.stroke();g.beginPath();g.moveTo(-262,-160);g.lineTo(0,30);g.lineTo(262,-160);g.stroke();txt('PAY',0,100,110,'#2f8a4a','#fff6ea');for(let i=0;i<16;i++){const u=Math.max(0,k*1.5-i*.03);if(!u)continue;const a=rnd(i)*3-3.05;g.save();g.translate(Math.cos(a)*420*u,-120+sin(a)*330*u+380*u*u);g.rotate(i+u*6);g.fillStyle=i%2?'#e8c070':'#6a4a3a';ink(9);g.beginPath();g.ellipse(0,0,34,18,0,0,7);g.fill();g.stroke();g.restore()}g.restore()};
const tag=(s,x,y,z,t)=>{const b=BK(t);if(b>.01){at();g.save();g.translate(x,y);g.rotate(-.05);g.scale(b,b);txt(s,0,0,z,'#fff',K);g.restore()}};
const big=(s,t)=>{const b=BK(P(t,.04,.24));S0();g.save();g.translate(540,430);g.scale(b,b);txt(s,0,0,230,'#fff',K);g.restore()};

const legShoes=(f,a=130,l=60)=>()=>{const L=run(f,a,l);shoe0(L[0][0]-16,L[0][1]-22,.62,0,-1);shoe0(L[1][0]+16,L[1][1]-22,.62,0,1)};
const rn=(e,x,y,s,f,o={})=>man('beach',e,x,y-34*abs(sin(f)),s,{L:UP,R:UPR,legs:run(f,130,60),front:1,prop:legShoes(f),...o});
const chill=(e,t,h)=>{plate('beach');wave_(1010,h,T,{fs:.95,base:40});sitB(e,500,1500,.7,t)};
const S=[
[0,0,t=>{cam(0,-20,60+90*t,0);chill('smug',t,mix(420,560,t/.45))}],
[.43,1,t=>{cam(0,0,60+90*t,0);rays('#c8323e','#d8444e',540,900);signW(540,600,.95*BK(P(t,0,.16)),'1',-.03);signW(290,1080,.95*BK(P(t,.14,.3)),'2',-.08);signW(790,1080,.95*BK(P(t,.28,.44)),'3',.08)}],
[1.25,1,t=>{cam(0,-150,mix(300,430,t/1.3),0,2);chill(t>.75?'grin':'smug',t,mix(560,760,t/1.3))}],
[2.6,1,t=>card(1,t)],
[3.16,0,t=>{cam(0,-10,120+100*t,sway());plate('beach');post(700,1420,1.0*BK(P(t,0,.2)),'LAND','$12');bh('joy',300,1560,.66,{L:UP,R:[[270,-900],[380,-1010]],front:1})}],
[4.6,1,t=>{cam(mix(-160,120,t/.7),-20,150,0);plate('beach')}],
[5.3,1,t=>{cam(0,-40,150+80*t,0);plate('vill');man('mason','flat',215,1480,.56,{...HIP,h:.1*sin(t*9)});man('kid','flat',850,1490,.46,{...HIP,h:.1*sin(t*9+1)});man('gran','mad',530,1540,.62,{...HIP,h:.1*sin(t*9+2)})}],
[6.3,1,t=>{cam(0,-60,190+90*t,.01*sin(t*8));plate('beach');bh('joy',540,1580,.76,{L:UP,R:UPR,h:.07*sin(t*13)});for(let i=0;i<12;i++){const u=(t*.9+rnd(i))%1;at();g.save();g.translate(rnd(i+9)*1080,300+1200*u);g.rotate(i+u*9);g.fillStyle=['#ffd24a','#ff5a78','#4ac8a0'][i%3];ink(6);g.fillRect(-20,-12,40,24);g.strokeRect(-20,-12,40,24);g.restore()}}],
[7.54,1,t=>card(2,t)],
[8.05,0,t=>{cam(180,mix(-40,10,E(t/.7)),mix(140,460,E(t/.7)),0,t<.15?8:0);plate('rock');lines(12,.6)}],
[9.3,1,t=>{const z=[[8.43,690],[8.74,835],[9.2,975],[9.51,1115]];let y=690;cam(178,10,430+40*t,0,t%.32<.06?5:0);plate('rock');spot(540,mix(480,1130,E(P(t,.0,1.0))),430,.62)}],
[10.87,0,t=>{cam(0,0,mix(60,150,t),0);plate('beach');const k=EO(P(t,.05,.3));at();ink(38);g.setLineDash([70,48]);g.beginPath();g.moveTo(-100,860);g.lineTo(-100+1300*k,860);g.stroke();ink(20,'#ff4a58');g.beginPath();g.moveTo(-100,860);g.lineTo(-100+1300*k,860);g.stroke();g.setLineDash([]);const b=BK(P(t,.28,.5));for(const x of[250,540,830])arrow(x,1190+18*sin(t*14),0,1.15*b)}],
[11.8,1,t=>{const k=EO(P(t,.1,.35));cam(20,-10,110+90*t,0);plate('rock');towel(mix(100,560,k),1,1-k*.7);bh('grin',300,1580,.7,{L:A.hip,R:[[270,-880],[430,mix(-1230,-1130,k)]],front:1})}],
[12.6,0,t=>{cam(178,10,mix(380,440,t/.6),0);plate('rock');towel(560,1,.5)}],
[13.18,1,t=>card(3,t)],
[13.8,0,t=>{cam(0,-200,mix(360,500,t/.9),0,t<.12?6:0);plate('vill');man('gran','mad',540,1590,.76,HIP)}],
[14.7,1,t=>{const k=EO(P(t,.05,.35));cam(0,-20,130+60*t,0);plate('vill');man('gran','flat',270,1560,.68,{L:A.hip,R:[[260,-840],[mix(300,430,k),-880]],front:1});bh('skep',830,1560,.64,{flip:1});shoe(mix(420,545,k),1010,.55);shoe(mix(440,575,k),955,.5)}],
[15.51,0,t=>{cam(0,0,70+100*t,0);rays('#ffc04a','#ffd070',540,900);const b=BK(P(t,0,.16));shoe(480,800,1.35*b,-.08);shoe(610,1080,1.35*b,.04)}],
[15.85,1,t=>{cam(0,-160,mix(330,400,t/.5),0);plate('vill');bh('skep',540,1600,.78,{L:A.hip,R:[[270,-820],[150,-980]],front:1,h:.07,prop:()=>{shoe0(130,-1010,.7,.2*sin(t*14));ball(150,-960)}})}],
[16.35,0,t=>{cam(0,-215,mix(460,600,t/.9),0);plate('vill');man('gran',t>.42&&t<.54?'shut':'flat',540,1590,.76,HIP)}],
[17.27,1,t=>{const k=EI(P(t,.32,.55));cam(0,-10,110+50*t,0,t>.54&&t<.75?16:0);plate('beach');dream(690,mix(-100,1270,k),1.15);bh(k<1?'skep':'grin',255,1540,.62,{L:A.hip,R:[[260,-900],[320,-1100]],front:1});if(k>=1)puff(690,1270,9,44,430,P(t,.55,1.0),3,'#e0c48a','#fff3d0')}],
[18.4,1,t=>{cam(0,-10,90+60*t,0);plate('beach');const u=(t*1.1)%1;at();g.fillStyle='#ffd24a';ink(12);g.beginPath();g.arc(mix(-60,1140,u),560-330*sin(u*3.14),84,0,7);g.fill();g.stroke();dream(770,1230,.95);tint('#1a2060',.45*Math.pow(abs(Math.cos(u*3.14)),3));sitB('smug',390,1520,.62,t)}],
[19.3,0,t=>{cam(-10,-150,mix(300,390,t/.7),0);plate('beach');dream(860,1250,.9);sitB('joy',500,1560,.76,t)}],
[20.0,1,t=>{cam(0,0,110+40*t,.03*sin(t*33),30);plate('beach');dream(800,1240,.8,1,.05*sin(t*40));bh('shock',430,1560,.7,{L:UP,R:UPR,r:.07*sin(t*31),legs:[[-120,0],[122,0]]});puff(540,1560,9,34,520,(t*1.5)%1,5,'#e0c48a','#fff3d0')}],
[20.92,1,t=>{const k=E(P(t,.05,.75));cam(0,0,90+60*t,0,4*(1-k));if(k<1)plate('beach');g.save();S0();g.globalAlpha=k;plate('dry',F,0,0,1,k);g.restore();at();const y=mix(1090,905,k);if(k<.98){g.fillStyle='#bfeeff';ink(12);for(let i=0;i<26;i++){g.beginPath();g.arc(-300+i*66,y+10*sin(t*20+i),(30+16*rnd(i))*(1-k*.7),0,7);g.fill();g.stroke()}}}],
[21.75,0,t=>{cam(20,-20,170+90*t,0);plate('dry');bh('oh',330,1570,.7,{...HIP});for(let i=0;i<3;i++){at();spr('q_fish',640+i*130,1200+i*110-110*abs(sin(t*14+i*2)),.34,.5*sin(t*17+i*2),i%2)}}],
[22.39,1,t=>{cam(0,-90,200+100*t,0);plate('dry');bh('joy',540,1580,.76,{L:[[-270,-900],[-330,-1120]],R:[[270,-900],[330,-1120]],front:1,h:.07*sin(t*13),prop:()=>{spr('q_fish',-340,-1170,.5,.3*sin(t*24));spr('q_fish',345,-1170,.5,-.3*sin(t*26),1);ball(-330,-1110);ball(330,-1110)}})}],
[23.75,1,t=>{cam(0,-200,mix(330,420,t/.6),0);plate('vill');tint('#3a4aa0',.15);man('gran','flat',540,1590,.76,HIP)}],
[24.37,0,t=>{cam(0,-225,mix(620,700,t/.3),0);plate('vill');tint('#3a4aa0',.2);man('gran','mad',540,1590,.76,HIP)}],
[24.69,1,t=>{cam(0,0,60+160*t,0,t<.15?10:0);rays('#c8323e','#d8444e',540,900);const b=1+.25*(1-EO(P(t,0,.2)));shoe(480,800,1.35*b,-.08);shoe(610,1080,1.35*b,.04);lines(12,.5*(1-P(t,.1,.6)))}],
[25.3,1,t=>{const f=T*24;cam(0,0,40+90*t,.014*sin(f),5);plate('dry');wave_(1000,60+300*t,t,{fs:.6,base:70});rn('shock',540,mix(1330,1560,t/.9),mix(.5,.74,t/.9),f)}],
[26.2,0,t=>{const f=T*26;cam(0,430,470,.02*sin(f),6);plate('dry');rn('shock',540,1560,.76,f);puff(540,1560,6,40,300,(t*2.5)%1,5,'#e0c48a','#fff3d0')}],
[27.1,1,t=>{cam(0,-20,mix(60,150,t/.7),0,6);plate('dry');wave_(1060,mix(300,640,E(t/.7)),t+1,{fs:1,base:mix(20,200,t/.7)});spray(12,900,t,3)}],
[27.75,0,t=>{cam(0,-20,130+90*t,.02*sin(t*4));plate('dry');wave_(1420,560,t,{fs:.8});at();spr('q_chair',540,930+24*sin(t*7),1.1,.5+.2*sin(t*6));wave_(1980,850,t+2,{fs:.8})}],
[28.62,1,t=>{cam(0,-10,120+80*t,.02*sin(t*8),6*(1-t));plate('beach');wave_(1400,mix(640,700,t),t+1,{fs:1.1});dream(560,1120+30*sin(t*7),1.15,1,.25*sin(t*4)+.2);wave_(2050,mix(880,960,t),t+3,{fs:1});spray(14,1200,t,4)}],
[29.72,1,t=>{const f=T*24;cam(0,0,120+80*t,.01*sin(f),4);plate('up');rn('worry',500,mix(1480,1400,t),.6,f);wave_(2150,mix(560,740,t),t+1,{});spray(12,1500,t,6)}],
[30.75,0,t=>{cam(0,20,mix(200,300,t/.6),0,7);plate('up');wave_(2200,mix(720,860,t/.6),t+2,{fs:1.25});spray(18,1420,t,9)}],
[31.33,1,t=>{cam(110,-20,mix(120,280,t/1.1),0,3*(1-t));plate('up');wave_(2200,mix(760,816,EO(t/1.1)),t,{fs:1});spray(8,1440,t,2)}],
[32.45,0,t=>{cam(150,40,mix(330,430,E(t/.9)),0);plate('up');wave_(2200,816-36*E(t/.9),t*.35,{fs:.9*(1-.45*E(t/.9))})}],
[33.42,1,t=>{cam(178,-10,mix(260,340,t/.8),0,t<.12?6:0);plate('rock');glint(690,640,P(t,.15,.6));tag('REAL',600,330,190,P(t,.3,.5))}],
[34.24,1,t=>{cam(0,0,60+80*t,0);rays('#3aa0c8','#4ab0d8',540,900);at();const w=T*7,b=BK(P(t,0,.2));g.save();g.translate(540,900);g.scale(b,b);const e=x=>16*sin(x*.012+w);g.beginPath();for(let x=-390;x<=390;x+=20)g.lineTo(x,-260+e(x));for(let x=390;x>=-390;x-=20)g.lineTo(x,260+e(x));g.closePath();g.fillStyle='#fffefa';ink(20);g.stroke();g.fill();g.fillStyle='#e0243c';g.beginPath();g.arc(0,e(0),150,0,7);g.fill();g.restore()}],
[35.03,1,t=>{cam(0,-20,120+70*t,0);plate('beach');for(const[x,y,s,i]of[[250,1210,.62,0],[560,1190,.56,1],[850,1215,.62,2]])dream(x,y,s);man('mason','flat',300,1520,.52,HIP);man('gran','flat',760,1520,.5,HIP);S0();g.save();g.translate(540,470);sepia();g.restore();const b=BK(P(t,.2,.4));S0();g.save();g.translate(540,430);g.scale(b,b);txt('1933',0,0,230,'#fff',K);g.restore()}],
[36.12,1,t=>{cam(0,-20,mix(40,150,t),0,5);plate('beach');for(const[x,y,s]of[[250,1210,.62],[560,1190,.56],[850,1215,.62]])dream(x,y,s);const c0=1;at();waveBack(t);sepia()}],
[36.9,0,t=>{cam(0,0,110+60*t,.02*sin(t*9),10*(1-t));plate('beach');wave_(1500,mix(800,640,t),t+1,{fs:1.2});at();for(let i=0;i<3;i++)dream(230+i*310+60*t,1010+i%2*70+30*sin(t*8+i),.62,1,.5*sin(t*4+i*2));wave_(2100,mix(860,820,t),t+3,{fs:1});spray(14,1250,t,4);sepia()}],
[37.5,1,t=>{const h=abs(sin(t*12));cam(60,-40,150+80*t,0,h>.96?5:0);plate('rock');man('mason','flat',330,1580,.7,{L:A.hip,R:[[280,-900],[mix(340,420,h),mix(-1120,-920,h)]],front:1,prop:()=>{g.save();g.translate(mix(340,420,h),mix(-1120,-920,h));g.rotate(-.4+.7*h);spr('q_chisel',-100,-150,.8,0);g.restore();ball(mix(340,420,h),mix(-1120,-920,h))}});sepia()}],
[38.7,0,t=>{cam(0,-200,mix(330,440,t),0);plate('rock');man('mason','sad',400,1610,.76,{...HIP,h:.05});sepia()}],
[39.42,1,t=>{cam(0,-20,mix(60,170,t),0,3);plate('dry');wave_(1000,mix(120,440,E(t/.95)),t,{fs:.8,base:mix(20,190,E(t/.95))});big('2011',t)}],
[40.3,0,t=>{cam(0,0,mix(120,260,t),0,7);plate('dry');wave_(1500,mix(720,1050,EI(t/.85)),t+1,{fs:1.4});spray(16,900,t,8);tint('#1a2a6a',.15)}],
[41.05,1,t=>{cam(mix(-60,60,t/1.2),mix(80,-110,E(t/1.2)),mix(120,460,E(t/1.2)),0);plate('up');wave_(2200,790,t*.5,{fs:.7})}],
[42.1,0,t=>{cam(200,mix(0,-20,t),mix(420,330,t/.6),0);plate('up');wave_(2200,790,t*.5,{fs:.7});glint(700,860,P(t,.05,.5))}],
[43.2,1,t=>{cam(0,-20,130+70*t,0);plate('vill');bh('grin',330,1550,.66,{L:A.hip,R:UPR,front:1});dream(770,1330,.95*BK(P(t,.05,.28)))}],
[44.5,0,t=>{cam(0,-20,130+80*t,0);plate('vill');post(720,1470,1.0*BK(P(t,0,.18)),'SOLD','$900K');bh(t>.35?'worry':'flat',300,1570,.68,{L:[[-270,-780],[-250,-520]],R:[[270,-780],[250,-520]],front:1})}],
[45.62,1,t=>{cam(150,0,mix(260,330,t/.8),0);plate('rock');towel(560,1,1);glint(700,620,P(t,.2,.6))}],
[46.36,0,t=>{cam(0,-20,mix(130,60,E(t/.8)),0);plate('rock');towel(560,1,.6);sitB(t>.45?'grin':'smug',370,1560,.68,t)}],
];
const waveBack=t=>{wave_(1060,mix(200,760,E(t/.76)),t,{fs:1,base:mix(20,330,E(t/.76))})};
const sitB=(e,x,y,s,t)=>{at();spr('q_chair',x-40,y-420,1.35,0);man('beach',e,x,y,s,{legs:[[-20,-210],[150,-190]],ns:1,r:-.1,L:A.dn,R:[[270,-850],[250,-1010]],front:1,prop:()=>{spr('q_mug',250,-1070,.6,.05*sin(t*9));ball(262,-1010)}})};
