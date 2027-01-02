# word times measured from the audio itself (speech recogniser), then mouth curve and tone check
import wave,json,re,difflib,numpy as np,sherpa_onnx,glob
V='vo_lift/';w=wave.open(V+'vo.wav');SR=48000;x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
T=json.load(open(V+'t.json'));y=np.interp(np.arange(0,len(x),3),np.arange(len(x)),x).astype(np.float32);R=16000
d='asr/sherpa-onnx-zipformer-gigaspeech-2023-12-12/';g=lambda n:d+n+'-epoch-30-avg-1.int8.onnx'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=g('encoder'),decoder=g('decoder'),joiner=g('joiner'),tokens=d+'tokens.txt',num_threads=4,decoding_method='modified_beam_search')
nz=lambda s:re.sub("[^a-z0-9']",'',s.lower());num={'40':['forty'],'41':['forty','one'],'42':['forty','two'],'43':['forty','three']}
H=[];D=len(y)/R
for c in np.arange(0,D,8.):
    A_=max(0,c-3);s=r.create_stream();s.accept_waveform(R,np.concatenate([np.zeros(3200,np.float32),y[int(A_*R):int((c+11)*R)],np.zeros(4800,np.float32)]));r.decode_stream(s);h=[]
    for tk,tm in zip(s.result.tokens,s.result.timestamps):
        if tk[0] in' ▁' or not h:h.append([tk.strip(' ▁').lower(),tm+A_-.2])
        else:h[-1][0]+=tk.lower()
    H+=[q for q in h if c<=q[1]<c+8]
W0=T['words'];S=[];ix=[]
for i,(q,_) in enumerate(W0):
    for p in num.get(nz(q),[nz(q)]):S.append(p);ix.append(i)
X=[h[0] for h in H];new=[None]*len(W0);print(' '.join(X))
for m in difflib.SequenceMatcher(None,S,X,autojunk=False).get_matching_blocks():
    for j in range(m.size):
        if new[ix[m.a+j]] is None and(m.a+j==0 or ix[m.a+j-1]!=ix[m.a+j]):new[ix[m.a+j]]=H[m.b+j][1]
print('unmatched',[(i,W0[i][0]) for i in range(len(W0)) if new[i] is None])
kn=[i for i in range(len(W0)) if new[i] is not None]
out=[[W0[i][0],float(np.interp(i,kn,[new[j] for j in kn]))] for i in range(len(W0))]
for i in range(1,len(out)):out[i][1]=max(out[i][1],out[i-1][1]+.05)
keep={'UP!'}
lo=lambda q:q if q in keep or nz(q)=='i' else (q.lower() if q.isupper() and len(nz(q))>1 and not q[0].isdigit() else q)
W=[[lo(q).replace('brake?','brake?!'),round(max(0,t-.03),3)] for q,t in out];k=0;L=[]
for a,b,l in T['lines']:
    n=len(l.split());L.append([W[k][1],0,' '.join(q for q,_ in W[k:k+n])]);k+=n
L[0][0]=0
for i in range(1,len(L)):L[i][0]=L[i][0]
for i in range(len(L)):L[i][1]=L[i+1][0] if i+1<len(L) else T['dur']
# quotation marks back on the two spoken lines
for i,(q,t) in enumerate(W):
    if q=='wrong':W[i][0]=('"' if W[i-1][0]=='screaming,' else '')+'Wrong'
    if q=='way!' and W[i+1][0]=='watching':W[i][0]='way!"'
    if q=='Almost':W[i][0]='"Almost'
    if q=='there,':W[i][0]='there,"'
T.update(words=W,lines=L);json.dump(T,open(V+'t.json','w'))
N=int(T['dur']*60)+4;e=np.array([np.sqrt((x[max(0,int((i/60-.02)*SR)):int((i/60+.02)*SR)+1]**2).mean()) if i/60<len(x)/SR else 0 for i in range(N)]);e=np.clip((e-.012)/(np.percentile(e,95)-.012),0,1);json.dump([round(float(v),4) for v in e],open(V+'env.json','w'))
def f0(a,b):
    o=[];G=[]
    for i in range(int(a*R),int(b*R)-1024,160):
        q=y[i:i+1024]*np.hanning(1024);G.append(np.sqrt((q*q).mean()))
        if G[-1]<.015:continue
        F=np.fft.rfft(q,4096);c=np.fft.irfft(abs(F)**2)[:400];c=c/c[0];kk=45+np.argmax(c[45:200])
        if c[kk]>.55:o.append(R/kk)
    return np.array(o),np.array(G)
Q=[f0(a,b) for a,b,_ in L];M=np.median(np.concatenate([q[0] for q in Q]))
for (a,b,l),(p,G) in zip(L,Q):
    q=12*np.log2(p/M);run=m=0
    for v in G<.012:run=run+1 if v else 0;m=max(m,run)
    print('%5.2f-%5.2f %-30s mid %+.1f spread %.1f loud %.1f gap %.2f'%(a,b,l[:30],np.median(q),np.percentile(q,85)-np.percentile(q,15),20*np.log10(np.sqrt((G**2).mean())),m*.01))
print(' '.join(f'{q}@{t:.2f}' for q,t in W))
