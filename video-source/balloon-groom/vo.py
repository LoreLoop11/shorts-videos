import sys,json,wave,subprocess,numpy as np,re
N_=sys.argv[1];SR=48000;TEMPO=float(sys.argv[2]) if len(sys.argv)>2 else 1.13
subprocess.run(f'ffmpeg -y -v error -i au/{N_}.mp3 -ac 1 -ar 48000 au/{N_}_r48.wav',shell=True,check=True)
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
def wr(p,x,sr):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
x=rd(f'au/{N_}_r48.wav');f=480;q=np.array([np.abs(x[i:i+f]).max() for i in range(0,len(x)-f,f)])<.012
out=[];mp=[(0,0)];i=0;pos=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]:j+=1
    a=x[i*f:j*f].copy();keep=int((.16 if j-i>38 else .13)*SR);L0=len(a)
    if q[i] and len(a)>keep:
        h=keep//2;l,r=a[:h].copy(),a[-h:].copy();n=240;l[-n:]*=np.linspace(1,0,n);r[:n]*=np.linspace(0,1,n)
        if i==0: a=r; mp+=[((L0-h)/SR,0)]
        else: a=np.concatenate([l,r]); mp+=[((i*f+h)/SR,(pos+h)/SR),((j*f-h)/SR,(pos+h)/SR)]
    out.append(a);pos+=len(a);mp.append((j*f/SR,pos/SR));i=j
y=np.concatenate(out);wr(f'au/{N_}_cut.wav',y,SR)
subprocess.run(f'ffmpeg -y -v error -i au/{N_}_cut.wav -af atempo={TEMPO} -ar 48000 au/{N_}_fast.wav',shell=True,check=True)
y=rd(f'au/{N_}_fast.wav');ref=rd('vo_shark/vo.wav');rms=lambda z:np.sqrt((z[np.abs(z)>.02]**2).mean());g=rms(ref)/rms(y);y=np.clip(y*g,-.97,.97)
D=len(y)/SR+.12;y=np.concatenate([y,np.zeros(int(.12*SR))]);wr(f'vo_{N_}/vo.wav',y,SR)
A=json.load(open(f'au/{N_}.json'));ch,st=A['characters'],A['character_start_times_seconds']
X=[a for a,_ in mp];Y=[b/TEMPO for _,b in mp];W=[];txt=''.join(ch)
for m in re.finditer(r'\S+',txt):W.append([m.group(),round(float(np.interp(st[m.start()],X,Y)),3)])
LN=json.load(open(f'au/{N_}_lines.json'))[1];L=[];k=0;S=[]
e=lambda t:np.abs(y[max(0,int((t-.015)*SR)):int((t+.015)*SR)+1]).max()
for l in LN:
    n=len(l.split());assert ' '.join(w for w,_ in W[k:k+n])==l,(l,W[k:k+n]);s0=W[k][1];S.append(0 if k==0 else min(np.arange(max(0,s0-.18),s0+.05,.01),key=e));k+=n
for i,l in enumerate(LN):L.append([round(float(S[i]),3),round(float(S[i+1] if i<len(S)-1 else D),3),l])
q=lambda w:w.replace('"','').replace('?!','?').replace('...',',')
W=[[q(w),t] for w,t in W];L=[[a,b,q(l)] for a,b,l in L]
json.dump({'dur':round(D,3),'words':W,'lines':L},open(f'vo_{N_}/t.json','w'))
print('dur',D,'gain',g)
for a,b,l in L:print(a,b,l[:50])
print(' '.join(f'{w}@{t:.2f}' for w,t in W))
