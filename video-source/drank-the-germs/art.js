const K='#291a24';let id=0;
const sam=(p,cl,n=16)=>{const o=[],N=p.length,g=i=>cl?p[(i+N)%N]:p[Math.max(0,Math.min(N-1,i))];for(let i=0;i<(cl?N:N-1);i++){const[a,b,c,d]=[g(i-1),g(i),g(i+1),g(i+2)];for(let k=0;k<n;k++){const t=k/n,f=j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t);o.push([f(0),f(1)])}}if(!cl)o.push(p[N-1]);return o};
const D=(q,z=1)=>'M'+q.map(a=>a[0].toFixed(1)+' '+a[1].toFixed(1)).join('L')+(z?'Z':'');
const C=p=>D(sam(p,1)),O=p=>D(sam(p,0),0);
// smooth tapered stroke
const br=(p,a,b,c,col=K)=>{const q=sam(p,0),n=q.length,l=[],r=[];q.forEach((e,i)=>{const t=i/(n-1),u=q[Math.max(0,i-1)],v=q[Math.min(n-1,i+1)],dx=v[0]-u[0],dy=v[1]-u[1],m=Math.hypot(dx,dy)||1,w=(t<.5?a+(b-a)*t*2:b+(c-b)*(t-.5)*2)/2;l.push([e[0]-dy/m*w,e[1]+dx/m*w]);r.unshift([e[0]+dy/m*w,e[1]-dx/m*w])});return `<path d="${D(l.concat(r))}" fill="${col}"/><circle cx="${q[0][0]}" cy="${q[0][1]}" r="${a/2}" fill="${col}"/><circle cx="${q[n-1][0]}" cy="${q[n-1][1]}" r="${c/2}" fill="${col}"/>`};
// inked, softly shaded shape: thin line toward the light (left), heavy line away from it
function sh(d,fill,{w=11,ox=7,oy=6,shade='#6a5a9a',so=.42,b=26,hx=-34,hy=-26,rim=1,inner=''}={}){const i='c'+id++;return `<g><path d="${d}" fill="${K}" stroke="${K}" stroke-width="${w*2}" stroke-linejoin="round" transform="translate(${ox} ${oy})"/><path d="${d}" fill="${K}" stroke="${K}" stroke-width="${w*1.5}" stroke-linejoin="round"/><clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})"><path d="${d}" fill="${fill}"/>${inner}<path d="${d} M-3000-3000H4000V4000H-3000Z" fill-rule="evenodd" fill="${shade}" opacity="${so}" transform="translate(${hx} ${hy})" style="filter:blur(${b}px)"/>${rim?`<path d="${d}" fill="none" stroke="#fff" stroke-width="9" opacity=".75" transform="translate(5 5)" style="filter:blur(1.5px)" mask="url(#left)"/>`:''}</g></g>`}
const limb=(p,w)=>`<path d="${O(p)}" fill="none" stroke="${K}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/><path d="${O(p)}" fill="none" stroke="#a899a8" stroke-width="${w*.13}" stroke-linecap="round" opacity=".6" transform="translate(${-w*.24} ${-w*.1})"/>`;
const ball=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${K}"/><ellipse cx="${x-r*.38}" cy="${y-r*.42}" rx="${r*.24}" ry="${r*.15}" fill="#b9aab8" opacity=".8" transform="rotate(-38 ${x-r*.38} ${y-r*.42})"/>`;
const head=(x,y,r)=>C([[0,-1],[.55,-.86],[.94,-.42],[1,.05],[.82,.56],[.42,.9],[0,.985],[-.42,.9],[-.82,.56],[-1,.05],[-.94,-.42],[-.55,-.86]].map(p=>[x+p[0]*r,y+p[1]*r]));
const body=(x,y,w,h)=>{const q=[[-.6,0],[.6,0],[.86,.2],[.98,.55],[1,.82],[.82,.96],[.4,1],[-.4,1],[-.82,.96],[-1,.82],[-.98,.55],[-.86,.2]];return C(q.map(p=>[x+p[0]*w,y+p[1]*h]))};
const T=(x,y,s,g,r=0)=>`<g transform="translate(${x} ${y}) scale(${s}) rotate(${r})">${g}</g>`;
function coat(x,y,w,h,shirt,tie,btn){const L=(p,a=5,c='#3a2a38',o=.75)=>`<path d="${O(p)}" stroke="${c}" stroke-width="${a}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="${o}"/>`,X=a=>x+a*w,Y=a=>y+a*h,PL=(p,f,s=6)=>`<path d="${D(p.map(q=>[X(q[0]),Y(q[1])]))}" fill="${f}" stroke="${K}" stroke-width="${s}" stroke-linejoin="round"/>`,k=w/165;
 return PL([[-.5,-.1],[.5,-.1],[.04,.5]],shirt,6*k)+PL([[-.12,.0],[.12,.0],[.08,.13],[-.08,.13]],tie,5*k)+PL([[-.08,.13],[.08,.13],[.14,.36],[.03,.46],[-.09,.36]],tie,5*k)
 +PL([[-.52,-.1],[-.86,.05],[-.62,.24],[-.7,.29],[.03,.54]],'#ffffff',6*k)+PL([[.52,-.1],[.86,.05],[.66,.24],[.72,.29],[.03,.54]],'#f3f1f6',6*k)
 +L([[X(.03),Y(.54)],[X(.05),Y(.78)],[X(.04),Y(1.02)]],7*k,K,1)
 +[.64,.8].map(q=>`<circle cx="${X(-.12)}" cy="${Y(q)}" r="${9*k}" fill="${btn}" stroke="${K}" stroke-width="${4*k}"/><circle cx="${X(-.12)-3*k}" cy="${Y(q)-3*k}" r="${2.6*k}" fill="#fff"/>`).join('')
 +`<path d="${D([[X(-.8),Y(.72)],[X(-.36),Y(.74)],[X(-.38),Y(.9)],[X(-.78),Y(.88)]])}" fill="#e9e7ee" stroke="#8d8399" stroke-width="${5*k}" stroke-linejoin="round"/>`+`<path d="${D([[X(.3),Y(.74)],[X(.76),Y(.72)],[X(.74),Y(.88)],[X(.32),Y(.9)]])}" fill="#e0dce8" stroke="#8d8399" stroke-width="${5*k}" stroke-linejoin="round"/>`}
