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

// ---- reference-style helpers
const sm=(x,y,s,o={})=>{at();const n=o.n||7,c=o.c||'235,232,228';for(let i=0;i<n;i++){const u=(T*(o.v||1.1)+i/n)%1,a=(o.a||.42)*sin(u*3.14),X=x+(o.dx||0)*u*s+(rnd(i*3+1)-.5)*s*.5,Y=y-s*.75*u*(o.up||1)+(rnd(i*5)-.5)*s*.1,r=s*(.18+.46*u);const q=g.createRadialGradient(X,Y,0,X,Y,r);q.addColorStop(0,'rgba('+c+','+a+')');q.addColorStop(.55,'rgba('+c+','+a*.55+')');q.addColorStop(1,'rgba('+c+',0)');g.fillStyle=q;g.beginPath();g.arc(X,Y,r,0,7);g.fill()}};
const rainy=(n=120,a=.34)=>{S0();for(let i=0;i<n;i++){const d=.3+rnd(i*7),u=(T*(2.4+d)+rnd(i))%1,x=1160*rnd(i*3)-30-60*u,y=-100+2100*u;ink(1.2+1.7*d,'rgba(205,220,255,'+a*(.3+.6*d)+')');g.beginPath();g.moveTo(x,y);g.lineTo(x-6*d,y+42+62*d);g.stroke()}for(let i=0;i<34;i++){const q=Math.floor(T*8+i*.37),x=1080*rnd(q*3+i*17),y=1180+700*rnd(q*5+i*11),u=(T*8+i*.37)%1,k=.3+(y-1180)/900;ink(2.2,'rgba(210,225,255,'+.38*(1-u)+')');g.beginPath();g.ellipse(x,y,(5+18*u)*k,(5+18*u)*k*.25,0,0,7);g.stroke()}};
// step a floor mark q times nearer to the lens (H = camera height in m)
const nr=(m,H,q=1,dx=0)=>{const h=m[1]-H*m[2];return[540+(m[0]-540)*q+dx,h+(m[1]-h)*q,m[2]*q]};
const st=(c,e,m,o={})=>{const s=m[2]*(o.hgt||2.0)/1430;if((c=='h1'||c=='h2')&&C.z==0&&C.x==0){const w=(c=='h2'?350:300)*s+24;m=[cl(m[0]/1080)*1080,m[1],m[2]];m[0]=Math.max(w,Math.min(1080-w,m[0]))}at();gsh(m[0]+26*s,m[1]+4,300*s,.62,.13);man(c,e,m[0],m[1],s,{ns:1,L:A.hip,R:A.hipR,...o})};
const fm=(p,i,k)=>{let j=Math.max(0,Math.round(i));for(let d=0;d<30;d++)for(const e of[-d,d]){const m=(MK[p+'_'+String(j+e).padStart(2,'0')]||{})[k];if(m)return m}return[540,1400,300]};
const fi=(p,i,k)=>{const a=Math.floor(i/2)*2,A_=fm(p,a,k),B_=fm(p,a+2,k),u=cl((i-a)/2);return A_.map((v,j)=>mix(v,B_[j],u))};
const zm=(m,z,cx=540,cy=1000)=>[cx+(m[0]-cx)*z*1.015,cy+(m[1]-cy)*z*1.015,m[2]*z*1.015];
const sq=(p,i,n,z=1,s=0,cx=540,cy=1000)=>{cam(0,0,0);seq(p,i,n,z,s,cx,cy)};
const rup=(n,q,dx)=>{const m=M_(n,'man');return[880+dx*.3,1420,m[2]*.80]},rlo=n=>{const m=M_(n,'man');return[m[0]-10,m[1]-20,m[2]*.90]},rno=()=>{const m=M_('rnon','man');return[840,1600,m[2]*.82]};
const JH={L:[[-290,-820],[-88,-660]],R:[[290,-820],[88,-660]],front:1,prop:jackh(1)};
const jk=(x=0,y=-520,z=1)=>({...JH,prop:jackh(z,x,y),L:[[-290,-820],[x-88*z,y-140*z]],R:[[290,-820],[x+88*z,y-140*z]]});
const LJK={L:A.hip,R:[[300,-820],[250,-560]],front:1,prop:()=>{g.save();g.translate(250,-560);g.rotate(.10);spr('q_jackb',0,330);g.restore();ball(250,-560)}};
const wv=(t,a=60)=>({L:A.hip,R:[[300,-900],[300+a*sin(t*13),-1130]],front:1});
const warm=(x,y,r,a=.35)=>glo(x,y,r,'rgba(255,190,110,1)',a);

