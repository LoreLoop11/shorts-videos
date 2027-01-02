# swap in the new "Turn it OFF!" and move everything after it along
import subprocess,wave,json,numpy as np
SR=48000;rd=lambda p:(lambda w:np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768)(wave.open(p))
x=rd('vo_eyes/vo_v1.wav');e=np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,len(x)-480,480)])
q=lambda a,b:(int(a*100)+int(np.argmin(np.convolve(e[int(a*100):int(b*100)],np.ones(3)/3,'same'))))/100
c0,c1=q(11.75,11.97),q(12.68,12.92);print('cut',c0,c1,20*np.log10(e[int(c0*100)]+1e-6),20*np.log10(e[int(c1*100)]+1e-6))
dec=lambda c,i=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+c,input=i,capture_output=True).stdout,np.float32).astype(float)
n=dec(['-i','au/eyes_off.mp3','-ac','1','-ar','48000','-f','f32le','-']);S=lambda a,b:n[int(a*SR):int(b*SR)].copy()
def fd(z,k=240):z=z.copy();z[:k]*=np.linspace(0,1,k);z[-k:]*=np.linspace(1,0,k);return z
A,B=fd(S(.07,.68)),fd(S(.79,1.80));TP=1.14;o=np.concatenate([A,np.zeros(int(.03*SR)),B]);o=dec(['-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={TP}','-f','f32le','-'],o.astype(np.float32).tobytes())
R=lambda z:np.sqrt((z[abs(z)>.02]**2).mean());o=o*R(x)/R(o)*10**(3.5/20);o=fd(np.tanh(o/.95)*.95)
p0,p1=.04,.10;y=np.concatenate([fd(x[:int(c0*SR)]),np.zeros(int(p0*SR)),o,np.zeros(int(p1*SR)),fd(x[int(c1*SR):])])
w=wave.open('vo_eyes/vo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-.98,.98)*32767).astype('<i2').tobytes());w.close()
T=json.load(open('vo_eyes/t_v1.json'));W=T['words'];d=(len(y)-len(x))/SR;t0=c0+p0;k=next(i for i,(a,_) in enumerate(W) if a=='"Turn')
W[k][1]=round(t0+.02,3);W[k+1][1]=round(t0+.33/TP,3);W[k+2][1]=round(t0+(len(A)/SR+.05)/TP,3)
for q_ in W[k+3:]:q_[1]=round(q_[1]+d,3)
T['dur']=round(len(y)/SR,3);i=0
for l in T['lines']:l[0]=W[i][1];i+=len(l[2].split())
T['lines'][0][0]=0
for a,b in zip(T['lines'],T['lines'][1:]):a[1]=b[0]
T['lines'][-1][1]=T['dur'];json.dump(T,open('vo_eyes/t.json','w'))
N=int(T['dur']*60)+4;E=np.array([np.sqrt((y[max(0,int((i/60-.02)*SR)):int((i/60+.02)*SR)+1]**2).mean()) if i/60<len(y)/SR else 0 for i in range(N)]);E=np.clip((E-.012)/(np.percentile(E,95)-.012),0,1);json.dump([round(float(v),4) for v in E],open('vo_eyes/env.json','w'))
print('line',len(o)/SR,'shift',d,'dur',T['dur'],W[k-1:k+5])
