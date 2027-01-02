import wave,json,numpy as np
w=wave.open('vo_plane/vo.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.;e=np.array([abs(x[i:i+480]).max() for i in range(0,len(x)-480,480)])
q=e<.02;on=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]:j+=1
    if q[i] and j-i>=6:on.append(j/100)
    i=j
T=json.load(open('vo_plane/t.json'));W=T['words'];D=[]
for o in on:
    k=min(range(len(W)),key=lambda k:abs(W[k][1]+.12-o))
    if abs(W[k][1]+.12-o)<.25:D.append(o-W[k][1]);print(W[k][0],round(o-W[k][1],2),end=' | ')
m=float(np.median(D));print('\nmedian late by',m,'n',len(D))
if not T.get('cal'):
    prev=-1
    for k,q in enumerate(W):
        t=q[1]+.10 if k else 0
        c=[o for o in on if abs(o-t)<.14]
        if k and c:t=min(c,key=lambda o:abs(o-t))-.02
        q[1]=round(max(t,prev+.05),3);prev=q[1]
    k=0
    for l in T['lines']:l[0]=W[k][1];k+=len(l[2].split())
    for a,b in zip(T['lines'],T['lines'][1:]):a[1]=b[0]
    T['lines'][-1][1]=T['dur'];T['cal']=1;json.dump(T,open('vo_plane/t.json','w'));print('calibrated',T['lines'][-1])
