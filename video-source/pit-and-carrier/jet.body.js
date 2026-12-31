// the night train flagman
const abs_=Math.abs;
const beam=(x,y,a,w=.13,L=2200,o=.34)=>{at();g.save();g.globalCompositeOperation='screen';const q=g.createLinearGradient(x,y,x+Math.cos(a)*L,y+sin(a)*L);q.addColorStop(0,'rgba(255,240,180,'+o*2+')');q.addColorStop(1,'rgba(255,240,180,0)');g.fillStyle=q;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a-w)*L,y+sin(a-w)*L);g.lineTo(x+Math.cos(a+w)*L,y+sin(a+w)*L);g.closePath();g.fill();g.restore()};
const cr=(x,y,r,t)=>{const k=EO(P(t,0,.12)),q=EO(P(t,.1,.24));at();for(const[w,c]of[[52,K],[28,'#ff3a4a']]){ink(w,c);g.beginPath();g.moveTo(x-r,y-r);g.lineTo(x-r+2*r*k,y-r+2*r*k);if(q>0){g.moveTo(x+r,y-r);g.lineTo(x+r-2*r*q,y-r+2*r*q)}g.stroke()}};
const veh=(n,x,y,w,r=0,ay=.95)=>{at();const I=IMG[n];if(!I){(window.MISS=window.MISS||new Set).add(n);return}const h=w*I.height/I.width;g.save();g.translate(x,y);g.rotate(r);g.drawImage(I,-w/2,-h*ay,w,h);g.restore()};
const glo=(x,y,r,c,a)=>{at();g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.restore()};
const gsh=(x,y,w,a=.8,h=.17)=>{at();g.save();g.translate(x,y);g.scale(1,h);const q=g.createRadialGradient(0,0,w*.15,0,0,w);q.addColorStop(0,'rgba(4,4,16,'+a+')');q.addColorStop(.6,'rgba(4,4,16,'+a*.6+')');q.addColorStop(1,'rgba(4,4,16,0)');g.fillStyle=q;g.beginPath();g.arc(0,0,w,0,7);g.fill();g.restore()};
const dust=(x,y,z,sd=0,n=5)=>{at();const D=[];for(let i=0;i<n;i++){const u=(T*2.6+i/n+sd)%1;D.push([x-z*1.6*u,y-z*.12-z*.5*u*rnd(i+sd*9),z*(.10+.20*sin(Math.PI*u))])}for(const[e,c,k]of[[7,K,0],[0,'#4a6478',0],[0,'#6a869a',1]]){g.fillStyle=c;D.forEach(([X,Y,R])=>{g.beginPath();g.arc(X-(k?R*.15:0),Y-(k?R*.25:0),R*(k?.62:1)+e,0,7);g.fill()})}};
const YL='rgba(255,236,170,.95)',RDG='rgba(255,70,40,.95)';
// lantern hanging from the hand at (hx,hy), z = size, sw = swing angle
const lanH=(hx,hy,z=.72,sw=0,gl=1)=>{g.save();g.translate(hx,hy);g.rotate(sw);const y=236*z;g.save();g.globalCompositeOperation='screen';const q=g.createRadialGradient(0,y,0,0,y,520*gl);q.addColorStop(0,'rgba(255,120,60,.85)');q.addColorStop(.35,'rgba(255,60,40,.32)');q.addColorStop(1,'rgba(255,40,40,0)');g.fillStyle=q;g.beginPath();g.arc(0,y,520*gl,0,7);g.fill();g.restore();spr('q_lan',0,y,z);g.restore();ball(hx,hy)};
const LN=(h=[300,-690],e=[290,-840],o={})=>({L:A.hip,R:[e,h],front:1,prop:()=>lanH(h[0],h[1],o.z||.72,o.sw??.08*sin(T*3),o.gl||1)});
const fg=(e,x,y,s,o={})=>{gsh(x,y+4,240*s,.75,.16);man('fg',e,x,y,s,{ns:1,...LN(),...o})};
// flare in the hand: white hot tip, red smoke light
const flare=(hx,hy,r=0,z=1)=>{g.save();g.translate(hx,hy);g.rotate(r);spr('q_flr',0,-70*z,.8*z);g.save();g.globalCompositeOperation='screen';const y=-170*z,q=g.createRadialGradient(0,y,0,0,y,620*z);q.addColorStop(0,'rgba(255,255,230,1)');q.addColorStop(.12,'rgba(255,150,110,.8)');q.addColorStop(.5,'rgba(255,50,40,.28)');q.addColorStop(1,'rgba(255,30,40,0)');g.fillStyle=q;g.beginPath();g.arc(0,y,620*z,0,7);g.fill();g.restore();for(let i=0;i<16;i++){const u=(T*3.2+i/16)%1,a=-1.57+(rnd(i*3)-.5)*2.4,R=(60+250*rnd(i+4))*u*z;ink(9*(1-u)+3,i%3?'#ffd860':'#ffffff');g.beginPath();g.moveTo(Math.cos(a)*R,y+sin(a)*R);g.lineTo(Math.cos(a)*(R+26*z),y+sin(a)*(R+26*z));g.stroke()}g.fillStyle='#fff';g.beginPath();g.arc(0,y,30*z*(1+.2*sin(T*50)),0,7);g.fill();g.restore();ball(hx,hy)};
// headlight wash from (x,y)
const hl=(x,y,a=1,r=900)=>{const f=1+.03*sin(T*31);glo(x,y,r*f,YL,.30*a);glo(x,y,r*.26*f,'rgba(255,255,240,1)',.9*a)};
const puffs=(x,y,s,n=7,vx=.5,a=1,sp=.9)=>{at();const D=[];for(let i=0;i<n*2;i++){const u=(T*sp+i/n/2)%1;D.push([x+vx*520*s*u+(40+60*u)*s*sin(i*4.3),y-430*s*u+26*s*sin(i*2.7),Math.max(0,s*(30+74*u)*Math.min(1,u*7)*Math.min(1,(1-u)*2.6))])}for(const[c,k,ox,e]of[['#1c2448',1,0,8],['#7484b4',1,0,0],['#a4b2da',.76,-.18,0],['#d6def6',.42,-.34,0]]){g.fillStyle=c;D.forEach(([X,Y,R])=>{if(R<3)return;g.beginPath();g.arc(X+ox*R,Y+ox*R,R*k+e,0,7);g.fill()})}};
const seq=(p,i,n,z=1,s=0,cx=540,cy=1000)=>{const i0=Math.max(0,Math.min(n,Math.floor(i+.01))),k=p+'_'+String(i0).padStart(2,'0');let I=IMG[p+'_q'+String(Math.round(Math.max(0,Math.min(n,i))*4)).padStart(3,'0')]||IMG[k];S0();if(!I){for(let d=1;d<30&&!I;d++)for(const e of[-d,d]){I=I||IMG[p+'_'+String(i0+e).padStart(2,'0')]}(window.MISS=window.MISS||new Set).add(k)}if(!I){(window.MISS=window.MISS||new Set).add(k);return}const zz=z*1.015,jx=s?(rnd(NT*31)-.5)*s:0,jy=s?(rnd(NT*57)-.5)*s:0;g.drawImage(I,cx-cx*zz+jx,cy-cy*zz+jy,1080*zz,1920*zz)};
const sparks=(x,y,n,a0,sp,s=1,sd=0)=>{at();for(let i=0;i<n;i++){const u=(T*3.4+rnd(i+sd))%1,a=a0+(rnd(i*3+sd)-.5)*1.1,v=sp*(.5+.8*rnd(i*7+sd)),X=x+Math.cos(a)*v*u,Y=y+sin(a)*v*u+260*s*u*u,dx=Math.cos(a)*46*s,dy=sin(a)*46*s+30*s*u;ink((13-9*u)*s,i%3?'#ffb52e':'#fff4c0');g.beginPath();g.moveTo(X,Y);g.lineTo(X+dx*(1-u*.5),Y+dy*(1-u*.5));g.stroke()}glo(x,y,240*s,'rgba(255,190,80,.95)',.8)};
const zz=(x,y,s,sd=0)=>{at();for(let i=0;i<3;i++){const u=(T*.55+i/3+sd)%1;g.globalAlpha=Math.min(1,u*5)*(1-u*u);g.save();g.translate(x+90*s*u+18*s*sin(u*7+sd*9),y-210*s*u);g.rotate(.15);txt('Z',0,0,(44+56*u)*s,'#fff',K);g.restore()}g.globalAlpha=1};
// somebody on a train bench: y = floor, w = drawn seat width
const sit=(c,e,x,y,w,o={})=>{gsh(x,y+6,w*.36,.8,.13);veh('v_seat',x,y,w,0,.80);const s=w/900*(o.s||.62),t=y-w*.165,b=o.wk?0:.012*sin(T*2+x);man(c,e,x,t+470*s,s,{noleg:1,ns:1,r:(o.r||0)+b,h:(o.h||0),L:o.L||[[-250,-760],[-90,-590]],R:o.R||[[250,-760],[100,-600]],front:1,prop:o.prop});at();for(const d of[-1,1]){const X=x+d*70*s;limb([X,t+4],[X+d*10*s,t+60*s],[X+d*12*s,y-10*s],30*s);limb([X+d*12*s,y-10*s],[X+d*36*s,y-8*s],[X+d*70*s,y-2*s],29*s)}};
const row=(L,y,w,m,o={})=>L.forEach(([c,x,r],i)=>{sit(c,m||'shut',x,y,w,{r:r||0,h:(r||0)*1.6,...o});});
const SL=[['gran',-.03],['kid',.12],['wait',-.10],['lady',.05],['res',-.06],['wo',.10],['yp',.06],['mom',0]];
// rows follow the coach floor: horizon 912, px per metre = (y-912)/2.35
const sleepers=(m,n=5,o={})=>{const R=[[1085,'res','yp'],[1140,'lady','kid'],[1220,'wo','gran'],[1350,'yp','res'],[1560,'kid','wait'],[1800,'gran','lady']].slice(0,n);R.forEach(([y,a,b],i)=>{const k=(y-912)/2.35;sit(a,m,540-1.3*k,y,2.46*k,{r:.10*(i%2?1:-1),h:.18*(i%2?1:-1),...o});sit(b,m,540+1.3*k,y,2.46*k,{r:.08*(i%2?-1:1),h:.14*(i%2?-1:1),...o});if(m=='shut'&&i>1){zz(540-1.3*k,y-1.35*k,k/300,i*.3);zz(540+1.3*k,y-1.35*k,k/300,i*.3+.5)}})};
const word=(t,w,x,y,z,c='#ffd23a',st=K,r=.08)=>{const b=BK(P(t,0,.14));if(b<.02)return;S0();g.save();g.translate(x,y);g.rotate(r);g.scale(b,b);txt(w,0,0,z,c,st);g.restore()};
const BANG=(x,y,t,r)=>boom_(x,y,t,r);

