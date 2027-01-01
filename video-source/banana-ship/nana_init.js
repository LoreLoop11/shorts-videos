const J=[im('rp_b'),im('q_cash')];
 for(const f of'worry shock flat side oh shut smug joy shout squint talk mad grin'.split(' '))J.push(im('lead_'+f,'c/h1_'+f+'.png'));
 for(const f of'b flat joy laugh shock shout worry'.split(' '))J.push(im('bak_'+f));await Promise.all(J);
 IMG.lead_b=outfit(hood('#2fa36b','#258656','#ffffff'));
 await document.fonts.load('900 50px LF');const MD='bnl sgl hb crown ncap heap flash bowl lid rship bunk quilt tabl ban1'.split(' ');await Promise.all(MD.map(X.load));for(const n of'flash bowl lid rship bunk quilt tabl ban1 crown'.split(' '))set[n]=add(model(n));
 // one banana skin colour scale: 0 green, 1 yellow, 2 brown mush
 {const b=model('bnl').body.material;TN=[...Array(41)].map((_,i)=>{const u=i/20,c=new T.Color();if(u<.5)c.set('#6fb030').lerp(new T.Color('#cfd034'),u*2);else if(u<1)c.set('#cfd034').lerp(new T.Color('#ffd022'),u*2-1);else if(u<1.5)c.set('#ffd022').lerp(new T.Color('#b0742a'),u*2-2);else c.set('#b0742a').lerp(new T.Color('#5a3418'),u*2-3);const m=new T.MeshStandardMaterial({vertexColors:true,color:c});m.onBeforeCompile=b.onBeforeCompile;m.customProgramCacheKey=()=>'tn';return m})}
 {const o=new T.Group();const bd=(w,h,z,c,k)=>{const m=box(w,z,h,c,{w:k,bev:.03});m.rotation.x=-PI/2;o.add(m);return m};
  const B_=bd(1.55,1.18,.07,'#c98f4e',.020);B_.position.set(.34,0,-.06);const W_=bd(1.40,1.03,.05,'#fff6e2',.008);W_.position.set(.34,0,-.02);
  const tb=cyl(.072,.96,'#dfeef4',{w:.014,v:24});tb.rotation.x=-PI/2;tb.position.set(-.13,.03,.055);o.add(tb);const mc=cyl(.046,.9,'#e0202e',{w:0,v:20});mc.rotation.x=-PI/2;mc.position.set(-.13,0,.105);o.add(mc);o.m=mc;const bu=ball(.125,'#e0202e',{w:.014,r:.18});bu.position.set(-.13,-.38,.07);o.add(bu);const hl=ball(.026,'#ffffff',{w:0});hl.position.set(-.17,-.34,.185);o.add(hl);
  for(let i=0;i<8;i++){const q=box(i%2?.06:.10,.010,.016,'#2a1c16',{w:0});q.position.set(.02+(i%2?0:.02),-.20+i*.092,.012);o.add(q)}for(const x of[-.34,1.02])for(const y of[-.50,.50]){const q=ball(.028,'#5a5a68',{w:.006});q.position.set(x,y,0);o.add(q)}
  const e=document.createElement('canvas');e.width=512;e.height=256;o.g=e.getContext('2d');o.tx=new T.CanvasTexture(e);o.tx.colorSpace=T.SRGBColorSpace;const m=new T.Mesh(new T.PlaneGeometry(1.0,.5),new T.MeshBasicMaterial({map:o.tx,transparent:true}));m.position.set(.56,0,.03);m.renderOrder=7;o.add(m);set.thermo=add(o)}
 set.bn=[...Array(160)].map(()=>add(model('bnl')));set.sg=[...Array(70)].map(()=>add(model('sgl')));set.hb=[...Array(6)].map(()=>add(model('hb')));set.cap=[...Array(6)].map(()=>add(model('ncap')));set.heap=add(model('heap'));
 set.drip=[...Array(40)].map(()=>add(ball(.07,'#6a4020',{w:.006,r:.25})));
