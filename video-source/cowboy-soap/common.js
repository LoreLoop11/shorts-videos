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


window.WL={};const UP=[[-250,-930],[-290,-1180]],UPR=[[250,-930],[290,-1180]],HIP={L:A.hip,R:A.hipR},PT=[[290,-820],[380,-960]];
const im=(n,x,y,s,r=0,fl=0)=>{if(!IMG[n]){(window.MISS=window.MISS||new Set).add(n);return}at();g.save();g.translate(x,y);g.rotate(r);g.scale(fl?-s:s,s);g.drawImage(IMG[n],-702,-1248,1404,2496);g.restore()};

const shadowW=(x,y,w)=>{g.save();g.translate(x,y);g.scale(1,.09);g.fillStyle='rgba(15,10,35,.42)';g.beginPath();g.arc(0,0,w,0,7);g.fill();g.restore()};

const fly=(n,x,y,t,N=16,sd=0,sp=900,s=.34)=>{if(t<=0||t>=1.6)return;at();for(let i=0;i<N;i++){const a=-Math.PI*(.05+.9*rnd(i*3+sd)),v=sp*(.5+.8*rnd(i+8+sd));spr(n,x+Math.cos(a)*v*t,y+sin(a)*v*t*1.25+760*t*t,s*(.8+.5*rnd(i+4)),T*(3+5*rnd(i))+i)}};
const rain=(n,N,s=.36,v=520,sd=0)=>{at();for(let i=0;i<N;i++){const x=rnd(i+sd)*1180-50+50*sin(T*2+i),y=((rnd(i*3+sd)*2200+T*v*(.6+.7*rnd(i+4)))%2300)-150;spr(n,x,y,s*(.7+.6*rnd(i+7)),T*(2+3*rnd(i))+i)}};

const bub=(x,y,w,h,f)=>{at();for(const[e,c]of[[9,K],[0,'#fff']]){g.fillStyle=c;for(let i=0;i<14;i++){const a=i/14*6.283;g.beginPath();g.arc(x+Math.cos(a)*w,y+sin(a)*h,h*.42+e+5*sin(T*4+i),0,7);g.fill()}g.beginPath();g.ellipse(x,y,w,h,0,0,7);g.fill();for(const[a,b,r]of[[-.55*w,h*1.75,34],[-.75*w,h*2.2,20]]){g.beginPath();g.arc(x+a,y+b,r+e,0,7);g.fill()}}f&&f()};
const dark=(a,c='#1a1036')=>{S0();g.globalAlpha=a;g.fillStyle=c;g.fillRect(0,0,1080,1920);g.globalAlpha=1};
const rays=(c1,c2,x=540,y=900)=>{at();g.fillStyle=c1;g.fillRect(-900,-900,3000,3800);g.fillStyle=c2;for(let i=0;i<14;i++){const a=i*6.283/14+T*.35;g.beginPath();g.moveTo(x,y);g.lineTo(x+2400*Math.cos(a),y+2400*sin(a));g.lineTo(x+2400*Math.cos(a+.224),y+2400*sin(a+.224));g.fill()}};

const wave=(x,y,t,c='#ffd75a',n=3,R0=80,R1=420)=>{at();for(let i=0;i<n;i++){const u=(t*1.4+i/n)%1;g.globalAlpha=1-u;ink(26);g.beginPath();g.arc(x,y,mix(R0,R1,u),0,7);g.stroke();ink(13,c);g.stroke();g.globalAlpha=1}};
const glint=(x,y,t)=>{if(t<=0||t>=1)return;at();g.save();g.translate(x,y);g.rotate(t*1.6);const r=110*sin(t*3.14);g.fillStyle='#fff';g.beginPath();for(let i=0;i<8;i++){const a=i*.785,q=i%2?r*.16:r;g.lineTo(Math.cos(a)*q,sin(a)*q)}g.fill();g.restore()};

const jet=(x,y,a,t,L=360)=>{at();const D=[];for(let i=0;i<11;i++){const u=(t*2.6+i/11)%1;D.push([x+Math.cos(a)*L*u,y+sin(a)*L*u+12*sin(i*5+T*9),(14+46*u)*(u>.8?(1-u)*5:1)])}for(const[q,c]of[[7,K],[0,'#cfd8ea']]){g.fillStyle=c;D.forEach(([X,Y,R])=>{g.beginPath();g.arc(X,Y,R+q,0,7);g.fill()})}g.fillStyle='#fff';D.forEach(([X,Y,R])=>{g.beginPath();g.arc(X-R*.15,Y-R*.2,R*.78,0,7);g.fill()})};
const longSh=(I,fy,k=.36,sk=-.55,a=.34)=>{at();g.save();g.transform(1,0,sk,-k,-sk*fy,fy*(1+k));g.globalAlpha=a;g.filter='brightness(0) blur(5px)';g.drawImage(I,0,0);g.restore();g.globalAlpha=1;g.filter='none'};
const bakeM=f=>{S0();g.clearRect(0,0,1080,1920);cam(0,0,0);f();const c=document.createElement('canvas');c.width=1080;c.height=1920;c.getContext('2d').drawImage(cv,0,0);S0();g.clearRect(0,0,1080,1920);return c};

