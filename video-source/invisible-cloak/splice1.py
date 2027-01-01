# put the new first line in front of the old lines 2-13
import json,subprocess,wave,numpy as np,re
w=wave.open('vo_cloak_v1/vo.wav');SR=w.getframerate();old=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768;T=json.load(open('vo_cloak_v1/t.json'));print(SR,w.getnchannels())
TEMPO=1.13
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','au/cloak_l1.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
h=int(.01*SR);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);on=e>.012*max(1,0)+0;idx=np.where(on)[0];a0=max(0,idx[0]-2);a1=min(len(e),idx[-1]+6)
keep=np.zeros(len(e),bool);keep[a0:a1]=True;run=0
for i in range(a0,a1):
    run=0 if on[i] else run+1
    if run>20:keep[i]=False
print('on',idx[0]*.01,idx[-1]*.01,'kept',keep.sum()*.01);segs=[];i=0
while i<len(keep):
    if keep[i]:
        j=i
        while j<len(keep) and keep[j]:j+=1
        segs.append((i,j));i=j
    else:i+=1
f=int(.006*SR);out=np.zeros(0)
for a,b in segs:
    s=x[a*h:b*h].copy();s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);out=np.concatenate([out,s])
mp=lambda t:float(keep[:int(t/.01)].sum())*.01/TEMPO
out=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=out.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
L=lambda s:np.sqrt((s[np.abs(s)>.01]**2).mean())
l2=T['words'][20][1];c=int((l2-.06)*SR);rest=old[c:];g=L(rest)/L(out)*10**(2.0/20);out*=g;out=np.tanh(out/.95)*.95;pad=int(.10*SR);new=np.concatenate([out,np.zeros(pad),rest]);d=(len(out)+pad-c)/SR
r=json.load(open('au/cloak_l1_raw.json'));W=[];cur='';t0=0;dp=0
for ch,s in zip(r['characters']+[' '],r['character_start_times_seconds']+[9]):
    if ch=='[':dp=1
    if dp:
        if ch==']':dp=0
        continue
    if ch==' ':
        if cur:W.append([cur.lower() if cur!='A' else 'A',round(mp(t0),3)]);cur=''
    else:
        if not cur:t0=s
        cur+=ch
W=[[re.sub('king','king',a),t] for a,t in W];print(W);assert len(W)==20
T['words']=W+[[a,round(t+d,3)] for a,t in T['words'][20:]];T['dur']=round(len(new)/SR,3);li=T['lines'];li[0]=[0,round(len(out)/SR,3),'A tailor sold a thief a cloak that nobody can see?! And sold the king glasses that can see everything?!'];T['lines']=[li[0]]+[[a+d,b+d,q] for a,b,q in li[1:]]
o=wave.open('vo_cloak/vo.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(new,-1,1)*32767).astype('<i2').tobytes());o.close();json.dump(T,open('vo_cloak/t.json','w'));print('shift',d,'dur',T['dur'])
