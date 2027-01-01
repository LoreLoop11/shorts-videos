# adds the action pauses (goat jump, shoes, cake run, anchor throw) into the real voice, and writes the mouth loudness track
import json,wave,numpy as np,re
SR=48000;J=json.load(open('vo_ball/t.json'));w=wave.open('vo_ball/vo.wav');y=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.
XT={(0,'away.'):.15,(1,'grass.'):.2,(5,'cupcake.',1):.2,(6,'go.'):.25,(6,'first.'):.3,(7,'way.'):.3,(7,'goat.'):.45,(8,'in.'):.85,(8,'shoe.'):.3,(8,'shoes.'):.4,(8,'move.'):.5,(9,'genius.'):.35,(9,'cake.'):.75,(10,'Stop!'):.3,(10,'this!'):1.05}
W=J['words'];L=J['lines'];ins=[]
for i,(w_,t) in enumerate(W):
    l=max(k for k in range(len(L)) if L[k][0]<=t+.03);n=sum(1 for a,b in W[:i+1] if a==w_ and L[l][0]<=b+.03)
    d=XT.get((l,w_)) if (l,w_) in XT else XT.get((l,w_,n-1))
    if d:
        nx=W[i+1][1];c=np.arange(max(t+.1,nx-.3),nx+.03,.005);q=min(c,key=lambda z:np.abs(y[int((z-.02)*SR):int((z+.02)*SR)]).max());ins.append((q,d,i,round(float(np.abs(y[int((q-.02)*SR):int((q+.02)*SR)]).max()),3)))
si=lambda k:sum(d for q,d,i,_ in ins if i<k)   # shift of word k: every pause after an earlier word
fi=[min(k for k in range(len(W)) if W[k][1]>=l[0]-.03) for l in L]
out=[];p=0
for q,d,*_ in ins:
    a=y[p:int(q*SR)].copy();n=240;a[-n:]*=np.linspace(1,0,n);out+=[a,np.zeros(int(d*SR))];p=int(q*SR)
b=y[p:].copy();out.append(b);z=np.concatenate(out)
W2=[[a,round(float(max([t]+[q+.02 for q,d,i,_ in ins if i==k-1])+si(k)),3)] for k,(a,t) in enumerate(W)];S=[0]+[round(float(W2[fi[j]][1]-.02),3) for j in range(1,len(L))];D=len(z)/SR
w=wave.open('vo_ball/vo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((z*32767).astype('<i2').tobytes());w.close()
L2=[[S[i],S[i+1] if i+1<len(S) else round(D,3),l[2]] for i,l in enumerate(L)]
json.dump({'dur':round(D,3),'words':W2,'lines':L2},open('vo_ball/t.json','w'))
h=SR//60;r=np.array([np.sqrt((z[i*h:(i+1)*h]**2).mean()) if (i+1)*h<=len(z) else 0 for i in range(int(D*60)+4)]);r=np.convolve(r,[.25,.5,.25],'same');json.dump([round(float(v),2) for v in np.clip(r/np.percentile(r,92),0,1)],open('vo_ball/env.json','w'))
print(ins);print('dur',D);[print(i+1,a,b) for i,(a,b,_) in enumerate(L2)]
