const L=(p,a,c,o=1)=>`<path d="${O(p)}" stroke="${c}" stroke-width="${a}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="${o}"/>`;
function sky(){let s=`<radialGradient id="mg"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".55"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></radialGradient><circle cx="700" cy="215" r="330" fill="url(#mg)"/>`+sh(head(700,215,92),'#fff6d2',{w:7,ox:4,oy:4,shade:'#8a86c0',so:.5,b:18,hx:-20,hy:-16,rim:0,inner:`<circle cx="672" cy="190" r="17" fill="#e6dcb8"/><circle cx="726" cy="236" r="23" fill="#e6dcb8"/><circle cx="718" cy="170" r="10" fill="#e6dcb8"/>`});
 for(let i=0;i<26;i++){const x=(i*389+60)%1080,y=(i*157)%560;if(Math.hypot(x-700,y-215)>130&&x>300&&x<800)s+=`<circle cx="${x}" cy="${y}" r="${1.6+i%3}" fill="#fff" opacity=".8"/>`}return s}
function snow(n,a,b,o,k){return `<g opacity="${o}">`+[...Array(n)].map((_,i)=>[(i*397+k*71)%1080,(i*617+k*133)%1920]).map((p,i)=>k>1&&((p[0]>90&&p[0]<660&&p[1]>480&&p[1]<1450)||(p[0]>640&&p[1]>850&&p[1]<1330))?'':`<circle cx="${(i*397+k*71)%1080}" cy="${(i*617+k*133)%1920}" r="${a+(i*7%5)/4*(b-a)}" fill="#fff"/>`).join('')+'</g>'}
function draw(){let s=snow(60,2,4,.7,1);
// ---------- man in rowboat, dragged toward the broken dam ----------
{const x=850,y=1015,r=112,B=1262;let g='';
 // wake streaming the wrong way
 g+=`<path d="${C([[618,1300],[700,1262],[1000,1262],[1100,1310],[1000,1350],[700,1348]])}" fill="#0d2c38" opacity=".55" style="filter:blur(12px)"/>`;
 const boatBack=C([[628,1168],[850,1150],[1062,1168],[1010,1214],[850,1226],[690,1214]]);g+=sh(boatBack,'#6b3d28',{w:9,ox:5,oy:4,b:16,so:.6,shade:'#24121c',rim:0});
 g+=sh(body(x,y+82,72,190),'#c94f3d',{w:9,ox:5,oy:4,b:18,hx:-20,hy:-14,inner:[0,1,2,3].map(i=>`<path d="M${x-90} ${y+118+i*34}H${x+90}" stroke="#f3e3c8" stroke-width="13"/>`).join('')+L([[x-40,y+80],[x-44,y+260]],13,'#3a4a78')+L([[x+40,y+80],[x+44,y+260]],13,'#3a4a78')});
 g+=sh(head(x,y,r),'#fffef9',{w:10,ox:6,oy:5,b:22,hx:-26,hy:-20,inner:`<ellipse cx="${x-60}" cy="${y+42}" rx="28" ry="17" fill="#ff9d9d" opacity=".4" style="filter:blur(8px)"/><ellipse cx="${x+74}" cy="${y+42}" rx="28" ry="17" fill="#ff9d9d" opacity=".4" style="filter:blur(8px)"/>`});
 // flat cap
 g+=sh(C([[x-118,y-46],[x-116,y-96],[x-60,y-136],[x+22,y-142],[x+94,y-112],[x+122,y-54],[x+60,y-68],[x-30,y-70]]),'#5f7fb0',{w:9,ox:5,oy:4,b:14,hx:-14,hy:-12,shade:'#1c2448',so:.65,rim:0,inner:L([[x-90,y-92],[x-34,y-122],[x+26,y-126]],6,'#a9c4ea',.9)+L([[x+6,y-140],[x+30,y-104],[x+34,y-64]],5,'#3a5080')});
 g+=sh(C([[x-134,y-44],[x-70,y-72],[x+20,y-74],[x+44,y-58],[x-20,y-48],[x-90,y-30]]),'#46639a',{w:8,ox:4,oy:4,b:8,hx:-8,hy:-8,rim:0});
 for(const q of[-1,1])g+=`<circle cx="${x-6+q*42}" cy="${y-8}" r="33" fill="#fff" stroke="${K}" stroke-width="8"/><circle cx="${x-6+q*42-3}" cy="${y-6}" r="8" fill="${K}"/>`;
 const m=C([[x-34,y+44],[x-6,y+36],[x+24,y+44],[x+28,y+74],[x-4,y+92],[x-36,y+74]]);g+=`<path d="${m}" fill="#4d1020" stroke="${K}" stroke-width="9"/><path d="M${x-26} ${y+47}Q${x-4} ${y+40} ${x+18} ${y+47}L${x+14} ${y+56}H${x-24}Z" fill="#fff"/><ellipse cx="${x-4}" cy="${y+80}" rx="18" ry="8" fill="#ff7484"/>`;
 // boat hull front
 const hull=C([[600,1150],[640,1178],[740,1198],[860,1204],[980,1196],[1066,1174],[1098,1148],[1080,1236],[1016,1304],[850,1318],[690,1304],[624,1240]]);
 g+=sh(hull,'#b9763f',{w:11,ox:6,oy:6,b:24,shade:'#3a1a2a',so:.6,hx:-20,hy:-26,rim:0,inner:L([[600,1206],[740,1240],[860,1246],[980,1240],[1100,1202]],6,'#7a4526')+L([[620,1252],[740,1278],[860,1284],[980,1278],[1090,1246]],6,'#7a4526')+L([[640,1192],[740,1212],[860,1218],[980,1210],[1070,1186]],7,'#e8ab6c')});
 // oars flung up + arms
 const oar=(a,b,w)=>{const dx=b[0]-a[0],dy=b[1]-a[1],m=Math.hypot(dx,dy),u=[dx/m,dy/m],n=[-u[1],u[0]],e=(t,k)=>[a[0]+dx*t+n[0]*k,a[1]+dy*t+n[1]*k];return L([a,b],20,K)+L([a,b],9,'#dca765')+sh(C([e(.96,9),e(1.05,w),e(1.38,w),e(1.45,0),e(1.38,-w),e(1.05,-w),e(.96,-9)]),'#e9b878',{w:7,ox:4,oy:4,b:8,hx:-8,hy:-8,rim:0})};
 g+=oar([1012,1172],[1010,960],20)+oar([700,1170],[678,960],20);
 g+=L([[x+62,y+112],[x+126,y+142],[1012,y+74]],19,K)+ball(1012,y+72,25)+L([[x-62,y+112],[x-124,y+146],[694,y+80]],19,K)+ball(692,y+78,25);
 // splash along waterline
 g+=[[612,1300,26],[652,1318,34],[706,1326,26],[762,1332,30],[826,1334,24],[884,1334,31],[944,1328,26],[1000,1322,34],[1052,1306,27],[1084,1290,18]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="${q[2]}" fill="${K}"/>`).join('')+[[612,1300,26],[652,1318,34],[706,1326,26],[762,1332,30],[826,1334,24],[884,1334,31],[944,1328,26],[1000,1322,34],[1052,1306,27],[1084,1290,18]].map(q=>`<circle cx="${q[0]-1}" cy="${q[1]-1}" r="${q[2]-7}" fill="#effff0"/>`).join('')+`<path d="M596 1306Q850 1366 1096 1296Q1070 1346 850 1362Q640 1352 596 1306Z" fill="#effff0"/>`+L([[640,1352],[850,1378],[1060,1346]],7,'#2f8673');
 for(const d of[[598,1236,11],[580,1196,7],[1062,1090,9],[640,1108,8],[760,1140,0]])if(d[2])g+=`<circle cx="${d[0]}" cy="${d[1]}" r="${d[2]}" fill="#dcfff0" stroke="${K}" stroke-width="5"/>`;
 s+=`<g transform="translate(838 1262) scale(.88) rotate(5) translate(-850 -1250)">${g}</g>`}
s+=snow(26,3,6,.8,3);
// ---------- direction sign, corrected in red paint ----------
{const arrow=(x,y,d,c,o)=>`<path d="M${x-d*92} ${y-15}H${x+d*26}V${y-46}L${x+d*96} ${y}L${x+d*26} ${y+46}V${y+15}H${x-d*92}Z" fill="${c}" ${o}/>`;let g=`<ellipse cx="868" cy="1836" rx="110" ry="16" fill="#140a20" opacity=".55" style="filter:blur(7px)"/>`+sh('M842 1560H894V1838H842Z','#7a4c32',{w:9,ox:5,oy:4,b:10,hx:-10,hy:-6,so:.6,shade:'#24121c',rim:0});
 g+=sh('M716 1478L1012 1466L1022 1700L724 1708Z','#d9a468',{w:12,ox:7,oy:7,b:20,hx:-18,hy:-16,so:.5,shade:'#4a2436',rim:0,inner:L([[720,1552],[860,1546],[1016,1544]],5,'#9a6238')+L([[722,1630],[860,1628],[1020,1622]],5,'#9a6238')+L([[760,1506],[830,1502]],3,'#b87c48')+L([[920,1668],[990,1664]],3,'#b87c48')+arrow(868,1553,1,'#3a2a38','opacity=".82"')});
 g+=L([[786,1512],[868,1553],[950,1594]],17,'#d3202c')+L([[952,1510],[866,1552],[784,1592]],17,'#d3202c')+arrow(868,1652,-1,'#d3202c','stroke="#d3202c" stroke-width="8" stroke-linejoin="round"')+L([[912,1664],[914,1696]],7,'#d3202c')+L([[934,1658],[935,1682]],6,'#d3202c');
 g+=[[738,1498],[992,1488],[1000,1682],[744,1690]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="6" fill="${K}"/>`).join('')+sh(C([[708,1484],[752,1456],[830,1462],[900,1448],[976,1454],[1022,1472],[940,1484],[850,1480],[770,1492]]),'#f4f8ff',{w:7,ox:3,oy:3,b:7,hx:-6,hy:-8,rim:0});
 s+=`<g transform="rotate(2 868 1830)">${g}</g>`}
// ---------- hero ----------
{const x=372,F=1832,r=236,y=690;let g='';
 g+=`<ellipse cx="${x}" cy="${F+8}" rx="215" ry="26" fill="#140a20" opacity=".55" style="filter:blur(9px)"/>`;
 g+=limb([[x-64,F-450],[x-74,F-220],[x-68,F-6]],37)+limb([[x+64,F-450],[x+78,F-220],[x+72,F-6]],37)+limb([[x-68,F-6],[x-130,F+4]],38)+limb([[x+72,F-6],[x+136,F+4]],38);
 // shovel, planted
 const X0=104;g+=L([[X0,1000],[X0+4,1640]],34,K)+L([[X0,1000],[X0+4,1640]],19,'#c98a4a')+L([[X0-4,1010],[X0,1630]],5,'#f0c088')+L([[X0-44,1000],[X0+44,1000]],34,K)+L([[X0-44,1000],[X0+44,1000]],19,'#c98a4a');
 g+=sh('M'+D([[X0-58,1626],[X0+66,1626],[X0+64,1770],[X0+4,1850],[X0-56,1770]]).slice(1),'#aebbd2',{w:11,ox:6,oy:6,b:16,shade:'#38406a',so:.6,hx:-16,hy:-12,inner:L([[X0+4,1650],[X0+4,1760]],8,'#7d89a8')+`<path d="M${X0-70} 1760Q${X0+4} 1720 ${X0+80} 1764V1870H${X0-70}Z" fill="#5a3626"/>`});
 g+=limb([[x-130,964],[x-236,1080],[X0+40,1196]],37);
 // frock coat
 const by=900,bw=172,bh=520,Xx=a=>x+a*bw,Yy=a=>by+a*bh,PL=(p,f,w=7)=>`<path d="${D(p.map(q=>[Xx(q[0]),Yy(q[1])]))}" fill="${f}" stroke="${K}" stroke-width="${w}" stroke-linejoin="round"/>`;
 g+=sh(body(x,by,bw,bh),'#7c2f52',{w:14,ox:8,oy:7,b:32,shade:'#1c0c2c',so:.6,inner:PL([[-.5,-.1],[.5,-.1],[.3,.74],[0,.84],[-.3,.74]],'#e6a92e')+PL([[-.36,-.1],[.36,-.1],[.02,.32]],'#fff')
  +[.42,.54,.66].map(q=>`<circle cx="${Xx(0)}" cy="${Yy(q)}" r="9" fill="#fff3c0" stroke="${K}" stroke-width="5"/>`).join('')
  +PL([[-.44,-.1],[-.9,.06],[-.66,.26],[-.76,.32],[-.26,.74],[-.3,.34]],'#93406a')+PL([[.44,-.1],[.9,.06],[.68,.26],[.78,.32],[.26,.74],[.3,.34]],'#85375f')
  +L([[Xx(-.27),Yy(.72)],[Xx(-.34),Yy(1.02)]],8,K)+L([[Xx(.27),Yy(.72)],[Xx(.34),Yy(1.02)]],8,K)
  +`<ellipse cx="${x}" cy="${by+4}" rx="190" ry="58" fill="#1c0c2c" opacity=".5" style="filter:blur(14px)"/>`});
 g+=sh(C([[x-8,by+52],[x-74,by+22],[x-80,by+92],[x-10,by+66],[x+64,by+94],[x+60,by+22],[x+2,by+50]]),'#d3343f',{w:7,ox:4,oy:4,b:9,hx:-9,hy:-9,rim:0})+sh(head(x-4,by+58,17),'#e9525c',{w:5,ox:2,oy:2,b:5,hx:-5,hy:-5,rim:0});
 g+=ball(X0+20,1200,43)+L([[X0-14,1184],[X0-26,1202]],22,K);
 // head
 const ex=x+30,ey=y+24;
 g+=sh(head(x,y,r),'#fffefa',{w:15,ox:9,oy:8,b:38,hx:-46,hy:-34,inner:`<ellipse cx="${x-116}" cy="${y+96}" rx="52" ry="30" fill="#ff8d8d" opacity=".42" style="filter:blur(14px)"/><ellipse cx="${x+172}" cy="${y+86}" rx="46" ry="30" fill="#ff8d8d" opacity=".42" style="filter:blur(14px)"/><ellipse cx="${x-250}" cy="${y}" rx="70" ry="190" fill="#ffb648" opacity=".35" style="filter:blur(30px)"/>`});
 // sideburns
 for(const q of[-1,1])g+=sh(C([[x+q*206,y-110],[x+q*250,y-60],[x+q*252,y+40],[x+q*226,y+112],[x+q*190,y+128],[x+q*206,y+56],[x+q*196,y-10],[x+q*184,y-70]]),'#a8a3b6',{w:10,ox:5,oy:5,shade:'#3a3058',so:.6,b:14,hx:-12,hy:-12,rim:0,inner:L([[x+q*226,y-50],[x+q*232,y+30],[x+q*212,y+92]],5,'#dcd8e6')});
 // top hat
 const hat='M'+D(sam([[x-186,y-150],[x-196,y-300],[x-214,y-470],[x-120,y-500],[x+20,y-508],[x+150,y-498],[x+232,y-466],[x+206,y-300],[x+192,y-150],[x+100,y-122],[x,y-114],[x-100,y-124]],1)).slice(1);
 g+=sh(hat,'#3b3560',{w:14,ox:8,oy:6,shade:'#0c0820',so:.8,b:30,hx:-40,hy:-20,rim:0,inner:`<path d="${O([[x-230,y-222],[x-100,y-190],[x,y-184],[x+100,y-190],[x+230,y-222]])}" stroke="${K}" stroke-width="82" fill="none"/><path d="${O([[x-230,y-222],[x-100,y-190],[x,y-184],[x+100,y-190],[x+230,y-222]])}" stroke="#c8323f" stroke-width="66" fill="none"/>`+br([[x-160,y-450],[x-150,y-360],[x-140,y-270]],6,24,6,'#8a84c0')+br([[x-112,y-462],[x-104,y-390],[x-100,y-330]],3,9,3,'#8a84c0')+L([[x-150,y-226],[x-90,y-212]],8,'#ff8a8a')});
 g+=sh(C([[x-300,y-150],[x-250,y-186],[x-150,y-158],[x,y-144],[x+150,y-158],[x+254,y-186],[x+304,y-150],[x+236,y-102],[x+110,y-80],[x,y-74],[x-110,y-80],[x-234,y-102]]),'#443d70',{w:13,ox:7,oy:7,shade:'#0c0820',so:.75,b:14,hx:-10,hy:-16,rim:0,inner:br([[x-262,y-150],[x-150,y-124],[x-20,y-114]],4,10,3,'#8a84c0')});
 // snow on brim
 g+=[[x-250,y-184,60,15],[x+244,y-184,52,14]].map(q=>sh(C([[q[0]-q[2],q[1]+10],[q[0]-q[2]*.5,q[1]-q[3]],[q[0]+q[2]*.4,q[1]-q[3]*.8],[q[0]+q[2],q[1]+10],[q[0],q[1]+16]]),'#f4f8ff',{w:5,ox:2,oy:2,b:5,hx:-4,hy:-6,rim:0})).join('');
 // eyes: smug, sliding toward the boat
 for(const q of[-1,1]){const cx=ex+q*82;g+=`<clipPath id="e${q+1}"><path d="M${cx-46} ${ey-10}H${cx+48}C${cx+46} ${ey+30} ${cx+24} ${ey+46} ${cx} ${ey+46}C${cx-24} ${ey+46} ${cx-46} ${ey+30} ${cx-46} ${ey-10}Z"/></clipPath><g clip-path="url(#e${q+1})"><rect x="${cx-60}" y="${ey-20}" width="120" height="80" fill="#fff"/><ellipse cx="${cx+18}" cy="${ey+12}" rx="21" ry="27" fill="${K}"/><ellipse cx="${cx+25}" cy="${ey+6}" rx="6" ry="8" fill="#fff"/></g><path d="M${cx-46} ${ey-10}C${cx-46} ${ey+30} ${cx-24} ${ey+46} ${cx} ${ey+46}C${cx+24} ${ey+46} ${cx+46} ${ey+30} ${cx+48} ${ey-10}" fill="none" stroke="${K}" stroke-width="8"/>`+br([[cx-56,ey-6],[cx,ey-14],[cx+58,ey-8]],11,19,11)}
 g+=br([[ex-138,ey-44],[ex-92,ey-62],[ex-42,ey-48]],11,25,15)+br([[ex+40,ey-58],[ex+88,ey-76],[ex+138,ey-58]],14,25,10);
 // smirk with a finger across it
 g+=br([[ex-72,ey+112],[ex-16,ey+140],[ex+62,ey+120],[ex+86,ey+92]],8,16,8)+br([[ex-84,ey+120],[ex-72,ey+112],[ex-64,ey+98]],4,10,4)+br([[ex+74,ey+82],[ex+88,ey+92],[ex+102,ey+94]],4,9,4);
 g+=limb([[x+134,966],[x+206,1072],[x+190,1020],[ex+30,958]].slice(0,2).concat([[x+160,1040],[ex+34,968]]),37);
 const fx=ex+12;g+=`<path d="M${fx} 946V${ey+92}" stroke="${K}" stroke-width="32" stroke-linecap="round"/><path d="M${fx-8} 930V${ey+94}" stroke="#a899a8" stroke-width="5" stroke-linecap="round" opacity=".8"/>`+ball(fx+10,958,43)+L([[fx+30,930],[fx+48,942]],20,K);
 s+=g}
s+=snow(12,6,10,.85,9);return s}
