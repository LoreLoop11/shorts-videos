const vgn=(a,c='30,6,30')=>{S0();const q=g.createRadialGradient(540,900,520,540,960,1250);q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(1,`rgba(${c},${a})`);g.fillStyle=q;g.fillRect(0,0,1080,1920)};
const TH=[
['his feet',()=>{T=.62;cam(0,0,0);plate('hill');hot(.5,850);wall(1080,900);embers(46);burn(560,1560,400,125);ring(560,1560,400,125,190,16,'b');
 man('fr','shock',150,1330,.4,{L:UP,R:UPR,front:1,legs:run(4.25,130,110),r:-.08});man('fc','shout',925,1350,.42,{L:UP,R:UPR,front:1,legs:run(4.25,130,110),r:.08});
 ff('smug',540,1580,.66,{...mtc(1.15)});ring(560,1560,400,125,190,16,'f',3);rb('q_rabw',900,1740,.42,{fl:1});vgn(.42)}],
['one more',()=>{T=.9;cam(0,0,0);plate('hill');hot(.5,850);wall(1100,1000);embers(46);at();feyes(690,500,1.35,-.6,.9,{mad:1});fmouth(690,715,1.4,.6);
 ff('ocalm',330,1590,.62,{...mtc(1.1)});burn(330,1600,250,80);ring(330,1600,250,80,130,12,'b');ff('ocalm',330,1590,.62,{...mtc(1.1)});ring(330,1600,250,80,130,12,'f',3);
 man('fc','shock',850,1560,.5,{L:UP,R:UPR,front:1,legs:run(4.25,130,110),r:.07});rb('q_rabw',620,1720,.4);vgn(.42)}],
['lie down',()=>{T=1.3;cam(0,0,0);plate('hill');hot(.5,850);wall(1130,1080);embers(46);burn(540,1590,560,190);ring(540,1590,560,190,130,20,'b');lie('ff','kind',930,1640,.5);rb('q_rabf',300,1500,.44);
 man('fr','shock',560,1430,.36,{L:UP,R:UPR,front:1});man('fc','shock',860,1450,.4,{L:UP,R:UPR,front:1});ring(540,1590,560,190,110,20,'f',3);vgn(.42)}]];
window.thumb7=(v,c)=>{NT=0;S0();g.globalAlpha=1;g.clearRect(0,0,1080,1920);TH[v][1]();S0();g.globalAlpha=1;if(!c)return;g.font='900 78px LF';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=8;g.shadowOffsetY=6;g.lineWidth=18;g.strokeStyle='#000';g.strokeText(TH[v][0],540,1345);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText(TH[v][0],540,1345)};
