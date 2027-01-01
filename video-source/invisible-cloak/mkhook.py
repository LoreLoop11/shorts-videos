# 5 second triple-hook opening: picture + big on-screen words + spoken line (built on top of cloak.js)
s=open('cloak.js').read();i=s.index('[0,t=>{HALL();const ck=w(1');e='else foc([0,-1,1.3])}],';j=s.index(e)+len(e)
new=r"""[0,t=>{HALL();const ck=w(1,'cloak'),nb=w(1,'nobody'),kg=w(1,'king'),gs=w(1,'glasses'),sv=w(1,'everything');
 put('thrn',[1.25,2.4,.30],[0,0,-.18],1.12);flo();const wv=sin(t*13),A=-.62,B=.66,Y=-1.55;
 const wd=sin(P(t,ck-.05,ck+.55)*PI),po=E(P(t,nb-.12,nb+.2)),bu=E(P(t,sv-.10,sv+.28)),gp=E(P(t,kg-.15,gs))*(1-E(P(t,sv-.34,sv+.10)));
 // the thief waves right in the king's face, strikes a pose, then shrinks back
 const wave=ps('st',{lean:.13,tilt:.05+.02*wv,h:[[-320,-1000],{w:[.07+.05*wv,Y-.25,1.74+.05*Math.abs(wv)]}],e:[-1,-1],f:[[-120,0],[110,0]]});
 const pose=ps('st',{lean:.02,tilt:.10*sin(t*6),h:[[-300,-1160],[300,-1160]],e:[-1,1],f:[[-120,0],[120,0]]}),back=ps('st',{lean:-.12,tilt:-.08,h:[[-310,-1010],[310,-1010]],e:[-1,1],f:[[-170,0],[70,0]]});
 fig('thief',pmix(pmix(wave,pose,po),back,bu),[A-.05*bu,Y,.12*sin(P(t,nb-.1,nb+.25)*PI)],bu>.4?'shock':'joy',{hat:cloakB,prop:cloakF,under:1,near:.05,hs:[1+.06*wd,1-.05*wd]});
 // the king stares straight at him the whole time
 const st=ps('st',{lean:.06+.02*sin(t*2),tilt:.05+.05*sin(t*6)*po,h:[[-165,-640],[170,-700]],e:[-1.4,1.3],f:[[-110,0],[120,0]]}),pu=ps('st',{lean:.05,tilt:.03,h:[[-165,-640],[170,-700]],e:[-1.4,1.3]}),into=ps('st',{lean:.17,tilt:.09,h:[[-175,-660],[200,-650]],e:[-1.4,1.3],f:[[-130,0],[130,0]]});
 fig('king',pmix(pmix(st,pu,gp),into,bu),[B-.03*bu,Y-.02,0],bu>.4?'joy':gp>.5?'smug':t>nb?'flat':'joy',{dir:-1,hat:kingH(1),near:.2});
 // the tailor behind them, money raining on him
 const la=[.02,1.0,.05*Math.abs(sin(t*5))];bags('tailor',[la[0]-.50,la[1]-.23,1.72+.06*sin(t*10)],[la[0]+.50,la[1]-.23,1.72-.06*sin(t*10)],la,'joy',{prop:tapeP});
 for(let i=0;i<14;i++){const o=set.coins[CN++];if(!o)break;const q=(t*.62+rnd(i+4)+.13)%1,z=4.3-4.4*q*(.55+.45*q);if(z<.05)continue;o.visible=true;o.position.set((i%2?1:-1)*(.35+.75*rnd(i+9)),1.35+.3*rnd(i+1),z);o.rotation.set(t*5+i*2,t*3+i,i);o.scale.setScalar(.95)}
 if(t>ck-.12&&t<ck+.55){const u=P(t,ck-.12,ck+.5),a=u*6.5;streak([A+.9*cos(a),-2.0,1.4],[.5*sin(a),0,-.7],t,8,[1.1,1.1])}
 spark([B-.05,Y-.5,1.80],P(t,gs-.05,gs+.5),.5);if(bu>0&&t<sv+.5)for(const k of[0,1])streak([B-.55+.1*k,-2.1,1.9-.7*k],[-1,0,0],t,5,[.5,.6]);
 const sh=.03*Math.exp(-Math.max(0,t-sv)*7)*(t>sv?1:0);
 look(CR(t,[[0,[.02,-5.5,1.42]],[ck,[-.04,-5.25,1.44]],[nb+.3,[-.30,-4.8,1.50]],[kg-.1,[-.08,-4.95,1.50]],[gs+.25,[.36,-4.75,1.55]],[sv-.18,[.33,-4.68,1.55]],[sv+.42,[.02,-5.35,1.46]],[6.2,[.02,-5.15,1.48]]]).map((v,k)=>v+(k==2?sh*sin(t*70):0)),CR(t,[[0,[.02,0,1.80]],[ck,[-.04,0,1.82]],[nb+.3,[-.26,0,1.90]],[kg-.1,[-.08,0,1.90]],[gs+.25,[.30,0,1.95]],[sv-.18,[.28,0,1.95]],[sv+.42,[.02,0,1.86]],[6.2,[.02,0,1.88]]]),53,.01);DOF.a=.18;foc([0,-1.5,1.4]);window.HK=[t,ck,nb,kg,gs,sv,A,B,Y]}],"""
