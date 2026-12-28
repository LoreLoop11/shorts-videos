import sys; q0=int(sys.argv[1]); sys.argv=['x','14','1','2']
from tts3 import *; import json,re,difflib
t=mk(); sr=24000; SP=eval(re.search(r'SP=(\[[^\]]*\])',open('vo5.py').read()).group(1)); LN=json.load(open('../vo2/t.json'))['lines']
w=wave.open('../vo2/vo.wav'); V=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32767
z='sherpa-onnx-zipformer-gigaspeech-2023-12-12/'
r=s.OfflineRecognizer.from_transducer(encoder=z+'encoder-epoch-30-avg-1.int8.onnx',decoder=z+'decoder-epoch-30-avg-1.onnx',joiner=z+'joiner-epoch-30-avg-1.int8.onnx',tokens=z+'tokens.txt',num_threads=2)
def words(a):
    st=r.create_stream(); st.accept_waveform(sr,a); r.decode_stream(st); h=[]
    for k,ts in zip(st.result.tokens,st.result.timestamps):
        if k[0] in ' ▁' or not h: h.append([k.strip(' ▁'),ts])
        else: h[-1][0]+=k
    return h
def gen(x,sp):
    a=np.array(t.generate(x,sid=14,speed=sp).samples,dtype=np.float32); k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-300):k[-1]+900]
    f=240;e=np.array([np.abs(a[i:i+f]).max() for i in range(0,len(a)-f,f)]);keep=np.ones(len(a),bool);run=0
    for i,x in enumerate(e):
        run=run+1 if x<.012 else 0
        if run>20: keep[i*f:(i+1)*f]=False
    return a[keep]
v=lambda x:re.sub(r'\b([Tt])he(?= [aeiou])','theev',x)
for i in range(q0,18,2):
    x=v(L[i])
    if not re.search(r'\b[Tt]he\b',x): continue
    a0,b0=int(round(LN[i][0]*sr)),int(round(LN[i][1]*sr)); old=V[a0:b0]; n=len(old); best=None
    for sp in[SP[i]*(1+d) for d in(-.03,-.015,0,.015,.03)]:
        a=gen(x,sp)
        if best is None or abs(len(a)-n)<abs(len(best)-n): best=a
    a=best; d=len(a)-n
    # finish the match by padding or trimming the silent tail only
    a=np.pad(a,(0,-d)) if d<0 else a[:n] if np.abs(a[n:]).max()<.02 else a
    a=a*np.sqrt((old**2).mean()/(a**2).mean()); h0,h1=words(old),words(a); sm=difflib.SequenceMatcher(None,[q[0] for q in h0],[q[0] for q in h1],autojunk=False); dr=[h1[j+k][1]-h0[p+k][1] for p,j,m in sm.get_matching_blocks() for k in range(m)]
    np.save(f'../vo3/{i}.npy',a); print(i,'len diff ms',round(d/24),'final',len(a)-n,'| caption drift ms max',round(max(map(abs,dr))*1000),'mean',round(np.mean(np.abs(dr))*1000),'|',' '.join(q[0] for q in h1),flush=True)
