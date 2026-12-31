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
const JH={L:[[-290,-820],[-88,-660]],R:[[290,-820],[88,-660]],front:1,prop:jackh(1)};
const jk=(x=0,y=-520,z=1)=>({...JH,prop:jackh(z,x,y),L:[[-290,-820],[x-88*z,y-140*z]],R:[[290,-820],[x+88*z,y-140*z]]});
const LJK={L:A.hip,R:[[300,-820],[250,-560]],front:1,prop:()=>{g.save();g.translate(250,-560);g.rotate(.10);spr('q_jackb',0,330);g.restore();ball(250,-560)}};
const wv=(t,a=60)=>({L:A.hip,R:[[300,-900],[300+a*sin(t*13),-1130]],front:1});
const warm=(x,y,r,a=.35)=>glo(x,y,r,'rgba(255,190,110,1)',a);

const RD=(o={})=>({L:A.hip,R:[[290,-860],[205,-1000]],front:1,prop:()=>{spr('q_radio',205,-1010,.85,-.15);ball(205,-980)},...o});
const pil=(e,o={})=>{const m=M_('kpln','hd'),s=m[2]*(o.k||.00150);plate('kpln');at();glo(m[0],m[1]+40,m[2]*1.5,'rgba(255,170,80,1)',.42);man('h3',e,m[0]+(o.x||0)*m[2],m[1]+.02*m[2]+1190*s+(o.y||0)*m[2],s,{noleg:1,ns:1,L:[[-250,-760],[-150,-560]],R:[[250,-760],[150,-560]],front:1,...o});if(o.pic){at();g.save();g.translate(m[0]+.62*m[2],m[1]-.02*m[2]);g.rotate(.10+.03*sin(T*3));const z=m[2]/520;g.scale(z,z);rrect(-105,-120,210,240,8,'#f6f1e6',10);g.fillStyle='#7ab0dc';g.fillRect(-86,-100,172,150);spr('q_dinner',0,-22,.42);g.restore()}plate('kpln_f');glo(m[0]-60,m[1]+.75*m[2],m[2]*1.1,'rgba(255,170,80,1)',.20)};
const cardk=(n,k)=>({L:A.hip,R:[[mix(250,330,k),mix(-700,-900,k)],[mix(210,250,k),mix(-560,-1010,k)]],front:1,prop:()=>{if(k>.03)spr('q_s'+n,mix(210,250,k),mix(-640,-1200,k),.95,.05*sin(T*4));ball(mix(210,250,k),mix(-560,-1000,k))}});
const pst=(n,x,y,z,e,o)=>{cam(x+z*.28,y,z);plate(n);st('h2',e,nr(M_(n,'man'),1.62,1.22,0),o)};
const hand=(n,k)=>{const m=M_(n,'btn');at();const x=m[0]+6,y=mix(m[1]-190,m[1]-34,k);limb([x+420,y-560],[x+230,y-160],[x+12,y],54);ball(x,y,62)};
const bg2=()=>{};
const S=[
[0,0,t=>{const k=t/a_(1,'jets'),i=5+k*11;sq('kind',i,21,mix(1,1.04,k),1);st('h2',t>.8?'worry':'side',nr(zm(fi('kind',i,'man'),mix(1,1.04,k)),1.05,1.18,0),RD())}],
[a_(1,'jets'),0,t=>{const k=EO(t/.8),i=16+k*5,z=1.10+.05*t;sq('kind',i,21,z,4*(1-k),560,1050);if(t<.8)for(const w of['wh','wl']){const m=zm(fi('kind',i,w),z,560,1050);sm(m[0],m[1],240*(1-t*.6),{a:.45})}st('h2',t<.5?'shock':'worry',nr(zm(fi('kind',i,'man'),z,560,1050),1.05,1.2,20),t<.5?{L:UP,R:UPR,front:1,r:-.06}:RD())}],
[a_(2),0,t=>{const k=t/(a_(2,'looks')-a_(2));sq('kckd',k*2.5,11,mix(1.03,1.12,k),1,540,1000)}],
[a_(2,'looks'),0,t=>{const k=t/(a_(2,'so')-a_(2,'looks'));sq('kckd',.6,11,mix(1.5,2.5,E(k)),1,545,1010)}],
[a_(2,'so'),0,t=>{const k=BK(P(t,.15,.45));pst('kstd',0,mix(0,-10,t),mix(40,130,t),'side',{L:A.hip,R:[[300,mix(-700,-860,k)],[mix(260,205,k),mix(-560,-1000,k)]],front:1,prop:()=>{const x=mix(260,205,k),y=mix(-560,-1000,k);spr('q_radio',x,y-10,.85,-.15);ball(x,y+20)}})}],
[a_(2,'and'),0,t=>{const q=Math.floor(t*7)%2,k=t/1.5;pst('kstd',mix(20,30,k),mix(-60,-80,k),mix(230,340,k),q?'talk':'squint',{...RD(),h:.03*sin(t*7),L:[[-300,-880],[-290+40*sin(t*9),-1080]]})}],
[a_(3),0,t=>{const k=t/1.4;pst('kstd',mix(20,30,k),mix(-130,-150,k),mix(480,620,k),'squint',{...RD(),h:.03})}],
[a_(3,'you'),0,t=>{const k=E(P(t,.2,.5));cam(mix(0,20,t),mix(20,0,t),mix(40,170,t));const r=t>.5;plate('kbtd');if(r){const m=M_('kbtd','btn');glo(m[0],m[1],420,'rgba(255,40,25,1)',.55)}hand('kbtd',k)}],
[a2(3,'and',2),0,t=>{const k=t/1.3,i=5+k*7,z=1.25;sq('kind',i,21,z,1,560,950)}],
[a_(3,"doesn't"),0,t=>{const k=t/1.3;pst('kstd',20,mix(-50,-70,k),mix(220,320,k),t>.8?'side':'flat',{L:A.hip,R:A.hipR,front:1})}],
[a_(4),0,t=>{const k=t/1,i=9+EO(k)*12;sq('kind',i,21,1.03,1);st('h2','smug',nr(zm(fi('kind',i,'man'),1.03),1.05,1.18,0),RD())}],
[a_(4,'the'),0,t=>{const m=M_('khkd','hook'),k=t/1.2;cam(mix(20,-10,k),mix(0,10,k),mix(40,190,k),0,t>.25&&t<.7?6:1);plate('khkd');if(t>.25&&t<.95){at();sparks(m[0],m[1],14,-1.2,480,.8);sm(m[0],m[1],220,{a:.3})}}],
[a_(4,'and'),0,t=>{const d=a_(5)-a_(4,'and'),k=t/d,i=EO(P(k,0,.86))*11,z=mix(1.02,1.12,k);sq('kwrd',i,11,z,k<.8?2:0,560,1060);if(k<.8){const m=zm(fi('kwrd',i,'wh'),z,560,1060);sm(m[0],m[1],200*(1-k),{a:.4,dx:-.8})}st('h2',k>.8?'joy':'side',nr(zm(fi('kwrd',i,'man'),z,560,1060),.95,1.05,10),RD())}],
[a_(5),0,t=>{const k=BK(P(t,.4,.65)),u=t/1.5;cam(mix(0,-10,u),0,mix(20,130,u));plate('kred');st('h2',k>.3?'smug':'flat',[215,1500,M_('kred','man')[2]*1.0],cardk(9,k))}],
[a_(5,'like'),0,t=>{const k=t/1.2;pst('kstd',mix(20,30,k),mix(-110,-130,k),mix(400,510,k),'smug',{h:.05*sin(t*4),...cardk(9,1)})}],
[a_(6),0,t=>{const k=P(t,.05,.6);cam(0,mix(0,-20,t),mix(20,110,t));plate('kstd');plate('kstn',F,0,0,1,E(k));at();st('h2',t>.7?'worry':'side',nr(M_('kstn','man'),1.62,1.22,0),RD())}],
[a_(7),0,t=>{const k=t/1.8;cam(0,mix(0,-20,k),mix(20,190,k),.006*sin(T*3),1);pil('smug',{r:.02*sin(t*3)})}],
[a2(7,'and',2),0,t=>{const k=t/1.5;cam(mix(20,40,k),mix(-40,-60,k),mix(250,370,k),.006*sin(T*3),1);pil(t>.5?'grin':'side',{pic:1,r:.02*sin(t*3)})}],
[a_(8),0,t=>{const k=t/(a2(8,"he's",2)-a_(8)),i=2+k*10,z=1.12;sq('kinn',i,21,z,1);const l=zm(fi('kinn',i,'lt'),z);at();glo(l[0],l[1],180+l[2]*1.2,'rgba(255,244,214,1)',.5);st('h2','side',nr(zm(fi('kinn',i,'man'),z),1.05,1.18,0),RD())}],
[a2(8,"he's",2),0,t=>{const k=t/(a_(8,'and')-a2(8,"he's",2));sq('kckn',1+k*10,11,1.05,3,540,950)}],
[a_(8,'and'),0,t=>{const k=E(t/1.1);pst('kstn',mix(20,30,k),mix(-130,-165,k),mix(470,680,k),'squint',{...RD(),h:.04*k})}],
[a_(9),0,t=>{const q=Math.floor(t*8)%2,k=t/1.2;pst('kstn',mix(10,20,k),mix(-30,-50,k),mix(150,250,k),q?'shout':'mad',{...RD(),L:[[-300,-900],[-290+60*sin(t*12),-1130]]})}],
[a_(9,'he'),0,t=>{const q=Math.floor(t*7)%2,k=t/1.7;cam(10,mix(-20,-50,k),mix(140,300,k),.006*sin(T*3),1);pil(q&&t>.3?'talk':'smug',{h:.03*sin(t*4)})}],
[a_(9,'thousand'),0,t=>{const k=t/.75,i=12+k*5,z=1.12;sq('kinn',i,21,z,2);const l=zm(fi('kinn',i,'lt'),z);at();glo(l[0],l[1],200+l[2]*1.4,'rgba(255,244,214,1)',.6);st('h2','shock',nr(zm(fi('kinn',i,'man'),z),1.05,1.2,0),RD())}],
[a_(10),0,t=>{const k=E(P(t,.15,.42)),r=t>.42;cam(mix(0,20,t),mix(20,0,t),mix(60,190,t),0,r&&t<.6?5:0);plate(r?'kbrn':'kbtn');hand('kbtn',k)}],
[a_(10,'every'),0,t=>{const k=t/(a_(10,'and')-a_(10,'every')),r=t>.22;cam(0,0,mix(20,170,k));plate(r?'kbr':'kba');const m=M_('kbr','b');at();glo(m[0],m[1],620,r?'rgba(255,50,30,1)':'rgba(255,180,70,1)',.30)}],
[a_(10,'and'),0,t=>{const e=M_('knen','edge'),n=M_('knen','man'),k=P(t,.18,.85),x=mix(e[0]+120,n[0]+180,k),y=mix(e[1]+40,n[1]+60,k)-190*sin(k*3.14);cam(mix(0,-10,t),mix(-10,10,t),mix(20,110,t/1.2));plate('knen');at();man('h2',k>0?'shock':'worry',x,y,mix(.36,.42,k),{ns:1,r:-1.05*E(k),L:UP,R:UPR,front:1,legs:k>0?[[-200,-60],[190,-120]]:undefined})}],
[a_(11),0,t=>{const k=t/(a_(12)-a_(11));sq('kov',3+k*28,37,1.03,3*sin(Math.min(1,k*1.1)*3.14)+1,540,900);lyh('hold',650,1770,.46)}],
[a_(12),0,t=>{const n=M_('knen','man'),k=t/1.8;cam(mix(-10,20,k),mix(20,10,k),mix(60,200,k));plate('knen');lyh(t>.9?'side':'worry',n[0]+300,n[1]+80,.46)}],
[a_(12,'yelling'),0,t=>{const q=Math.floor(t*9)%2,k=t/1.2;cam(0,mix(-20,-40,k),mix(140,230,k),0,2);pil(q?'shout':'mad',{r:.03*sin(t*18),R:[[300,-800],[330,-1000+40*sin(t*18)]]})}],
[a_(12,'i'),0,t=>{const q=Math.floor(t*9)%2,k=t/1.4;cam(10,mix(-80,-100,k),mix(380,520,k),0,3);pil(q?'shout':'mad',{r:.04*sin(t*18)})}],
[a_(13),0,t=>{const k=E(P(t,.1,.85)),e=M_('knen','edge');cam(0,0,mix(40,120,t));plate('knen');at();const x=mix(e[0]-60,e[0]+90,k),y=mix(e[1]+420,e[1]+70,k);man('h2','squint',x,y,.44,{ns:1,r:.08*sin(t*12),L:[[-250,-1000],[-180+30*sin(t*12),-1230]],R:[[250,-1000],[200,-1210-40*sin(t*12)]],front:1,legs:run(t*12,50,60)})}],
[a2(13,'you',2),0,t=>{const k=BK(P(t,.15,.4));pst('kstn',10,mix(-20,-30,t),mix(120,200,t),'flat',{L:A.hip,R:[[300,mix(-700,-860,k)],[mix(260,205,k),mix(-560,-1000,k)]],front:1,prop:()=>{const x=mix(260,205,k),y=mix(-560,-1000,k);spr('q_radio',x,y-10,.85,-.15);ball(x,y+20)}})}],
[a_(13,'sir'),0,t=>{pst('kstn',mix(20,30,t),mix(-140,-155,t),mix(520,620,t),Math.floor(t*6)%2?'talk':'flat',RD())}],
[a_(13,'your'),0,t=>{const k=E(t/.8);cam(mix(-20,20,k),mix(-60,-120,k),mix(30,300,k));plate('kg0')}],
[a_(14),0,t=>{const k=t/2.4;cam(10,mix(-20,-90,k),mix(120,430,k),.004*sin(T*2));pil(t<.9?'shock':t<1.5?'side':'flat',{r:0})}],
[a_(15),0,t=>{const k=t/.9;sq('kov',k*15,37,1.02,1,540,900)}],
[a_(15,'the'),0,t=>{const o=a_(15,'down')-a_(15,'the'),d=t>o;cam(mix(-10,20,t),mix(-40,-80,t),mix(40,190,t),0,d&&t<o+.2?5:1);plate(d?'kg1':'kg0')}],
[a_(15,'and'),0,t=>{const d=a_(16)-a_(15,'and'),k=t/d,i=EO(P(k,0,.8))*11,z=mix(1.02,1.1,k);sq('kwrn',i,11,z,k<.75?2:0,560,1060);if(k<.75){const m=zm(fi('kwrn',i,'wh'),z,560,1060);sm(m[0],m[1],200*(1-k),{a:.4,dx:-.8,c:'190,200,225'})}st('h2',k>.7?'smug':'side',nr(zm(fi('kwrn',i,'man'),z,560,1060),.95,1.05,10),RD())}],
[a_(16),0,t=>{const k=E(t/.95),l=M_('kpk','lad'),m=nr(M_('kpk','pil'),1.22,1.0,60);cam(0,0,mix(10,80,t));plate('kpk');st('h3','flat',[mix(l[0]+30,m[0]+40,k),mix(l[1]-120,m[1]-60,k),mix(l[2],m[2]*.9,k)],{legs:run(t*11,40,30)});st('h2','side',nr(M_('kpk','man'),1.22,1.0,0),RD())}],
[a_(16,'walks'),0,t=>{const k=t/1.3,m=nr(M_('kpk','pil'),1.22,1,60);cam(mix(10,0,k),mix(-10,-30,k),mix(70,170,k));plate('kpk');st('h3',k>.6?'mad':'flat',nr(m,1.22,mix(.9,1.12,k),mix(60,0,k)),{legs:run(t*11,60,44),bob:-10*abs_(sin(t*11))});st('h2','worry',nr(M_('kpk','man'),1.22,1.0,0),RD({h:.04}))}],
[a_(16,'and'),0,t=>{const k=t/1.3;duo(mix(-10,0,k),mix(-90,-110,k),mix(260,360,k),t>.8?'side':'mad','worry',{L:A.hip,R:A.hipR,front:1},RD())}],
[a_(16,'just',-.2),0,t=>{const k=BK(P(t,.12,.36));duo(20,mix(-150,-170,t),mix(430,520,t),'flat',k>.5?'oh':'worry',{L:A.dn,R:[[mix(250,380,k),mix(-740,-960,k)],[mix(208,170,k),mix(-566,-1210,k)]],front:1,prop:()=>{if(k>.6)limb([170,-1210],[130,-1236],[90,-1262],30)}},{L:A.hip,R:A.hipR,front:1})}],
[a_(17),0,t=>{const k=BK(P(t,.45,.7));duo(0,mix(-60,-80,t),mix(190,280,t),k>.4?'shock':'flat','smug',{L:A.dn,R:k>.4?A.dnR:[[380,-960],[170,-1210]],front:1},cardk(2,k))}],
[a_(18),0,t=>{const k=t/.6,i=k*5;sq('kind',i,21,1,1);st('h2','side',nr(zm(fi('kind',i,'man'),1),1.05,1.18,0),RD())}],
];
function duo(x,y,z,e1,e2,o1,o2){cam(x,y,z);plate('kpk');st('h3',e1,nr(M_('kpk','pil'),1.22,1.12,40),o1);st('h2',e2,nr(M_('kpk','man'),1.22,1.02,0),o2)}
function lyh(e,x,y,s){at();g.save();g.translate(x,y);const b=6*sin(T*5);g.restore();man('h2',e,x,y+b,s,{ns:1,r:-1.35,L:[[-260,-700],[-200,-520]],R:[[260,-720],[230,-540]],front:1,legs:[[-90,-20],[110,10]]})}