s=s[:i]+new+s[j:]
ov=r"""function over(){const[t,ck,nb,kg,gs,sv,A,B,Y]=window.HK,g=cv.getContext('2d');g.save();g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
 const tx=(s,x,y,z,c,k=1,r=0,lw=.24)=>{if(k<=.01)return;g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);g.font=`900 ${z}px LF`;g.shadowColor='rgba(0,0,0,.45)';g.shadowOffsetY=10;g.shadowBlur=14;g.strokeStyle='#17131c';g.lineWidth=z*lw;g.strokeText(s,0,0);g.shadowColor='transparent';g.fillStyle=c;g.fillText(s,0,0);g.restore()};
 const b=1+.05*Math.exp(-((t*2)%1)*6);tx('WHO GOT',540,212,112,'#ffffff',1,-.035);tx('SCAMMED?',540,338,152,'#ff3b30',b,-.035);
 const pj=p=>{const v=new T.Vector3(...p).project(X.CAM);return[(v.x+1)*540,(1-v.y)*960]};
 const tag=(s,x,y,c,a,r,w0)=>{const k=pp(t,a,99);if(k<=0)return;g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);g.font='900 62px LF';const w=g.measureText(s).width+46;g.fillStyle='#17131c';g.beginPath();g.roundRect(-w/2-7,-52,w+14,104,24);g.fill();g.beginPath();g.moveTo(-30,44);g.lineTo(30,44);g.lineTo(0,92);g.fill();g.fillStyle=c;g.beginPath();g.roundRect(-w/2,-45,w,90,18);g.fill();g.beginPath();g.moveTo(-20,42);g.lineTo(20,42);g.lineTo(0,76);g.fill();g.fillStyle='#17131c';g.fillText(s,0,5);g.restore()};
 const a=pj([A-.02,Y,2.06]),c=pj([B+.0,Y,2.36]);tag('INVISIBLE',Math.max(215,a[0]),Math.max(500,a[1]-60),'#8fe3ff',ck,-.05);tag('SEES ALL',Math.min(880,c[0]),Math.max(500,c[1]-50),'#ffd23a',gs,.05);g.restore()}
"""
k=s.index('function over(){');k2=s.index('\n',k);s=s[:k]+ov+s[k2:]
s=s.replace('const t=n/60;let i=S.length-1','const t=Math.min(5.86,n/60*1.115);let i=S.length-1',1)
open('hook.js','w').write(s)
