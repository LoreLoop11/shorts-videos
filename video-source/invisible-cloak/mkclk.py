import re
s=open('door.js').read();d=open('deal_mid.js').read()
pre=s[:s.find('let S=[];\nfunction SHOTS')];tail=s[s.find('// ------------------------------------------------------------ joins'):]
i=s.find(' G=[X.ground(260,260');j=s.find(" for(const n of'lead kid mom my'");scn=s[i:j]
c2=re.search(r" const cv2=.*?\n",s).group(0);fi=re.search(r" set\.fists=.*?\n",s).group(0)
pre=pre.replace("RAIN.v=0;SUN.f=null","RAIN.v=0;CN=0;LN_=0;SUN.f=null")
dr=d[:d.index('let S=[];')];bag=re.search(r"const bags=.*?\n",d).group(0)
hall=d[d.index(' set.hall=grp('):d.index(' // half a storm')]
m=open('clk_mid.js').read();P={}
for q in re.split(r'(?m)^//@@',m)[1:]:
    k,b=q.split('\n',1);P[k.strip()]=b
dr=re.sub(r'(?m)^const specs=.*\n','',dr) # drop the old specs
init=P['INIT'].replace('/*SCN*/',scn).replace('/*CV2*/',c2).replace('/*FISTS*/',fi).replace('/*HALL*/',hall)
tail=open('nana_tail.js').read()
open('cloak.js','w').write(pre+dr+bag+P['PRE']+P['SETS']+P['GRAN']+P['SHOTS']+init+'\n'+tail)
