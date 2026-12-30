# mood voices: same narrator sound (first half of the style), different delivery (second half)
import numpy as np,os,sys
K='kokoro-multi-lang-v1_0/'; O='kmood/'; os.makedirs(O,exist_ok=True)
for f in os.listdir(K):
    if f!='voices.bin' and not os.path.lexists(O+f): os.symlink(os.path.abspath(K+f),O+f)
v=np.fromfile(K+'voices.bin',np.float32); n=v.size//(510*256); v=v.reshape(n,510,256).copy(); src=v.copy()
def mk_(slot,pros,tim=None):
    t=sum(w*src[i,:,:128] for i,w in (tim or {14:1}).items()); p=sum(w*src[i,:,128:] for i,w in pros.items()); v[slot,:,:128]=t; v[slot,:,128:]=p
M={0:({14:1},),1:({16:1},),2:({17:1},),3:({12:1},),4:({13:1},),5:({26:1},),6:({27:1},),7:({11:1},),8:({14:.5,17:.5},),9:({14:.4,16:.6},),20:({17:.5,16:.5},{14:.8,17:.2}),21:({24:1},)}
for k,a in M.items(): mk_(k,*a)
v.tofile(O+'voices.bin'); print(n)
