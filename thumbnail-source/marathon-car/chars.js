const {chromium}=require('playwright');const O=__dirname+'/';
const K='#1e1219';
const defs=`<defs><radialGradient id="h" cx=".42" cy=".38" r=".62"><stop offset=".62" stop-color="#fff"/><stop offset=".86" stop-color="#ece6f3"/><stop offset="1" stop-color="#bdb0cf"/></radialGradient>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".16" stop-color="#fff" stop-opacity="0"/><stop offset=".66" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0830" stop-opacity=".42"/></linearGradient></defs>`;
const L=(d,w=24)=>`<path d="${d}" fill="none" stroke="${K}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const ball=(x,y,r=22)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${K}"/>`;
const P=(d,f,w=20)=>`<path d="${d}" fill="${f}" stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
const pill='M395 560 Q500 520 605 560 Q665 700 652 850 Q640 925 500 925 Q360 925 348 850 Q335 700 395 560Z';
const body=(fill,inner)=>`<clipPath id="c"><path d="${pill}"/></clipPath><path d="${pill}" fill="${fill}"/><g clip-path="url(#c)">${inner}<rect x="330" y="500" width="340" height="440" fill="url(#sh)"/></g><path d="${pill}" fill="none" stroke="${K}" stroke-width="24"/>`;
const head=`<ellipse cx="500" cy="340" rx="222" ry="212" fill="url(#h)" stroke="${K}" stroke-width="26"/>`;
const num=(n,x=500,y=735)=>`<rect x="${x-78}" y="${y-68}" width="156" height="112" rx="6" fill="#fff" stroke="${K}" stroke-width="9"/><text x="${x}" y="${y+26}" font-family="Inter" font-weight="900" font-size="104" text-anchor="middle" fill="${K}">${n}</text>`;
const drop=(x,y,s=1,r=0)=>`<path transform="translate(${x} ${y}) rotate(${r}) scale(${s})" d="M0 -34 Q26 4 0 22 Q-26 4 0 -34Z" fill="#62cdf7" stroke="${K}" stroke-width="8"/>`;
const singlet=(c,s)=>`<path d="M330 500H670V620Q610 640 585 540H415Q390 640 330 620Z" fill="#fff"/><rect x="330" y="640" width="340" height="16" fill="${s}"/><rect x="330" y="812" width="340" height="130" fill="${c}"/><rect x="330" y="806" width="340" height="10" fill="${K}"/>`;
const C={
// smug hero, relaxed: one arm behind head, one waving
hero:''+L('M384 590 Q220 640 214 760 Q220 800 262 822',26)+ball(270,826,26)
 +body('#fdfaf4',singlet('#2b2f77','#e0242f')+num(31))+head
 +P('M286 296 Q262 130 420 104 Q440 66 520 92 Q690 74 722 214 Q734 262 716 300 Q690 236 640 206 Q520 238 408 192 Q318 218 286 296Z','#7a3f1c',22)
 +`<path d="M330 214Q380 140 470 128M430 160Q530 126 640 150" stroke="#b56a35" stroke-width="13" fill="none" stroke-linecap="round"/>`
 +`<ellipse cx="428" cy="338" rx="21" ry="31" fill="${K}"/><ellipse cx="566" cy="338" rx="21" ry="31" fill="${K}"/><path d="M394 334V296H462V322ZM532 322V296H600V334Z" fill="#fbf9fd"/>`
 +L('M390 326L464 320',12)+L('M530 320L604 326',12)+L('M382 282Q424 252 466 274',15)+L('M528 262Q572 232 612 268',15)
 +L('M422 440 Q520 482 598 410',14)+L('M590 398Q606 404 610 422',11)
 +L('M622 600 Q770 690 742 800 L700 770',26)+P('M622 590H776L752 780H646Z','#fff3b0',16)+`<path d="M634 634H765L747 772H652Z" fill="#ffd31f"/><rect x="660" y="650" width="42" height="42" rx="7" fill="#fff9d8" stroke="#e0a800" stroke-width="6" transform="rotate(12 680 670)"/>`+L('M706 640L742 510L790 494',24)+`<path d="M706 640L742 510L790 494" stroke="#ff4a5a" stroke-width="11" fill="none" stroke-linejoin="round"/>`+L('M690 760Q650 735 640 700',26)+ball(642,704,29),
driver:L('M610 600 Q730 660 690 770 L600 800',26)+ball(600,800,26)+L('M390 600 Q270 660 310 770 L400 800',26)+ball(400,800,26)
 +body('#b98a4e',`<path d="M440 520L500 640L560 520Z" fill="#fff"/><path d="M500 640V940" stroke="${K}" stroke-width="8"/><circle cx="526" cy="700" r="11" fill="#f5cf4a" stroke="${K}" stroke-width="6"/><circle cx="526" cy="780" r="11" fill="#f5cf4a" stroke="${K}" stroke-width="6"/><path d="M430 520L480 680M570 520L520 680" stroke="${K}" stroke-width="9"/>`)+head
 +P('M284 262 Q270 96 500 92 Q730 96 716 262 Q500 206 284 262Z','#8a6238',22)+P('M300 258 Q500 190 640 236 Q560 300 330 296Z','#5f4022',18)
 +`<path d="M340 190Q390 130 470 124" stroke="#c39a68" stroke-width="13" fill="none" stroke-linecap="round"/>`
 +`<circle cx="424" cy="352" r="56" fill="#f5c22f" stroke="${K}" stroke-width="15"/><circle cx="574" cy="352" r="56" fill="#f5c22f" stroke="${K}" stroke-width="15"/><circle cx="424" cy="352" r="37" fill="#d7f2ff" stroke="${K}" stroke-width="8"/><circle cx="574" cy="352" r="37" fill="#d7f2ff" stroke="${K}" stroke-width="8"/><ellipse cx="432" cy="354" rx="13" ry="19" fill="${K}"/><ellipse cx="582" cy="354" rx="13" ry="19" fill="${K}"/>`
 +P('M500 432 Q440 396 384 452 Q440 484 500 456 Q560 484 616 452 Q560 396 500 432Z','#4a2a16',9),
r1:L('M455 905L420 1050L300 1110',28)+L('M300 1110L262 1070',28)+L('M545 905L610 1060L590 1240L650 1246',28)
 +L('M618 600L740 700L700 590',26)+ball(700,584,27)+L('M384 600L270 720L340 800',26)+ball(344,804,27)
 +body('#fdfaf4',singlet('#c4222c','#2456c9')+num(20))+head
 +P('M282 300 Q250 120 460 112 Q720 80 720 290 Q660 200 560 214 L520 176 L470 226 L420 186 L370 246Z','#1f1a24',20)
 +L('M392 330L450 352L392 374',16)+L('M608 330L550 352L608 374',16)+L('M380 290L456 312',15)+L('M620 290L544 312',15)
 +`<ellipse cx="500" cy="448" rx="62" ry="46" fill="#6d0f1c" stroke="${K}" stroke-width="13"/>`+P('M478 462 Q520 440 536 470 Q556 560 512 556 Q474 552 478 462Z','#f0647a',10)
 +drop(262,200,1.5,-30)+drop(760,190,1.6,30)+drop(800,330,1.2,50)+drop(690,470,1),
r2:L('M455 905L500 1060L410 1200L350 1180',28)+L('M545 905L650 1030L780 1010L800 960',28)
 +L('M618 600L760 640L800 520',26)+ball(802,510,27)+L('M384 600L250 640L220 540',26)+ball(218,530,27)
 +body('#38a05a',singlet('#f0f0f0','#ffd034').replace('#fff"','#38a05a"')+num(3))+head
 +P('M276 268 Q300 90 520 96 Q740 110 722 250 Q500 170 276 268Z','#a03a2c',22)
 +`<circle cx="425" cy="336" r="47" fill="#fff" stroke="${K}" stroke-width="12"/><circle cx="575" cy="336" r="47" fill="#fff" stroke="${K}" stroke-width="12"/><circle cx="418" cy="344" r="15" fill="${K}"/><circle cx="568" cy="344" r="15" fill="${K}"/>`
 +P('M424 420H576V476H424Z','#fff',12)+L('M424 448H576M462 420V476M500 420V476M538 420V476',7)+drop(250,190,1.5,-35)+drop(768,240,1.6,35),
r3:L('M455 905L400 1050L450 1200L510 1200',28)+L('M545 905L600 1040L720 1090L760 1050',28)
 +L('M618 600L710 730L800 690',26)+ball(806,688,27)+L('M384 600L300 740L210 700',26)+ball(204,698,27)
 +body('#f39a1f',num(8))+head+P('M300 250 Q330 100 500 104 Q680 100 700 250 Q600 180 500 200 Q400 180 300 250Z','#d8a13a',20)
 +L('M388 300L460 322',15)+L('M612 300L540 322',15)+`<ellipse cx="428" cy="352" rx="17" ry="24" fill="${K}"/><ellipse cx="572" cy="352" rx="17" ry="24" fill="${K}"/><ellipse cx="500" cy="450" rx="40" ry="30" fill="${K}"/>`+drop(756,220,1.5,35),
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1300}});
for(const k in C){await p.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1300">${defs}${C[k]}</svg>`);await p.screenshot({path:O+k+'.png',omitBackground:true});}
await p.setViewportSize({width:1400,height:330});
await p.setContent(`<body style="margin:0;display:flex;height:330px;background:#0a4fc0"><style>@font-face{font-family:LG}</style><div style="margin:auto;font:900 150px Inter;letter-spacing:4px;color:#fff;background:#d3202c;width:1400px;height:330px;line-height:330px;text-align:center;box-sizing:border-box;border:16px solid #fff5dc;line-height:298px">MARATHON 1904</div>`);await p.screenshot({path:O+'banner.png'});
await b.close()})();
