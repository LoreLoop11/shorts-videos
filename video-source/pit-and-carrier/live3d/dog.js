// a fluffy golden dog, side on and facing left, drawn fresh every frame: wagging tail, four jointed legs, panting
const K='#291a24',S=Math.sin,C=Math.cos;
function build(d){const p=new Path2D();let x=0,y=0;for(const s of d){if(s[0]=='M'){[,x,y]=s;p.moveTo(x,y)}else if(s[0]=='C'){p.bezierCurveTo(...s.slice(1));x=s[5];y=s[6]}else if(s[0]=='L'){p.lineTo(s[1],s[2]);x=s[1];y=s[2]}else{ // F x y n len skew : a fringe of fur
 const[,X,Y,n,l,k=0]=s,dx=(X-x)/n,dy=(Y-y)/n,m=Math.hypot(dx,dy)||1,nx=dy/m,ny=-dx/m;for(let i=0;i<n;i++){const ax=x+dx*i,ay=y+dy*i,q=l*(.8+.4*Math.abs(S(i*2.3+X))),tx=ax+dx*(.5+k)+nx*q,ty=ay+dy*(.5+k)+ny*q;p.quadraticCurveTo(ax+dx*.1+nx*q*.75,ay+dy*.1+ny*q*.75,tx,ty);p.quadraticCurveTo(ax+dx*.85+nx*q*.35,ay+dy*.85+ny*q*.35,ax+dx,ay+dy)}x=X;y=Y}}p.closePath();return p}
