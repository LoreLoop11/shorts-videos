const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;document.body.append(cv);const g=cv.getContext('2d');g.imageSmoothingQuality='high';
const K='#291a24',F=1500;let C={x:0,y:0,z:0,r:0,s:0};const IMG={};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t,E=t=>{t=cl(t);return t*t*(3-2*t)},EO=t=>1-Math.pow(1-cl(t),3),EI=t=>Math.pow(cl(t),3),BK=t=>{t=cl(t)-1;return Math.max(0,1+t*t*(2.7*t+1.7))},P=(t,a,b)=>cl((t-a)/(b-a)),sin=Math.sin;
const rnd=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
let T=0,NT=0;
function at(d=F){const q=d-C.z,k=d/q;g.setTransform(1,0,0,1,0,0);g.translate(540,960);g.rotate(C.r);const j=C.s;if(j)g.translate((rnd(NT*31)-.5)*j,(rnd(NT*57)-.5)*j);g.translate(-F*C.x/q-540*k,-F*C.y/q-960*k);g.scale(k,k)}
const S0=()=>g.setTransform(1,0,0,1,0,0),cam=(x,y,z,r=0,s=0)=>{C={x,y,z,r,s}};
const plate=(n,d=F,dx=0,dy=0,s=1,a=1,fl=0)=>{if(!IMG[n]){(window.MISS=window.MISS||new Set).add(n);n='bare'}at(d);g.globalAlpha=a;g.translate(540+dx,960+dy);g.scale(fl?-s:s,s);g.drawImage(IMG[n],-702,-1248,1404,2496);g.globalAlpha=1};
const ink=(w,c=K)=>{g.lineWidth=w;g.strokeStyle=c;g.lineCap='round';g.lineJoin='round'};
const OR=n=>n.endsWith('_b')?[220,60,440,660]:/^q_(plane|fly)/.test(n)?[590,640,1140,1060]:n[0]=='q'?[380,380,760,760]:[360,540,720,800];
function spr(n,x=0,y=0,s=1,r=0,fl=0){if(!IMG[n]){(window.MISS=window.MISS||new Set).add(n);return}const o=OR(n);g.save();g.translate(x,y);g.rotate(r);g.scale(fl?-s:s,s);g.drawImage(IMG[n],-o[0],-o[1],o[2],o[3]);g.restore()}
function limb(a,b,c,w=29){const q=()=>{g.beginPath();g.moveTo(a[0],a[1]);g.quadraticCurveTo(b[0],b[1],c[0],c[1])};q();ink(w);g.stroke();g.save();g.translate(-w*.24,-w*.1);q();ink(w*.12,'rgba(170,155,170,.6)');g.stroke();g.restore()}
function ball(x,y,r=37){g.fillStyle=K;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='rgba(185,170,184,.8)';g.beginPath();g.ellipse(x-r*.38,y-r*.42,r*.24,r*.15,-.7,0,7);g.fill()}
function shadow(x,y,w){g.save();g.translate(x,y);g.scale(1,.16);const q=g.createRadialGradient(0,0,0,0,0,w);q.addColorStop(0,'rgba(20,10,30,.5)');q.addColorStop(1,'rgba(20,10,30,0)');g.fillStyle=q;g.beginPath();g.arc(0,0,w,0,7);g.fill();g.restore()}
// puppet, feet at (x,y); scale 1 = thumbnail hero (about 1430 px tall)
const A={dn:[[-236,-742],[-208,-566]],dnR:[[236,-742],[208,-566]],hip:[[-300,-790],[-138,-640]],hipR:[[300,-790],[138,-640]]};
const BD={old:'navy',bun:'gown',tuft:'olive',p2:'plum',p3:'gown'};
function man(c,e,x,y,s,o={}){if(!o.nt)at(o.d||F);else g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);g.rotate(o.r||0);const by=(o.bob||0)+7*sin(T*3+x);
 if(!o.noleg){const L=o.legs||[[-74,0],[76,0]];if(!o.ns)shadow(0,4,300);L.forEach((l,i)=>{const h=i?64:-64;limb([h,-450+by],[h*1.25+(o.knee||0)*(i?1:-1),-225+l[1]/2],[l[0],l[1]-8]);limb([l[0],l[1]-8],[l[0]+(i?35:-30),l[1]-5],[l[0]+(i?68:-62),l[1]],28)})}
 g.save();g.translate(0,by);const q=o.sq||0;g.scale(1+q*.5,1-q);const L=o.L||A.dn,R=o.R||A.dnR;const arm=(a,sd)=>{limb([sd*132,-895],a[0],a[1]);ball(...a[1])};
 if(o.propb)o.propb();if(o.back){arm(L,-1);arm(R,1)}spr((o.bd||BD[c]||c)+'_b',0,-970);if(!o.back&&!o.front){arm(L,-1);arm(R,1)}if(o.mid)o.mid();
 g.save();g.translate(0,-980);g.rotate((o.h||0)+.012*sin(T*2.3+x));spr(c+'_'+e,0,-210+(o.hy||0));if(o.face)o.face();g.restore();
 if(o.front){arm(L,-1);arm(R,1)}if(o.prop)o.prop();g.restore();if(o.nt)g.restore()}
