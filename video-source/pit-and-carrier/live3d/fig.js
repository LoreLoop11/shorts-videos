import {T,W,CAM,U,cl,mix,E,P,sin,cos,PI,rnd,ns} from './eng.js';
export const IMG={};const KK='#291a24',PX=715; // 715 rig px = 1 m, so a rig person is 2.0 m tall
const OR=n=>n.endsWith('_b')?[220,60,440,660]:n[0]=='q'?[380,380,760,760]:[360,540,720,800];
export const POSE={ // hip offset, lean, head tilt/shift, feet, foot angles, knee dirs, hands (torso frame), elbow dirs, squash
 st:{hip:[0,-452],lean:0,tilt:0,hd:[0,0],f:[[-72,0],[74,0]],fa:[0,0],k:[-1,1],h:[[-214,-560],[214,-560]],e:[-1,1],sq:0},
 hip:{h:[[-150,-640],[150,-640]],e:[-1.4,1.4]},
 rest:{hip:[16,-446],lean:-.03,tilt:.05,f:[[-88,0],[66,0]],h:[[-206,-566],[150,-640]],e:[-1,1.4]},
 tall:{hip:[0,-462],lean:-.02,h:[[-196,-540],[196,-540]]},
 brace:{hip:[-10,-392],lean:.10,tilt:-.05,f:[[-150,0],[140,0]],k:[-1,1]},
 crouch:{hip:[-30,-300],lean:.34,tilt:-.16,f:[[-130,0],[104,0]],k:[1,1],h:[[-60,-500],[210,-520]],sq:.03},
 coil:{hip:[-20,-270],lean:.42,tilt:-.1,f:[[-86,0],[70,0]],k:[1,1],h:[[-300,-720],[-240,-640]],e:[-1,-1],sq:.05},
 launch:{hip:[40,-470],lean:.26,tilt:-.12,f:[[-150,-30],[-60,-10]],fa:[.8,.7],k:[1,1],h:[[150,-1190],[330,-1120]],e:[1,1],sq:-.05},
 fly:{hip:[0,-440],lean:.10,tilt:.06,f:[[-220,-120],[190,-190]],fa:[.6,-.2],k:[1,1],h:[[-330,-1080],[340,-1120]],e:[-1,1],sq:-.03},
 tuck:{hip:[0,-400],lean:-.06,tilt:.12,f:[[-110,-170],[170,-210]],fa:[.2,-.5],k:[1,1],h:[[-330,-900],[330,-920]]},
 cheer:{hip:[0,-458],lean:0,tilt:-.05,h:[[-260,-1200],[260,-1200]],e:[-1,1]},
 think:{h:[[-120,-650],[110,-880]],e:[-1.3,1]},
 shrug:{h:[[-330,-760],[330,-760]],e:[-1,1],tilt:.12},
 point:{lean:.05,h:[[-150,-640],[400,-900]],e:[-1.4,1]},
 salute:{hip:[0,-464],lean:-.02,h:[[-150,-520],[150,-1175]],e:[-1,1.5]},
 radio:{h:[[-150,-640],[196,-1000]],e:[-1.4,1.5],tilt:.05},
 shield:{lean:-.16,hip:[-30,-410],tilt:-.12,f:[[-150,0],[110,0]],h:[[60,-1100],[210,-1010]],e:[-1,1]},
 lie:{hip:[0,-440],lean:0,f:[[-150,-60],[130,-20]],fa:[-.5,.5],k:[-1,1],h:[[-300,-690],[300,-760]]},
};
for(const k in POSE)if(k!='st')POSE[k]={...POSE.st,...POSE[k]};
const lerp=(a,b,u)=>typeof a=='number'?mix(a,b,u):Array.isArray(a)?a.map((v,i)=>v&&(v.w||v.m)||b[i]&&(b[i].w||b[i].m)?(u<=0?v:u>=1?b[i]:{m:[v,b[i],u]}):lerp(v,b[i],u)):(u<.5?a:b);
export const pmix=(a,b,u)=>{const o={};for(const k in{...a,...b})o[k]=a[k]===undefined?b[k]:b[k]===undefined?a[k]:lerp(a[k],b[k],u);return o};
export const ps=(n,o)=>o?{...POSE[n],...o}:POSE[n];
// gaits: d = metres travelled. Stance foot stays planted: it moves back exactly as the body moves forward.
export function walk(d,o={}){const A=o.A||165,cyc=4*A/PX,ph=d/cyc,f=[],fa=[];for(let i=0;i<2;i++){let u=((ph+i*.5)%1+1)%1;if(u<.5){f.push([mix(A,-A,u*2)+i*14,0]);fa.push(u<.08?-.35*(1-u/.08):u>.38?.6*(u-.38)/.12:0)}else{const v=(u-.5)*2;f.push([mix(-A,A,E(v))+i*14,-86*sin(v*PI)]);fa.push(mix(.7,-.35,v))}}const s=sin(ph*2*PI);return{...POSE.st,hip:[6,-436-14*Math.abs(cos(ph*2*PI))],lean:.05,tilt:.03*s,f,fa,k:[1,1],h:[[-150-150*s,-590+20*Math.abs(s)],[150-150*s*-1*-1,-590+20*Math.abs(s)]],e:[-1,-1],prof:1,...o.p}}
export function run(d,o={}){const A=o.A||230,cyc=2.05*(A/230),ph=d/cyc,f=[],fa=[];for(let i=0;i<2;i++){let u=((ph+i*.5)%1+1)%1;if(u<.36){const v=u/.36;f.push([mix(A*.72,-A,v),0]);fa.push(v>.55?.95*(v-.55)/.45:-.2*(1-v))}else{const v=(u-.36)/.64,q=E(v);f.push([mix(-A,A*.72,q),-210*Math.pow(sin(v*PI),.8)*(v<.5?1:.8)]);fa.push(mix(1.25,-.3,q))}}const s=sin(ph*2*PI),fl=Math.abs(sin(ph*2*PI+.6));return{...POSE.st,hip:[10,-420-34*fl],lean:.24,tilt:-.12,f,fa,k:[1,1],h:[[-40-210*s,-700-70*s],[40+210*s,-700+70*s]],e:[-1,-1],prof:1,sq:-.02*fl,...o.p}}
function ik(a,b,l,dir){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1;const m=l*2*.999;if(d>m){b=[a[0]+dx/d*m,a[1]+dy/d*m];dx=b[0]-a[0];dy=b[1]-a[1];d=m}const h=Math.sqrt(Math.max(0,l*l-d*d/4))*Math.sign(dir||1)*Math.min(1.25,Math.max(.75,Math.abs(dir)));return[[(a[0]+b[0])/2+dy/d*h,(a[1]+b[1])/2-dx/d*h],b]}
const Q=new Set;export const flush=()=>{for(const f of Q)f.go()};
export class Fig{constructor(ch){this.ch=ch;this.cv=document.createElement('canvas');this.g=this.cv.getContext('2d');this.tx=null;this.mt=new T.MeshBasicMaterial({transparent:true,alphaTest:.02,side:T.DoubleSide});this.m=new T.Mesh(new T.PlaneGeometry(1,1),this.mt);this.m.castShadow=true;this.m.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,alphaTest:.5,side:T.DoubleSide});this.m.renderOrder=4;this.o=new T.Group();this.o.add(this.m);W.add(this.o);
  const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(18,10,26,.62)');q.addColorStop(.5,'rgba(18,10,26,.34)');q.addColorStop(1,'rgba(18,10,26,0)');g.fillStyle=q;g.fillRect(0,0,64,64);this.bl=new T.Mesh(new T.PlaneGeometry(1.1,.62),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4}));this.bl.renderOrder=3;W.add(this.bl);this.o.visible=this.bl.visible=false}
 // p: pose, a: {at:[x,y,z], dir, face, rot, s, full, gz, prop, back}
 set(p,a,tm){this.q=[p,a,tm];this.o.visible=true;Q.add(this)}
 go(){const[p,a,tm]=this.q;const o=this.o,s=a.s||1,dir=a.dir||1;o.visible=true;o.position.set(...a.at);const gz=a.gz===undefined?0:a.gz,bv=a.blob!==0&&a.at[2]-gz<1.6;this.bl.visible=bv;if(bv){const hgt=Math.max(0,a.at[2]-gz);this.bl.position.set(a.at[0],a.at[1],gz+.012);const k=s*(1-hgt*.3);this.bl.scale.set(k*(a.bw||1),k,1);this.bl.material.opacity=1-hgt*.55}
  // turn to camera
  const c=CAM.position,yaw=Math.atan2(c.y-a.at[1],c.x-a.at[0])+PI/2;o.rotation.set(0,0,0);const ey=new T.Vector3(cos(yaw),sin(yaw),0);let up=new T.Vector3(0,0,1);if(a.full){const q=CAM.matrixWorld.elements;ey.set(q[0],q[1],q[2]);up.set(q[4],q[5],q[6])}const nz=new T.Vector3().crossVectors(ey,up);o.matrixAutoUpdate=false;const M=new T.Matrix4().makeBasis(ey,up,nz);let nb=a.near===undefined?.2:a.near;if(a.hold){const dx=c.x-a.at[0],dy=c.y-a.at[1],m=Math.hypot(dx,dy)||1,dp=((a.hold[0]-a.at[0])*dx+(a.hold[1]-a.at[1])*dy)/m-.12-.25*Math.abs(dx/m);nb=Math.min(nb,dp)}const cd=new T.Vector3(c.x-a.at[0],c.y-a.at[1],0).setLength(nb);M.setPosition(a.at[0]+cd.x,a.at[1]+cd.y,a.at[2]);o.matrix.copy(M);const P0=[a.at[0]+cd.x,a.at[1]+cd.y,a.at[2]];if(bv&&a.hold)this.bl.position.set(P0[0],P0[1],gz+.012);
  // resolution from distance
  const d=Math.max(.6,Math.hypot(c.x-a.at[0],c.y-a.at[1],c.z-a.at[2]-1)),ppm=960/Math.tan(CAM.fov*PI/360)/d*s;let R=[110,170,250,360,500,680].find(q=>q>=ppm*1.0)||760;const WM=a.wide||3.4,HM=a.high||3.3,DN=a.down===undefined?.55:a.down;const w=Math.round(WM*R),h=Math.round(HM*R);if(this.cv.width!=w||this.cv.height!=h){this.cv.width=w;this.cv.height=h;if(this.tx)this.tx.dispose();this.tx=new T.CanvasTexture(this.cv);this.tx.colorSpace=T.SRGBColorSpace;this.tx.generateMipmaps=false;this.tx.minFilter=T.LinearFilter;this.mt.map=this.tx;this.mt.needsUpdate=true;this.m.customDepthMaterial.map=this.tx;this.m.customDepthMaterial.needsUpdate=true}else this.tx.needsUpdate=true;
  this.m.scale.set(WM*s,HM*s,1);this.m.position.set(0,(HM/2-DN)*s,0);this.mt.depthTest=!a.over;this.mt.color.copy(U.fig);if(a.lit)this.mt.color.lerp(new T.Color(a.lit[0]),a.lit[1]);
  const g=this.g,k=R/PX;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,w,h);g.setTransform(k*dir,0,0,k,w/2,h-DN*R);g.imageSmoothingQuality='high';
  // world-space targets for hands -> rig px
  const tw=q=>{let v=new T.Vector3(...q.w);if(1){const o0=new T.Vector3(...P0),d=v.clone().sub(c),k=o0.clone().sub(c).dot(nz)/d.dot(nz);v=c.clone().addScaledVector(d,k).sub(o0).divideScalar(s)}else v.sub(new T.Vector3(...a.at)).divideScalar(s);return[v.dot(ey)*PX*dir,-v.dot(up)*PX]};this.draw(g,p,a,tm,tw);o.updateMatrixWorld(true)}
 hide(){Q.delete(this);this.o.visible=this.bl.visible=false}
 draw(g,p,a,tm,tw){const ch=this.ch,sd=ch.charCodeAt(1)*3+(a.sd||0),lw=29;const br=sin(tm*2.6+sd);let hip=[p.hip[0]+(a.still?0:3*sin(tm*1.3+sd)),p.hip[1]+(a.still?0:2.5*br)];const lean=p.lean+(a.still?0:.008*sin(tm*1.1+sd));if(a.rot){g.translate(0,-452);g.rotate(a.rot);g.translate(0,452)}
  const tq=q=>{const x=q[0],y=q[1]+452,c=cos(lean),s=sin(lean);return[hip[0]+x*c-y*s,hip[1]+x*s+y*c]};// torso frame -> figure
  const itq=q=>{const x=q[0]-hip[0],y=q[1]-hip[1],c=cos(lean),s=sin(lean);return[x*c+y*s,-x*s+y*c-452]};
  const pr=p.prof?1:0,hs=mix(56,26,pr),ss=mix(128,104,pr);
  const line=(pts,w)=>{g.lineCap='round';g.lineJoin='round';const q=()=>{g.beginPath();g.moveTo(...pts[0]);const[k0,k1,k2]=pts,m1=[mix(k0[0],k1[0],.72),mix(k0[1],k1[1],.72)],m2=[mix(k2[0],k1[0],.72),mix(k2[1],k1[1],.72)];g.lineTo(...m1);g.quadraticCurveTo(k1[0],k1[1],m2[0],m2[1]);g.lineTo(...k2)};q();g.lineWidth=w;g.strokeStyle=KK;g.stroke();g.save();g.translate(-w*.24,-w*.1);q();g.lineWidth=w*.13;g.strokeStyle='rgba(170,155,170,.55)';g.stroke();g.restore()};
  const leg=i=>{const a0=tq([(i?1:-1)*hs,-470]),FS=v=>v.m?[mix(FS(v.m[0])[0],FS(v.m[1])[0],v.m[2]),mix(FS(v.m[0])[1],FS(v.m[1])[1],v.m[2])]:v.w?tw(v):v,ft=FS(p.f[i]);const an=p.fa[i],ank=[ft[0]-sin(an)*22*(an>0?1:0),ft[1]-24-Math.abs(sin(an))*22];const[kn,b]=ik(a0,ank,234,p.k[i]||1);line([a0,kn,b],lw);g.save();g.translate(b[0],b[1]+10);g.rotate(an);g.fillStyle=KK;g.beginPath();const fd=p.prof||p.k[i]>0?1:-1;g.ellipse(fd*24,4,44,17,0,0,7);g.fill();g.fillStyle='rgba(170,155,170,.45)';g.beginPath();g.ellipse(fd*30,-4,16,4,0,0,7);g.fill();g.restore()};
  if(!a.noleg){leg(0);leg(1)}
  g.save();g.translate(hip[0],hip[1]);g.rotate(lean);g.translate(0,452);const q=p.sq||0;
  const RS=v=>{if(v.m){const A=RS(v.m[0]),B=RS(v.m[1]),u=v.m[2];return[mix(A[0],B[0],u),mix(A[1],B[1],u)]}return v.w?itq(tw(v)):v};const H=p.h.map(RS);if(!a.still){H[0]=[H[0][0]+(p.h[0].w?0:4*sin(tm*1.9+sd)),H[0][1]+(p.h[0].w?0:3*br)];H[1]=[H[1][0]+(p.h[1].w?0:4*sin(tm*1.7+sd+2)),H[1][1]+(p.h[1].w?0:3*br)]}
  const arm=i=>{const s0=[(i?1:-1)*ss,-892];let el,b;if(a.hold&&(p.h[i].w||p.h[i].m)){b=H[i];const d=Math.hypot(b[0]-s0[0],b[1]-s0[1]),h=Math.min(150,Math.sqrt(Math.max(0,206*206-d*d/4)));el=[(s0[0]+b[0])/2+(i?1:-1)*h*.45,(s0[1]+b[1])/2+h*.62]}else [el,b]=ik(s0,H[i],p.h[i].w||p.h[i].m?Math.min(262,Math.max(206,Math.hypot(H[i][0]-s0[0],H[i][1]-s0[1])*.505)):206,(p.e[i]||1)*(H[i][1]<-930?-1:1));line([s0,el,b],lw);g.fillStyle=KK;g.beginPath();g.arc(b[0],b[1],35,0,7);g.fill();g.fillStyle='rgba(185,170,184,.75)';g.beginPath();g.ellipse(b[0]-13,b[1]-15,9,5,-.7,0,7);g.fill();this.hand=this.hand||[];this.hand[i]=b};
  const spr=(n,x,y,s=1,r=0,fl=0)=>{const I=IMG[n];if(!I){(window.MISS=window.MISS||new Set).add(n);return}const o=OR(n);g.save();g.translate(x,y);g.rotate(r);g.scale(fl?-s:s,s);g.drawImage(I,-o[0],-o[1],o[2],o[3]);g.restore()};this.spr=spr;
  const bk=p.bk||[0,0];if(pr||bk[0])arm(0);if(bk[1])arm(1);g.save();g.scale(1+q*.6,1-q);spr(ch+'_b',0,-970);g.restore();if(a.prop&&a.under)a.prop(g,H,spr);
  const front=a.front;if(!front){if(!(pr||bk[0]))arm(0);if(!bk[1])arm(1);if(a.prop&&!a.under)a.prop(g,H,spr)}
  let f=a.face||'side';const bt=(tm+rnd(sd)*3)%(2.6+rnd(sd+4)*1.4);if(!a.nb&&bt<.12&&!/shut|joy|shout|grin|mad/.test(f)&&IMG[ch+'_shut'])f=/shock|worry/.test(f)?f:f;
  g.save();g.translate(p.hd[0],-980*(1-q*.6)+p.hd[1]);g.rotate(p.tilt+.012*sin(tm*2.1+sd)-lean*.55);if(a.hs)g.scale(a.hs[0],a.hs[1]);spr(ch+'_'+f,0,-210);if(a.hat)a.hat(g,spr);g.restore();
  if(front){if(!(pr||bk[0]))arm(0);if(!bk[1])arm(1);if(a.prop&&!a.under)a.prop(g,H,spr)}g.restore()}
}
