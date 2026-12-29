import sys;A=sys.argv;sys.argv=['x','x','1']
from voc_all import *;import time
k,eng,sid,seed=A[1],A[2],int(A[3]),int(A[4])
P="Okay, so get this. There's a guy, right, and he's standing in the middle of the desert, and he has no idea what's about to happen. But honestly? He doesn't even care! He just keeps on walking."
a=mk(eng).generate(P,sid=sid,speed=1.05);ref=np.array(a.samples,np.float32);rs=a.sample_rate
d='../tts2/x_pocket/sherpa-onnx-pocket-tts-2026-01-26/'
t=s.OfflineTts(s.OfflineTtsConfig(model=C(pocket=s.OfflineTtsPocketModelConfig(lm_flow=d+'lm_flow.onnx',lm_main=d+'lm_main.onnx',encoder=d+'encoder.onnx',decoder=d+'decoder.onnx',text_conditioner=d+'text_conditioner.onnx',vocab_json=d+'vocab.json',token_scores_json=d+'token_scores.json'),num_threads=1)))
g=s.GenerationConfig();g.reference_audio=ref;g.reference_sample_rate=rs;g.num_steps=4;g.extra={'seed':str(seed),'temperature':'0.7'}
from scr import A as SC
L=[(n,q[0]) for n,q in enumerate(SC['soap'])]
z='sherpa-onnx-zipformer-gigaspeech-2023-12-12/'
r=s.OfflineRecognizer.from_transducer(encoder=z+'encoder-epoch-30-avg-1.int8.onnx',decoder=z+'decoder-epoch-30-avg-1.onnx',joiner=z+'joiner-epoch-30-avg-1.int8.onnx',tokens=z+'tokens.txt',num_threads=1)
import re,difflib
nm=lambda l:re.sub(r"[^a-z ]",'',l.lower()).split()
pt=int(A[5]);os.makedirs('../vo_soap4',exist_ok=True)
for n,l in L[pt::3]:
    best=None
    for sd in (seed,11,22,33):
        g.extra={'seed':str(sd),'temperature':'0.7'}
        a=t.generate(l,g);x=np.array(a.samples,np.float32);q=np.where(np.abs(x)>.01)[0];x=x[max(0,q[0]-200):q[-1]+1500]
        o=r.create_stream();o.accept_waveform(a.sample_rate,x);r.decode_stream(o)
        m=difflib.SequenceMatcher(None,nm(l),nm(o.result.text)).ratio()
        if best is None or m>best[0]: best=(m,sd,x,o.result.text)
        if m>.99: break
    np.save(f'../vo_soap4/{n}.npy',best[2]);print(n,a.sample_rate,f'{len(best[2])/a.sample_rate:.2f}s m{best[0]:.2f} seed{best[1]} {best[3]}',flush=True)
