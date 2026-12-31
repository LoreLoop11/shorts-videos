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

const JK2={L:[[-290,-820],[-88,-660]],R:[[290,-820],[88,-660]],front:1,prop:jackh(1)};
const bg=(p,i,n,z=1,s=0,cx=540,cy=1000)=>{cam(0,0,0);seq(p,i,n,z,s,cx,cy)};
const X0=320,Y0=1470,Z0=.60;
const M_=(p,k)=>(MK[p]||{})[k]||[540,1400,300];
const LJ_=()=>ball(330,-1080);
// the driver sitting in the cockpit, behind the halo
const cockpit=(e,r=0,dy=0)=>{const m=M_('pdrv','drv');plate('pdrv');man('rd',e,m[0]-14,m[1]+262+dy,.64,{noleg:1,ns:1,r,h:r,L:[[-230,-760],[-120,-560]],R:[[230,-760],[120,-560]],front:1});front('pdrv')};
const sprayW=i=>{let j=Math.min(19,Math.floor(i));while(j&&!MK['pinw_'+String(j).padStart(2,'0')])j--;const k='pinw_'+String(j).padStart(2,'0');for(const s of['w-1','w1']){const m=M_(k,s);if(m[2]>30)dst(m[0],m[1],(s=='w-1'?1:-1)*m[2]*1.1,1,7,'#8a9ac0','#d8e4fa')}};
const conf=n=>{S0();for(let i=0;i<n;i++){const u=(T*(.3+.3*rnd(i))+rnd(i*7))%1;g.save();g.translate(1080*rnd(i*3)+40*sin(T*4+i),-40+2000*u);g.rotate(T*5+i);g.fillStyle=['#e02634','#ffc42e','#2f6fd0','#fff','#5ad08a'][i%5];ink(4);const w=22*Math.abs(sin(T*7+i))+4;g.fillRect(-w/2,-14,w,28);g.strokeRect(-w/2,-14,w,28);g.restore()}};
const podium=(x,y,z,e)=>{cam(x,y,z);plate('ppd');const q=i=>M_('ppd','p'+i);const m=q(0),a=q(1),b=q(2);who('cw','flat',a[0],a[1]+14,.40,{L:A.hip,R:A.hipR,front:1});who('gd','flat',b[0],b[1]+14,.40,{L:A.hip,R:A.hipR,front:1});who('rd',e,m[0],m[1]+20,.52,{h:.05*sin(T*5),L:A.hip,R:[[300,-930],[230,-1230]],front:1,prop:()=>{spr('q_troph',230,-1330,.9,.08*sin(T*8));ball(230,-1190)}})};
const micR=t=>({L:A.hip,R:[[300,-820],[400,-760]],front:1,prop:()=>{spr('q_mic',420,-860,.75,.3);ball(400,-740)}});
const rep=(t,z,x,e1,e2)=>{const m=M_('ppd','p0');cam(x,mix(20,0,t),z);plate('ppd');who('rd',e2,m[0]+170,m[1]+260,.66,{L:A.hip,R:A.hipR,front:1});who('rp',Math.floor(t*7)%2?e1:'side',m[0]-220,m[1]+290,.64,micR(t));conf(20)};
const grey=(a,h=1150)=>{S0();g.globalCompositeOperation='saturation';g.globalAlpha=a;g.fillStyle=(()=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(128,128,128,1)');q.addColorStop(.72,'rgba(128,128,128,1)');q.addColorStop(1,'rgba(128,128,128,0)');return q})();g.fillRect(0,0,1080,h);g.globalAlpha=1;g.globalCompositeOperation='source-over'};
const S=[
[0,0,t=>{const k=P(t,0,a_(1,'hope'));bg('pin',11+k*12.5,25,mix(1,1.04,k),mix(1,7,k),620,1060);speed(12,.35);who('pc',t>.75?'worry':'side',X0,Y0,Z0,{r:.012*sin(T*40)*k,...JK2})}],
[a_(1,'hope'),0,t=>{const k=EO(P(t,0,.6));bg('pin',23+k*2.4,25,mix(1.32,1.42,P(t,0,1.3)),12*(1-k)+1,420,1060);if(t<.8){smoke(760,1330,420*(1-P(t,.3,.8)),1);smoke(1010,1330,-300*(1-P(t,.3,.8)),2)}who('pc',t<.55?'hold':'worry',330,1720,.80,{r:.014*sin(T*48)*(1-k),...JK2})}],
[a_(2),1,t=>{const k=t/1.6;cam(mix(-50,-10,k),mix(20,0,k),mix(60,130,k));plate('psd');front('psd');who('pc','flat',300,1560,.66,{r:.02,...JK2})}],
[a_(2,'until'),1,t=>{const k=t/1.5,u=E(P(t,.25,.7));cam(mix(90,120,k),mix(10,-10,k),mix(20,110,k));plate('pup');front('pup',0,16*(1-u));who('pc',u<1?'squint':'joy',930,1420,.56,{r:.10*u,...JK2,prop:jackh(1,-30,-520)})}],
[a_(2,'only'),1,t=>{const b=BK(P(t,.3,.5));cam(0,mix(-150,-170,t),mix(330,430,t/1.3));plate('pgr');who('pc',b>.3?'smug':'flat',540,1800,.80,{L:A.hip,R:[[320,-820],[mix(210,40,b),mix(-560,-640,b)]],front:1,prop:()=>{if(b>.3)limb([40,-640],[20,-660],[-8,-672],26)}})}],
[a_(3),1,t=>{const k=t/(a_(3,'straight')-a_(3));bg('pck',k*13,15,1.03,mix(3,9,k),540,900);speed(22,.45);const m=[540,mix(866,900,k)],s=mix(.07,.17,k*k);at();who('pc','worry',m[0],m[1]+40*k,s,JK2)}],
[a_(3,'straight'),1,t=>{const k=t/(a_(3,'and')-a_(3,'straight'));bg('pin',8+k*13,25,mix(1.1,1.25,k),mix(6,14,k),640,1060);speed(26,.5);who('pc','shock',300,1600,.70,{r:.02*sin(T*50),...JK2})}],
[a_(3,'and'),1,t=>{cam(-180,mix(-90,-120,t),mix(420,520,t/1.6));plate('psd');front('psd');who('pc',t>.7?'worry':'flat',300,1560,.66,{r:.008*sin(T*50),h:.05*sin(t*5)*(t>.7),...JK2})}],
[a_(4),1,t=>{cam(-30,mix(0,-20,t),mix(150,210,t));plate('psd');front('psd');who('pc','smug',310,1570,.66,{L:A.hip,R:[[300,-820],[250,-560]],front:1,prop:()=>{g.save();g.translate(250,-560);g.rotate(.10);spr('q_jackb',0,330);g.restore();ball(250,-560)}})}],
[a_(4,'he'),1,t=>{const k=EO(t/.95);bg('pin',17+k*8.4,25,1.06,8*(1-k),640,1060);if(t<.7){smoke(420,1270,300*(1-t),1);smoke(860,1270,-260*(1-t),2)}who('pc','side',X0,Y0,Z0,JK2)}],
[a_(4,'you'),1,t=>{const k=E(P(t,.05,.5));cam(130,mix(60,40,t),mix(170,240,t));plate('pup');front('pup',0,16);who('pc','squint',mix(1010,900,k),1420,.56,{r:-.06*k,...JK2,prop:jackh(1,-70*k,-500)})}],
[a_(4,'lean'),1,t=>{const u=BK(P(t,.35,.75));cam(mix(90,120,t),mix(0,-10,t),mix(30,90,t/1.6),0,t>.4&&t<.6?8:0);plate('pup');front('pup',0,18*(1-u));who('pc',u>.4?'joy':'squint',930,1430,.58,{r:.20*Math.min(1,u),sq:.05*(1-u),...JK2,prop:jackh(1,-60,-520)});word(t-.7,'UP!',470,560,190)}],
[a_(5),1,t=>{cam(mix(70,110,t),20,mix(40,100,t));plate('pup');const cr=(x,y,s,f,i)=>who('cw',i%2?'shout':'squint',x,y,s,{flip:f,sq:.10,r:.10*sin(T*22+i)*.4,L:A.hip,R:[[250,-760],[330,-560]],front:1,prop:()=>{g.save();g.translate(330+6*sin(T*60),-560);g.scale(-1,1);spr('q_gunw',0,0,1.1);g.restore();ball(320,-520)}});cr(455,1200,.24,1,1);front('pup');cr(170,1390,.40,0,0);at();sparks(188,1100,9,-1.9,420,.7);sparks(870,1080,6,-1.9,300,.5,3);who('pc','squint',960,1440,.56,{r:.14,...JK2,prop:jackh(1,-60,-520)})}],
[a_(5,'two'),1,t=>{cam(-150,mix(20,0,t),mix(330,400,t));plate('pup');front('pup');who('cw','shout',30,1370,.46,{r:.05*sin(T*40),L:A.hip,R:[[250,-760],[330,-560]],front:1,prop:()=>{g.save();g.translate(330+8*sin(T*60),-560);g.scale(-1,1);spr('q_gunw',0,0,1.1);g.restore();ball(320,-520)}});at();sparks(200,1100,16,-1.6,620,1);S0();rrect(330,330,420,170,34,'#17171f',14);txt((Math.min(2,t*2.2)).toFixed(1)+'s',540,420,118,'#5affb0')}],
[a_(5,'you'),1,t=>{const k=E(P(t,.25,.85));cam(0,mix(20,0,t),mix(40,80,t));plate('pup');front('pup',0,18*E(P(t,.05,.25)));who('pc',t<.3?'squint':'shock',mix(900,760,k),mix(1430,1560,k)-240*sin(k*3.14),.60,{r:-.30*sin(k*3.14),...JK2,prop:jackh(1,40,-560),legs:k>0&&k<1?[[-190,-90],[180,-130]]:undefined})}],
[a_(5,'and'),1,t=>{const k=t/(a_(5,'wave',-.3)-a_(5,'and'));bg('prr',k*13,13,1.04,mix(14,4,k),600,1060);const f=1-k;smoke(mix(420,560,k),mix(1330,1100,k),420*f,1);smoke(mix(900,640,k),mix(1330,1100,k),-420*f,2);speed(18,.4*f);who('pc','shock',230,1520,.62,{r:-.10*f,L:A.hip,R:[[300,-900],[330,-1080]],front:1,prop:()=>LJ_()})}],
[a_(5,'wave',-.3),0,t=>{bg('prr',13,13,1.2,2,600,1060);const w=sin(t*16);who('pc','flat',300,1640,.76,{L:A.hip,R:[[300,-900],[300+70*w,-1140]],front:1})}],
[a_(6),1,t=>{cam(0,mix(30,-10,t),mix(40,130,t/1.1));plate('pgr');who('pc','smug',560,1780,.72,{h:.04*sin(t*7),L:A.hip,R:A.hipR,front:1});tint('#4a5a8a',.35*P(t,.4,1))}],
[a_(6,'it'),1,t=>{const k=P(t,0,.4);cam(20,mix(-20,-50,t),mix(20,110,t/1.2));plate('ptp');const m=M_('ptp','man');who('pc',t>.35?'worry':'side',m[0],m[1],m[2]/560,{...JK2,h:-.05});for(let i=0;i<4;i++)for(const s of[-1,1]){const q=M_('ptp','c'+i+s);if(q[0]>20&&q[0]<1060)who('cw','flat',q[0],q[1],q[2]/640,{L:A.hip,R:A.hipR,front:1})}wet(110,.55*k)}],
[a_(7),1,t=>{const k=t/(a_(7,'on')-a_(7));bg('pinw',k*13,21,1.05,mix(4,10,k),600,1060);sprayW(k*13);who('pc','worry',X0,Y0,Z0,{r:.012*sin(T*40),...JK2});wet()}],
[a_(7,'on'),1,t=>{cam(mix(10,-10,t),mix(-60,-80,t),mix(260,340,t),.02*sin(T*20),6);cockpit('worry',.03*sin(T*24));wet(60)}],
[a_(8),1,t=>{cam(0,-90,mix(430,520,t),-.03,12);cockpit('shout',-.08);wet(60)}],
[a_(8,'wheels',-.1),1,t=>{cam(mix(-20,10,t),mix(0,-10,t),mix(40,140,t),0,14);plate('pwh');at();const m=M_('pwh','w');sparks(m[0]-40,m[1]-10,16,-2.6,760,1.1);smoke(m[0]-60,m[1]+20,460,1);smoke(m[0]+160,m[1]+30,360,3);wet(80,.6)}],
[a_(8,'and'),1,t=>{const k=t/(a_(9)-a_(8,'and'));bg('pinw',7+k*9,21,1.12,10,640,1060);sprayW(7+k*9);speed(18,.35);who('pc','shock',300,1580,.68,{r:.02*sin(T*50),...JK2});wet()}],
[a_(9),1,t=>{cam(10,mix(0,-20,t),mix(30,90,t),0,3);plate('ptp');const m=M_('ptp','man');for(let i=0;i<4;i++)for(const s of[-1,1]){const q=M_('ptp','c'+i+s),k=EO(P(t,.15+i*.05,.75));if(q[0]>-80&&q[0]<1160)who('cw',k>0?'shock':'side',q[0]+s*q[2]*1.2*k,q[1]-120*sin(k*3.14),q[2]/640,{r:s*.5*sin(k*2.4),L:UP,R:UPR,front:1,legs:k>0&&k<1?[[-190,-60],[190,-90]]:undefined})}who('pc','flat',m[0],m[1],m[2]/560,JK2);wet()}],
[a_(10),1,t=>{cam(-20,mix(-80,-100,t),mix(300,390,t));plate('ptp');at();who('pc','worry',430,1690,.78,{r:.012*sin(T*48),...JK2});wet()}],
[a_(10,'because'),1,t=>{const k=t/(a_(11)-a_(10,'because'));bg('pck',4+k*10,15,1.03,mix(6,10,k),540,900);grey(.8);tint('#6a76a0',.5);speed(20,.35);const y=mix(882,950,k),s=mix(.09,.20,k);who('pc','shock',540,y,s,JK2);aim(540,y-640*s,mix(90,170,k),t-.35);wet(80,.5,1.6)}],
[a_(11),1,t=>{const k=t/1.1;bg('pinw',13+k*4,21,1.10,10,640,1060);sprayW(13+k*4);const u=E(P(t,.2,.6));who('pc','worry',310,1580,.68,{r:-.05*u,...JK2,prop:jackh(1,90*u,-540)});wet()}],
[a_(11,'and'),1,t=>{const k=t/1.2;bg('pinw',16.5+k*2.5,21,mix(1.4,1.6,k),12,560,1060);who('pc',t>.35?'shut':'worry',400,1880,1.0,{r:.012*sin(T*55),h:t>.35?-.06:0,...JK2});wet()}],
[a_(12),1,t=>{const k=P(t,0,a_(12,'tink')-a_(12));bg('psdw',4+EO(k)*13.4,17,1.04,k<1?6:0,360,1060);who('pc','shut',430,1520,.64,{r:-.02,...JK2,prop:jackh(1,110,-520)});wet(80,k<1?.55:.35,k<1?1:.35);if(k>=1)word(t-(a_(12,'tink')-a_(12)),'TINK.',650,560,170,'#fff')}],
[a_(13),1,t=>{const m=M_('pno','nose');cam(130,mix(20,10,t),mix(200,270,t/1.2));plate('pno');front('pno');who('pc',t>.6?'hold':'shut',850,1640,.74,{...JK2,prop:jackh(1,-150,-500)});at();const b=BK(P(t,.35,.5));if(b>.05){g.save();g.translate(m[0]+66,m[1]-90);g.scale(b,b);for(const[w,c]of[[24,K],[10,'#ffd23a']]){ink(w,c);g.beginPath();g.moveTo(-70,-30);g.lineTo(-70,30);g.moveTo(-70,0);g.lineTo(70,0);g.moveTo(70,-30);g.lineTo(70,30);g.stroke()}txt('1 INCH',0,-86,84,'#ffd23a',K);g.restore()}wet(50,.35)}],
[a_(14),1,t=>{const k=BK(P(t,.1,.4));cam(mix(0,10,t),mix(-40,-60,t),mix(190,270,t));cockpit('mad',.05*k,30*(1-k));wet(40,.35)}],
[a_(14,'why'),1,t=>{const q=Math.floor(t*8)%2;cam(0,-110,mix(470,570,t),0,6);cockpit(q?'shout':'mad',.05*sin(t*20));wet(40,.35);}],
[a_(15),1,t=>{cam(130,-130,mix(400,440,t));plate('pno');front('pno');who('pc',t>.75&&t<.9?'shut':'flat',830,1640,.74,{...JK2,prop:jackh(1,-150,-500)});wet(40,.3)}],
[a2(15,'you',2),1,t=>{const u=BK(P(t,.3,.6));cam(135,mix(-20,-30,t),mix(110,150,t),0,t>.3&&t<.5?8:0);plate('pno');front('pno',0,-30*u);who('pc',u>.4?'smug':'flat',850,1640,.74,{r:.15*Math.min(1,u),...JK2,prop:jackh(1,-160,-500)});wet(40,.3)}],
[a_(16),1,t=>{const k=t/(a_(16,'passes',-.15)-a_(16));bg('prr',k*13,13,1.05,mix(12,4,k),600,1060);grey(.8,900);tint('#6a76a0',.5);const f=1-P(k,.2,1);smoke(mix(420,560,k),mix(1330,1100,k),420*f,1,'#8a9ac0','#d8e4fa');smoke(mix(900,640,k),mix(1330,1100,k),-420*f,2,'#8a9ac0','#d8e4fa');who('pc','joy',230,1540,.64,{L:A.hip,R:[[300,-900],[320+60*sin(t*15),-1130]],front:1});wet(80,.5)}],
[a_(16,'passes',-.15),1,t=>{const k=t/1.0;bg('pck',2+k*12,15,1.03,8,540,900);grey(.7);tint('#7a86b0',.35);speed(30,.6);wet(50,.4,1.8)}],
[a_(16,'and'),1,t=>{const f=t*13;cam(mix(20,-20,t),mix(20,0,t),mix(30,110,t/1.4),0,2);plate('pfn');front('pfn');who('gd','joy',165,1500,.58,{L:A.hip,R:[[300,-900],[310,-1120]],front:1,prop:()=>{g.save();g.translate(310,-1120);g.rotate(.45*sin(f));spr('q_flagc',0,-120,.95);g.restore();ball(310,-1120)}});conf(60)}],
[a_(17),1,t=>{podium(0,mix(-60,-80,t),mix(120,200,t),'shut');bubl(800,450,160,135,P(t,.3,.5),()=>{spr('mom_grin',0,20,.42)});conf(50)}],
[a_(17,'dog',-.55),1,t=>{const m=M_('ppd','p0');podium(40,-140,mix(230,290,t),t>.35?'joy':'grin');bubl(800,480,160,135,P(t,.25,.45),()=>{spr('q_dogs',0,10,.34)});conf(40)}],
[a_(17,'does',-.15),1,t=>{cam(0,mix(20,0,t),mix(60,130,t/1.2));plate('pgr');who('pc',t>.75?'side':'flat',540,1700,.70,{sq:.03,L:A.hip,R:[[300,-820],[250,-560]],front:1,prop:()=>{spr('q_jackb',250,-230);ball(250,-560)}})}],
[a_(18),1,t=>{rep(t,mix(80,150,t),0,'talk','smug')}],
[a_(18,'how'),1,t=>{const m=M_('ppd','p0');cam(-60,-190,mix(430,540,t/1.5));plate('ppd');who('rd','side',m[0]+150,m[1]+230,.74,{L:A.hip,R:A.hipR,front:1});who('rp',Math.floor(t*7)%2?'talk':'side',m[0]-230,m[1]+260,.70,micR(t))}],
[a_(19),1,t=>{const m=M_('ppd','p0');cam(60,-200,mix(470,570,t));plate('ppd');who('rd',Math.floor(t*6)%2&&t>.4?'talk':'smug',m[0]+90,m[1]+260,.82,{h:.04*sin(t*6),L:A.hip,R:A.hipR,front:1,prop:()=>{spr('q_mic',-300,-520,.8,.35)}});conf(24)}],
[a_(19,'just'),1,t=>{const k=t/1.4;bg('pin',25,25,mix(1.1,1.2,k),1,420,1060);who('pc',t>.7?'side':'smug',330,1560,.70,{L:A.hip,R:[[300,-900],[300+50*sin(t*12),-1120]],front:1});aim(330,1160,210,t-.15)}],
[a_(20),1,t=>{const k=t/.75;bg('pin',mix(4,11,k),25,1.0,1,620,1060);speed(8,.25);who('pc',k>.5?'side':'smug',X0,Y0,Z0,JK2)}],
];