BD.old='old';const sway=()=>.008*sin(T*1.7);
const abs=Math.abs;
// walking or running legs
const run=(f,a=130,l=50)=>[[-80+a*sin(f),-l*Math.max(0,Math.cos(f))-8],[82-a*sin(f),-l*Math.max(0,-Math.cos(f))-8]];
const sitL=[[-84,-215],[88,-215]];
// cached long floor shadow for the opening and closing picture
const SHC={};const lsh=(k,f,fy,kk=.36,sk=-.5,a=.38)=>{if(!SHC[k]){const c0=C,t0=T;T=0;SHC[k]=bakeM(f);T=t0;C=c0;S0();g.globalAlpha=1;g.fillStyle='#222';g.fillRect(0,0,1080,1920)}return()=>longSh(SHC[k],fy,kk,sk,a)};
const flat=(c1,c2)=>{at();const q=g.createLinearGradient(0,-300,0,2200);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillRect(-1200,-1200,3500,4600)};
const note=(x,y,s,c='#ffd75a')=>{at();g.save();g.translate(x,y);g.scale(s,s);for(const[w,k]of[[24,K],[10,c]]){ink(w,k);g.beginPath();g.moveTo(-26,36);g.lineTo(-26,-60);g.lineTo(44,-78);g.lineTo(44,18);g.stroke();for(const[a,b]of[[-44,40],[26,22]]){g.fillStyle=k;g.beginPath();g.ellipse(a,b,k==K?32:24,k==K?25:17,-.3,0,7);g.fill()}}g.restore()};
const notes=(x,y,n=4,sp=1,s=.9)=>{for(let i=0;i<n;i++){const u=(T*.9*sp+i/n)%1;g.save();note(x+120*u+50*sin(u*7+i*2),y-330*u,s*Math.min(1,u*5)*(u>.8?(1-u)*5:1),['#ffd75a','#8fe0ff','#ff9ab8','#b6f08a'][i%4]);g.restore()}};
const qm=(x,y,z,t=1,c='#ffd75a',s='?')=>{const b=BK(t);if(b<=.01)return;at();g.save();g.translate(x,y);g.scale(b,b);txt(s,0,0,z,c,K);g.restore()};
const heart=(x,y,s)=>{at();g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#ff4a78';ink(9);g.beginPath();g.moveTo(0,36);g.bezierCurveTo(-70,-20,-30,-66,0,-26);g.bezierCurveTo(30,-66,70,-20,0,36);g.fill();g.stroke();g.restore()};
const bulge=(D,cs,z=1)=>{for(const[e2,c,ox,oy,k]of[[8*z,K,0,0,1],[0,cs[0],0,0,1],[0,cs[1],-.13,-.16,.84],[0,cs[2],-.24,-.3,.52]]){g.fillStyle=c;D.forEach(([X,Y,R])=>{g.beginPath();g.arc(X+ox*R,Y+oy*R,Math.max(0,R*k+e2),0,7);g.fill()})}};
const GASC=['#5a3a9a','#7a56c8','#a586ee'];
const gasBank=(y,h,a=1,n=22,sd=0)=>{at();g.save();g.globalAlpha=a;const D=[];for(let i=0;i<n;i++)D.push([-160+i*1400/n+40*sin(T*1.3+i*2),y+30*sin(T*1.7+i),h*(.55+.6*rnd(i+sd))]);bulge(D,GASC);g.restore();g.globalAlpha=1};
const drop=(x,y,s,r=0)=>{at();g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);g.fillStyle='#8fdcff';ink(8);g.beginPath();g.moveTo(0,-46);g.quadraticCurveTo(38,10,0,34);g.quadraticCurveTo(-38,10,0,-46);g.fill();g.stroke();g.restore()};
const sepia=(a=1)=>{S0();g.save();g.globalCompositeOperation='saturation';g.globalAlpha=.92*a;g.fillStyle='#808080';g.fillRect(0,0,1080,1920);g.globalCompositeOperation='multiply';g.globalAlpha=.85*a;g.fillStyle='#e8bc84';g.fillRect(0,0,1080,1920);g.restore();g.globalAlpha=1;g.globalCompositeOperation='source-over'};
const spot=(x,y,r,a=.72)=>{S0();const q=g.createRadialGradient(x,y,r*.55,x,y,r*1.5);q.addColorStop(0,'rgba(14,8,34,0)');q.addColorStop(1,'rgba(14,8,34,'+a+')');g.fillStyle=q;g.fillRect(0,0,1080,1920)};
// the bird cage in a man's right hand
const cg=(q='q_cagep',sw=0,s=.92)=>({bd:undefined,L:A.hip,R:[[280,-1010],[470,-985]],front:1,prop:()=>{g.save();g.translate(470,-985);g.rotate(sw);spr(q,30,293,s,.02);g.restore();ball(470,-985)}});
const cage=(q,x,y,s,r=0)=>{at();spr(q,x,y,s,r)};
const arrow=(x,y,r,s=1,c='#ff4a58')=>{at();g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);g.fillStyle=c;ink(14);g.beginPath();g.moveTo(0,0);g.lineTo(-70,-74);g.lineTo(-30,-74);g.lineTo(-30,-190);g.lineTo(30,-190);g.lineTo(30,-74);g.lineTo(70,-74);g.closePath();g.stroke();g.fill();g.restore()};
const clock=(x,y,s,h,m)=>{at();spr('q_clock',x,y,s);g.save();g.translate(x,y);g.scale(s,s);ink(24);g.beginPath();g.moveTo(0,0);g.lineTo(sin(h)*96,-Math.cos(h)*96);g.stroke();ink(16,'#e8424e');g.beginPath();g.moveTo(0,0);g.lineTo(sin(m)*150,-Math.cos(m)*150);g.stroke();g.fillStyle=K;g.beginPath();g.arc(0,0,20,0,7);g.fill();g.restore()};

const END=window.TM.dur;
