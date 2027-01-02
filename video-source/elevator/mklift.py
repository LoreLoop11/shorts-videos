import re
s=open('cloak.js').read();L=s.split('\n')
i=next(k for k,l in enumerate(L) if l.startswith('// ---') and 'the balloon' in l)
pre='\n'.join(l for l in L[:i] if not l.startswith(('const dress','const veil')))
need=[l for l in L if re.match(r'const (foc|indoor|grp)=',l)]
c2=re.search(r" const cv2=.*?\n",s).group(0);fi=re.search(r" set\.fists=.*?\n",s).group(0)
pre=pre.replace('FN=0;SN=0;','FN=0;SN=0;WN_=0;').replace('CN=0;LN_=0;','')
m=open('lift_mid.js').read().replace('/*CV2*/',c2).replace('/*FISTS*/',fi)
open('lift.js','w').write(pre+'\n'+'\n'.join(need)+'\n'+m+'\n'+s[s.index('// ------------------------------------------------------------ joins'):])
