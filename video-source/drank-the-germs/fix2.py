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

d='sherpa-onnx-whisper-small.en/'; import glob
R2=s.OfflineRecognizer.from_whisper(encoder=glob.glob(d+'*encoder.int8.onnx')[0],decoder=glob.glob(d+'*decoder.int8.onnx')[0],tokens=glob.glob(d+'*tokens.txt')[0],num_threads=2)
def wh(a): st=R2.create_stream(); st.accept_waveform(sr,a); R2.decode_stream(st); return st.result.text
i=q0; x=v(L[i]); need={4:'so he',8:'and downs'}[i]
a0,b0=int(round(LN[i][0]*sr)),int(round(LN[i][1]*sr)); old=V[a0:b0]; n=len(old); C=[]
for dd in(-.045,-.0375,-.0225,-.0075,.0075,.0225,.0375,.045):
    a=gen(x,SP[i]*(1+dd)); C.append((abs(len(a)-n),dd,a))
for df,dd,a in sorted(C,key=lambda q:q[0]):
    d_=len(a)-n
    if d_>0 and np.abs(a[n:]).max()>=.03: continue
    if df>1900: continue
    a=np.pad(a,(0,-d_)) if d_<0 else a[:n]; a=a*np.sqrt((old**2).mean()/(a**2).mean()); g=words(a); h0=words(old)
    a1=' '.join(q[0] for q in g).lower(); a2=wh(a); ok=need in a1 and need in a2.lower()
    sm=difflib.SequenceMatcher(None,[q[0] for q in h0],[q[0] for q in g],autojunk=False); dr=max(abs(g[j+k][1]-h0[p+k][1]) for p,j,m in sm.get_matching_blocks() for k in range(m))
    print(i,dd,round(d_/24),'ms drift',round(dr*1000),ok,a2,flush=True)
    if ok: np.save(f'../vo3/{i}.npy',a); print(i,'SAVED'); break