function sh(g,d,c,{w=15,lo='rgba(96,40,10,.55)',hi='rgba(255,240,190,.55)',box=[0,0,0,1],lines=[]}={}){const p=build(d);g.lineJoin=g.lineCap='round';g.strokeStyle=K;g.lineWidth=w*2;g.stroke(p);g.fillStyle=c;g.fill(p);g.save();g.clip(p);const q=g.createLinearGradient(...box);q.addColorStop(0,hi);q.addColorStop(.38,'rgba(255,220,150,0)');q.addColorStop(.62,'rgba(120,50,10,0)');q.addColorStop(1,lo);g.fillStyle=q;g.fillRect(-900,-900,2800,2800);for(const[a,b,e,f,k,col]of lines){g.strokeStyle=col||'rgba(110,55,15,.75)';g.lineWidth=k||5;g.beginPath();g.moveTo(a,b);g.quadraticCurveTo((a+e)/2+(f-b)*.18,(b+f)/2-(e-a)*.18,e,f);g.stroke()}g.restore()}
const G='#e2a043',GD='#b87527',GL='#f6d08a',HL='rgba(255,236,180,.9)';
const paw=(g,x,y,c)=>{sh(g,[['M',x-46,y],['C',x-62,y-34,x-34,y-58,x-2,y-54],['C',x+30,y-52,x+44,y-26,x+38,y]],c,{w:13,box:[x,y-60,x,y+6]});g.strokeStyle=K;g.lineWidth=6;for(const q of[-26,-6]){g.beginPath();g.moveTo(x+q,y-4);g.quadraticCurveTo(x+q-4,y-18,x+q+3,y-28);g.stroke()}};
const fore=(g,x,l,c,cp)=>{g.save();g.translate(0,-l);sh(g,[['M',x-44,560],['C',x-46,650,x-36,720,x-34,800],['L',x+26,800],['C',x+26,740,x+30,720,x+34,690],['F',x+56,560,3,-22,.1]],c,{box:[x-40,560,x+40,820],lines:[[x+10,620,x+4,680],[x+22,650,x+14,712],[x-20,600,x-22,680,5,HL]]});paw(g,x-6,832,cp);g.restore()};
const hind=(g,x,c,cp)=>{sh(g,[['M',x-74,520],['C',x-84,610,x-40,650,x-6,680],['C',x+6,700,x+2,750,x-10,802],['L',x+44,802],['C',x+56,750,x+74,710,x+70,672],['F',x+92,500,4,-22,.1]],c,{box:[x-60,500,x+60,840],lines:[[x+30,560,x+44,640],[x+8,590,x+26,664],[x-34,540,x-26,610,5,HL],[x+40,700,x+34,760]]});paw(g,x+10,832,cp)};
export function drawDog(g,t,ex=0){ // ex 0..1: just heard his name
 const wag=S(t*(11+7*ex))*(.16+.20*ex),br=S(t*9),bob=6*Math.abs(S(t*7))*ex;
 // tail, a big plume
 g.save();g.translate(668,470);g.rotate(wag+.1);sh(g,[['M',-20,34],['C',40,10,80,-50,92,-150],['C',98,-190,112,-214,140,-236],['F',196,-90,4,-34,-.1],['F',96,40,4,-34,-.2],['C',60,66,10,74,-20,60]],G,{box:[60,-220,170,40],lines:[[110,-150,96,-60],[130,-110,104,-20],[150,-150,140,-80,5,HL],[76,-10,30,30]]});g.restore();
 const l1=26*Math.max(0,S(t*8))*ex,l2=26*Math.max(0,-S(t*8))*ex;
 hind(g,590,GD,'#cf9040');fore(g,388,l2,GD,'#cf9040');
 g.save();g.translate(0,-bob*.5);
 hind(g,650,G,GL);fore(g,330,l1+bob*.0,G,GL);
 // body
 sh(g,[['M',300,420],['C',380,384,520,404,640,410],['C',724,420,752,500,716,590],['C',690,620,650,606,620,590],['F',400,622,7,-26,.1],['F',262,560,4,-34,.1],['C',244,500,262,450,300,420]],G,{box:[480,380,500,640],lines:[[430,440,500,452,5,HL],[520,430,600,440,5,HL],[610,470,690,500],[590,510,664,540],[470,500,530,524],[430,540,490,566],[540,560,600,574],[360,480,410,520]]});
 // thigh over the body
 sh(g,[['M',596,560],['C',586,480,650,440,704,470],['C',744,500,748,580,722,640],['C',690,664,626,650,596,560]],G,{w:0,box:[640,440,680,690],lines:[[660,490,700,520,5,HL],[650,560,690,610],[676,540,712,580]]});
 // chest ruff
 sh(g,[['M',214,330],['C',196,420,200,480,226,540],['F',300,640,3,-30,.1],['F',392,530,4,-30,.2],['C',400,450,380,380,350,330]],GL,{box:[290,340,310,650],lo:'rgba(170,90,30,.55)',lines:[[250,430,262,520],[290,440,296,560],[330,430,326,530],[232,400,238,470,5,HL],[310,560,300,610],[262,540,280,590]]});
 // head
 g.translate(276,330);g.rotate(.05+.06*S(t*3.1)-.05*ex);g.translate(-276,-330);const o=.55+.45*br;
 // far ear
 sh(g,[['M',232,176],['C',204,176,196,220,204,262],['L',246,240]],GD,{box:[200,170,240,270]});
 // jaw + tongue
 sh(g,[['M',150,372],['C',150,398+16*o,190,420+18*o,240,408+8*o],['L',262,366]],G,{w:13,box:[190,360,200,440]});g.fillStyle='#6d1024';g.beginPath();g.moveTo(126,366);g.quadraticCurveTo(170,402+16*o,250,370);g.closePath();g.fill();
 sh(g,[['M',150,374],['C',132,410,128,446+16*o,150,462+18*o],['C',176,466+18*o,186,430,188,380]],'#ff7f92',{w:9,lo:'rgba(200,40,80,.5)',hi:'rgba(255,220,225,.5)',box:[150,370,165,480],lines:[[164,384,158,440+14*o,5,'rgba(190,50,80,.8)']]});
 // skull and muzzle
 sh(g,[['M',150,384],['C',104,384,84,356,90,330],['C',96,306,130,298,168,290],['C',178,230,210,176,276,166],['F',350,196,3,-18,.1],['C',396,240,392,330,346,372],['F',262,392,3,-18,.1],['C',226,380,186,388,150,384]],G,{box:[230,170,260,400],lines:[[262,190,292,204,5,HL],[300,196,326,222,5,HL],[330,300,350,340],[300,340,320,368]]});
 // pale muzzle, blaze and brow
 g.fillStyle='rgba(255,232,186,.85)';g.beginPath();g.moveTo(112,336);g.bezierCurveTo(150,318,196,320,214,348);g.bezierCurveTo(206,376,160,378,128,372);g.closePath();g.fill();
 g.strokeStyle=K;g.lineWidth=9;g.beginPath();g.moveTo(100,362);g.quadraticCurveTo(160,384,226,362);g.quadraticCurveTo(244,350,246,336);g.stroke();
 g.fillStyle='rgba(120,60,20,.8)';for(const[x,y]of[[150,346],[170,352],[158,362]]){g.beginPath();g.arc(x,y,4,0,7);g.fill()}
 // nose
 g.fillStyle=K;g.beginPath();g.ellipse(100,322,31,25,-.2,0,7);g.fill();g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.ellipse(92,311,10,5,-.3,0,7);g.fill();
 // eye
 const bl=(t%2.7)<.12;if(bl){g.strokeStyle=K;g.lineWidth=10;g.beginPath();g.moveTo(196,266);g.quadraticCurveTo(218,280,240,264);g.stroke()}else{g.fillStyle=K;g.beginPath();g.ellipse(217,262,21,26,.05,0,7);g.fill();g.fillStyle='#6b3a16';g.beginPath();g.ellipse(214,266,13,16,0,0,7);g.fill();g.fillStyle=K;g.beginPath();g.ellipse(212,264,8,10,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(208,252,8,0,7);g.arc(222,274,4,0,7);g.fill()}
 g.strokeStyle='#8a4f18';g.lineWidth=11;g.beginPath();g.moveTo(192,226-8*ex);g.quadraticCurveTo(214,208-8*ex,240,220-6*ex);g.stroke();
 // near ear flops
 g.save();g.translate(312,196);g.rotate(-.08*S(t*7)*(.4+ex));sh(g,[['M',-28,-6],['C',10,-30,52,-10,66,44],['F',60,168,4,-20,.1],['C',26,190,-8,160,-14,110],['C',-18,70,-40,30,-28,-6]],GD,{box:[0,-20,40,190],lines:[[10,20,20,90,5,'rgba(255,214,140,.8)'],[34,30,42,110],[14,110,26,156],[46,90,40,150]]});g.restore();
 // team collar and tag
 g.restore();g.lineCap='round';g.strokeStyle=K;g.lineWidth=44;g.beginPath();g.moveTo(222,424);g.quadraticCurveTo(290,470,372,410);g.stroke();g.strokeStyle='#e02634';g.lineWidth=25;g.stroke();g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=5;g.beginPath();g.moveTo(232,421);g.quadraticCurveTo(290,456,350,418);g.stroke();
 const sw=5*S(t*8);g.fillStyle=K;g.beginPath();g.arc(286+sw,478,27,0,7);g.fill();g.fillStyle='#ffc42e';g.beginPath();g.arc(286+sw,478,17,0,7);g.fill();g.fillStyle='#fff2b8';g.beginPath();g.arc(281+sw,472,5,0,7);g.fill()}
