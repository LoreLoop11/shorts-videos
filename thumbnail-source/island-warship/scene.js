const L=(p,a,c,o=1)=>`<path d="${O(p)}" stroke="${c}" stroke-width="${a}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="${o}"/>`;
// palm leaf from (x,y), length l, angle r (deg), droops with d
function leaf(x,y,l,r,d=.35,c='#4fa83f',w=.34){const n=11,sp=[];for(let i=0;i<=16;i++){const t=i/16;sp.push([l*t,d*l*t*t])}
 const at=t=>[l*t,d*l*t*t],bl=(t,q)=>{const p=at(t),a=Math.atan2(2*d*t,1)+q*(1.02-.55*t),m=l*w*(.55+.75*Math.sin(Math.PI*Math.min(1,t*.8+.12)))*(t>.9?.7:1),u=[Math.cos(a),Math.sin(a)],v=[-u[1],u[0]],e=(k,o)=>[p[0]+u[0]*m*k+v[0]*o*l*.03+0,p[1]+u[1]*m*k+v[1]*o*l*.03+(k*k*m*.16)];return D([p,e(.25,1),e(.6,.95),e(1,0),e(.6,-.95),e(.25,-1)])};
 let U='',W='';for(let i=1;i<=n;i++){const t=i/n*.94+.03;U+=bl(t,-1);W+=bl(t,1)}const all=U+W;
 return `<g transform="translate(${x} ${y}) rotate(${r})"><path d="${all}" fill="${K}" stroke="${K}" stroke-width="17" stroke-linejoin="round" transform="translate(3 3)"/>${L(sp,24,K)}<path d="${W}" fill="${c}" style="filter:brightness(.74)"/><path d="${U}" fill="${c}"/>${L(sp,9,'#b7e077')}</g>`}
