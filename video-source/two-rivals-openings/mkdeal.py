import re
s=open('door.js').read()
pre=s[:s.find('let S=[];\nfunction SHOTS')]; tail=s[s.find('// ------------------------------------------------------------ joins'):]
i=s.find(' G=[X.ground(260,260'); j=s.find(" for(const n of'lead kid mom my'"); scn=s[i:j]
c2=re.search(r" const cv2=.*?\n",s).group(0); fi=re.search(r" set\.fists=.*?\n",s).group(0)
pre=pre.replace("if(!o.notent)","if(0)")
mid=open('deal_mid.js').read().replace('/*SCN*/',scn).replace('/*CV2*/',c2).replace('/*FISTS*/',fi)
tail=tail.replace("g.strokeText('If you',540,1340);g.fillText('If you',540,1340)","const w_=['A witch','A man','A tailor','A builder','A wizard'][Math.floor(PQ.n/60)]||'';g.strokeText(w_,540,1340);g.fillText(w_,540,1340)")
open('deal.js','w').write(pre+mid+tail)
