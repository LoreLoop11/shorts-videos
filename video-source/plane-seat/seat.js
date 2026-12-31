import * as X from './eng.js';import {Fig,flush,IMG,POSE,ps,pmix,walk,run} from './fig.js';import {post,RAIN,acc,cv} from './post.js';
const {T,W,K,CR,cl,mix,P,E,EO,EI,BK,sin,cos,PI,rnd,ns,model,box,cyl,ball,rodTo,puff,sparks,shake,look,lamp,tod,U,SUN}=X;
const L=window.TM.lines,WD=window.TM.words,DUR=window.TM.dur;const a_=(l,w,d=0)=>{const[s,e]=L[l-1];if(!w)return s+d;const q=WD.find(x=>x[1]>=s-.02&&x[1]<=e+.02&&x[0].toLowerCase().replace(/[^a-z']/g,'')==w);if(!q)console.log('no word',l,w);return(q?q[1]:s)+d};
const r_=(l,w,d=0)=>a_(l,w,d)-a_(l);
let G=[],set={},F={},TT=0,LB=null;const add=(o,x=0,y=0,z=0,s=1,rz=0)=>{o.position.set(x,y,z);o.scale.setScalar(s);o.rotation.z=rz;W.add(o);return o};
const say=t=>{const e=window.TM.env,i=t*60,a=Math.max(0,Math.min(e.length-2,Math.floor(i)));return mix(e[a],e[a+1],cl(i-a))};
const put=(n,p,r=[0,0,0],s=1)=>{const o=set[n];o.visible=true;o.position.set(...p);o.rotation.set(...r);o.scale.setScalar(s);return o};
let FN=0,SL=0;const fist=p=>{const f=set.fists[FN++];f.visible=true;f.position.set(...p)};
const cash=(p,n,sd=0,w=3)=>{for(let i=0;i<n;i++){const o=set.cash.find(c=>!c.visible);if(!o)return;o.visible=true;const k=i%w,l=Math.floor(i/w);o.position.set(p[0]+(k-(w-1)/2)*.27+(rnd(i+sd)-.5)*.03,p[1]+(rnd(i*3+sd)-.5)*.04,p[2]+.045+l*.088);o.rotation.set(0,0,(rnd(i*5+sd)-.5)*.2)}};
const hide=()=>{for(const k in F)F[k].hide();for(const k in set){const s=set[k];(Array.isArray(s)?s:[s]).forEach(o=>o.visible=false)}FN=SL=0;LB=null;RAIN.v=0;SUN.f=null;SUN.r=11;SUN.az=-1.15;SUN.el=.82;G.forEach(g=>g.visible=false)};
const fig=(n,p,at,face,a={})=>F[n].set(p,{at,face,front:1,...a},TT);

const h_=[[-205,-610],[205,-610]],SE={lead:[1.38,.4],gran:[2.05,.4],lau:[-1.38,.4],mom:[-2.05,.4],pal:[1.38,1.65],wait:[2.05,1.65],dad:[-1.38,1.65],kid:[-2.05,1.65],bu:[1.38,2.9],yp:[2.05,2.9],pr:[-1.38,2.9],oi:[-2.05,2.9],my:[1.38,4.15],farm:[2.05,4.15],wo:[-1.38,4.15],nh:[-2.05,4.15]};
const DF={lead:'flat',gran:'flat',lau:'flat',mom:'kind',pal:'flat',wait:'flat',dad:'flat',kid:'flat',bu:'flat',yp:'flat',pr:'flat',oi:'flat',my:'flat',farm:'flat',wo:'flat',nh:'flat'};
const sit=(n,x,y,f,p={},a={})=>{const s=a.s||(n=='kid'?.8:1);fig(n,ps('st',{h:h_,...p}),[x,y-.02,.532-.632*s],f,{noleg:1,blob:0,near:.07,my:.33,...a,s});const o=set.stl[SL++];if(o){o.visible=true;o.position.set(x,y,a.dz||0)}};
const seat=(n,f,p,a)=>sit(n,...SE[n],f||DF[n],p,a);
// whole cabin: ov = {name:0 (empty) | [face,pose,opts]}, f = face for everyone else
const crowd=(ov={},f)=>{for(const n in SE){if(ov[n]===0)continue;const o=ov[n]||[];seat(n,o[0]||(f&&(typeof f=='function'?f(n):f)),o[1],{...(o[2]||{})})}};
const shocky=n=>({mom:'mad',pr:'worry',nh:'side'}[n]||'shock');
const cabin=(w=0)=>{tod(0);U.sky.value.forEach(c=>c.set('#ffcf9a'));X.sun.intensity=.95;X.sun.color.set('#fff0dc');X.sun.castShadow=true;X.hemi.color.set('#fff8f0');X.hemi.groundColor.set('#c4bcc4');X.hemi.intensity=2.35;SUN.az=-1.5;SUN.el=.9;SUN.r=6;SUN.f=[0,0,1];U.fig=new T.Color('#fff');set.cab2.visible=true;for(let i=0;i<4;i++){const q=set.shd[i];q.visible=true;q.position.set([1.38,2.05,-1.38,-2.05][i],-.10,.012)}};
const hall=()=>{tod(.62);U.fig=new T.Color('#fff4ec');X.hemi.intensity=1.9;X.sun.intensity=1.7;SUN.az=1.15;SUN.el=.62;SUN.r=11;set.term.visible=true;G[0].visible=true;U.wet.value=.42;set.sky.forEach(o=>o.visible=true);lamp(0,[0,0,4.6],'#fff0d8',26,14)};
const out=()=>{tod(.92);U.fig.lerp(new T.Color('#fff'),.45);G[1].visible=true;set.tarm.visible=true;set.sky.forEach(o=>o.visible=true)};
// price card held in both hands
const CT={};const cardtx=(s,c)=>{const k=s+c;if(CT[k])return CT[k];const e=document.createElement('canvas');e.width=640;e.height=400;const g=e.getContext('2d');g.fillStyle='#fffaf0';g.fillRect(0,0,640,400);g.strokeStyle=c;g.lineWidth=22;g.strokeRect(24,24,592,352);const L_=s.split('|');g.fillStyle=c;g.textAlign='center';g.textBaseline='middle';L_.forEach((q,i)=>{let z=L_.length>1?150:240;g.font=`900 ${z}px LF`;while(g.measureText(q).width>530)g.font=`900 ${z-=6}px LF`;g.fillText(q,320,L_.length>1?125+i*155:212)});const t=new T.CanvasTexture(e);t.colorSpace=T.SRGBColorSpace;return CT[k]=t};
const card=(s,p,rx=0,rz=0,k=1,c='#1f7a3e')=>{const o=put('card',p,[rx,0,rz],k);o.f.material.map=cardtx(s,c);o.f.material.needsUpdate=true;o.updateMatrixWorld(true);const g=[-1,1].map(i=>o.localToWorld(new T.Vector3(i*.33,-.045,-.10)).toArray());g.forEach(fist);return g};
const crew=(p,face,o={},pz={})=>fig('crew',ps('st',pz),p,face,o);
// hanging board: lines of [text,color,size]
let BK_='';const board=(p,L_,k=1)=>{put('sbd',p,[0,0,0],k);const key=JSON.stringify(L_);if(key==BK_)return;BK_=key;const g=set.sbd.g;g.fillStyle='#0f1626';g.fillRect(0,0,1000,590);g.textAlign='center';g.textBaseline='middle';const tot=L_.reduce((a,l)=>a+l[2]*1.12,0);let y=300-tot/2;for(const[s,c,z]of L_){let q=z;g.font=`900 ${q}px LF`;while(g.measureText(s).width>930)g.font=`900 ${q-=4}px LF`;g.fillStyle=c;g.fillText(s,500,y+z*.56);y+=z*1.12}set.sbd.tx.needsUpdate=true};
const bills=(t,c,n=20,h=2.1)=>{for(let i=0;i<n;i++){const o=set.bill[i],q=t-rnd(i)*.35;if(q<0)continue;const a=rnd(i*3)*6.28,v=.5+rnd(i+7)*.8;o.visible=true;const z=c[2]+(1.5+rnd(i+2))*q*Math.exp(-q*1.2)*1.6-.45*q*q*.55;if(z<.03){o.visible=false;continue}o.position.set(c[0]+cos(a)*v*Math.min(q,1.2)+.08*sin(q*5+i),c[1]+sin(a)*v*.7*Math.min(q,1.2)-.1,Math.min(z,h));o.rotation.set(.6*sin(q*4+i),.6*cos(q*5+i*2),i+q*1.5)}};
const heap=(p,n=10,sd=0)=>{for(let i=0;i<n;i++){const o=set.cash.find(c=>!c.visible);if(!o)return;o.visible=true;const l=i>>1;o.position.set(p[0]+(i%2?.135:-.135)+(rnd(i+sd)-.5)*.02,p[1],p[2]+.03+l*.088);o.rotation.set(0,0,(rnd(i+4+sd)-.5)*.12)}return[-1,1].map(s=>[p[0]+s*.20,p[1]-.02,p[2]-.04])};
// rising out of a seat: slides forward off the cushion while the legs straighten
const rise=(n,u,f,p={},a={})=>{const[x,y]=SE[n];if(u<=0)return seat(n,f,p,a);const v=E(u);fig(n,ps('st',{h:h_,...p,lean:.12*sin(v*PI)+(p.lean||0),f:[[-60,-72*(1-v)],[60,-72*(1-v)]]}),[mix(x,Math.sign(x)*.90,v),mix(y-.02,-.42,E(u*1.25)),-.10*(1-v)+(a.hop||0)],f,{gz:0,near:.05,blob:u<.5?0:1,...a})};
const tray=(u)=>{const x=1.38,y=-.20;const o=put('tray',[mix(x,x+.31,u),y,mix(.80,.94,u)],[0,mix(0,-PI/2,u),0],1);if(u<.05)put('snack',[x,y-.02,.81])};
const shades=(g)=>{g.save();g.translate(42,-196);g.fillStyle='#17131c';g.strokeStyle='#291a24';g.lineWidth=10;for(const x of[-58,62]){g.beginPath();g.roundRect(x-50,-34,100,68,[14,14,34,34]);g.fill();g.stroke();g.fillStyle='rgba(255,255,255,.35)';g.fillRect(x-34,-24,14,34);g.fillStyle='#17131c'}g.beginPath();g.moveTo(-110,-22);g.lineTo(114,-22);g.stroke();g.restore()};
const label=(s,t)=>{LB=[s,t]};
async function init(){const im=(n,src)=>new Promise(r=>{const i=new Image();i.onload=()=>{const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);IMG[n]=c;r()};i.onerror=()=>{console.log('no img',n);r()};i.src=src||'c/'+n+'.png'});
 const hf='worry shock flat side oh shut smug joy shout squint talk mad grin'.split(' '),J=[];
 for(const[n,h,b]of[['lead','h1','h3_b'],['pal','h3','co_b'],['dad','rd','oi_b']]){J.push(im(n+'_b','c/'+b+'.png'));for(const f of hf)J.push(im(n+'_'+f,'c/'+h+'_'+f+'.png'))}
 for(const f of'b flat joy laugh mad shock shout smug talk worry'.split(' '))J.push(im('lau_'+f,'c/nb1_'+f+'.png'));
 for(const f of'b flat kind sad side slyL smug soft'.split(' '))J.push(im('crew_'+f,'c/care_'+f+'.png'));
 for(const[c,l]of[['gran','b flat mad shock shout shut smug talk worry'],['kid','b flat grin joy oh shock smug'],['mom','b grin joy kind mad'],['wait','b flat look oh shock joy smug worry'],['bu','b flat joy mad oh shock worry'],['yp','b flat joy oh shock smug side worry'],['pr','b flat kind worry'],['oi','b flat side shock smug worry'],['my','b flat smug shock mad worry'],['farm','b flat joy shock smug oh'],['wo','b flat grin oh worry smug'],['nh','b flat side smug']])for(const f of l.split(' '))J.push(im(c+'_'+f));
 J.push(im('wo_shock','c/wo_oh.png'),im('nh_shock','c/nh_side.png'),im('pr_shock','c/pr_worry.png'),im('mom_flat','c/mom_kind.png'),im('mom_shock','c/mom_mad.png'),im('mom_side','c/mom_kind.png'),im('q_mug'));
 for(const c of['gran','lau','kid','wait','bu','pr','my','farm','wo'])J.push(im(c+'_side','c/'+(c=='lau'?'nb1':c)+'_'+(c=='pr'?'flat':c=='kid'?'oh':'worry')+'.png'));await Promise.all(J);
 await document.fonts.load('900 50px LF');const MD='cab2 term jet tarm sbd tray snack case bagb spk stl'.split(' ');await Promise.all(MD.map(X.load));
 for(const n of MD)if(n!='stl')set[n]=add(model(n));set.case2=add(model('case',{'#c83a3a':'#2f9a7a'}));set.stl=[...Array(18)].map(()=>add(model('stl')));
 {const m=new T.Mesh(new T.PlaneGeometry(200,200),new T.MeshBasicMaterial({color:'#e8e2dc'}));m.visible=false}
 set.shd=[0,1,2,3].map(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(18,10,26,.7)');q.addColorStop(1,'rgba(18,10,26,0)');g.fillStyle=q;g.fillRect(0,0,64,64);return add(new T.Mesh(new T.PlaneGeometry(.85,1.5),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false})))});
 set.cash=[...Array(90)].map(()=>{const o=new T.Group();o.add(box(.25,.13,.084,'#58a860',{w:.007}));const b=box(.07,.134,.088,'#f4efe4',{w:0});o.add(b);return add(o)});
 {const c=document.createElement('canvas');c.width=256;c.height=116;const g=c.getContext('2d');g.fillStyle='#291a24';g.fillRect(0,0,256,116);g.fillStyle='#6cc06a';g.fillRect(8,8,240,100);g.strokeStyle='#2f7a3e';g.lineWidth=6;g.strokeRect(20,20,216,76);g.fillStyle='#e4f4dc';g.beginPath();g.arc(128,58,32,0,7);g.fill();g.fillStyle='#2f7a3e';g.font='900 50px LF';g.textAlign='center';g.fillText('$',128,76);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;set.bill=[...Array(40)].map(()=>{const m=new T.Mesh(new T.PlaneGeometry(.34,.155,8,1),new T.MeshBasicMaterial({map:t,side:T.DoubleSide}));const q=m.geometry.attributes.position;for(let i=0;i<q.count;i++)q.setZ(i,.03*sin(q.getX(i)*15));m.castShadow=true;const o=new T.Group();o.add(m);return add(o)})}
 set.fists=[...Array(24)].map(()=>{const f=new T.Group();f.add(ball(.050,'#291a24',{w:0,r:.9}));const s=ball(.011,'#b9aab8',{w:0});s.position.set(-.016,-.03,.038);f.add(s);return add(f)});
 set.cloth=['#e0506a','#ffc42e','#2f9a7a','#f4f6fa','#7a4ab8','#ff7a1e'].map(c=>add(box(.22,.16,.07,c,{w:.008})));
 {const o=new T.Group();o.add(box(.66,.03,.42,'#fffaf0',{w:.012}));const m=new T.Mesh(new T.PlaneGeometry(.655,.41),new T.MeshBasicMaterial());m.rotation.x=PI/2;m.position.y=-.017;o.add(m);o.f=m;set.card=add(o)}
 {const c=document.createElement('canvas');c.width=1000;c.height=590;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const m=new T.Mesh(new T.PlaneGeometry(2.9,1.71),new T.MeshBasicMaterial({map:t}));m.rotation.x=PI/2;m.position.y=-.108;set.sbd.add(m);set.sbd.g=c.getContext('2d');set.sbd.tx=t}
 G=[X.ground(24.6,18.6,'#c9ccd6','#d6d9e2'),X.ground(300,360,'#5c5e68','#686a74')];G[0].position.y=-.9;{const m=G[1].geometry;}G.forEach(g=>W.add(g));
 {const a=new T.Mesh(new T.PlaneGeometry(300,120),new T.MeshStandardMaterial({color:'#686a74',roughness:.95}));a.position.set(0,68.6,-.02);a.receiveShadow=true;set.apron=add(a);a.position.set(0,68.6,-.02)}
 set.sky=[[-60,240,30,18,1],[40,260,38,22,2],[95,230,26,16,3],[-120,150,32,20,4],[120,-90,30,20,5],[20,-230,30,20,6],[-60,-220,26,18,7]].map(c=>{const o=X.cloud(...c);W.add(o);return o});
 for(const n of'lead pal dad lau crew gran kid mom wait bu yp pr oi my farm wo nh'.split(' '))F[n]=new Fig(n);SHOTS();window.ready=1}
let S=[];
const plane=(p,rz)=>{put('jet',p,[0,0,rz]);set.apron.visible=true;set.apron.position.set(0,68.6,-.02)};
function hook(t){cabin();const gv=E(P(t,.70,1.08)),up=P(t,1.22,1.62),b=.012*sin(t*5);
 const c0=[.70,-.42,1.12+b],c1=[1.38,-.36,.92],v=E(up),c2=[.90,-.80,.91+.04*sin(t*9)];let c=mixv(mixv(c0,c1,gv),c2,v);const h=heap(c,10);
 const got=t>.98;h.forEach(fist);const w=h.map(w=>({w}));
 crowd({lead:0,gran:[got?'shock':'side'],lau:[t<1.25?'side':'shock'],pal:['mad'],wait:['oh'],bu:['mad'],mom:['grin']});
 const reach=E(P(t,.55,.95));rise('lead',up,got?'joy':'oh',{h:reach<1?h_.map((q,i)=>pmix({q},{q:w[i]},reach).q):w,tilt:up>0?.06*sin(t*10):0},{hold:[c[0],c[1],0],hop:up>=1?.07*Math.abs(sin((t-1.62)*9)):0});
 const rl=E(P(t,1.0,1.35));crew([.02,-.10,0],'smug',{hold:gv<.9?[c[0],c[1],0]:0},{tilt:.05,lean:.05*(1-rl),h:gv<1?w:[mixv([-60,-700],[-150,-640],rl),mixv([330,-760],[150,-640],rl)],f:[[-60,0],[60,0]]});
 if(t>1.25)bills(t-1.25,[.86,-.20,1.75],24,2.45);
 look(CR(t,[[0,[.22,-4.35,1.55]],[.7,[.05,-3.75,1.45]],[1.3,[.25,-3.15,1.28]],[2.3,[.72,-3.15,1.10]]]),CR(t,[[0,[.50,.3,1.22]],[.7,[.62,.3,1.18]],[1.3,[.92,.1,1.22]],[2.3,[.86,0,1.34]]]),K(t,[[0,54],[2.3,57]]))}
const mixv=(a,b,u)=>a.map((v,i)=>mix(v,b[i],u));
function SHOTS(){S=[
[0,hook],
// eight people too many: the queue on the stairs, camera sweeps in under the nose
[a_(2),t=>{out();plane([0,0,0],0);const D=a_(2,'so')-a_(2);const q='kid yp my oi farm wo bu pr'.split(' ');q.forEach((n,i)=>{const on=i<4,k=on?1.5+i*2.75:0,x=on?-2.55-k*.30:-6.9-(i-4)*.82,z=on?3.04-Math.round(k)*.24:0,X_=on?-2.55-Math.round(k)*.30:x;fig(n,ps('st',{tilt:.05*sin(t*6+i),h:i%3==1?[[-300,-820],[300,-820]]:[[-150,-640],[205,-600]]}),[X_,5.0,z],['oh','oh','mad','worry','oh','worry','mad','worry'][i],{gz:z,s:.92})});put('case',[-7.45,4.75,0],[0,0,.3]);put('case2',[-9.15,4.7,0],[0,0,-.3]);lamp(0,[-3.2,3.6,5.2],'#ffd28a',22,9);
 look(CR(t,[[0,[-12.5,-6.5,1.2]],[D*.55,[-9.6,-3.6,1.7]],[D,[-7.2,-1.6,2.4]]]),CR(t,[[0,[-3.0,6,3.0]],[D*.55,[-4.6,5,2.5]],[D,[-4.6,5,2.5]]]),K(t,[[0,62],[D,56]]))}],
// she walks up the aisle with the card
[a_(2,'so'),t=>{const b=a_(2,'so'),D=a_(3)-b,f=a_(2,'five')-b-.08,nb=a_(2,'nobody')-b;cabin();const d=K(t,[[0,0],[f+.1,2.5,'l'],[f+.5,2.8,'o']]),y=2.9-d,u=BK(P(t,f-.10,f+.12)),mv=t<f+.2;const p=[0,y-.40,mix(.98,1.24,u)+(mv?.012*Math.abs(sin(d*9)):0)];const g=card('$500',p,mix(-.9,-.08,cl(u)),0,1.08);
 crowd({},n=>t>nb-.1&&n=='kid'?'oh':0);crew([0,y,0],'smug',{hold:p},{...(mv?walk(d):POSE.st),h:g.map(w=>({w})),e:[-1,1]});if(t>f&&t<f+.12)shake(.03);
 look(CR(t,[[0,[.30,-1.1,1.75]],[f,[.10,-2.15,1.50]],[nb,[-.05,-2.9,1.45]],[D,[-.02,-3.35,1.42]]]),CR(t,[[0,[0,2.2,1.3]],[f,[0,y,1.28]],[nb,[0,.3,1.22]],[D,[0,.4,1.18]]]),54)}],
// hand up, granny pulls it down
[a_(3),t=>{cabin();const D=a_(4)-a_(3),pl=r_(3,'pulls'),nt=r_(3,'not'),u=BK(P(t,.18,.40)),dn=E(P(t,pl,pl+.38)),gr=E(P(t,pl-.42,pl-.06));const wig=t<pl?(.05*sin(t*15)*u):0;const H=mixv([1.66,.20,.78],[1.75+wig,.20,1.92],u-dn*.94),wr=[H[0]+.015,H[1]-.03,H[2]-.11];
 crowd({gran:0,lead:0,pal:[t>.4?'oh':'flat']});seat('gran',t<pl-.4?'side':t>nt-.05?'flat':'smug',{tilt:-.05*gr,h:[gr<=0?h_[0]:{m:[h_[0],{w:wr},gr]},h_[1]]},{hold:[1.7,.15,0],talk:t>nt-.05?say(TT):undefined,mk:{sm:9}});seat('lead',t<pl+.05?'joy':t<nt?'oh':'worry',{tilt:-.13*u*(1-dn)+.02*sin(t*8)*(1-dn),lean:-.09*u*(1-dn),hd:[-34*u*(1-dn),0],h:[h_[0],{w:H}]},{hold:[1.7,.15,0]});if(gr>.95)fist(wr);
 look(CR(t,[[0,[.80,-1.65,.90]],[.6,[.72,-2.75,1.05]],[pl,[1.45,-2.35,1.55]],[nt,[1.70,-1.95,1.32]],[D,[1.95,-1.55,1.28]]]),CR(t,[[0,[1.30,.4,1.16]],[.55,[1.55,.4,1.30]],[pl,[1.66,.4,1.38]],[nt,[1.76,.4,1.16]],[D,[1.86,.4,1.18]]]),52)}],
// whip across the aisle to the laughing man
[a_(4),t=>{cabin();const D=a_(5)-a_(4),yo=r_(4,"you'd");const w=E(P(t,0,.42)),lf=t<yo-.05;crowd({lead:['mad'],gran:['flat'],mom:['grin'],lau:[lf?'laugh':'smug',lf?{lean:-.06+.05*sin(t*19),tilt:-.08+.05*sin(t*19),h:[[-120,-640],[130+20*sin(t*19),-660]]}:{lean:.06,h:[[-150,-640],[330,-900+14*sin(t*7)]],e:[-1,1]},lf?{}:{talk:say(TT),mk:{sm:8,y:20}}],dad:['side'],kid:['joy']});
 look(CR(t,[[0,[.95,-1.9,1.34]],[.42,[-.35,-2.15,1.40]],[yo,[-.65,-1.95,1.40]],[D,[-.95,-1.45,1.36]]]),[mix(1.75,-1.36,w),.4,mix(1.18,1.20,w)],mix(54,50,P(t,.4,D)))}],
// 1,000. nobody.
[a_(5),t=>{cabin();const D=a_(5,'two')-a_(5),nb=r_(5,'nobody'),u=BK(P(t,.0,.16));const p=[.0,-.75,1.05+.06*(1-u)];const g=card('$1,000',p,-.08,.0,mix(.8,1.12,u));crowd({lead:['oh'],gran:['shut',{tilt:.12*sin(t*7)}],lau:['smug']});crew([0,-.35,0],'smug',{hold:p},{h:g.map(w=>({w}))});const w=E(P(t,nb-.12,nb+.25));look([mix(-.35,-.75,w),mix(-2.3,-2.6,w),mix(1.2,1.45,w)],[mix(0,1.35,w),mix(-.4,.4,w),mix(1.10,1.18,w)],50,mix(.05,-.02,w))}],
// 2,000. dad packs
[a_(5,'two'),t=>{const b=a_(5,'two'),D=a_(5,'five')-b,dd=a_(5,'dad')-b;cabin();const u=BK(P(t,0,.16));const p=[-.10,2.35,1.10];const g=card('$2,000',p,-.08,0,mix(.8,1.1,u));crew([-.10,2.75,0],'slyL',{hold:p},{h:g.map(w=>({w}))});
 const ri=E(P(t,dd-.35,dd));const kp=sin(t*13);crowd({dad:ri>0?0:['oh'],lead:['side'],gran:['flat'],lau:['smug'],kid:[t>dd?'joy':'oh',t>dd?{h:[[-260,-1100],[260,-1100+30*kp]]}:{}]});
 if(ri>0){const bx=[.02,-.62,0];put('bagb',[bx[0],bx[1],.0],[0,0,.0],1.0);const hz=[.62+.22*kp,.62-.22*kp];const g2=[[-.20,-.55,hz[0]],[.22,-.55,hz[1]]];g2.forEach(fist);fig('dad',ps('crouch',{lean:.10,tilt:.06*kp,hip:[0,-400],f:[[-110,0],[110,0]],k:[-1,1],h:g2.map(w=>({w})),e:[-1,1]}),[mix(-.7,.02,ri),mix(1.0,-.18,ri),0],'grin',{hold:[0,-.5,0]});set.cloth.forEach((o,i)=>{const q=((t-dd)*1.9+i/6)%1;if(t<dd)return;o.visible=true;const s=i%2?1:-1;o.position.set(mix(s*.75,bx[0]+s*.06,q),mix(-.35,-.62,q),mix(.95,.42,q)+1.5*q*(1-q));o.rotation.set(q*5,q*4,i)})}
 look(CR(t,[[0,[.35,.2,1.45]],[dd-.3,[.35,-2.7,1.40]],[D,[.50,-3.5,1.15]]]),CR(t,[[0,[-.10,2.5,1.35]],[dd-.3,[-.05,1.2,1.2]],[D,[0,-.3,.98]]]),53)}],
// 5,000. everybody stares
[a_(5,'five'),t=>{const b=a_(5,'five'),D=a_(6)-b,nw=a_(5,'now')-b;cabin();const u=BK(P(t,0,.16)),y=3.0;const p=[0,y-.4,1.08];const g=card('$5,000',p,-.08,0,mix(.8,1.3,u));crew([0,y,0],'smug',{hold:p},{h:g.map(w=>({w}))});const sw=n=>{const i=Object.keys(SE).indexOf(n),k=Math.floor((t-nw)*2.1+rnd(i));return k%2?1:-1};
 crowd(Object.fromEntries(Object.keys(SE).map(n=>[n,[t<nw?'shock':'side',{},{dir:t<nw?1:sw(n)}]])));if(t<.1)shake(.05);
 look(CR(t,[[0,[.10,.9,1.35]],[nw-.1,[.05,.3,1.38]],[D,[0,-3.5,1.38]]]),CR(t,[[0,[0,y,1.10]],[nw-.1,[0,y,1.16]],[D,[0,1.0,1.18]]]),K(t,[[0,50],[D,60]]))}],
// she stops at his seat
[a_(6),t=>{cabin();const D=a_(6,'everyone')-a_(6),st=r_(6,'stops'),si=r_(6,'sir');const d=Math.min(t/st,1),dd=2.4*E(d*.5+.5*d),y=2.35-dd*1.0+(-.10+.10),yy=mix(2.4,-.05,E(d));tray(0);const pt=E(P(t,r_(6,'need')-.3,r_(6,'need')));crowd({lead:[t<st-.1?'side':'worry',{sq:-.0}],gran:[t<si?'side':'worry'],lau:['side'],pal:['oh']});
 crew([mix(.0,.22,E(d)),yy,0],t<st?'flat':'flat',{dir:1,talk:t>si-.05?say(TT):undefined,mk:{sm:-3}},{...(d<1?walk((2.4-yy)):POSE.st),lean:d<1?.04:.09,h:[[-150,-640],[mix(150,330,pt),mix(-640,-800,pt)]],e:[-1.4,1]});
 look(CR(t,[[0,[1.05,-2.3,1.0]],[st,[.75,-2.75,1.25]],[si,[.55,-2.6,1.42]],[D,[.62,-2.0,1.45]]]),CR(t,[[0,[.35,1.6,1.35]],[st,[.75,.2,1.25]],[si,[.80,.2,1.28]],[D,[.70,.2,1.32]]]),54)}],
// freeze
[a_(6,'everyone'),t=>{const b=a_(6,'everyone'),D=a_(6,'tray')-b;cabin();tray(0);crowd(Object.fromEntries(Object.keys(SE).map(n=>[n,[shocky(n),n=='gran'?{h:[[-120,-880],[120,-880]]}:{},{still:1}]])));crew([.22,-.05,0],'flat',{still:1},{lean:.09,h:[[-150,-640],[330,-800]],e:[-1.4,1]});look(CR(t,[[0,[2.35,-1.7,1.55]],[D,[1.0,-3.6,1.5]]]),CR(t,[[0,[1.5,.6,1.2]],[D,[.35,.8,1.2]]]),52)}],
// tray table up
[a_(6,'tray'),t=>{const b=a_(6,'tray'),D=a_(7)-b,up=a_(6,'up')-b;cabin();tray(E(P(t,up,up+.22)));crowd({lead:[t<up+.1?'worry':'shut',{tilt:t>up+.1?.10:0,sq:.03*E(P(t,up+.1,up+.4))}],gran:['shut'],lau:['laugh'],pal:['flat']});crew([.22,-.05,0],'flat',{talk:t<up+.35?say(TT):undefined,mk:{sm:5}},{lean:.09,h:[[-150,-640],[mix(330,390,P(t,0,.2)),-690]],e:[-1.4,1]});look([mix(.75,.95,E(t/D)),mix(-2.3,-1.95,E(t/D)),1.36],[.80,.2,1.14],56)}],
// the speaker
[a_(7),t=>{const D=a_(7,'ten')-a_(7),ck=r_(7,'clicks');cabin();crowd();const z=2.765;put('spk',[0,.3,z],[0,0,0],.86);if(t>ck)shake(.012);look(CR(t,[[0,[.75,-1.75,1.35]],[ck,[.30,-.75,1.75]],[D,[.12,-.45,1.98]]]),[0,mix(.45,.34,t/D),2.72],50,-.05)}],
[a_(7,'ten'),t=>{const D=a_(7,'thousand')-a_(7,'ten');cabin();crowd({lead:['shock',{},{still:1}],gran:['shock']});shake(.03*(1-cl(t/.2)));look([mix(1.15,1.25,t/D),mix(-1.7,-1.0,EO(t/D)),1.32],[1.42,.4,1.24],46)}],
[a_(7,'thousand'),t=>{const D=a_(7,'dollars')-a_(7,'thousand');cabin();crowd({lead:['shock'],gran:['shock',{h:[[-130,-900],[130,-900]]}],lau:['shock']});shake(.03*(1-cl(t/.2)));look([mix(-1.0,-1.15,t/D),mix(-1.7,-1.0,EO(t/D)),1.32],[-1.42,.4,1.22],46)}],
[a_(7,'dollars'),t=>{const D=a_(8)-a_(7,'dollars');cabin();{const hh=[[-250,-1010],[250,-1010]],u=BK(P(t,0,.14));const p=[0,.55,1.12],g=card('$10,000',p,-.08,0,mix(.8,1.22,u));crew([0,.95,0],'smug',{hold:p},{h:g.map(w=>({w}))});crowd({lead:['shock',{h:hh}],gran:['shock'],lau:['shock',{h:hh}]},shocky)};shake(.06*(1-cl(t/.25)));look([0,mix(-1.7,-3.0,EO(t/D)),1.45],[0,.6,1.14],mix(62,70,EO(t/D)))}],
// granny lets go; he goes
[a_(8),t=>{const D=a_(8,'and')-a_(8),hd=r_(8,'hand'),gn=r_(8,'gone')-.28;cabin();const rl=E(P(t,r_(8,'lets')-.05,r_(8,'go')+.12)),H=[1.68,.12,.80],wr=[1.70,.09,.80];const u=P(t,gn-.18,gn+.05),go=E(P(t,gn+.05,gn+.38));
 crowd({gran:0,lead:0,pal:['shock']},shocky);seat('gran',t<gn?'side':'smug',{h:[{m:[{w:wr},[-150,-900],rl]},h_[1]]},{hold:[1.7,.1,0]});if(rl<.02)fist(wr);if(go<1){const x=mix(1.38,.05,go),y=mix(-.30,-1.7,go);if(go<=0)rise('lead',u,t<r_(8,'lets')+.1?'side':'joy',{h:[h_[0],u>0?h_[1]:{w:H}]},{hold:0});else fig('lead',run(go*1.6),[mix(.90,-2.4,go),mix(-.42,-.75,go),0],'joy',{dir:-1})}
 for(let i=0;i<8;i++){const q=(t-gn-.05)/.6;if(q>0&&q<1)puff(1.3-i*.12-q*.3,-.3+rnd(i)*.2,.15+q*.4*rnd(i+2),.4+.6*q,.5*(1-q),'#f0ece8',i)}
 look(CR(t,[[0,[1.62,-1.35,1.05]],[r_(8,'hand'),[1.55,-1.9,1.2]],[gn,[1.35,-2.6,1.3]],[D,[1.45,-2.9,1.3]]]),CR(t,[[0,[1.68,.4,.92]],[r_(8,'hand'),[1.68,.4,1.08]],[gn,[1.35,.2,1.15]],[D,[1.45,.2,1.1]]]),52)}],
// out in the terminal, granny is already ahead
[a_(8,'and'),t=>{const b=a_(8,'and'),D=a_(9)-b;hall();plane([-14,26,0],-PI/2);const x=-4.6+4.6*t,gx=x+1.55+.25*t;fig('lead',run(x*1.0,{p:{h:[[330,-880+60*sin(t*20)],[420,-820-60*sin(t*20)]]}}),[x,1.1,0],'shock',{});fig('gran',run(gx+.4),[gx,.75,0],'smug',{s:.94});
 for(const[p,o]of[[x-.35,1.1],[gx-.35,.75]])for(let i=0;i<4;i++){const q=((t*3+i/4)%1);puff(p-q*.8,o,.08+.15*q,.25+.45*q,.35*(1-q),'#ffffff',i)}
 fig('wo',ps('st',{h:[[-300,-880],[300,-880]]}),[1.3,2.45,0],gx>.2?'oh':'flat',{dir:-1});sit('nh',5.6,.12,'side');
 look([x+1.45,mix(-4.5,-4.0,t/D),mix(1.05,1.25,t/D)],[x+mix(.70,1.02,t/D),1,1.10],56,.03)}],
// the one who laughed
[a_(9),t=>{const D=a_(10)-a_(9),th=r_(9,"they're"),ld=r_(9,'and',0),la=r_(9,'last')-.55;cabin();const lf=t<th-.05,e=E(P(t,th-.35,th+.35));crowd({lead:0,gran:0,dad:0,mom:[lf?'grin':'joy'],kid:['joy'],lau:[lf?'laugh':t<la?'worry':'shock',lf?{lean:-.06+.05*sin(t*19),tilt:-.08+.05*sin(t*19),h:[[-120,-640],[130+20*sin(t*19),-660]]}:{tilt:-.04}]});
 if(e>0){const u=BK(P(t,la-.1,la+.12)),p=[-.42,-.72,mix(.98,1.26,cl(u))];const y=mix(2.6,-.32,e);let hh=[[-150,-640],[150,-640]];if(t>la-.1){hh=card('CHECKED IN|LAST',[-.35,y-.38,p[2]],mix(-.9,-.06,cl(u)),0,1.1,'#c2303a').map(w=>({w}))}crew([-.15,y,0],'smug',{dir:-1,hold:t>la-.1?[-.35,y-.38,0]:0},{...(e<1?walk(2.6-y):POSE.st),h:hh,e:t>la-.1?[-1,1]:[-1.4,1.4]})}
 look(CR(t,[[0,[-1.05,-1.6,1.28]],[th-.1,[-.65,-2.2,1.35]],[la,[-.42,-3.25,1.4]],[D,[-.50,-2.95,1.4]]]),CR(t,[[0,[-1.42,.4,1.15]],[th-.1,[-1.0,.4,1.18]],[la,[-.68,.2,1.14]],[D,[-.66,.2,1.16]]]),52)}],
// the rule: more tickets than seats
[a_(10),t=>{const D=a_(10,'but')-a_(10),tk=r_(10,'tickets'),se=r_(10,'seats');hall();plane([-14,26,0],-PI/2);const n=Math.round(mix(180,188,P(t,tk,se)));board([0,2.6,3.05],[['SEATS','#8fd0ff',92],['180','#ffffff',150],['TICKETS SOLD','#ffc42e',92],[''+n,n>180?'#ff5a4a':'#ffffff',150]]);
 crew([-.95,.9,0],'smug',{},{h:[[-150,-640],[320,-1130]],e:[-1.4,1],tilt:.05});'yp my wait oi'.split(' ').forEach((k,i)=>fig(k,ps('st',{tilt:.04*sin(t*4+i),h:POSE.hip.h,e:[-1.4,1.4]}),[.25+i*.72,1.35+.25*(i%2),0],t>se?['shock','mad','oh','worry'][i]:'flat',{dir:-1}));
 look(CR(t,[[0,[3.5,-2.6,1.05]],[se,[.7,-4.0,1.45]],[D,[-.3,-3.7,1.75]]]),CR(t,[[0,[.8,2,1.7]],[se,[.15,2,2.15]],[D,[.05,2,2.35]]]),58)}],
// must ask first, and the offer has no ceiling
[a_(10,'but'),t=>{const b=a_(10,'but'),D=a_(11)-b,vo=a_(10,'volunteers')-b,no=a_(10,'no')-b;hall();plane([-14,26,0],-PI/2);board([0,4.9,3.4],[['WHO WANTS','#ffffff',150],['TO GET OFF?','#ffc42e',150]]);const up=BK(P(t,vo-.1,vo+.15));
 crew([-1.15,.5,0],t<no?'flat':'smug',{talk:t<vo?.45+.45*sin(t*17):undefined},{h:[[-150,-640],t<no?[330,-960]:[270,-1190]],e:[-1.4,1]});'yp my wait'.split(' ').forEach((k,i)=>fig(k,ps('st',{tilt:.05*sin(t*8+i),h:[[-205,-560],[mix(205,240,up),mix(-560,-1200,up)]]}),[.95+i*.68,1.6+.2*(i%2),0],t>no+.4?'shock':t>vo-.1?(k=='my'?'smug':'joy'):'flat',{dir:-1}));
 const N=Math.floor(P(t,no-.1,D-.15)*88);for(let i=0;i<N;i++){const o=set.cash[i];o.visible=true;const l=i>>1,s=.018*l*.35*sin(t*2.2+l*.1);const land=1;o.position.set(-.05+(i%2?.17:-.17)+s+(rnd(i)-.5)*.03,.35+(rnd(i+3)-.5)*.02,.055+l*.110);o.rotation.set(0,0,(rnd(i+4)-.5)*.14);o.scale.setScalar(1.25)}
 lamp(0,[0,-2.5,3.2],'#fff0d8',14,12);look(CR(t,[[0,[2.1,-3.7,1.05]],[vo,[-.5,-3.9,1.45]],[no,[.15,-3.5,1.3]],[D,[-.25,-3.2,.85]]]),CR(t,[[0,[-.12,1,1.35]],[no,[-.08,1,1.35]],[D,[-.02,.6,2.75]]]),K(t,[[0,54],[D,62]]))}],
// if nobody bites
[a_(11),t=>{const D=a_(12)-a_(11),pk=r_(11,'pick'),an=r_(11,'and'),up=r_(11,'up');hall();plane([-14,26,0],-PI/2);const b=BK(P(t,an,an+.25));if(t>an)board([0,2.7,mix(5.2,3.28,cl(b))],[['BUMPED?','#ff5a4a',130],['4x YOUR TICKET','#ffffff',120],...(t>up-.1?[['UP TO ABOUT $2,000','#ffc42e',104]]:[])]);
 const s=E(P(t,pk,pk+.3)),pt=E(P(t,pk-.2,pk));crew([-.92,.62,0],'smug',{},{lean:.05*pt,h:[[-150,-640],[mix(150,390,pt),mix(-640,-860,pt)]],e:[-1.4,1]});
 const put_=(n,x,f)=>fig(n,ps('st',{h:s>.05?[[-205,-560],[205,-560]]:POSE.hip.h,e:[-1.4,1.4]}),[mix(x,x+.55,s),mix(.9,2.0,s),0],f,{dir:-1});put_('bu',.86,s>.5?'joy':'side');put_('yp',1.52,s>.5?'joy':'side');put_('oi',2.18,s>.5?'smug':'side');
 const got=t>up;const c=[.10,.18,1.0];let h=[[-205,-560],[205,-560]];if(got){const q=BK(P(t,up,up+.2));h=heap([.15,.12,mix(1.5,.98,cl(q))],4).map(w=>({w}));h.forEach(v=>fist(v.w))}fig('lau',ps('st',{h,tilt:got?.04:0}),[.15,.55,0],t<pk?'flat':t<an+.3?'shock':got?'smug':'worry',{dir:-1,hold:got?[.15,.12,0]:0});put('case',[.88,.45,0],[0,0,.2]);
 look(CR(t,[[0,[2.3,-2.9,1.15]],[pk,[.2,-3.4,1.45]],[an,[-.45,-3.7,1.45]],[D,[.75,-4.1,1.15]]]),CR(t,[[0,[.2,1,1.2]],[pk,[-.22,.8,1.2]],[an,[-.12,1,1.5]],[D,[-.05,1.2,1.85]]]),56)}],
// it really happened
[a_(12),t=>{const D=a_(13)-a_(12),of=r_(12,'offered')-.1;hall();plane([-12,24,0],-PI/2);if(t>r_(12,'twenty')-.05&&t<of)label('MICHIGAN, 2022',t-r_(12,'twenty')+.05);if(t>of+.35)label('$10,000 EACH',t-of-.35);const N_='farm yp wait my kid oi bu wo'.split(' ');N_.forEach((n,i)=>{const a=(i-3.5)*.74,y=1.5-.0*a+.10*a*a*.5,g=BK(P(t,of+i*.05,of+i*.05+.2)),s=n=='kid'?.8:.96;let h=[[-205,-560],[205,-560]];if(t>of+i*.05){h=heap([a,y-.36,mix(.62,.95*s+.05,cl(g))],6,i*9).map(w=>({w}));h.forEach(v=>fist(v.w))}fig(n,ps('st',{tilt:.05*sin(t*7+i),h}),[a,y,0],t<of?(i%2?'flat':'oh'):n=='my'||n=='wo'||n=='oi'?(n=='wo'?'grin':'smug'):'joy',{s,hold:t>of+i*.05?[a,y-.36,0]:0,hop:0})});
 look(CR(t,[[0,[-3.9,-1.4,1.25]],[of,[-.4,-3.9,1.55]],[D,[2.6,-2.5,1.35]]]),CR(t,[[0,[-1.4,1.6,1.25]],[of,[0,1.6,1.25]],[D,[.7,1.6,1.15]]]),58)}],
// paid to take the next one
[a_(13),t=>{const lp=DUR-.24-a_(13);if(t>lp)return hook(0);hall();const ju=r_(13,'just'),pd=r_(13,'paid');const jt=P(t,0,lp);plane([mix(-14,44,jt*jt*.6+jt*.4),40,mix(0,9,EI(P(t,1.0,lp)))],PI/2*0-PI/2+PI);set.jet.rotation.set(0,mix(0,-.14,E(P(t,.9,1.6))),PI/2);
 const L_=[1.86,2.52],y=3.36;heap([1.86,y-.42,.70],8);heap([2.52,y-.42,.70],10,9);const hb=[[1.62,y-.44,.72],[2.10,y-.44,.72]];sit('lead',L_[0],y,'smug',{tilt:.05*sin(t*3),h:[{w:hb[0]},{w:hb[1]}]},{dz:-.06,hat:shades,hold:0});const cl_=[[2.32,y-.44,.72]];cl_.forEach(fist);hb.forEach(fist);sit('gran',L_[1],y,'smug',{tilt:.05*sin(t*3+1),h:[{w:cl_[0]},[250,-880]]},{dz:-.06,hat:shades,prop:(g,H,s)=>s('q_mug',H[1][0]+10,H[1][1]-40,.55)});put('case',[1.0,2.9,0],[0,0,.3]);
 look(CR(t,[[0,[3.3,-.9,1.0]],[pd,[2.2,-.3,1.25]],[lp,[1.7,.45,1.35]]]),CR(t,[[0,[1.9,3.4,1.5]],[pd,[2.12,3.4,1.25]],[lp,[2.18,3.4,1.22]]]),56)}],
];S.sort((a,b)=>a[0]-b[0]);for(let i=0;i<S.length;i++)if(S[i][0]===undefined)console.log('bad shot',i)}
const PQ={p:new T.Vector3(),q:new T.Quaternion(),n:-9};
function over(){if(!LB)return;const g=cv.getContext('2d'),k=BK(LB[1]/.14);g.save();g.translate(540,205);g.scale(k,k);g.rotate(-.03);g.font=`900 ${LB[0].length>9?90:118}px LF`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const w=g.measureText(LB[0]).width+70;g.fillStyle='#17131c';g.beginPath();g.roundRect(-w/2-8,-88,w+16,176,26);g.fill();g.fillStyle='#ffc42e';g.beginPath();g.roundRect(-w/2,-80,w,160,20);g.fill();g.fillStyle='#17131c';g.fillText(LB[0],0,8);g.restore()}
window.frame=n=>{const F_=60,t=n/F_;let i=S.length-1;while(i&&S[i][0]>t+1e-4)i--;const run_=q=>{TT=q;X.begin();hide();S[i][1](q-S[i][0])};run_(t);const c=X.CAM,mv=PQ.n==n-1&&PQ.i==i&&(c.quaternion.angleTo(PQ.q)>.009||c.position.distanceTo(PQ.p)>.07);PQ.p.copy(c.position);PQ.q.copy(c.quaternion);PQ.n=n;PQ.i=i;const k=(mv||X.BL.v)&&!window.NOBLUR?3:1;for(let j=0;j<k;j++){if(j)run_(t+j/k*.5/F_);X.draw(t+j/k*.5/F_,G.filter(g=>g.visible),flush);acc(j)}post(t,window.NOCAP);over()};init().catch(e=>console.log('INIT',e.stack));
