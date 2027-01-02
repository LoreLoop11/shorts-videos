s=open('lift.js').read()
pre=s[:s.index('// ---- clothes')];m=open('plane_mid.js').read()
pre=pre.replace("const hide=()=>{","const hide=()=>{{const s=X.SC.children.find(o=>o.renderOrder==-10&&o.isMesh);s&&s.rotation.set(0,0,0);SUN.az=-1;SUN.el=.85}")
open('plane.js','w').write(pre+m+'\n'+s[s.index('// ------------------------------------------------------------ joins'):].replace('post(t,window.NOCAP);over()};','post(t,window.NOCAP);over();SUBP(t)};'))
