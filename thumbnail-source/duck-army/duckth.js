const SAL={L:A.hip,R:[[270,-930],[205,-1190]],front:1};
const vg=(a=.3,c='20,10,45')=>{S0();const q=g.createRadialGradient(540,900,640,540,960,1250);q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(1,`rgba(${c},${a})`);g.fillStyle=q;g.fillRect(0,0,1080,1920)};
const nbs=(k=1)=>{man('nb2','laugh',520,1010,.33*k,{ns:1,L:[[-250,-760],[-60,-600]],R:[[250,-860],[330,-1010]],front:1});man('nb1','laugh',690,1015,.33*k,{ns:1,flip:1,r:.06,L:A.hip,R:[[250,-860],[380,-960]],front:1})};
const TH=[
['like soldiers',()=>{cam(0,0,0);plate('farm');nbs();plate('farmfg');
 for(let r=0;r<6;r++)for(let c=0;c<3;c++){const z=1/(1+(5-r)*.3),y=1010+(1500-1010)*(z-.4)/.6;const x=560+(1-z)*-10+c*230*z;dk('q_ducks',x+60*z,y,.6*z,-1)}
 man('farm','flat',255,1560,.7,{...SAL});dk('q_dkts',610,1815,.62,-1,0);vg(.3)}]
];
window.thumb7=(v,c)=>{T=0;NT=0;S0();g.globalAlpha=1;g.clearRect(0,0,1080,1920);TH[v][1]();S0();if(!c)return;g.font='900 70px LF';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=7;g.shadowOffsetY=5;g.lineWidth=17;g.strokeStyle='#000';g.strokeText(TH[v][0],540,1345);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText(TH[v][0],540,1345)};