const tint=(c,a,m='multiply')=>{S0();g.globalCompositeOperation=m;g.globalAlpha=a;g.fillStyle=c;g.fillRect(0,0,1080,1920);g.globalAlpha=1;g.globalCompositeOperation='source-over'};
const rad=(c,a,x=540,y=800,r=900,m='screen')=>{S0();const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(0,0,0,0)');g.globalCompositeOperation=m;g.globalAlpha=a;g.fillStyle=q;g.fillRect(0,0,1080,1920);g.globalAlpha=1;g.globalCompositeOperation='source-over'};
const flash=(t,a=1,c='255,255,250')=>{if(t>0&&t<1){S0();g.fillStyle=`rgba(${c},${a*(1-t)})`;g.fillRect(0,0,1080,1920)}};
function lines(n,a){S0();for(let i=0;i<n;i++){const s=i+Math.floor(NT/2)*17,an=rnd(s+9)*6.28,r=640+rnd(s)*250;ink(4+rnd(s)*8,`rgba(255,255,255,${a*(.4+rnd(s+5)*.6)})`);g.beginPath();g.moveTo(540+Math.cos(an)*r,900+Math.sin(an)*r*1.35);g.lineTo(540+Math.cos(an)*1400,900+Math.sin(an)*1900);g.stroke()}}
function puff(x,y,n,r,sp,t,seed,c1,c2,d=F){if(t<=0||t>=1)return;at(d);const D=[];for(let i=0;i<n;i++){const a=rnd(i+seed)*6.28,v=.4+rnd(i*3+seed),q=EO(t*1.2);D.push([x+Math.cos(a)*sp*v*q,y+Math.sin(a)*sp*.55*v*q-60*q,r*(.5+rnd(i*7+seed))*(q*.9+.25)*(1-t*t*t)])}
 for(const[e,c,f]of[[7,K,0],[0,c1,0],[0,c2,1]]){g.fillStyle=c;D.forEach(([X,Y,R])=>{g.beginPath();g.arc(X-(f?R*.14:0),Y-(f?R*.18:0),Math.max(0,R*(f?.76:1)+e),0,7);g.fill()})}}
function rrect(x,y,w,h,r,f,lw=12){g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=f;g.fill();ink(lw);g.stroke()}
function txt(s,x,y,z,f='#2a1b22',st){g.font=`900 ${z}px LF`;g.textAlign='center';g.textBaseline='middle';if(st){g.lineJoin='round';g.lineWidth=z*.24;g.strokeStyle=st;g.strokeText(s,x,y)}g.fillStyle=f;g.fillText(s,x,y)}
function drops(t0,n,x0,x1,seed,c){}// unused

function foam(x,y,w,n=8,s=1){for(const[e,c]of[[7*s,K],[0,'#effff0']]){g.fillStyle=c;for(let i=0;i<n;i++){const u=i/(n-1)*2-1,r=(24+9*rnd(i)+5*sin(T*9+i*2))*s;g.beginPath();g.arc(x+u*w,y+14*s*(1-u*u)+5*s*sin(T*7+i),r+e,0,7);g.fill()}if(!e)g.fillRect(x-w,y,2*w,22*s)}}
const splash=(x,y,t,n=14,sp=520,c='#8a7434',c2='#cdbb6a')=>{if(t<=0||t>=1)return;at();for(let i=0;i<n;i++){const a=-Math.PI*(.12+.76*rnd(i*3)),v=sp*(.5+.7*rnd(i+8)),X=x+Math.cos(a)*v*t*1.2,Y=y+Math.sin(a)*v*t*1.7+900*t*t*1.1,r=(12+22*rnd(i+4))*(1-t*.6);g.fillStyle=c2;ink(8);g.beginPath();g.ellipse(X,Y,r*.8,r*1.2,a+1.57,0,7);g.fill();g.stroke()}ink(14,c2);g.globalAlpha=1-t;g.beginPath();g.ellipse(x,y,60+300*t,18+70*t,0,0,7);g.stroke();g.globalAlpha=1};


window.WL={};const HIP={L:A.hip,R:A.hipR};
const longSh=(I,fy,k=.36,sk=-.55,a=.34)=>{at();g.save();g.transform(1,0,sk,-k,-sk*fy,fy*(1+k));g.globalAlpha=a;g.filter='brightness(0) blur(5px)';g.drawImage(I,0,0);g.restore();g.globalAlpha=1;g.filter='none'};
const bakeM=f=>{S0();g.clearRect(0,0,1080,1920);cam(0,0,0);f();const c=document.createElement('canvas');c.width=1080;c.height=1920;c.getContext('2d').drawImage(cv,0,0);S0();g.clearRect(0,0,1080,1920);return c};

let BK_=[],BI=0,BAKE=0;const both=(f,fy,k=.36,sk=-.55,a=.34)=>{if(BAKE){BK_.push(bakeM(f));return}longSh(BK_[BI++],fy,k,sk,a);f()};
const vg=(a=.36,c='20,10,45')=>{S0();const q=g.createRadialGradient(540,900,640,540,960,1250);q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(1,`rgba(${c},${a})`);g.fillStyle=q;g.fillRect(0,0,1080,1920)};
const T3={
mine(){plate('mine');
 // the new guy is already leaving
 both(()=>man('new','shock',868,1150,.36,{ns:1,r:.1,L:[[-250,-930],[-300,-1150]],R:[[250,-930],[300,-1150]],front:1,legs:[[-190,-70],[150,-26]]}),1144,.4,.5,.4);
 rad('rgba(255,214,130,.55)',.5,560,880,560);
 both(()=>man('old','down',318,1560,.7,{bd:'old',ns:1,h:.05,L:A.hip,R:[[280,-1010],[470,-985]],front:1,prop:()=>{spr('q_cage',500,-692,.92,.03);ball(470,-985)}}),1548,.36,-.5,.42);vg(.5)},
stop(){plate('stop');
 both(()=>man('care','side',800,1330,.47,{ns:1,L:A.hip,R:[[230,-860],[170,-760]],front:1,prop:()=>{spr('q_mug',120,-800,.72);ball(178,-770)}}),1324,.34,.6,.36);
 both(()=>man('wait','look',338,1530,.7,{ns:1,h:-.02,L:[[-250,-760],[-236,-560]],R:[[250,-860],[60,-690]],front:1,prop:()=>{spr('q_case',-238,-372,.92,.03);ball(-236,-545);rr();}}),1520,.36,.5,.38);vg(.3)},
rock(){plate('rock');
 both(()=>man('beach','skep',345,1560,.7,{ns:1,h:.03,L:[[-250,-770],[-200,-640]],R:A.hipR,back:0,propb:()=>spr('q_chair',-205,-560,1.05,.08),front:1}),1550,.36,.5,.36);vg(.3)}};
const rr=()=>{g.fillStyle='#ffc93a';ink(9);g.beginPath();g.roundRect(70,-722,44,60,12);g.fill();g.stroke();ball(56,-690);g.fillStyle='#fffefa';g.beginPath();g.arc(104,-706,25,0,7);g.fill();g.stroke();ink(6);g.beginPath();g.moveTo(104,-720);g.lineTo(104,-705);g.lineTo(114,-700);g.stroke()};
const CAPT={mine:'it drops',stop:'never coming',rock:'told him no'};
window.thumb=(v,c)=>{T=0;NT=0;S0();g.clearRect(0,0,1080,1920);cam(0,0,0);BK_=[];BI=0;BAKE=1;T3[v]();BAKE=0;S0();g.clearRect(0,0,1080,1920);cam(0,0,0);T3[v]();S0();if(!c)return;g.font='900 70px LF';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=7;g.shadowOffsetY=5;g.lineWidth=17;g.strokeStyle='#000';g.strokeText(CAPT[v],540,1345);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText(CAPT[v],540,1345)};
