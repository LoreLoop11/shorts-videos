# put the new opening line in place of the old one; everything from "Stop!" on stays exactly where it was
import json,wave,subprocess,re,numpy as np
SR=48000;V='vo_ball/';T=json.load(open('au/t_ball_v2.json'));E=json.load(open('au/env_ball_v2.json'))
w=wave.open('au/vo_ball_v2.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768;cut=3.74
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','au/open0.mp3','-ac','1','-ar','48000']+f+['-f','f32le','-'],capture_output=True).stdout,np.float32)
r=rd([]);h=480;e=np.array([np.abs(r[i:i+h]).max() for i in range(0,len(r)-h,h)]);on=np.where(e>.03)[0];a,b=max(0,on[0]/100-.03),on[-1]/100+.05;tp=max(1.0,(b-a)/3.50);print('speech',a,b,'tempo',tp)
y=rd(['-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={tp}']).copy()
rms=lambda z:np.sqrt((z[np.abs(z)>.02]**2).mean());y*=rms(x)/rms(y);pk=np.abs(y).max();y=np.tanh(y/.9)*.9 if pk>.9 else y
q=np.arange(len(y))/SR;y*=10**(2.5*np.clip(1-q/.7,0,1)/20);f=240;y[:f]*=np.linspace(0,1,f);y[-f*4:]*=np.linspace(1,0,f*4);o0=.08;o=x.copy();o[:int(cut*SR)]=0;i=int(o0*SR);o[i:i+len(y)]=y
assert o0+len(y)/SR<cut,(len(y)/SR)
n=wave.open(V+'vo.wav','wb');n.setnchannels(1);n.setsampwidth(2);n.setframerate(SR);n.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes());n.close()
A=json.load(open('au/open0.json'));t=''.join(A['characters']);W=[A['character_start_times_seconds'][m.start()] for m in re.finditer(r'\S+',t)][1:]
for k,s in enumerate(W):T['words'][k][1]=round(max(.03,o0+(s-a)/tp),3)
json.dump(T,open(V+'t.json','w'));print(T['words'][:13])
k=int(3.7*60);z=np.array([np.sqrt((o[int(j/60*SR):int((j+1)/60*SR)]**2).mean()) for j in range(k)]);old=np.array([np.sqrt((x[int(j/60*SR):int((j+1)/60*SR)]**2).mean()) for j in range(len(E)-2)]);g=np.percentile(np.array(E[:len(old)]),95)/np.percentile(old,95)
json.dump([round(float(min(1,q*g)),4) for q in z]+E[k:],open(V+'env.json','w'))