const dst=(x,y,z,sd,n,c1='#b8b4c4',c2='#ecebf4')=>{at();const dir=Math.sign(z)||1;z=abs_(z);if(z<4)return;const D=[];for(let i=0;i<n;i++){const u=(T*2.6+i/n+sd)%1;D.push([x-dir*z*1.3*u,y-z*.1-z*.4*u*rnd(i+sd*9),z*(.08+.16*sin(Math.PI*u))])}for(const[e,c,k]of[[7,K,0],[0,c1,0],[0,c2,1]]){g.fillStyle=c;D.forEach(([X,Y,R])=>{g.beginPath();g.arc(X-(k?R*.15:0),Y-(k?R*.25:0),R*(k?.62:1)+e,0,7);g.fill()})}};
const chr=(c,e,x,y,s,o={})=>{gsh(x,y+4,240*s,.8,.16);man(c,e,x,y,s,{ns:1,...o})};
const cheer=(f=0)=>({L:[[-260,-930],[-330+20*sin(T*13+f),-1230+40*sin(T*15+f)]],R:[[260,-930],[340-20*sin(T*13+f),-1230-40*sin(T*15+f)]],front:1,bob:-26*abs_(sin(T*9+f))});
const bubs=(x,y,s)=>{at();for(let i=0;i<7;i++){const u=(T*.8+i/7)%1;g.globalAlpha=1-u;g.fillStyle='rgba(255,240,200,.9)';ink(6);g.beginPath();g.arc(x+50*s*sin(i*3+u*5),y-190*s*u,(7+11*rnd(i))*s,0,7);g.fill();g.stroke()}g.globalAlpha=1};
const speed=(n,a)=>{S0();for(let i=0;i<n;i++){const y=700+800*rnd(i+Math.floor(NT/2)*3),q=(y-960)/700,l=i%2;ink(4+6*rnd(i),'rgba(255,255,255,'+a+')');const x0=l?1100:-20;g.beginPath();g.moveTo(x0,y+q*160);g.lineTo(x0+(l?-1:1)*(150+190*rnd(i+4)),y);g.stroke()}};
const jackh=(z=1,x=0,y=-520)=>()=>{g.save();g.translate(x,y);g.scale(z,z);spr('q_jackb',0,190);g.restore();ball(x-88*z,y-140*z);ball(x+88*z,y-140*z)};
const JK={L:[[-290,-820],[-88,-660]],R:[[290,-820],[88,-660]],front:1,prop:jackh()};
const netk=(sw,f=1)=>({L:[[-250,-900],[-90,-1010]],R:[[270,-880],[60,-900]],front:1,prop:()=>{g.save();g.translate(0,-1010);g.rotate(sw);spr('q_net',0,-240,1.25);g.restore();ball(-90,-1010);ball(60,-900)}});

