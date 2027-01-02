# camera/motion smoothness: global shift per frame by phase correlation, then flag sudden changes of speed
import numpy as np,subprocess,sys
w,h=108,192;r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,h,w).astype(float);d=np.abs(np.diff(F,axis=0)).mean((1,2))
# jerk: a frame whose change is much bigger or smaller than both neighbours' average
o=[]
for i in range(3,len(d)-3):
    m=np.median(np.r_[d[i-3:i],d[i+1:i+4]])
    if d[i]>2.2*m+2.5 or (m>6 and d[i]<.4*m):o.append((round((i+1)/60,2),round(d[i],1),round(m,1)))
print(len(o),o)
fast=[(round(i/60,2),round(d[i:i+6].mean(),1)) for i in range(0,len(d)-6,6) if d[i:i+6].mean()>11];print('fast',fast)
