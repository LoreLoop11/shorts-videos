// figures in Rick-like proportions: head radius 236 units, small lidded eyes, thin limbs
const T27=p=>limb(p,27);
const lidEye=(x,y,{px=0,lid=0,s=1}={})=>{const i='l'+id++;return `<g transform="translate(${x} ${y}) scale(${s})"><clipPath id="${i}"><path d="M-60 ${lid}H60V70H-60Z"/></clipPath><g clip-path="url(#${i})"><ellipse cx="${px}" cy="6" rx="19" ry="27" fill="${K}"/><ellipse cx="${px+6}" cy="${lid+10}" rx="5" ry="6" fill="#fff"/></g>${br([[-44,lid+5],[0,lid-3],[46,lid+3]],10,17,10)}</g>`};
const ringEye=(x,y,px,py,r=40)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" stroke="${K}" stroke-width="9"/><circle cx="${x+px}" cy="${y+py}" r="11" fill="${K}"/>`;
const rBrow=(x,y,t)=>br([[x-42,y+t],[x,y-6],[x+42,y-t]],9,20,11);
const legs2=(a=0)=>T27([[-58,692],[-66-a,930],[-60-a,1196]])+T27([[62,692],[74+a,930],[70+a,1196]])+T27([[-60-a,1196],[-122-a,1204]])+T27([[70+a,1196],[134+a,1204]]);
const cast=(g,fy,k=.42,sk=.5,o=.34)=>`<g transform="matrix(1 0 ${sk} ${-k} ${-sk*fy} ${fy*(1+k)})" opacity="${o}" style="filter:brightness(0) blur(5px)">${g}</g>`;
const fig=(x,y,s,g,shd=[.42,.5,.34],r=0,fl=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${fl?-s:s} ${s})">${cast(g,1204,...shd)}<ellipse cx="6" cy="1212" rx="170" ry="17" fill="#1a0c20" opacity=".5" style="filter:blur(6px)"/>${g}</g>`;
const crown=(k=1)=>leaf(-30,-300,300*k,-164,-.45,'#3f9a3a')+leaf(40,-300,300*k,-16,.45,'#3f9a3a')+leaf(-10,-316,280*k,-138,-.5,'#4fa83f')+leaf(16,-316,280*k,-42,.5,'#4fa83f')+leaf(0,-316,220*k,-92,.3,'#74bf4a');
const sailorBody=()=>{const by=200,bw=168,bh=520;return sh(body(0,by,bw,bh),'#f6f6ff',{w:13,ox:8,oy:7,b:30,shade:'#4a4080',so:.5,inner:[0,1,2,3,4,5].map(i=>`<path d="M-200 ${by+96+i*62}Q0 ${by+116+i*62} 200 ${by+96+i*62}" stroke="#2f5fc0" stroke-width="25" fill="none"/>`).join('')+`<path d="M-200 ${by+420}H200V${by+600}H-200Z" fill="#2c3f78" stroke="${K}" stroke-width="8"/><rect x="-24" y="${by+404}" width="52" height="38" rx="6" fill="#ffc93a" stroke="${K}" stroke-width="7"/>`+`<ellipse cx="0" cy="${by+4}" rx="185" ry="54" fill="#1c1440" opacity=".42" style="filter:blur(14px)"/>`})+sh(C([[-92,by+30],[0,by+62],[96,by+30],[60,by+120],[6,by+168],[-56,by+120]]),'#d3343f',{w:8,ox:4,oy:4,b:10,hx:-9,hy:-9,rim:0})};
const sailorHead=(f,hair='#6a3a24')=>sh(head(0,0,236),'#fffefa',{w:14,ox:9,oy:8,b:38,hx:-46,hy:-34,inner:`<ellipse cx="-120" cy="84" rx="46" ry="27" fill="#ff8d8d" opacity=".42" style="filter:blur(13px)"/><ellipse cx="164" cy="78" rx="42" ry="27" fill="#ff8d8d" opacity=".42" style="filter:blur(13px)"/>`})+sh(C([[-226,-70],[-196,-150],[-60,-196],[90,-196],[206,-142],[230,-60],[206,-40],[190,-96],[90,-124],[-40,-128],[-170,-100],[-204,-34]]),hair,{w:11,ox:6,oy:6,b:14,shade:'#200c20',rim:0})+f
 +sh(C([[-176,-162],[-190,-262],[-100,-316],[20,-326],[136,-306],[196,-250],[180,-158],[90,-136],[0,-130],[-90,-138]]),'#fdfdff',{w:13,ox:7,oy:6,b:20,shade:'#5a5a9a',so:.5,hx:-22,hy:-18,rim:0})+sh(C([[-206,-176],[-196,-232],[-90,-196],[10,-188],[110,-198],[210,-236],[214,-176],[110,-128],[0,-118],[-110,-130]]),'#f1f2ff',{w:12,ox:6,oy:6,b:12,shade:'#5a5a9a',so:.5,rim:0});