// driver seated: head sits at the headrest
const drv=(n,e,o={})=>{const ck=n[1]=='c',m0=M_(n,'drv'),m=ck?[m0[0]-10,m0[1]-.14*m0[2],m0[2]]:m0,s=m[2]*(o.k||.00118);plate(n);at();man('rd',e,m[0]+(o.x||0)*m[2],m[1]-.20*m[2]+1190*s+(o.y||0)*m[2],s,{noleg:1,ns:1,L:[[-250,-760],[-150,-560]],R:[[250,-760],[150,-560]],front:1,...o});plate(n+'_f')};
const crw=(m,e,f,o={})=>st('cw',e,m,{hgt:1.9,flip:f,L:A.hip,R:[[250,-760],[330,-560]],front:1,prop:()=>{g.save();g.translate(330+5*sin(T*60),-560);g.scale(-1,1);spr('q_gunw',0,0,1.1);g.restore();ball(320,-520)},...o});
const pod=(x,y,z,f)=>{cam(x,y,z);plate('rpon');f(i=>M_('rpon','p'+i));};
const S=[
[0,0,t=>{const k=t/a_(1,'hope'),i=4+k*13;sq('rind',i,21,mix(1,1.05,k),1);st('h1',t>.9?'worry':'side',nr(zm(fi('rind',i,'man'),mix(1,1.05,k)),1.02,1.18,30),jk())}],
[a_(1,'hope'),0,t=>{const k=t/1.0,u=EO(t/.5);cam(mix(-10,-30,k),mix(0,20,k),mix(20,110,k));plate('rlowd');plate('rlowd_f',F,10*(1-u),0);st('h1',t>.55?'worry':'hold',rlo('rlowd'),jk(20));if(t<.6)sm(560,1150,260*(1-t),{a:.3})}],
[a_(2),0,t=>{const k=t/1.6;cam(mix(-20,20,k),mix(10,0,k),mix(20,150,k));plate('rwhd');const m=M_('rwhd','w');crw([m[0]-230,m[1]+70,m[2]*.92],'squint',0,{sq:.05})}],
[a_(2,'until'),0,t=>{const k=t/1.5;cam(mix(20,40,k),mix(10,-10,k),mix(10,110,k));plate('rupd');plate('rupd_f',F,0,10*(1-E(P(t,.2,.7))));st('h1','squint',rup('rupd',1.12,60),jk(-60))}],
[a_(2,'only'),0,t=>{const k=t/1.4,b=E(P(t,.4,.65)),m=M_('rhrd','man');cam(0,mix(0,-30,k),mix(40,170,k));plate('rhrd');st('h1',b>.5?'smug':'side',m,{L:A.hip,R:[[320,-820],[mix(210,40,b),mix(-560,-640,b)]],front:1})}],
[a_(3),0,t=>{const k=t/1.6;cam(0,mix(-10,-30,k),mix(40,200,k),.006*sin(T*17),2);drv('rckd','squint',{r:.02*sin(T*11)})}],
[a_(3,'straight'),0,t=>{const k=t/(a_(3,'and')-a_(3,'straight')),i=k*12.4;sq('rpvd',i,13,1.03,2,540,900);const m=zm(fi('rpvd',i,'man'),1.03,540,900);st('h1',k>.5?'worry':'flat',m,jk());}],
[a_(3,'and'),0,t=>{const k=t/1.5;cam(mix(70,90,k),mix(-60,-90,k),mix(120,220,k));plate('rlowd');plate('rlowd_f');st('h1',t>.7?'hold':'side',rlo('rlowd'),{...jk(20),h:.02*sin(t*6)})}],
[a_(4),0,t=>{const k=t/1;cam(20,mix(-20,-30,k),mix(120,190,k));plate('rhrd');st('h1','smug',M_('rhrd','man'),LJK)}],
[a_(4,'he'),0,t=>{const k=EO(t/.95),i=13+k*8;sq('rind',i,21,1.06,1);const m=zm(fi('rind',i,'man'),1.06);st('h1','side',nr(m,1.02,1.18,20),jk());}],
[a_(4,'you'),0,t=>{const k=t/1,u=E(P(t,.05,.5));cam(mix(50,70,k),mix(0,-10,k),mix(70,150,k));plate('rlowd');plate('rlowd_f');st('h1','squint',rlo('rlowd'),{...jk(mix(-60,60,u),mix(-540,-500,u)),r:.05*u})}],
[a_(4,'lean'),0,t=>{const k=t/1.9,u=E(P(t,.3,.75));cam(mix(60,90,k),mix(10,-10,k),mix(60,150,k));plate('rupd');plate('rupd_f',F,0,44*(1-u));st('h1',u>.6?'joy':'squint',rup('rupd',1.12,70),{...jk(-60,-520),r:.16*u,sq:.04*(1-u)})}],
[a_(5),0,t=>{const k=t/1.2;cam(mix(20,-10,k),0,mix(60,160,k));plate('rwhd');const m=M_('rwhd','w');crw([m[0]-215+5*sin(T*50),m[1]+66,m[2]*.92],'shout',0,{r:.03*sin(T*30)});at();sparks(m[0]-30,m[1]-.55*m[2],7,-2.4,260,.55)}],
[a_(5,'two'),0,t=>{const k=t/1.1;cam(mix(-10,20,k),0,mix(40,110,k));plate('rupd');const f=M_('rupd','fl'),r=M_('rupd','rl');crw([r[0]-60,r[1],r[2]*1.0],'squint',0);plate('rupd_f');crw([f[0]-120,f[1]+40,f[2]],'shout',0,{r:.03*sin(T*30)});st('h1','joy',rup('rupd',1.12,80),{...jk(-60),r:.12})}],
[a_(5,'you'),0,t=>{const k=E(P(t,.3,.85)),m=rup('rupd',1.14,-480);cam(70,0,mix(60,110,t));plate('rupd');plate('rupd_f',F,0,44*E(P(t,.05,.25)));st('h1',t<.3?'squint':'shock',[m[0]+90*k,m[1]+40*k-150*sin(k*3.14),m[2]],{...jk(30,-560),r:.24*sin(k*3.14),legs:k>0&&k<1?[[-190,-90],[180,-130]]:undefined})}],
[a_(5,'and'),0,t=>{const k=t/(a_(5,'wave',-.3)-a_(5,'and')),i=k*12;sq('rred',i,13,1.03,2);const l=fi('rred',i,'l'),r=fi('rred',i,'r');sm(l[0],l[1],l[2]*.8,{a:.34});sm(r[0],r[1],r[2]*.8,{a:.34});const m=nr(fi('rred',i,'man'),.92,1.12,10);st('h1','shock',m,{r:-.06*(1-k),...wv(0,0)})}],
[a_(5,'wave',-.3),0,t=>{sq('rred',13,13,1.12+.05*t,0,420,1060);st('h1','flat',nr(zm(fi('rred',13,'man'),1.12,420,1060),1,1.25,40),wv(t,50))}],
[a_(6),0,t=>{const k=t/1.35;cam(mix(-10,30,k),mix(0,-20,k),mix(60,230,k));plate('rmis')}],
[a_(6,'it'),0,t=>{const k=t/.9;cam(0,mix(-10,-30,k),mix(80,180,k));plate('rhrn');st('h1',t>.35?'worry':'side',M_('rhrn','man'),{h:-.05,...LJK});rainy()}],
[a_(7),0,t=>{const k=t/(a_(7,'on')-a_(7)),z=mix(1.25,1.75,k);sq('rmin',k*11,11,z,1,mix(560,590,k),900);rainy(80,.26)}],
[a_(7,'on'),0,t=>{const k=t/1.1;cam(0,mix(-10,-30,k),mix(70,200,k),.010*sin(T*15),3);drv('rckn','worry',{r:.03*sin(T*13)});rainy(90,.3)}],
[a_(8),0,t=>{const k=t/1;cam(mix(20,0,k),mix(0,-10,k),mix(20,110,k),0,4);plate('rwhn');const m=M_('rwhn','w');sm(m[0]+40,m[1]-10,300,{a:.32,c:'190,200,225',dx:.8});rainy()}],
[a_(8,'wheels',-.1),0,t=>{const k=t/.9;cam(mix(-40,-70,k),mix(30,20,k),mix(330,430,k),0,7);plate('rwhn');const m=M_('rwhn','w');at();sparks(m[0]-30,m[1]-6,9,-2.7,420,.6);sm(m[0]+60,m[1],380,{a:.42,c:'190,200,225',dx:.9});rainy()}],
[a_(8,'and'),0,t=>{const k=t/(a_(9)-a_(8,'and')),i=3+k*11,z=1.06;sq('rinn',i,21,z,3);for(const w of['w-1','w1']){const m=zm(fi('rinn',i,w),z);sm(m[0],m[1],m[2]*.8,{a:.30,c:'180,195,225',dx:w=='w1'?.5:-.5})}st('h1','shock',nr(zm(fi('rinn',i,'man'),z),1.02,1.18,30),jk());rainy()}],
[a_(9),0,t=>{const k=t/1.2;cam(0,mix(0,-20,k),mix(50,130,k));plate('rcrn');at();[[2,.1],[3,.16],[1,.06],[4,.12],[0,.0],[5,.04]].forEach(([i,d])=>{const m=M_('rcrn','c'+i),s=i<3?-1:1,j=EO(P(t,.18+d,.72+d));st('cw',j>0?'shock':'side',[m[0]+s*m[2]*1.5*j,m[1]-m[2]*.5*sin(j*3.14),m[2]],{hgt:1.85,r:s*.45*sin(j*2.6),L:j>0?UP:A.hip,R:j>0?UPR:A.hipR,front:1,legs:j>0&&j<1?[[-190,-60],[190,-90]]:undefined})});st('h1','side',M_('rcrn','man'),jk());rainy()}],
[a_(10),0,t=>{const k=t/1;cam(0,mix(-20,-40,k),mix(150,260,k));plate('rcrn');st('h1',t>.4?'worry':'flat',M_('rcrn','man'),{...jk(),r:.008*sin(T*40)});rainy()}],
[a_(10,'because'),0,t=>{const k=t/(a_(11)-a_(10,'because')),i=2+k*10.4,z=1.04;sq('rpvn',i,13,z,3,540,900);const m=zm(fi('rpvn',i,'man'),z,540,900);at();glo(m[0],m[1]-m[2],m[2]*2.2,'rgba(255,240,200,1)',.28);st('h1','worry',m,jk());rainy(110,.36)}],
[a_(11),0,t=>{const k=t/1.1,i=12+k*5,z=1.08;sq('rinn',i,21,z,2);const u=E(P(t,.2,.6));st('h1','worry',nr(zm(fi('rinn',i,'man'),z),1.02,1.22,30),{...jk(50*u,-540),r:-.04*u});rainy()}],
[a_(11,'and'),0,t=>{const k=t/1.2;cam(0,mix(-150,-175,k),mix(520,640,k));plate('rcrn');st('h1',t>.35?'shut':'worry',M_('rcrn','man'),{...jk(),r:.008*sin(T*45),h:t>.35?-.05:0});rainy()}],
[a_(12),0,t=>{const e=a_(12,'tink')-a_(12),k=P(t,0,e);const i=3+EO(k)*12;sq('rsdn',i,15,1.03,k<1?3:0,560,1060);const m=zm(fi('rsdn',i,'man'),1.03,560,1060);st('h1','shut',nr(m,.62,1.1,10),{...jk(110,-520),r:-.02});rainy()}],
[a_(13),0,t=>{const k=t/1.4;cam(mix(20,40,k),mix(20,30,k),mix(60,240,k));plate('rnon');plate('rnon_f');st('h1',t>.6?'hold':'shut',rno(),jk(-130,-500));rainy(70,.26)}],
[a_(14),0,t=>{const k=t/1.3,u=BK(P(t,.15,.45));cam(0,mix(0,-10,k),mix(20,100,k));drv('rsidn','mad',{x:-.42*u,y:-.26*u,r:-.16*u,L:[[-300,-700],[-250,-500]]});rainy(60,.24)}],
[a_(14,'why'),0,t=>{const k=t/1.4,q=Math.floor(t*8)%2;cam(mix(50,60,k),mix(-90,-110,k),mix(330,440,k));drv('rsidn',q?'shout':'mad',{x:-.42,y:-.26+.02*sin(t*16),r:-.16+.03*sin(t*15),L:[[-300,-760],[-330,-930+40*sin(t*15)]]});rainy(60,.24)}],
[a_(15),0,t=>{const k=t/1;cam(mix(60,70,k),mix(-60,-70,k),mix(280,340,k));plate('rnon');plate('rnon_f');st('h1',t>.75&&t<.88?'shut':'flat',rno(),jk(-130,-500));rainy(60,.24)}],
[a2(15,'you',2),0,t=>{const u=E(P(t,.2,.55));cam(30,0,mix(40,90,t));plate('rupn');plate('rupn_f',F,0,44*(1-u));st('h1',u>.5?'smug':'flat',rup('rupn',1.12,70),{...jk(-60),r:.14*u});rainy(70,.28)}],
[a_(16),0,t=>{const k=t/(a_(16,'passes',-.15)-a_(16)),i=k*11;sq('rren',i,13,1.03,2);for(const w of['l','r']){const l=fi('rren',i,w);sm(l[0],l[1],l[2]*.9,{a:.34,c:'185,198,228'})}st('h1','side',nr(fi('rren',i,'man'),.92,1.12,10),wv(t,40));rainy()}],
[a_(16,'passes',-.15),0,t=>{const k=t/1;cam(0,mix(-20,-40,k),mix(120,220,k),.008*sin(T*17),3);drv('rckn','smug',{r:.02*sin(T*11)});rainy(110,.36)}],
[a_(16,'and'),0,t=>{const f=t*11,k=t/1.4;cam(0,mix(0,-20,k),mix(10,100,k));plate('rfin');plate('rfin_f');st('gd','joy',nr(M_('rfin','flag'),.82,1.0,190),{L:A.hip,R:[[300,-900],[310,-1120]],front:1,prop:()=>{g.save();g.translate(310,-1120);g.rotate(.45*sin(f));spr('q_flagc',0,-120,.95);g.restore();ball(310,-1120)}});rainy(60,.24)}],
[a_(17),0,t=>{const k=t/1.3;pod(0,mix(0,-10,k),mix(30,120,k),p=>{const m=p(0),a=p(1);st('mom','grin',[a[0]+215,a[1],a[2]],{hgt:1.8,L:A.hip,R:A.hipR,front:1});st('rd','joy',m,{hgt:1.95,L:[[-300,-900],[-330,-1080]],R:[[300,-930],[230,-1230]],front:1,prop:()=>{spr('q_troph',230,-1330,.9,.06*sin(T*7));ball(230,-1190)}})})}],
[a_(17,'dog',-.55),0,t=>{const k=t/1.2;pod(mix(60,90,k),-20,mix(130,210,k),p=>{const m=p(0),b=p(2);at();spr('q_dogs',b[0]-250,b[1]-120-14*abs_(sin(t*9)),.62);st('rd','grin',m,{hgt:1.95,h:.06,L:A.hip,R:[[300,-930],[230,-1230]],front:1,prop:()=>{spr('q_troph',230,-1330,.9,0);ball(230,-1190)}})})}],
[a_(17,'does',-.15),0,t=>{const k=t/1.2;cam(0,mix(-20,-40,k),mix(130,230,k));plate('rhrn');st('h1',t>.75?'side':'flat',M_('rhrn','man'),LJK);rainy(60,.22)}],
[a_(18),0,t=>{const k=t/1.2;pod(0,mix(-20,-40,k),mix(90,170,k),p=>{const m=p(0),q=[m[0]+130,m[1]+150,m[2]*1.25],r=[m[0]-190,m[1]+190,m[2]*1.25];st('rd','smug',q,{});st('rp',Math.floor(t*7)%2?'talk':'side',r,{hgt:1.85,...micR(t)})})}],
[a_(18,'how'),0,t=>{const k=t/1.5;pod(mix(-40,-50,k),mix(-120,-150,k),mix(360,470,k),p=>{const m=p(0),q=[m[0]+130,m[1]+150,m[2]*1.25],r=[m[0]-190,m[1]+190,m[2]*1.25];st('rd','side',q,{});st('rp',Math.floor(t*7)%2?'talk':'side',r,{hgt:1.85,...micR(t)})})}],
[a_(19),0,t=>{const k=t/1.1;pod(60,mix(-140,-160,k),mix(470,570,k),p=>{const m=p(0),q=[m[0]+100,m[1]+150,m[2]*1.25];st('rd',Math.floor(t*6)%2&&t>.4?'talk':'smug',q,{h:.03*sin(t*6),prop:()=>{spr('q_mic',-300,-520,.8,.35)},front:1})})}],
[a_(19,'just'),0,t=>{const k=t/1.4;cam(0,mix(0,-30,k),mix(40,170,k));plate('rhrd');st('h1',t>.7?'side':'smug',M_('rhrd','man'),wv(t,36))}],
[a_(20),0,t=>{const k=t/.75,i=k*4;sq('rind',i,21,1,1);st('h1',k>.5?'side':'smug',nr(zm(fi('rind',i,'man'),1),1.02,1.18,30),jk())}],
];
