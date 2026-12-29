import numpy as np,json,re,difflib,wave,sherpa_onnx as s
sr=24000;J=json.load(open('../vo_soap/t.json'));LN=J['lines'];OW=J['words']
z='sherpa-onnx-zipformer-gigaspeech-2023-12-12/'
r=s.OfflineRecognizer.from_transducer(encoder=z+'encoder-epoch-30-avg-1.int8.onnx',decoder=z+'decoder-epoch-30-avg-1.onnx',joiner=z+'joiner-epoch-30-avg-1.int8.onnx',tokens=z+'tokens.txt',num_threads=3)
nm=lambda w:re.sub(r"[^a-z0-9]",'',w.lower())
def words(x,sw):
    o=r.create_stream();o.accept_waveform(sr,x);r.decode_stream(o);hw=[]
    for tok,ts in zip(o.result.tokens,o.result.timestamps):
        if tok[0] in ' ▁' or not hw: hw.append([tok.strip(' ▁'),ts])
        else: hw[-1][0]+=tok
    tm=[None]*len(sw)
    for i,j,n in difflib.SequenceMatcher(None,[nm(w) for w in sw],[nm(w[0]) for w in hw],autojunk=False).get_matching_blocks():
        for q in range(n): tm[i+q]=max(0,hw[j+q][1]-.03)
    print(sum(a is None for a in tm),'missing',end=' ');k=[i for i,a in enumerate(tm) if a is not None]
    return list(np.interp(range(len(sw)),k,[tm[i] for i in k]))
def tight(a,mx=17):
    f=240;keep=np.ones(len(a),bool);run=0
    for i in range(len(a)//f):
        run=run+1 if np.abs(a[i*f:(i+1)*f]).max()<.012 else 0
        if run>mx: keep[i*f:(i+1)*f]=False
    return a[keep]
P=[];W=[];L2=[];T=0
for n,(a0,a1,l) in enumerate(LN):
    sw=l.split()
    if n==15:
        x=X0;tm=T0[:len(sw)];x=x[:int((T0[len(sw)]-.01)*sr)].copy();x[-240:]*=np.linspace(1,0,240)
    else:
        x=np.load(f'../vo_soap4/{n}.npy');x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.12;k=np.where(np.abs(x)>.01)[0];x=tight(x[max(0,k[0]-120):k[-1]+900]);x[-200:]*=np.linspace(1,0,200);tm=words(x,sw)
        if n==0: X0,T0=x,tm
    tm[0]=0
    W+=[[w,round(T+t,3)] for w,t in zip(sw,tm)];d=len(x)/sr;L2.append([round(T,3),round(T+d,3),l])
    g=(LN[n+1][0]-a1) if n<15 else 0; g=min(.32,max(.24,g)); g=g if n<15 else 0
    P+=[x,np.zeros(int(g*sr),np.float32)];T+=d+g
x=np.concatenate(P);x=np.tanh(x*1.0);x=x/np.abs(x).max()*.95;D=len(x)/sr
w=wave.open('../vo_soap4/vo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
assert [a for a,_ in OW]==[a for a,_ in W],(len(OW),len(W))
ox=[t for _,t in OW]+[J['dur']];nx=[t for _,t in W]+[D]
cuts=[float(a) for a in re.findall(r'^\[([\d.]+),[01],t=>',open('../v7/soap.js').read(),re.M)];mp=[[c,round(float(np.interp(c,ox,nx)),3)] for c in cuts]+[[J['dur'],D]]
json.dump({'dur':D,'words':W,'lines':L2,'map':mp},open('../vo_soap4/t.json','w'))
print('\ntotal',round(D,2),'wpm',round(len(W)/D*60));print([(a,b,round((mp[i+1][1]-b)/(mp[i+1][0]-a),2)) for i,(a,b) in enumerate(mp[:-1])])
