import sherpa_onnx as s,numpy as np,sys,wave
from lines15 import L
d='kokoro-multi-lang-v1_0/'
def mk(): return s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon='lex3.txt'),num_threads=int(sys.argv[3]) if len(sys.argv)>3 else 1)))
def save(p,a,sr):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes());w.close()
def f0(a,sr):
    o=[];n=int(.04*sr)
    for k in range(0,len(a)-2*n,n):
        x=a[k:k+2*n]
        if (x**2).mean()<1e-3: continue
        c=np.correlate(x,x,'full')[2*n-1:];lo,hi=int(sr/300),int(sr/70);j=lo+c[lo:hi].argmax()
        if c[j]>.45*c[0]:o.append(sr/j)
    return np.percentile(o,[10,50,90]).round()
if __name__=='__main__':
    sid=int(sys.argv[1]);t=mk();a=t.generate(' '.join(L[:4]),sid=sid,speed=1.15);x=np.array(a.samples);save(f'../vo/t{sid}.wav',x,a.sample_rate);print(sid,'dur',round(len(x)/a.sample_rate,1),'wpm',round(sum(len(l.split()) for l in L[:4])/(len(x)/a.sample_rate)*60),'pitch',f0(x,a.sample_rate))
