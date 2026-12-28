const sitB=(e,x,y,s,t)=>{at();spr('q_chair',x-40,y-420,1.35,0);man('beach',e,x,y,s,{legs:[[-20,-210],[150,-190]],ns:1,r:-.1,L:A.dn,R:[[270,-850],[250,-1010]],front:1,prop:()=>{spr('q_mug',250,-1070,.6,.05*sin(t*9));ball(262,-1010)}})};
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
const towel=(y0=560,s=1,w=0,h=600)=>{at();g.save();g.translate(795,y0);g.scale(s,s);const L=-185,Rr=185,wv=x=>14*sin(x*.03+T*2)*w;g.beginPath();g.moveTo(L+34,-26);g.quadraticCurveTo(0,-70,Rr-34,-26);g.lineTo(Rr,h);for(let x=Rr;x>=L;x-=20)g.lineTo(x,h+wv(x)+10*sin(x*.05));g.closePath();ink(18);g.stroke();g.save();g.clip();for(let i=0;i<9;i++){g.fillStyle=i%2?'#ff5a78':'#fff6ea';g.fillRect(-260,-90+i*82,520,84)}for(const x of[-110,20,130]){const q=g.createLinearGradient(x-46,0,x+46,0);q.addColorStop(0,'rgba(60,10,60,0)');q.addColorStop(.5,'rgba(60,10,60,.18)');q.addColorStop(1,'rgba(60,10,60,0)');g.fillStyle=q;g.fillRect(x-46,-90,92,800)}g.restore();ink(9,'#fff6ea');for(let x=L+14;x<Rr;x+=26){g.beginPath();g.moveTo(x,h+wv(x)+8);g.lineTo(x,h+wv(x)+34);g.stroke()}g.restore()};
const alarmB=(x,y,s,on)=>{at();g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#f4f2fa';ink(18);g.beginPath();g.arc(0,0,300,0,7);g.fill();g.stroke();g.fillStyle='#d8d4e6';g.beginPath();g.arc(0,0,232,0,7);g.fill();ink(9);g.stroke();for(let i=0;i<24;i++){const a=i/24*6.283;ink(12);g.beginPath();g.moveTo(250*Math.cos(a),250*sin(a));g.lineTo(280*Math.cos(a),280*sin(a));g.stroke()}g.restore();spr('q_bird'+(on?'s':''),x-10,y+16,.92*s);g.fillStyle=on?'#ff3a48':'#8a2030';ink(10);g.beginPath();g.arc(x+200*s,y-200*s,30*s,0,7);g.fill();g.stroke();if(on)for(let i=0;i<3;i++){ink(14,'#ffd24a');g.beginPath();g.arc(x,y,(350+i*56)*s,-.5,.5);g.stroke();g.beginPath();g.arc(x,y,(350+i*56)*s,2.64,3.64);g.stroke()}};
const machine=(x,y,s,on,r=0)=>{at();g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);g.fillStyle='#f2b632';ink(18);g.beginPath();g.roundRect(-190,-290,380,580,44);g.fill();g.stroke();g.fillStyle='#c98a1a';g.fillRect(-181,190,362,40);g.fillStyle='#1e2a34';ink(12);g.beginPath();g.roundRect(-140,-230,280,170,18);g.fill();g.stroke();txt('0.00',0,-140,100,on?'#6aff8a':'#3a8a54','#1e2a34');for(let i=0;i<4;i++){ink(14);g.beginPath();g.moveTo(-90,0+i*34);g.lineTo(90,0+i*34);g.stroke()}g.fillStyle=on?'#ff3a48':'#7a2430';ink(11);g.beginPath();g.arc(0,-330,34,0,7);g.fill();g.stroke();g.restore()};
const pay=(x,y,s,k)=>{at();g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#fff6ea';ink(16);g.beginPath();g.roundRect(-270,-170,540,340,20);g.fill();g.stroke();g.beginPath();g.moveTo(-262,-160);g.lineTo(0,30);g.lineTo(262,-160);g.stroke();txt('PAY',0,100,110,'#2f8a4a','#fff6ea');for(let i=0;i<16;i++){const u=Math.max(0,k*1.5-i*.03);if(!u)continue;const a=rnd(i)*3-3.05;g.save();g.translate(Math.cos(a)*420*u,-120+sin(a)*330*u+380*u*u);g.rotate(i+u*6);g.fillStyle=i%2?'#e8c070':'#6a4a3a';ink(9);g.beginPath();g.ellipse(0,0,34,18,0,0,7);g.fill();g.stroke();g.restore()}g.restore()};
const tag=(s,x,y,z,t)=>{const b=BK(t);if(b>.01){at();g.save();g.translate(x,y);g.rotate(-.05);g.scale(b,b);txt(s,0,0,z,'#fff',K);g.restore()}};
const big=(s,t)=>{const b=BK(P(t,.04,.24));S0();g.save();g.translate(540,430);g.scale(b,b);txt(s,0,0,230,'#fff',K);g.restore()};

const legShoes=(f,a=130,l=60)=>()=>{const L=run(f,a,l);shoe0(L[0][0]-16,L[0][1]-22,.62,0,-1);shoe0(L[1][0]+16,L[1][1]-22,.62,0,1)};
const rn=(e,x,y,s,f,o={})=>man('beach',e,x,y-34*abs(sin(f)),s,{L:UP,R:UPR,legs:run(f,130,60),front:1,prop:legShoes(f),...o});
const chill=(e,t,h)=>{plate('beach');wave_(1010,h,T,{fs:.95,base:40});sitB(e,500,1500,.7,t)};
const UPg=[[-250,-930],[-300,-1140]];
const layer=f=>bakeM(f);
// cast shadow on the ground, falling back and to the right like the 3D sun
const gsh=(I,fy,k=.2,sk=-.75,a=.42)=>{S0();g.save();g.transform(1,0,sk,k,-sk*fy,fy*(1-k));g.globalAlpha=a;g.filter='brightness(0) blur(4px)';g.drawImage(I,0,0);g.restore();g.globalAlpha=1;g.filter='none'};
// put scene light on a character: warm left, cool shade right and below, thin sun rim
const lit=(I,cool='rgba(38,36,120,',warm='rgba(255,196,120,',a=.42)=>{const c=document.createElement('canvas');c.width=1080;c.height=1920;const x=c.getContext('2d'),d=I.getContext('2d').getImageData(0,0,1080,1920).data;let l=1080,r=0,t=1920,b=0;for(let y=0;y<1920;y+=6)for(let q=0;q<1080;q+=6)if(d[(y*1080+q)*4+3]>200){l=Math.min(l,q);r=Math.max(r,q);t=Math.min(t,y);b=Math.max(b,y)}
 x.drawImage(I,0,0);x.globalCompositeOperation='source-atop';let q=x.createLinearGradient(l,t,r,b);q.addColorStop(0,cool+'0)');q.addColorStop(.42,cool+'0)');q.addColorStop(1,cool+a+')');x.fillStyle=q;x.fillRect(0,0,1080,1920);x.globalCompositeOperation='source-over';
 const m=document.createElement('canvas');m.width=1080;m.height=1920;const y=m.getContext('2d');y.drawImage(I,0,0);y.globalCompositeOperation='source-in';y.fillStyle=warm+'1)';y.fillRect(0,0,1080,1920);y.globalCompositeOperation='destination-out';y.drawImage(I,9,7);x.globalCompositeOperation='source-atop';x.globalAlpha=.32;x.drawImage(m,0,0);return c};
const put_=(I,fy,o={})=>{if(!o.ns)gsh(I,fy,o.k,o.sk,o.a);S0();g.drawImage(lit(I,undefined,undefined,o.sh),0,0)};
const vg=(a,c='14,8,40')=>{S0();const q=g.createRadialGradient(540,900,520,540,960,1250);q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(1,`rgba(${c},${a})`);g.fillStyle=q;g.fillRect(0,0,1080,1920)};
const CK2=(I)=>I;
const fr=4.25;const shr=(I,k,px,py,nx,ny)=>{const c=document.createElement('canvas');c.width=1080;c.height=1920;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.translate(nx,ny);x.scale(k,k);x.drawImage(I,-px,-py);return c};
const dust=(x,y,s=1,c1='#e0b878',c2='#ffe9bd')=>{puff(x,y,30,27*s,120*s,.42,5,c1,c2)};
const TH=[
['perfect.',()=>{T=.4;
 const a=shr(layer(()=>sitB('smug',540,1470,.62,0)),.8,540,1470,575,1420),b=layer(()=>man('gran','shock',215,1600,.56,{ns:1,r:-.1,h:-.06,L:UP,R:UPR,legs:run(fr,120,110),front:1})),
 c=layer(()=>{man('kid','shock',895,1330,.31,{ns:1,flip:1,r:-.1,L:UP,R:UPR,legs:run(fr,120,110),front:1})});
 cam(0,0,0);plate('tb');put_(c,1330);put_(a,1420);dust(285,1600,.9);put_(b,1600);vg(.42)}],
['his towel',()=>{T=.4;
 const k=layer(()=>man('kid','shock',70,1230,.36,{ns:1,L:UP,R:UPR,front:1})),m=layer(()=>man('mason','shock',318,1225,.4,{ns:1,L:A.hip,R:[[260,-860],[120,-985]],front:1})),
 gr=layer(()=>man('gran','mad',180,1600,.55,{ns:1,r:.03,h:.05,L:A.hip,R:[[330,-900],[480,-1000]],front:1})),
 a=layer(()=>bh('joy',925,1500,.56,{ns:1,h:-.06,L:[[-290,-900],[-300,-1190]],R:A.hipR,front:1,r:-.02})),
 w=shr(layer(()=>towel(560,1,1,196)),.76,795,500,602,612);
 cam(0,0,0);plate('tw',F,-105);put_(k,1230);put_(m,1225);S0();gsh(w,1060,.2,-.3,.0);g.drawImage(lit(w),0,0);put_(a,1500);put_(gr,1600);vg(.28)}],
['so fast',()=>{T=.4;
 const a=layer(()=>man('beach','shock',650,1520,.56,{ns:1,r:.07,h:-.04,L:UP,R:UPR,legs:run(fr,130,120),front:1,prop:legShoes(fr,130,120)})),b=layer(()=>man('gran','smug',225,1640,.56,{ns:1,r:.09,L:[[-240,-800],[-120,-720]],R:[[250,-760],[330,-900]],legs:run(fr,120,110),front:1}));
 cam(0,0,0);plate('tc');dust(600,1510,1,'#d8b07a','#fff0d0');put_(a,1520);dust(165,1640,.9,'#d8b07a','#fff0d0');put_(b,1640);vg(.4)}]];
window.thumb7=(v,c)=>{T=0;NT=0;S0();g.globalAlpha=1;g.clearRect(0,0,1080,1920);TH[v][1]();S0();g.globalAlpha=1;if(!c)return;g.font='900 78px LF';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=8;g.shadowOffsetY=6;g.lineWidth=18;g.strokeStyle='#000';g.strokeText(TH[v][0],540,1345);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText(TH[v][0],540,1345)};