const W_=window.TM.words,LN_=window.TM.lines;const a_=(l,w='',o=0)=>{const[s,e]=LN_[l-1];if(!w)return s+o;const q=W_.find(([x,t])=>t>=s-1e-6&&t<e&&x.toLowerCase().replace(/[^a-z']/g,'')==w);if(!q)throw Error('no '+l+' '+w);return q[1]+o};

const a2=(l,w,n,o=0)=>{const[s,e]=LN_[l-1];return W_.filter(([x,t])=>t>=s-1e-6&&t<e&&x.toLowerCase().replace(/[^a-z']/g,'')==w)[n-1][1]+o};
const MK=window.MK||{};
// person standing on the ground of plate p at picture point (x,y): size follows the camera
const GD={pin:[1060,.8],pinw:[1060,.8]};
const who=(c,e,x,y,s,o={})=>{at();gsh(x,y+4,250*s,.85,.16);man(c,e,x,y,s,{ns:1,...o})};
const front=(n,dx=0,dy=0,s=1)=>plate(n+'_f',F,dx,dy,s);
const wet=(n=90,a=.5,sp=1)=>{S0();for(let i=0;i<n;i++){const d=.4+rnd(i*7),u=(T*(2.1+d)*sp+rnd(i))%1,x=1200*rnd(i*3)-60-120*u,y=-120+2160*u;ink(2+3.4*d,'rgba(214,230,255,'+a*(.35+.5*d)+')');g.beginPath();g.moveTo(x,y);g.lineTo(x-13*d,y+(70+70*d));g.stroke()}for(let i=0;i<26;i++){const q=Math.floor(T*9+i*.37),x=1080*rnd(q*3+i*17),y=1160+720*rnd(q*5+i*11),u=(T*9+i*.37)%1;ink(4,'rgba(220,235,255,'+.6*(1-u)+')');g.beginPath();g.ellipse(x,y,8+30*u,(8+30*u)*.28,0,0,7);g.stroke()}};
const aim=(x,y,r,t)=>{const k=BK(P(t,0,.2));at();g.save();g.translate(x,y);g.rotate((1-k)*1.4);g.scale(k*(1+.05*sin(T*12)),k*(1+.05*sin(T*12)));for(const[w,c]of[[26,K],[12,'#ff3a4a']]){ink(w,c);g.beginPath();g.arc(0,0,r,0,7);for(const a of[0,1.571,3.142,4.712]){g.moveTo(Math.cos(a)*r*.62,sin(a)*r*.62);g.lineTo(Math.cos(a)*r*1.3,sin(a)*r*1.3)}g.stroke()}g.restore()};
const smoke=(x,y,s,sd=0,c1='#b8bccc',c2='#eef0f8')=>dst(x,y,s,sd,8,c1,c2);
const shine=(x,y,s=1,n=1)=>glint(x,y,n);
const RADO=(e=[190,-1000],o={})=>({L:A.hip,R:[[280,-850],e],front:1,prop:()=>{spr('q_radio',e[0],e[1]-10,.85,-.15);ball(e[0],e[1]+20)},...o});
const LJ=(x,y,s,r=0)=>{at();g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);spr('q_jackb',0,-330);g.restore()};

const M_=(p,k)=>(MK[p]||{})[k]||[540,1400,300];
const bg=(p,i,n,z=1,s=0,cx=540,cy=1000)=>{cam(0,0,0);seq(p,i,n,z,s,cx,cy)};
const X0=225,Y0=1480,Z0=.60,wind=t=>.02*sin(T*17);
// the pilot in his seat, behind the canopy bow
const cockpit=(e,r=0,q=0)=>{const m=M_('jpl','hd');plate('jpl');man('pi',e,m[0],m[1]+540,.56,{noleg:1,ns:1,r,h:r,L:[[-230,-760],[-120,-560]],R:[[230,-760],[120,-560]],front:1});front('jpl')};
const press=(k,p)=>{at();const m=M_(p,'btn'),x=mix(m[0]+520,m[0]+6,k),y=mix(m[1]-560,m[1]-24,k);limb([x+420,y-420],[x+260,y-300],[x,y-10],74);ball(x,y-6,84);for(let i=0;i<3;i++)limb([x-10+i*14,y+16],[x-34+i*28,y+54],[x-40+i*36,y+72],32)};
const lying=(e,x,y,s,t,o={})=>{at();gsh(x,y+18,420*s,.5,.2);g.save();g.translate(x,y);g.rotate(-1.38);g.scale(s,s);const b=14*sin(T*2.4);for(const d of[-1,1]){limb([d*64,-450],[d*150,-250],[d*110+b,-40],29)}spr('lo_b',0,-970);limb([-132,-895],[-330,-840],[-420,-640+b],29);ball(-420,-640+b);limb([132,-895],[330,-900],[430,-760-b],29);ball(430,-760-b);g.save();g.translate(0,-980);g.rotate(1.0+(o.h||0));spr('lo_'+e,20,-190);g.restore();g.restore()};
const redF=(a=.30)=>{const k=.5+.5*sin(T*20);tint('#ff4a3a',a*k,'screen')};
const spd=(v)=>{S0();rrect(300,300,480,210,34,'#0c1420',15);txt(String(Math.round(v)),540,385,138,v>0?'#5affb0':'#ffd23a');txt('MPH',540,470,46,'#fff')};
const card=(n,k,x=250)=>({L:A.hip,R:[[320,-900],[x,mix(-640,-1080,k)]],front:1,prop:()=>{if(k>.02)spr('q_s'+n,x,mix(-640,-1080,k)-180,1.05,.08*sin(T*5));ball(x,mix(-640,-1080,k)+30)}});
const quiet=t=>{S0();for(let i=0;i<3;i++){const b=BK(P(t,.35+i*.4,.5+i*.4));if(b>.02){g.fillStyle='#fff';ink(14);g.beginPath();g.arc(420+i*120,470,34*b,0,7);g.stroke();g.fill()}}};
const lamp_=(i,z,cx=640,cy=1000)=>{let k=Math.floor(i),m;while(k>=0&&!(m=(MK['jnt_'+String(k).padStart(2,'0')]||{}).lt))k--;if(!m)return;const n=(MK['jnt_'+String(k+2).padStart(2,'0')]||{}).lt||m,u=cl((i-k)/2),x=mix(m[0],n[0],u),y=mix(m[1],n[1],u),r=mix(m[2],n[2],u);const X=cx+(x-cx)*z,Y=cy+(y-cy)*z;glo(X,Y,200+r*5,'rgba(255,240,200,1)',.55);glo(X,Y,40+r*1.2,'rgba(255,255,245,1)',1)};
const S=[
[0,0,t=>{const k=t/a_(1,'jets');bg("jin",14.5+k*6,23,mix(1,1.04,k),mix(1,7,k),700,1000);speed(12,.35);who('lo',t>.8?'worry':'side',X0,Y0,Z0,{r:.012*sin(T*40)*k,...RADO(),flip:1})}],
[a_(1,'jets'),0,t=>{const k=EO(P(t,0,.6));bg('jin',20.5+k*2.9,23,mix(1.26,1.34,t),16*(1-k)+2,420,1040);if(t<.7){smoke(700,1300,420*(1-t),1);smoke(1010,1300,-300*(1-t),2)}who('lo',t<.42?'shock':'squint',270,1720,.80,{r:-.10*(1-k),L:UP,R:UPR,front:1,...(t>.42?RADO():{})})}],
[a_(2),1,t=>{const k=t/(a_(2,'looks')-a_(2));bg('jck',k*6,13,1.04,3,540,900)}],
[a_(2,'looks'),1,t=>{const k=t/(a_(2,'so')-a_(2,'looks'));bg('jck',6,13,mix(1.5,2.3,E(k)),2,540,1080);const b=BK(P(t,.45,.62));if(b>.05){S0();g.save();g.translate(540,1010);g.rotate(-.05);g.scale(b,b);const w=250,h=190;g.beginPath();for(let i=0;i<=10;i++)g.arc(-w+i*w/5,-h,17,0,7);ink(26,'#fff');g.setLineDash([2,50]);g.strokeStyle='#fff';ink(52,'#fff');g.beginPath();g.rect(-w,-h,2*w,2*h);g.stroke();g.setLineDash([]);ink(20,'#fff');g.strokeRect(-w,-h,2*w,2*h);ink(7);g.strokeRect(-w+14,-h+14,2*w-28,2*h-28);txt('1¢',w-66,h-60,64,'#e8303e','#fff');g.restore()}}],
[a_(2,'so'),1,t=>{const k=BK(P(t,.15,.45)),m=M_('jst','man');cam(0,mix(10,0,t),mix(110,170,t));plate('jst');who('lo','side',500,1640,.72,{r:wind(),L:A.hip,R:[[300,mix(-700,-850,k)],[mix(260,190,k),mix(-560,-1000,k)]],front:1,prop:()=>{const x=mix(260,190,k),y=mix(-560,-1000,k);spr('q_radio',x,y-10,.85,-.15);ball(x,y+20)}})}],
[a_(2,'and'),1,t=>{const q=Math.floor(t*7)%2;cam(0,-160,mix(330,440,t/1.5));plate('jst');who('lo',q?'talk':'squint',520,1720,.84,{r:wind(),h:.03*sin(t*7),L:[[-300,-880],[-290+60*sin(t*9),-1080]],...{R:[[280,-850],[190,-1000]],front:1,prop:()=>{spr('q_radio',190,-1010,.85,-.15);ball(190,-980)}}})}],
[a_(3),1,t=>{cam(0,mix(-200,-215,t),mix(560,680,t/1.4));plate('jst');who('lo','squint',540,1740,.90,{h:.03,...RADO()})}],
[a_(3,'you'),1,t=>{const k=E(P(t,.15,.50));cam(20,mix(20,0,t),mix(80,180,t));plate(t>.5?'jbrd':'jbtd');press(t>.7?k-.12*E(P(t,.7,.95)):k,'jbt');if(t>.5){flash(P(t,.5,.68),.5,'255,90,70')}}],
[a2(3,'and',2),1,t=>{const k=t/1.3;bg('jin',7.5+k*6.5,23,1.10,3,640,1000);redF(.2);at();cr(600,850,240,t-.35)}],
[a_(3,"doesn't"),1,t=>{cam(0,-150,mix(330,410,t));plate('jst');who('lo','flat',540,1730,.84,{r:wind(),L:A.hip,R:A.hipR,front:1})}],
[a_(4),1,t=>{const k=EO(t/.95);bg('jin',13+k*10.4,23,1.05,6*(1-k)+1,700,1000);who('lo','smug',X0,Y0,Z0,RADO())}],
[a_(4,'the'),1,t=>{const m=M_('jhk','hook'),u=P(t,.25,.4);cam(mix(20,-10,t),mix(0,10,t),mix(60,190,t),0,t<.8?12:4);plate('jhk');if(t>.25){at();sparks(m[0],m[1],20,-1.2,700,1.1);sparks(m[0],m[1],12,-2.4,520,.9,6);if(t<.7)word(t-.25,'CLANG!',560,1080,150)}}],
[a_(4,'and'),1,t=>{const d=a_(5)-a_(4,'and'),k=t/d,v=150*Math.pow(1-P(k,.1,.86),1.5);bg('jwr',EO(P(k,0,.86))*11.4,11,1.04,k<.86?7:1,560,1060);if(k<.8){speed(20,.45*(1-k));smoke(500,1240,360*(1-k),1)}who('lo',k>.8?'joy':'side',175,1590,.58,{r:-.04,...RADO()});spd(v)}],
[a_(5),1,t=>{const k=BK(P(t,.4,.65));cam(0,mix(-20,-50,t),mix(130,220,t/1.5));plate('jst');who('lo',k>.3?'smug':'flat',480,1660,.74,card(9,k))}],
[a_(5,'like'),1,t=>{const b=E(P(t,0,1));cam(0,mix(-200,-215,t),mix(420,520,t));plate('jst');who('lo','smug',540,1740,.84,{h:.06*sin(t*4),...card(9,1,250)});at();glint(800,560,P(t,.2,.7))}],
[a_(6),1,t=>{const k=P(t,.1,.55);cam(0,mix(-10,-30,t),mix(60,130,t));plate('jst');at();g.globalAlpha=1;plate('jsn',F,0,0,1,E(k));who('lo',t>.7?'worry':'side',480,1640,.70,RADO())}],
[a_(7),1,t=>{cam(mix(-20,10,t),mix(-20,-40,t),mix(60,190,t/1.6),.015*sin(T*3),2);cockpit('smug',.03*sin(t*3))}],
[a2(7,'and',2),1,t=>{cam(-40,mix(-60,-70,t),mix(260,330,t),.015*sin(T*3),2);cockpit(t>.5?'grin':'side',.03*sin(t*3));bubl(690,540,175,140,P(t,.25,.45),()=>{spr('q_dinner',0,10,.80);})}],
[a_(8),1,t=>{const k=t/(a2(8,"he's",2)-a_(8));bg('jnt',3+k*10,23,1.12,3,640,1000);lamp_(3+k*10,1.12);who('lo','side',880,Y0,Z0,{...RADO(),flip:1})}],
[a2(8,"he's",2),1,t=>{const k=t/(a_(8,'and')-a2(8,"he's",2));bg('jcn',2+k*10,13,1.04,mix(5,10,k),540,900);speed(26,.4)}],
[a_(8,'and'),1,t=>{const k=E(t/1.1);cam(0,mix(-200,-235,k),mix(520,760,k));plate('jsn');who('lo','squint',540,1740,.90,{h:.04*k,...RADO()})}],
[a_(9),1,t=>{const q=Math.floor(t*8)%2,w=sin(t*13);cam(0,-90,mix(230,300,t),0,2);plate('jsn');who('lo',q?'shout':'mad',500,1690,.78,{r:.03*w,L:[[-300,-900],[-280+90*w,-1150]],R:[[280,-850],[190,-1000]],front:1,prop:()=>{spr('q_radio',190,-1010,.85,-.15);ball(190,-980)}})}],
[a_(9,'he'),1,t=>{const q=Math.floor(t*7)%2;cam(0,mix(-60,-80,t),mix(220,320,t/1.6),.015*sin(T*3),2);cockpit(q&&t>.3?'talk':'smug',.05*sin(t*4))}],
[a_(9,'thousand'),1,t=>{const k=t/.75;bg('jnt',12+k*5,23,1.12,8,640,1000);lamp_(12+k*5,1.12);speed(18,.35);who('lo','shock',880,1520,.64,{r:.05,...RADO(),flip:1})}],
[a_(10),1,t=>{const k=E(P(t,.18,.42));cam(10,mix(10,-10,t),mix(130,230,t),0,t>.42?12:0);plate(t>.42?'jbr':'jbt');press(k,'jbt');if(t>.42){flash(P(t,.42,.6),.6,'255,70,50');redF(.15)}}],
[a_(10,'every'),1,t=>{const k=t/(a_(10,'and')-a_(10,'every'));bg('jnt',16+k*3,23,1.25,8,400,1040);lamp_(16+k*3,1.25,400,1040);redF(.42);at();for(const[x,y]of[[120,1160],[1000,1190]])glo(x,y,330,'rgba(255,40,20,1)',.6);who('lo','shock',880,1540,.66,{L:UP,R:UPR,front:1})}],
[a_(10,'and'),1,t=>{const e=M_('jne','edge'),n=M_('jne','man'),k=P(t,.18,.85),x=mix(e[0]+150,n[0]+250,k),y=mix(e[1]+90,n[1]+110,k)-210*sin(k*3.14);cam(mix(0,-10,t),mix(-10,20,t),mix(40,110,t/1.2),0,3);plate('jne');at();man('lo',k>0?'shock':'worry',x,y,mix(.42,.50,k),{ns:1,r:-1.05*E(k),L:UP,R:UPR,front:1,legs:k>0?[[-200,-60],[190,-120]]:undefined});redF(.12)}],
[a_(11),1,t=>{const k=t/(a_(12)-a_(11));bg('jov',1+k*10.6,13,1.05,14*sin(Math.min(1,k*1.1)*3.14)+3,540,900);speed(24,.45);lying('hold',610,1790,.46,t);at();if(t>.25)word(t-.25,'VRROOOM!',560,430,150)}],
[a_(12),1,t=>{const n=M_('jne','man');cam(mix(-10,20,t),mix(30,20,t),mix(120,230,t/1.8));plate('jne');lying(t>.9?'side':'worry',n[0]+330,n[1]+120,.52,t);}],
[a_(12,'yelling'),1,t=>{const q=Math.floor(t*9)%2;cam(0,-50,mix(200,260,t),0,5);cockpit(q?'shout':'mad',.05*sin(t*18))}],
[a_(12,'i'),1,t=>{const q=Math.floor(t*9)%2;cam(0,-100,mix(420,540,t/1.4),0,8);cockpit(q?'shout':'mad',.07*sin(t*18))}],
[a_(13),1,t=>{const k=E(P(t,.1,.85)),e=M_('jne','edge');cam(0,0,mix(80,150,t));plate('jne');at();const x=mix(e[0]-140,e[0]+20,k),y=mix(e[1]+520,e[1]+130,k);man('lo','squint',x,y,.56,{ns:1,r:.12*sin(t*12),L:[[-250,-1000],[-180+30*sin(t*12),-1230]],R:[[250,-1000],[200,-1210-40*sin(t*12)]],front:1,legs:run(t*12,50,60)})}],
[a2(13,'you',2),1,t=>{const k=BK(P(t,.15,.4));cam(0,mix(-60,-80,t),mix(180,260,t));plate('jsn');who('lo','flat',500,1680,.78,{r:.02,L:A.hip,R:[[290,mix(-700,-850,k)],[mix(270,190,k),mix(-560,-1000,k)]],front:1,prop:()=>{const x=mix(270,190,k),y=mix(-560,-1000,k);spr('q_radio',x,y-10,.85,-.15);ball(x,y+20)}})}],
[a_(13,'sir'),1,t=>{cam(0,-210,mix(560,620,t));plate('jsn');who('lo',Math.floor(t*6)%2?'talk':'flat',540,1740,.90,RADO())}],
[a_(13,'your'),1,t=>{const k=E(t/.8);cam(mix(-20,20,k),mix(-120,-180,k),mix(60,330,k));plate('jg0');aim(560,760,190,t-.12)}],
[a_(14),1,t=>{const k=t/2.4;cam(0,mix(-60,-90,k),mix(160,400,k),.01*sin(T*2),1);cockpit(t<.9?'shock':t<1.5?'side':'flat',.02*sin(t*2));quiet(t)}],
[a_(15),1,t=>{const k=t/.9;bg('jov',mix(0,5.5,k),13,1.0,3,540,900);speed(12,.25)}],
[a_(15,'the'),1,t=>{const o=a_(15,'down')-a_(15,'the');const d=t>o;cam(mix(-10,20,t),mix(-60,-110,t),mix(80,200,t),0,d&&t<o+.25?16:2);plate(d?'jg1':'jg0');if(d)word(t-o,'CLUNK!',400,1180,150)}],
[a_(15,'and'),1,t=>{const d=a_(16)-a_(15,'and'),k=t/d;bg('jwn',EO(P(k,0,.8))*11.4,11,1.04,k<.8?6:1,560,1060);if(k<.75)smoke(500,1240,360*(1-k),1);who('lo',k>.7?'smug':'side',175,1590,.58,RADO())}],
[a_(16),1,t=>{const k=E(t/.8),m=M_('jpk','pil');cam(0,mix(0,-10,t),mix(20,80,t));plate('jpk');who('pi','flat',mix(720,690,k),mix(1270,1390,k),mix(.42,.48,k),{legs:run(t*11,40,30)});who('lo','side',230,1600,.62,RADO([190,-640]))}],
[a_(16,'walks'),1,t=>{const k=t/1.3;cam(mix(20,0,k),mix(-20,-40,k),mix(90,160,k));plate('jpk');who('pi',k>.6?'mad':'flat',mix(780,760,k),mix(1370,1600,k),mix(.44,.64,k),{legs:run(t*11,60,44),bob:-10*abs_(sin(t*11))});who('lo','worry',215,1620,.62,{h:.04,...RADO([190,-640])})}],
[a_(16,'and'),1,t=>{cam(0,-140,mix(330,410,t));plate('jpk');who('pi',t>.8?'side':'mad',760,1740,.80,{L:A.hip,R:A.hipR,front:1});who('lo','worry',300,1740,.80,{h:.04,...RADO([190,-640])})}],
[a_(16,'just',-.2),1,t=>{const k=BK(P(t,.12,.36));cam(0,-60,mix(210,270,t));plate('jpk');who('pi','flat',750,1720,.78,{L:A.dn,R:[[mix(250,380,k),mix(-740,-960,k)],[mix(208,170,k),mix(-566,-1210,k)]],front:1,prop:()=>{if(k>.6)limb([170,-1210],[130,-1236],[90,-1262],30)}});who('lo',k>.5?'oh':'worry',300,1720,.78,{L:A.hip,R:A.hipR,front:1})}],
[a_(17),1,t=>{const k=BK(P(t,.45,.7));cam(0,mix(-70,-90,t),mix(230,310,t));plate('jpk');who('pi',k>.4?'shock':'flat',760,1730,.78,{L:A.dn,R:k>.4?A.dnR:[[380,-960],[170,-1210]],front:1});who('lo','smug',290,1730,.78,card(2,k,150))}],
[a_(18),1,t=>{const k=t/.65;bg('jin',mix(10,14.5,k),23,1.0,1,700,1000);speed(8,.25);who('lo','side',X0,Y0,Z0,{...RADO(),flip:1})}],
];
