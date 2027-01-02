import subprocess,wave,json,numpy as np
SR=48000;rd=lambda p:(lambda w:np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768)(wave.open(p))
x=rd('vo_lift/vo.wav');e=np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,len(x)-480,480)])
q=lambda a,b:(int(a*100)+int(np.argmin(np.convolve(e[int(a*100):int(b*100)],np.ones(5)/5,'same'))))/100
c0,c1=q(25.45,26.15),q(30.45,30.75);print('cuts',c0,c1,20*np.log10(e[int(c0*100)]+1e-6),20*np.log10(e[int(c1*100)]+1e-6));print(' '.join('%.0f'%(20*np.log10(v+1e-5)) for v in e[2510:2660:3]))
n=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','au/lift5.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
f=480;on=np.array([abs(n[i:i+f]).max() for i in range(0,len(n)-f,f)])>.012;o=[];i=0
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
R=lambda z:np.sqrt((z[abs(z)>.02]**2).mean());o=np.clip(o*R(x[int(c0*SR):int(c1*SR)])/R(o),-.97,.97)
k=240;o[:k]*=np.linspace(0,1,k);o[-k:]*=np.linspace(1,0,k);a=x[:int(c0*SR)].copy();b=x[int(c1*SR):].copy();a[-k:]*=np.linspace(1,0,k);b[:k]*=np.linspace(0,1,k);g=np.zeros(int(.08*SR))
y=np.concatenate([a,g,o,g,b]);w=wave.open('vo_lift/vo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
T=json.load(open('vo_lift/t.json'));T['dur']=round(len(y)/SR,3);json.dump(T,open('vo_lift/t.json','w'));print('new line',len(o)/SR,'dur',T['dur'])
