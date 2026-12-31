import sys
P='''
const CAPS=['hope it stops.',"you can't",'hope it stops.'];
const smoke=(x,y,c)=>{for(const s of[-1,1])for(let i=0;i<9;i++)puff(x+s*(1.15+.14*i)+.1*rnd(i),y+1.6+.6*i,.25+.13*i,.8+.32*i,.46-.035*i,c,i+s)};
function TH(){const A=(v)=>{const t=3;pit(v);if(v>1){lamp(0,[-4.4,1.5,3.0],'#ffb866',34,16);lamp(1,[-4.4,8,3.0],'#ffb866',34,16);lamp(2,[-4.4,15,3.0],'#ffb866',34,16);lamp(3,[1.4,-3.6,2.6],'#ffd9b0',9,7);lamp(4,[-2.4,-1.2,2.2],'#ffcf98',7,6)}SUN.az=v>1?-1.0:-2.0;SUN.el=.6;
 const y=.75,x=-1.12;car(set.c0,x,y,{d:.3,dip:.013,yaw:-.10});driver(set.c0,'shout',{dir:1});car(CARS[1],2.6,9,{d:1});car(CARS[2],-3.0,17,{d:1});smoke(x,y,v>1?'#ffe0cc':'#ffffff');
 him(t,'shock',{x:.46,y:-1.35,p:{lean:.08,tilt:.10,f:[[-112,0],[120,0]],hip:[10,-410]}});look([.50,-4.35,.98],[.03,.4,1.20],42,-.05)};return [
[0,()=>A(1.45)],
[1,()=>{const t=3;pit(2,1);night();lamp(3,[-.9,-3.7,2.5],'#ffdcb0',11,7);const y=.7,x=.98;car(set.c0,x,y,{d:.3,dip:.013,yaw:.10,lit:1});set.c0.hl.forEach(l=>l.visible=false);lamp(4,[x-.1,y-1.7,.8],'#fff2cc',12,8);driver(set.c0,'shock',{dir:-1});car(CARS[1],-3.1,8,{d:1});car(CARS[2],3.4,15,{d:1});
 for(const s of[-1,1])for(let i=0;i<8;i++)puff(x+s*(1.15+.15*i),y+1.5+.5*i,.3+.15*i,.7+.3*i,.34-.03*i,'#c4d4ff',i+s);
 him(t,'worry',{x:-.45,y:-1.30,p:{lean:-.09,tilt:-.10,f:[[-120,0],[112,0]],hip:[-10,-410]}});look([-.50,-4.35,.96],[-.03,.4,1.20],42,.05)}],
[2,()=>A(0)]]}
'''
J='''
const CAPS=['the jets land.','a two.','he lands.'];
function TH(){return [
[0,()=>{const t=3;tod(1.4);board(0);lamp(0,[-4.6,-1.4,2.8],'#ffcf98',7,6);lamp(1,[-1.0,-4.5,3.2],'#ffd9a0',22,14);lamp(3,[-2.4,-.9,2.3],'#ffd9b0',7,6);SUN.az=1.3;SUN.el=.5;
 jet(1,[-1.95,-8.0,JZ+.95],{pitch:.10,bank:-.07});
 off('shock',ps('crouch',{lean:.10,tilt:.10,hip:[-14,-365],f:[[-130,0],[120,0]],k:[-1,1],h:[[-250,-640],[250,-700]]}),{at:[-3.36,-3.4,0]});
 look([-2.95,.05,1.05],[-3.07,-6,1.62],47,.05)}],
[1,()=>{const t=3;tod(1.4);board(0);lamp(0,[-4.9,-3.6,2.8],'#ffc070',12,9);lamp(1,[.5,1,4.5],'#ffd9a0',50,20);lamp(3,[-2.4,-4.4,2.4],'#ffe0b8',8,7);SUN.az=-2.0;SUN.el=.5;
 jet(0,[-1.9,2.4,JZ],{kind:'c',yaw:PI+.35});F.h3.set(ps('hip',{tilt:-.10,lean:.06}),{at:[-2.46,-1.55,0],dir:-1,face:'mad',front:1},t);
 off('smug',ps('hip',{h:[[-150,-640],[330,-1010]],e:[-1.4,1]}),{at:[-3.72,-2.0,0],high:4,prop:(g,H,sp)=>sp('q_s2',H[1][0]+12,H[1][1]-225,1.0,.07)});
 look([-3.0,-6.3,1.15],[-3.13,-1.2,1.42],45,-.03)}],
[2,()=>{const t=3;night(1);lamp(4,[-3,2.6,2.4],'#ffb0a0',7,6);jet(1,[-2.6,-6.5,JZ+1.9],{pitch:.16,bank:.08});slam(t,t-.02,{ready:'mad'});look([-3.3,4.6,1.25],[-3.75,-2,1.95],54,.05)}],
]}
'''
for n,b in(('pit',P),('jet',J)):
    s=open(n+'.js').read();a='SHOTS();window.ready=1';assert s.count(a)==1
    s=s.replace(a,'S=TH();window.ready=1');i=s.index('window.frame=');s=s[:i].rstrip()+b+s[i:]
    assert s.count('post(t)};')==1;s=s.replace('post(t)};','post(t,1);capt(CAPS[i])};')
    s+='''\nfunction capt(s){const g=document.querySelector('canvas').getContext('2d');g.save();g.translate(540,1345);g.font='900 78px LF';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=8;g.shadowOffsetY=5;g.lineWidth=19;g.strokeStyle='#000';if(!window.NOCAP){g.strokeText(s,0,0);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText(s,0,0)}g.restore()}'''
    open('th_'+n+'.js','w').write(s)
r=open('run3.js').read()
r=r.replace("D+'../vo_'+NM","D+'../vo_'+NM.replace('th_','')");open('runth.js','w').write(r)