function germ(x,y,s,c,c2,r,face){let g='';for(const[a,b,q]of[[-48,8,1],[-36,32,1],[-6,40,1],[24,37,1],[47,14,1],[-30,-36,-1],[2,-41,-1],[32,-34,-1]])g+=`<path d="${O([[a*.8,b*.8],[a*1.25,b*1.2],[a*1.38+6*q,b*1.6]])}" stroke="${K}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
 const d=C([[-52,-4],[-38,-30],[0,-36],[40,-30],[54,2],[38,31],[0,35],[-40,29]]);g+=`<path d="${O([[-50,0],[-76,-14],[-92,8],[-114,-6]])}" stroke="${K}" stroke-width="7" fill="none" stroke-linecap="round"/>`+sh(d,c,{w:5,ox:2.5,oy:2.5,shade:c2,so:.95,b:7,hx:-9,hy:-9,rim:0})+`<path d="${O([[-36,-14],[-22,-24],[-2,-27]])}" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".85"/><circle cx="-34" cy="10" r="4" fill="${c2}"/><circle cx="-24" cy="20" r="3" fill="${c2}"/>`;
 g+=[4,30].map((e,i)=>`<ellipse cx="${e}" cy="-3" rx="5.4" ry="8.5" fill="${K}"/><circle cx="${e-1.6}" cy="-6" r="1.8" fill="#fff"/>`+br(i?[[24,-17],[38,-21]]:[[-6,-21],[10,-15]],5,5,4)).join('')+(face?`<path d="M2 10Q18 14 33 8Q28 26 16 25Q5 24 2 10Z" fill="${K}"/><path d="M6 13Q18 16 30 12L28 16Q17 19 8 17Z" fill="#fff"/>`:br([[4,13],[17,19],[31,10]],3,6,4));return T(x,y,s,g,r)}
function draw(cap){let s='';
// ---------- colleague (background) ----------
{const x=889,F=1422,r=128,y=F-625;let g='';
 g+=limb([[x-34,F-250],[x-40,F-120],[x-36,F-4]],20)+limb([[x+34,F-250],[x+42,F-120],[x+38,F-4]],20)+limb([[x-36,F-4],[x-66,F]],19)+limb([[x+38,F-4],[x+68,F]],19);
 g+=sh(body(x,F-522,84,290),'#fbfbfd',{w:8,ox:5,oy:4,b:18,hx:-20,hy:-14,inner:coat(x,F-522,84,290,'#8fd0c8','#d9a531','#c5cbe0')});
 const f=`<ellipse cx="${x-8}" cy="${y+34}" rx="118" ry="74" fill="#9ccf5e" opacity=".75" style="filter:blur(20px)"/>`;
 for(const q of[-1,1])g+=sh(C([[x+q*96,y-74],[x+q*126,y-82],[x+q*132,y-58],[x+q*154,y-52],[x+q*146,y-26],[x+q*162,y-6],[x+q*144,y+10],[x+q*146,y+34],[x+q*112,y+36]]),'#d5d0de',{w:7,ox:3,oy:3,b:9,hx:-8,hy:-6,so:.5,rim:0});
 g+=sh(head(x,y,r),'#fffef9',{w:9,ox:5,oy:4,b:20,hx:-26,hy:-20,inner:f});
 // side hair + bald top + big moustache-free sick face
 g+=br([[x-22,y-112],[x-6,y-122],[x+14,y-116]],3,5,2,'#8d8399');
 for(const q of[-1,1])g+=`<circle cx="${x-8+q*44}" cy="${y-16}" r="33" fill="#fff" stroke="${K}" stroke-width="8"/><circle cx="${x-8+q*44-10}" cy="${y-6}" r="8" fill="${K}"/><path d="M${x-8+q*44-22} ${y+22}q22 12 44 0" stroke="#7a9a58" stroke-width="5" fill="none" stroke-linecap="round"/>`;
 g+=br([[x-86,y-58],[x-62,y-72],[x-38,y-76]],6,13,8)+br([[x+18,y-76],[x+44,y-72],[x+68,y-58]],8,13,6);
 g+=`<path d="${O([[x-48,y+64],[x-34,y+52],[x-20,y+64],[x-6,y+52],[x+8,y+64],[x+22,y+52],[x+36,y+62]])}" stroke="${K}" stroke-width="9" fill="none" stroke-linecap="round"/>`;
 // sweat
 g+=sh('M'+(x+92)+' '+(y-84)+'q20 32 0 42q-20-10 0-42Z','#8fd8f5',{w:4,ox:2,oy:2,b:4,hx:-4,hy:-4,rim:0,so:.4});
 // hands to cheeks
 g+=limb([[x+70,F-470],[x+128,F-440],[x+118,F-545]],19)+ball(x+112,y+72,24);
 g+=limb([[x-68,F-466],[x-104,F-414],[x-78,F-396]],19)+limb([[x-78,F-396],[x-36,F-404]],19)+ball(x-26,F-402,23);
 s+=`<g style="filter:brightness(.97) saturate(.97)">${g}</g>`}
// ---------- hero ----------
{const x=381,F=1832,r=246,y=642;let g='';
 g+=limb([[x-64,F-470],[x-78,F-220],[x-70,F-6]],37)+limb([[x+64,F-470],[x+82,F-220],[x+76,F-6]],37)+limb([[x-70,F-6],[x-132,F+4]],36)+limb([[x+76,F-6],[x+140,F+4]],36);
 // arm behind: hand on hip
 g+=limb([[x-128,936],[x-262,1064],[x-250,1150],[x-140,1196]],37);
 g+=sh(body(x,862,168,530),'#fdfdff',{w:14,ox:8,oy:7,b:32,inner:coat(x,862,168,530,'#8fc1ee','#d3343f','#b9c4e0')+`<ellipse cx="${x}" cy="866" rx="190" ry="62" fill="#4a3a6a" opacity=".5" style="filter:blur(14px)"/>`});
 g+=ball(x-134,1198,42);
 // stethoscope
 const st=[[x-112,884],[x-122,980],[x-74,1064],[x-4,1090]];g+=`<path d="${O(st)}" stroke="${K}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="${O(st)}" stroke="#4a78b8" stroke-width="11" fill="none" stroke-linecap="round"/><path d="${O(st)}" stroke="#a8cdf2" stroke-width="3" fill="none" stroke-linecap="round" transform="translate(-2 -2)"/>`+sh(C([[x+2,1066],[x+30,1090],[x+4,1118],[x-24,1092]]),'#dfe7f2',{w:6,ox:3,oy:3,b:8,hx:-8,hy:-8,rim:0})+`<circle cx="${x+3}" cy="1092" r="12" fill="none" stroke="#7f8ca6" stroke-width="4"/>`;
 // back hair
 g+=sh(head(x,y,r),'#fffefa',{w:15,ox:9,oy:8,b:38,hx:-46,hy:-34,inner:`<ellipse cx="${x-120}" cy="${y+96}" rx="52" ry="30" fill="#ff9d9d" opacity=".32" style="filter:blur(14px)"/><ellipse cx="${x+168}" cy="${y+90}" rx="46" ry="30" fill="#ff9d9d" opacity=".32" style="filter:blur(14px)"/><ellipse cx="${x+250}" cy="${y+190}" rx="90" ry="110" fill="#8be03a" opacity=".5" style="filter:blur(34px)"/>`});
 // hair: chunky swept shape
 const H=[[x-256,y-18],[x-272,y-84],[x-252,y-176],[x-176,y-256],[x-66,y-300],[x+52,y-304],[x+160,y-264],[x+238,y-186],[x+272,y-80],[x+258,y-22],[x+232,y-14],[x+218,y-70],[x+184,y-126],[x+92,y-148],[x-20,y-136],[x-120,y-150],[x-196,y-104],[x-218,y-64],[x-230,y-14]];
 g+=sh(C(H),'#7d4a2a',{w:12,ox:7,oy:6,shade:'#2b1420',so:.75,b:22,hx:-24,hy:-22,rim:0,inner:br([[x-236,y-60],[x-206,y-160],[x-120,y-238]],3,14,3,'#b87c48')+br([[x-212,y-40],[x-180,y-126],[x-96,y-190]],2,6,2,'#a56a3c')+br([[x+70,y-288],[x+160,y-236],[x+214,y-150]],2,9,2,'#a56a3c')+br([[x+20,y-300],[x+62,y-230],[x+70,y-152]],3,8,2,'#4a2718')+br([[x-60,y-298],[x-84,y-226],[x-70,y-146]],2,7,2,'#4a2718')+br([[x+120,y-262],[x+178,y-190],[x+196,y-116]],2,7,2,'#4a2718')});
 // head mirror
 g+=`<path d="${O([[x-262,y-96],[x-130,y-190],[x+10,y-214],[x+140,y-192],[x+258,y-104]])}" stroke="${K}" stroke-width="38" fill="none"/><path d="${O([[x-262,y-96],[x-130,y-190],[x+10,y-214],[x+140,y-192],[x+258,y-104]])}" stroke="#34466e" stroke-width="22" fill="none"/><path d="${O([[x-250,y-108],[x-130,y-196],[x-60,y-212]])}" stroke="#7f9bd0" stroke-width="4" fill="none" stroke-linecap="round"/>`;
 const mx=x+14,my=y-222;g+=sh(C([[mx,my-78],[mx+56,my-56],[mx+78,my],[mx+56,my+56],[mx,my+78],[mx-56,my+56],[mx-78,my],[mx-56,my-56]]),'#e3ecf6',{w:10,ox:6,oy:5,b:14,hx:-16,hy:-14,rim:0,shade:'#5a6a98',so:.6,inner:`<circle cx="${mx}" cy="${my}" r="60" fill="#c3d2e6"/><path d="M${mx-60} ${my+34}L${mx+22} ${my-78}L${mx+56} ${my-60}L${mx-34} ${my+62}Z" fill="#fff" opacity=".8"/><path d="M${mx+4} ${my+70}L${mx+74} ${my-30}L${mx+82} ${my-14}L${mx+22} ${my+74}Z" fill="#fff" opacity=".55"/>`})+`<circle cx="${mx}" cy="${my}" r="19" fill="${K}"/><circle cx="${mx-6}" cy="${my-7}" r="4.5" fill="#fff" opacity=".8"/>`;
 // face: smug, looking down at the germs
 const ex=x+26,ey=y+8;
 for(const q of[-1,1]){const cx=ex+q*84;g+=`<path d="M${cx-27} ${ey-14}H${cx+27}C${cx+30} ${ey+18} ${cx+18} ${ey+44} ${cx} ${ey+44}C${cx-18} ${ey+44} ${cx-30} ${ey+18} ${cx-27} ${ey-14}Z" fill="${K}"/><ellipse cx="${cx+9}" cy="${ey+8}" rx="6" ry="8" fill="#fff" opacity=".9"/>`+br([[cx-52,ey-10],[cx,ey-17],[cx+54,ey-11]],10,17,10)}
 g+=br([[ex-138,ey-54],[ex-92,ey-72],[ex-44,ey-60]],11,26,15)+br([[ex+40,ey-86],[ex+88,ey-112],[ex+136,ey-92]],14,26,10);
 // smirk + straw mouth
 g+=br([[ex-68,ey+110],[ex-20,ey+134],[ex+46,ey+128]],8,15,17)+br([[ex-80,ey+116],[ex-68,ey+110],[ex-60,ey+98]],4,10,4);
 s+=g;
 // ---------- glass ----------
 const gx=690,gt=868,gb=1196,wt=134,wb=112;const side=[[gx-wt,gt],[gx-wb,gb-26],[gx-wb+26,gb],[gx+wb-26,gb],[gx+wb,gb-26],[gx+wt,gt]];const gd='M'+side.map(p=>p.join(' ')).join('L')+'Z',gc=`M${gx-wt} ${gt}L${gx-wb-2} ${gb-34}Q${gx-wb} ${gb} ${gx-wb+36} ${gb}H${gx+wb-36}Q${gx+wb} ${gb} ${gx+wb+2} ${gb-34}L${gx+wt} ${gt}Z`;
 const ly=950;
 g=`<ellipse cx="${gx}" cy="1060" rx="250" ry="250" fill="#a8ff3a" opacity=".16" style="filter:blur(50px);mix-blend-mode:screen"/>`;
 g+=`<clipPath id="gl"><path d="${gc}"/></clipPath><path d="${gc.replace(/Z$/,"")}" fill="none" stroke="${K}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round" transform="translate(5 5)"/><ellipse cx="${gx}" cy="${gt}" rx="${wt}" ry="27" fill="#eefaf8" opacity=".93"/><g clip-path="url(#gl)"><path d="${gc}" fill="#dff3f1"/><rect x="${gx-160}" y="${ly}" width="320" height="300" fill="url(#liq)"/><ellipse cx="${gx-30}" cy="1080" rx="80" ry="90" fill="#eaff7a" opacity=".55" style="filter:blur(26px)"/>`;
 g+=[[600,1010,7],[648,1172,9],[742,1000,8],[776,1086,11],[614,1130,6],[700,1096,6],[662,985,5],[784,1150,6],[720,1180,5]].map(b=>`<circle cx="${b[0]}" cy="${b[1]}" r="${b[2]}" fill="#dcff8a" stroke="#4c9a18" stroke-width="3"/><circle cx="${b[0]-b[2]*.3}" cy="${b[1]-b[2]*.3}" r="${b[2]*.28}" fill="#fff"/>`).join('');
 g+=germ(704,1016,.8,'#ff86ae','#d2447c',-8,1)+germ(648,1094,.76,'#ffc93a','#e0861c',12,0)+germ(748,1126,.74,'#b18bff','#7446d8',-6,1);
 g+=`<path d="M${gx+wt} ${gt}L${gx+wb} ${gb}H${gx+wb-46}L${gx+wt-52} ${gt}Z" fill="#1c5a18" opacity=".28" style="filter:blur(9px)"/></g>`;
 g+=`<ellipse cx="${gx}" cy="${ly}" rx="${wt-10}" ry="24" fill="#c6f76a" stroke="#3f8a14" stroke-width="6"/>`+[[-60,3,16],[-34,-4,11],[52,4,14],[78,-3,9],[20,8,9]].map(b=>`<ellipse cx="${gx+b[0]}" cy="${ly+b[1]}" rx="${b[2]}" ry="${b[2]*.6}" fill="#eaffb4" stroke="#5aa51f" stroke-width="3"/>`).join('');
 // straw with bend, going to mouth
 const sp=[[gx+20,ly+6],[gx-8,858],[gx-34,790],[gx-74,766]],sq=[[gx-74,766],[ex+48,ey+126]];const all=[[gx+22,ly+8],[gx-4,868],[gx-24,804],[gx-58,776],[ex+50,ey+125]];
 g+=`<path d="${O(all)}" stroke="${K}" stroke-width="40" fill="none" stroke-linecap="butt"/><path d="${O(all)}" stroke="#fffdf8" stroke-width="24" fill="none"/><path d="${O(all)}" stroke="#e23a3a" stroke-width="24" fill="none" stroke-dasharray="17 19"/><path d="${O(all)}" stroke="#fff" stroke-width="5" opacity=".7" fill="none" transform="translate(-5 -4)"/><path d="${O(all)}" stroke="#5a1430" stroke-width="7" opacity=".28" fill="none" transform="translate(7 5)"/>`;
 g+=br([[ex+40,ey+98],[ex+52,ey+125],[ex+40,ey+152]],8,19,8);
 // front rim + glass outline + reflections
 g+=`<path d="${gc.replace(/Z$/,"")}" fill="none" stroke="${K}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/><path d="M${gx-wt} ${gt}A${wt} 27 0 0 0 ${gx+wt} ${gt}" stroke="${K}" stroke-width="13" fill="none"/><path d="M${gx-wt} ${gt}A${wt} 27 0 0 1 ${gx+wt} ${gt}" stroke="${K}" stroke-width="10" fill="none"/><path d="M${gx-wt+14} ${gt+14}A${wt-12} 24 0 0 0 ${gx+wt-14} ${gt+14}" stroke="#fff" stroke-width="6" opacity=".9" fill="none"/>`;
 g+=`<path d="M${gx-wt+22} ${gt+48}L${gx-wb+14} ${gb-50}" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".85"/><path d="M${gx-wt+44} ${gt+52}L${gx-wb+40} ${gt+190}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>`;
 g+=[0,1,2].map(i=>`<path d="M${gx+wt-14-i*4} ${ly+34+i*38}h${i%2?-20:-32}" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`).join('');
 // front arm supporting the glass
 g+=limb([[x+134,950],[x+176,1090],[x+196,1216],[gx-34,1236]],37)+ball(gx-14,1222,42)+limb([[gx-10,1226],[gx+30,1226],[gx+58,1210]],22)+limb([[gx-30,1210],[gx-52,1184],[gx-50,1160]],22);
 s+=g}
if(cap)s+=`<text x="540" y="1366" text-anchor="middle" font-family="Arimo,Arial" font-weight="900" font-size="78" fill="#fff" stroke="#000" stroke-width="22" stroke-linejoin="round" paint-order="stroke" class="cap">${cap}</text>`;
return s}
