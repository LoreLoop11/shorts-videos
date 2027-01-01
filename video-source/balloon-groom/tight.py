# tight.py: shorten the dead air near the end of the balloon narration. Cuts only silence, moves every later word, line and mouth value with it
import wave,json,numpy as np
V='../vo_ball_v1/';O='../vo_ball/';w=wave.open(V+'vo.wav');SR=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32);assert w.getnchannels()==1
G=[(47.08,47.50,.20),(48.68,49.18,.24),(50.66,51.62,.26),(52.26,52.66,.24),(53.14,53.56,.24),(55.26,55.78,.20),(58.54,58.98,.20),(60.96,61.92,.34),(62.28,62.58,.18),(64.68,65.72,.50)]
# the room left after a word stays, the cut comes out of the later part of each gap
C=[(a+k*.6,b-k*.4) for a,b,k in G]
T=json.load(open(V+'t.json'));E=json.load(open(V+'env.json'))
def m(t):
    d=0
    for a,b in C:
        if t>=b:d+=b-a
        elif t>a:d+=t-a
    return round(t-d,3)
p=[];q=0
for a,b in C:
    s=x[int(q*SR):int(a*SR)].copy();n=int(.006*SR);s[-n:]*=np.linspace(1,0,n);
    if p:s[:n]*=np.linspace(0,1,n)
    p.append(s);q=b
s=x[int(q*SR):].copy();s[:n]*=np.linspace(0,1,n);p.append(s);y=np.concatenate(p)
o=wave.open(O+'vo.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(np.clip(y,-32767,32767).astype('<i2').tobytes());o.close()
D=m(T['dur']);e=np.array(E);n=int(len(e)*D/T['dur']);inv_t=np.arange(0,T['dur']+.02,.001);inv=np.array([m(t) for t in inv_t])
N=int(D*60)+2;src=np.interp(np.arange(N)/60,inv,inv_t);ee=np.interp(src*60,np.arange(len(e)),e)
json.dump([round(float(v),4) for v in ee],open(O+'env.json','w'))
T2=dict(T,dur=D,words=[[a,m(t)] for a,t in T['words']],lines=[[m(a),m(b),l] for a,b,l in T['lines']]);json.dump(T2,open(O+'t.json','w'))
print('was',T['dur'],'now',D,'audio',len(y)/SR,[(a,t) for a,t in T2['words'] if t>46])
