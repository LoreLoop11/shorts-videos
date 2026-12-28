import sys; NM=sys.argv[1]; sys.argv=['x','14','1','2']
from tts6 import *; import json,difflib,re,glob,os
from scr import A; L=[q[0] for q in A[NM]]; O='../vo_'+NM+'/'; os.makedirs(O,exist_ok=True)
t=mk(); SP=[q[1] for q in A[NM]]; GAP=[q[2] for q in A[NM]]
z='sherpa-onnx-zipformer-gigaspeech-2023-12-12/'
r=s.OfflineRecognizer.from_transducer(encoder=z+'encoder-epoch-30-avg-1.int8.onnx',decoder=z+'decoder-epoch-30-avg-1.onnx',joiner=z+'joiner-epoch-30-avg-1.int8.onnx',tokens=z+'tokens.txt',num_threads=2)
T=0;P=[];W=[];LN=[];sr=24000
v_=lambda x:re.sub(r'\b([Tt])he(?= [aeiou])','theev',x)
tx=lambda l:v_(l.replace('St. Louis','Saint Lewis'))
nm=lambda w:re.sub(r"[^a-z0-9]",'',w.lower())
for li,(l,sp,g) in enumerate(zip(L,SP,GAP)):
    if l=='Chirp.':
        W.append([l,round(T,3)]);LN.append([round(T,3),round(T+.3,3),l]);P.append(np.zeros(int((.3+g)*sr),np.float32));T+=.3+g;continue
    a=np.array(t.generate(tx(l),sid=14,speed=sp).samples,dtype=np.float32)
    k=np.where(np.abs(a)>.012)[0];a=a[max(0,k[0]-300):k[-1]+900]
    # tighten internal silences longer than .22s
    f=240;e=np.array([np.abs(a[i:i+f]).max() for i in range(0,len(a)-f,f)]);keep=np.ones(len(a),bool);run=0
    for i,x in enumerate(e):
        run=run+1 if x<.012 else 0
        if run>20: keep[i*f:(i+1)*f]=False
    a=a[keep]
    st=r.create_stream();st.accept_waveform(sr,a);r.decode_stream(st)
    hw=[]
    for tok,ts in zip(st.result.tokens,st.result.timestamps):
        if tok[0] in ' ▁' or not hw: hw.append([tok.strip(' ▁'),ts])
        else: hw[-1][0]+=tok
    sw=l.split();[h.__setitem__(0,{'SAINT':'ST','LEWIS':'LOUIS'}.get(h[0],h[0])) for h in hw];hw=[h for h in hw if nm(h[0])!='eighteen' or not h.__setitem__(0,'EIGHTEEN')];hw=[[('1850s' if h[0]=='EIGHTEEN' else h[0]),h[1]] for h in hw if nm(h[0])!='fifties'];sm=difflib.SequenceMatcher(None,[nm(w) for w in sw],[nm(w[0]) for w in hw],autojunk=False);tm=[None]*len(sw)
    for i,j,n in sm.get_matching_blocks():
        for q in range(n): tm[i+q]=hw[j+q][1]
    d=len(a)/sr; miss=sum(x is None for x in tm)
    if tm[0] is None: tm[0]=0
    i=0
    while i<len(tm):
        if tm[i] is None:
            j=i
            while j<len(tm) and tm[j] is None:j+=1
            hi=tm[j] if j<len(tm) else d-.15
            for q in range(i,j): tm[q]=tm[i-1]+(hi-tm[i-1])*(q-i+1)/(j-i+1)
            i=j
        else:i+=1
    for w,x in zip(sw,tm): W.append([w,round(T+max(0,x-.03),3)])
    LN.append([round(T,3),round(T+d,3),l]);P+=[a.astype(np.float32),np.zeros(int(g*sr),np.float32)]
    print(f'{T:6.2f} {d:5.2f} miss{miss} | {st.result.text}');T+=d+g
x=np.concatenate(P);save(O+'vo.wav',x/np.abs(x).max()*.95,sr);json.dump({'dur':len(x)/sr,'words':W,'lines':LN},open(O+'t.json','w'));print('total',len(x)/sr,'wpm',len(W)/(len(x)/sr)*60)