const grit=(x,y,w=52)=>`<path d="${C([[x-w,y-20],[x,y-26],[x+w,y-20],[x+w+4,y+10],[x+w-6,y+26],[x,y+30],[x-w+6,y+26],[x-w-4,y+8]])}" fill="#fff" stroke="${K}" stroke-width="9"/>`+L([[x-w,y+3],[x+w,y+3]],6,K)+[-.5,0,.5].map(q=>L([[x+w*q,y-22],[x+w*q,y+26]],6,K)).join('');
const D_=()=>{let s='';
 s+=G(300,210,.36,8,plane()+wing());
 // sailor strapped into a palm costume, further back
 const f=ringEye(-26,20,4,-14)+ringEye(84,20,4,-14)+rBrow(-30,-52,12)+rBrow(90,-52,-12)+grit(30,106);
 let sl=legs2()+sailorBody()+T27([[-128,270],[-250,220],[-296,60]])+T27([[132,270],[254,220],[300,60]])+leaf(-296,40,260,-150,-.4,'#3f9a3a')+leaf(-296,40,280,-112,-.3,'#4fa83f')+leaf(-296,40,240,-72,.35,'#6cbc48')+leaf(300,40,260,-30,.4,'#3f9a3a')+leaf(300,40,280,-66,.3,'#4fa83f')+leaf(300,40,240,-106,-.35,'#6cbc48')+ball(-296,56,32)+ball(300,56,32)+sailorHead(f)+crown(.9)+drop(-206,-16,.46,16)+drop(250,40,.4,-14);
 s+=fig(232,812,.42,sl);
 const cf=lidEye(-18,26,{px:16,lid:-4})+lidEye(100,26,{px:16,lid:-4})+rBrow(-22,-20,-4)+rBrow(104,-24,8)+br([[-14,104],[36,124],[96,106],[116,84]],8,15,8)+br([[104,76],[117,84],[130,85]],4,8,4);
 let c=T27([[-134,284],[-268,392],[-168,520]])+legs2()+capBody()+T27([[134,284],[262,330],[330,190]])+T27([[330,190],[352,130]])+ball(328,196,33)+ball(-166,522,33)+capHead(cf);
 s+=fig(752,730,.68,c,[.42,-.5,.34],0,1);return s};
const E_=()=>{let s='';
 // sailor hauling a palm tree over the shoulder
 const f=ringEye(-60,24,-10,8,36)+ringEye(38,24,-10,8,36)+rBrow(-64,-40,-14)+rBrow(42,-40,14)+br([[-52,116],[-14,100],[28,118]],8,14,8);
 const tree=`<g transform="translate(40 250) rotate(34)">${leaf(0,-470,330,-170,-.5,'#3f9a3a')+leaf(0,-470,330,-10,.5,'#3f9a3a')+L([[0,470],[10,0],[0,-470]],92,K)+L([[0,470],[10,0],[0,-470]],66,'#a87c50')+[-360,-250,-140,-30,80,190,300,410].map(q=>L([[-28,q],[4,q+12],[38,q]],8,'#6f4a2c')).join('')+leaf(0,-470,320,-138,-.5,'#4fa83f')+leaf(0,-470,320,-42,.5,'#4fa83f')+leaf(0,-470,300,-92,.3,'#74bf4a')+leaf(0,-470,280,-206,-.4,'#57b045')+leaf(0,-470,280,26,.4,'#57b045')}</g>`;
 let sl=legs2(16)+sailorBody()+tree+T27([[-128,270],[-190,380],[-120,346]])+ball(-120,346,33)+T27([[130,270],[230,340],[196,196]])+ball(196,192,33)+sailorHead(f,'#2a2030')+drop(-216,-10,.46,16)+drop(236,30,.4,-14);
 s+=fig(222,858,.42,sl,[.4,.55,.34],0,1);
 const cf=lidEye(-18,26,{px:16,lid:-2})+lidEye(100,26,{px:16,lid:-2})+rBrow(-22,-22,-4)+rBrow(104,-30,10)+br([[-20,108],[34,128],[92,110],[116,88]],8,15,8)+br([[104,80],[117,88],[130,89]],4,8,4);
 let c=T27([[-134,284],[-272,400],[-168,524]])+T27([[134,284],[272,400],[172,524]])+legs2()+capBody()+ball(-166,526,33)+ball(170,526,33)+capHead(cf)+leaf(110,-300,210,-50,.5,'#4fa83f')+leaf(110,-300,180,-88,.3,'#74bf4a');
 s+=fig(560,722,.68,c,[.42,-.5,.34]);return s};