const drop=(x,y,s,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${sh('M0-70Q58 14 58 46A58 58 0 0 1-58 46Q-58 14 0-70Z','#8fd8f5',{w:10,b:12,shade:'#2f7fc0',rim:0})}</g>`;
const eye=(cx,ey,o)=>{const i='y'+id++,{px=0,py=12,lid=-10,s=1}=o;return `<g transform="translate(${cx} ${ey}) scale(${s})"><clipPath id="${i}"><path d="M-46 ${lid}H48C46 30 24 46 0 46C-24 46-46 30-46 ${lid}Z"/></clipPath><g clip-path="url(#${i})"><rect x="-60" y="-60" width="120" height="120" fill="#fff"/><ellipse cx="${px}" cy="${py}" rx="21" ry="27" fill="${K}"/><ellipse cx="${px+7}" cy="${py-7}" rx="6" ry="8" fill="#fff"/></g><path d="M-46 ${lid}C-46 30-24 46 0 46C24 46 46 30 48 ${lid}" fill="none" stroke="${K}" stroke-width="8"/>${br([[-56,lid+4],[0,lid-4],[58,lid+2]],11,19,11)}</g>`};
const wide=(cx,ey,px,py,r=48)=>`<circle cx="${cx}" cy="${ey}" r="${r}" fill="#fff" stroke="${K}" stroke-width="10"/><circle cx="${cx+px}" cy="${ey+py}" r="13" fill="${K}"/>`;
// ---- captain, head centre 0,0, radius 236 ----
function capBody(){const x=0,by=210,bw=172,bh=520,X=a=>x+a*bw,Y=a=>by+a*bh,PL=(p,f,w=7)=>`<path d="${D(p.map(q=>[X(q[0]),Y(q[1])]))}" fill="${f}" stroke="${K}" stroke-width="${w}" stroke-linejoin="round"/>`;
 return sh(body(x,by,bw,bh),'#2f4c94',{w:14,ox:8,oy:7,b:32,shade:'#0e0c30',so:.6,inner:PL([[-.4,-.1],[.4,-.1],[0,.36]],'#fff')+PL([[-.09,.08],[.09,.08],[.13,.27],[0,.36],[-.13,.27]],'#1f1a2c')+PL([[-.4,-.1],[-.84,.08],[-.56,.24],[-.62,.31],[0,.52],[.02,.38]],'#3d5dab')+PL([[.4,-.1],[.84,.08],[.6,.24],[.66,.31],[.08,.56],[0,.38]],'#385599')
 +L([[X(.06),Y(.54)],[X(.09),Y(1.02)]],8,K)+[[-.36,.52],[-.38,.67],[-.38,.82],[.46,.52],[.48,.67],[.48,.82]].map(q=>`<circle cx="${X(q[0])}" cy="${Y(q[1])}" r="16" fill="#ffc93a" stroke="${K}" stroke-width="7"/><circle cx="${X(q[0])-4}" cy="${Y(q[1])-5}" r="4.5" fill="#fff3b8"/>`).join('')+`<ellipse cx="0" cy="${by+4}" rx="190" ry="58" fill="#0e0c30" opacity=".5" style="filter:blur(14px)"/>`})}
function capHead(f){const r=236,x=0,y=0;let g=sh(head(0,0,r),'#fffefa',{w:15,ox:9,oy:8,b:38,hx:-46,hy:-34,inner:`<ellipse cx="-126" cy="78" rx="50" ry="30" fill="#ff8d8d" opacity=".45" style="filter:blur(14px)"/><ellipse cx="168" cy="72" rx="46" ry="30" fill="#ff8d8d" opacity=".45" style="filter:blur(14px)"/>`});
 // beard hugging the jaw, then side hair
 g+=sh(C([[-238,-40],[-206,-30],[-196,60],[-150,136],[-70,168],[20,176],[110,166],[176,130],[206,56],[212,-30],[240,-40],[250,60],[214,176],[120,256],[10,282],[-104,258],[-206,178],[-248,60]]),'#d8913c',{w:12,ox:7,oy:7,b:22,shade:'#5a2440',so:.5,hx:-20,hy:-20,rim:0,inner:L([[-214,70],[-170,160],[-90,216]],6,'#f3bd6c')+L([[-60,206],[-40,250]],6,'#a9652a')+L([[30,214],[32,262]],6,'#a9652a')+L([[116,204],[104,246]],6,'#a9652a')});
 g+=f;
 // white peaked cap
 g+=sh(C([[-212,-126],[-268,-206],[-262,-286],[-150,-344],[10,-364],[170,-342],[272,-282],[270,-204],[214,-126],[100,-100],[0,-94],[-100,-102]]),'#fdfdff',{w:14,ox:8,oy:6,b:28,shade:'#5a5a9a',so:.55,hx:-34,hy:-20,rim:0,inner:L([[-228,-236],[-120,-204],[0,-196],[130,-206],[240,-238]],7,'#a9a8cc')+`<path d="${O([[-250,-176],[-110,-142],[0,-134],[110,-142],[250,-178]])}" stroke="${K}" stroke-width="84" fill="none"/><path d="${O([[-250,-176],[-110,-142],[0,-134],[110,-142],[250,-178]])}" stroke="#26305e" stroke-width="68" fill="none"/>`+L([[-190,-172],[-120,-156]],8,'#6d7cc0')});
 g+=sh(C([[8,-232],[52,-214],[58,-170],[8,-126],[-42,-170],[-36,-214]]),'#ffc93a',{w:9,ox:4,oy:4,b:9,shade:'#9a4a20',so:.5,hx:-9,hy:-9,rim:0})+L([[8,-206],[8,-150]],8,K)+L([[-14,-192],[30,-192]],7,K)+L([[-20,-168],[8,-148],[36,-168]],8,K);
 g+=sh(C([[-190,-112],[-100,-96],[10,-90],[120,-96],[196,-114],[206,-86],[120,-44],[10,-32],[-100,-44],[-196,-84]]),'#1f2036',{w:12,ox:7,oy:6,b:10,hx:-8,hy:-12,rim:0,inner:br([[-160,-88],[-80,-70],[10,-64]],4,11,3,'#8d93c8')});return g}
const legs=()=>limb([[-64,692],[-74,922],[-68,1136]],37)+limb([[64,692],[78,922],[72,1136]],37)+limb([[-68,1136],[-130,1146]],38)+limb([[72,1136],[136,1146]],38);
const G=(x,y,s,r,g)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${g}</g>`;
const flat=(y=120)=>br([[-54,y],[20,y-7],[96,y+3]],9,17,9);
const smirk=()=>br([[-46,106],[14,134],[88,112],[112,82]],8,16,8)+br([[98,72],[114,82],[128,84]],4,9,4);
const brow=(a,b)=>br([[-104,14+a],[-56,-8+a],[-6,8+a]],11,24,14)+br([[72,8+b],[124,-10+b],[172,12+b]],14,24,10);
// ---- plane: side view, nose right ----
function plane(s,o={}){let g='';const fu=C([[-470,-40],[-300,-74],[-60,-104],[170,-96],[330,-70],[392,0],[330,74],[150,104],[-120,84],[-330,34],[-476,6]]);
 g+=sh(C([[-486,-26],[-540,-190],[-470,-206],[-360,-66],[-400,-20]]),'#6f7f4a',{w:14,ox:8,oy:7,b:20,shade:'#22203a',rim:0,inner:`<path d="M-580-230H-440V-150H-580Z" fill="#e8b93a"/>`});
 g+=sh(fu,'#8a9a5a',{w:15,ox:9,oy:8,b:34,shade:'#22203a',so:.6,inner:`<path d="M-520 30Q-100 84 420 30V160H-520Z" fill="#c9cfae"/>`+[[-300,-30,70],[-90,-50,90],[-190,10,60]].map(q=>`<ellipse cx="${q[0]}" cy="${q[1]}" rx="${q[2]}" ry="26" fill="#6b7a44"/>`).join('')+L([[190,-110],[204,0],[188,110]],7,'#4b5632')+L([[-340,-66],[-346,30]],6,'#4b5632')+L([[-20,-104],[-16,92]],6,'#4b5632')+L([[-430,-46],[-200,-82],[60,-98]],7,'#c3d08c')});
 g+=sh(C([[324,-78],[400,-52],[420,0],[400,54],[324,80],[306,0]]),'#c8323f',{w:13,ox:7,oy:7,b:14,shade:'#3a1030',rim:0});
 g+=`<ellipse cx="428" cy="0" rx="26" ry="250" fill="#fff" opacity=".45" stroke="${K}" stroke-width="6" stroke-opacity=".45"/>`+L([[430,-236],[424,0],[430,236]],22,K)+L([[430,-230],[425,0]],9,'#a87a4a')+sh(head(432,0,36),'#ffc93a',{w:11,ox:4,oy:4,b:10,hx:-10,hy:-10,rim:0});return g}
const wing=()=>sh(C([[60,30],[200,16],[260,60],[-30,330],[-190,380],[-200,320],[-90,120]]),'#7d8d50',{w:15,ox:9,oy:9,b:26,shade:'#1c1a34',so:.6,inner:L([[180,60],[-60,290],[-170,350]],8,'#c3d08c')+`<path d="M-230 300L-60 230L-60 420H-260Z" fill="#e8b93a"/>`});
const A=()=>{let s='';
 s+=G(792,268,.5,9,plane()+`<g transform="translate(-30 -96)">${sh(C([[-110,10],[-70,-84],[30,-96],[110,-30],[130,10]]),'#bfe6fa',{w:12,ox:6,oy:5,b:14,shade:'#3a5a9a',rim:0,inner:`<circle cx="10" cy="-20" r="50" fill="#fffefa" stroke="${K}" stroke-width="10"/><circle cx="28" cy="-14" r="8" fill="${K}"/><path d="M-46-24Q10-96 66-24Z" fill="#7a4a2c" stroke="${K}" stroke-width="8"/>`+L([[-60,-60],[-84,-6]],10,'#fff',.8)})}</g>`+wing());
 const g=`<ellipse cx="0" cy="1152" rx="225" ry="26" fill="#3a1a20" opacity=".5" style="filter:blur(9px)"/>`+legs()+leaf(-180,-560+300,10,0)+capBody()
 +leaf(-318,50,300,-150,-.5,'#3f9a3a')+leaf(-318,50,320,-116,-.3,'#4fa83f')+leaf(-318,50,280,-80,.35,'#6cbc48')+leaf(322,40,250,-58,.3,'#4fa83f')+leaf(322,40,250,-100,-.35,'#6cbc48')
 +L([[-338,40],[-318,300]],30,K)+L([[-338,40],[-318,300]],15,'#a87c50')+L([[346,30],[320,300]],30,K)+L([[346,30],[320,300]],15,'#a87c50')
 +limb([[-134,276],[-250,300],[-326,164]],37)+limb([[134,276],[254,300],[334,160]],37)+ball(-328,160,44)+ball(334,156,44)
 +leaf(-40,-300,330,-164,-.45,'#3f9a3a')+leaf(50,-300,330,-16,.45,'#3f9a3a')+capHead(brow(-34,-34)+eye(-54,34,{px:20,py:-2,lid:-22})+eye(126,34,{px:20,py:-2,lid:-22})+flat(124))
 +leaf(-10,-326,290,-136,-.5,'#4fa83f')+leaf(16,-326,290,-44,.5,'#4fa83f')+leaf(0,-326,230,-92,.3,'#74bf4a')+drop(-196,-30,.5,14);
 s+=G(335,905,.8,0,g);return s};
const B=()=>{let s='';
 // small captain and crew pretending to be trees: placed on the deck
 s+=(window.CB||(()=>''))();
 let g=plane();
 let h=sh(body(0,170,150,380),'#7a4a2c',{w:14,ox:8,oy:7,b:28,shade:'#26102a',so:.6,inner:`<path d="M-180 200Q0 300 180 200V120H-180Z" fill="#f3e3c8" stroke="${K}" stroke-width="10"/>`});
 h+=sh(head(0,0,222),'#fffefa',{w:15,ox:9,oy:8,b:36,hx:-44,hy:-34,inner:`<ellipse cx="-96" cy="88" rx="48" ry="28" fill="#ff8d8d" opacity=".45" style="filter:blur(14px)"/><ellipse cx="166" cy="84" rx="42" ry="28" fill="#ff8d8d" opacity=".45" style="filter:blur(14px)"/>`});
 h+=sh(C([[-232,70],[-250,-60],[-200,-180],[-90,-246],[30,-254],[150,-214],[226,-120],[236,-30],[190,-60],[60,-86],[-70,-78],[-150,-40],[-166,60],[-176,160],[-216,176]]),'#8a5230',{w:14,ox:8,oy:6,b:26,shade:'#26102a',so:.65,hx:-26,hy:-20,rim:0,inner:L([[-196,-110],[-110,-196],[0,-222]],9,'#c98a56')+L([[-20,-254],[-6,-160],[-4,-80]],6,'#5a2f1c')});
 // goggles up on the forehead
 h+=L([[-226,-116],[-110,-150],[40,-160],[222,-112]],44,K)+L([[-226,-116],[-110,-150],[40,-160],[222,-112]],26,'#3a3448')+[-26,120].map(q=>sh(head(q,-144,66),'#ffc93a',{w:11,ox:5,oy:5,b:12,shade:'#7a3a20',hx:-10,hy:-10,rim:0,inner:`<circle cx="${q}" cy="-144" r="46" fill="#8fd6f2" stroke="${K}" stroke-width="8"/>`+L([[q-22,-150],[q-4,-172]],10,'#fff')})).join('');
 h+=br([[-86,-10],[-40,-22],[10,-2]],12,25,14)+br([[78,-34],[126,-58],[176,-36]],14,25,10)+eye(-28,44,{px:18,py:26,lid:8})+eye(132,44,{px:18,py:26,lid:-8})+br([[-6,140],[50,126],[112,146]],9,17,9)+br([[-14,150],[-6,140],[-2,128]],4,9,4);
 g=`<clipPath id="pc"><path d="M-900-900H900V40H-900Z"/></clipPath><g clip-path="url(#pc)">${G(-40,-296,1,8,h)}</g>`+`<g>${plane()}</g>`+sh(C([[-260,-88],[-60,-118],[180,-104],[196,-66],[-50,-76],[-262,-48]]),'#5a3a2c',{w:12,ox:6,oy:6,b:10,shade:'#20102a',rim:0})+sh('M206-100L282-246L322-240L300-82Z','#bfe6fa',{w:12,ox:6,oy:5,b:10,shade:'#3a5a9a',rim:0,inner:L([[262,-190],[240,-130]],9,'#fff',.9)})+ball(-176,-92,42)+L([[-196,-110],[-206,-84]],20,K)+ball(150,-96,40)+`<g transform="translate(-60 30) scale(.8)">${wing()}</g>`;
 s+=G(470,660,.94,5,g);return s};
const waterY=x=>window.WY+13*Math.sin(x*.012+1)+8*Math.sin(x*.03);
const under=()=>{let p=[];for(let x=-40;x<=1120;x+=20)p.push([x,waterY(x)]);const e=D([...p,[1120,1960],[-40,1960]]);let s=`<linearGradient id="uw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2fc4dc"/><stop offset=".4" stop-color="#1683c0"/><stop offset="1" stop-color="#0c2f78"/></linearGradient>`;return{e,p,s}};
