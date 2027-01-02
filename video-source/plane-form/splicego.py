import subprocess,wave,json,numpy as np
SR=48000;rd=lambda p:(lambda w:np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768)(wave.open(p))
x=rd('vo_plane/vo_v2.wav');e=np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,len(x)-480,480)])
q=lambda a,b:(int(a*100)+int(np.argmin(np.convolve(e[int(a*100):int(b*100)],np.ones(3)/3,'same'))))/100
c0,c1=q(26.15,26.45),q(26.95,27.2);print('cut',c0,c1,20*np.log10(e[int(c0*100)]+1e-6),20*np.log10(e[int(c1*100)]+1e-6))
n=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','au/plane_go.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
n=n[int(4.42*SR):int(5.72*SR)];f=480;on=np.array([abs(n[i:i+f]).max() for i in range(0,len(n)-f,f)])>.012;o=[];i=0
while i<len(on):
    j=i
    while j<len(on) and on[j]==on[i]:j+=1
    s=n[i*f:j*f].copy()
    if not on[i]:
        if i==0 or j==len(on):s=s[:0]
        elif len(s)>.13*SR:
            h=int(.065*SR);l,r=s[:h],s[-h:];l[-240:]*=np.linspace(1,0,240);r[:240]*=np.linspace(0,1,240);s=np.concatenate([l,r])
    o.append(s);i=j
o=np.concatenate(o);o=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','atempo=1.16','-f','f32le','-'],input=o.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
R=lambda z:np.sqrt((z[abs(z)>.02]**2).mean());o=o*R(x)/R(o)*10**(2.5/20);o=np.tanh(o*1.0/.9)*.9   # three decibels over the rest, soft top
k=240;o[:k]*=np.linspace(0,1,k);o[-k:]*=np.linspace(1,0,k);b=x[int(c1*SR):].copy();b[:k]*=np.linspace(0,1,k)
a=x[:int(c0*SR)].copy();a[-k:]*=np.linspace(1,0,k);y=np.concatenate([a,np.zeros(int(.05*SR)),o,np.zeros(int(.07*SR)),b]);w=wave.open('vo_plane/vo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-.98,.98)*32767).astype('<i2').tobytes());w.close()
T=json.load(open('vo_plane/t_v2.json'));T['dur']=round(len(y)/SR,3);T.pop('cal',None);json.dump(T,open('vo_plane/t.json','w'));print('new line',len(o)/SR,'dur',T['dur'])
