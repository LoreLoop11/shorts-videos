# fill in-between frames by optical flow: tween.py seq first last -> p/<seq>_qKKK.jpg, K = quarter frames
import sys,cv2,numpy as np
D=__file__.rsplit('/',1)[0]+'/p/'; import os
s,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(1); cv2.setNumThreads(1)
def warp(I,F,t):
    h,w=F.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(I,X+F[...,0]*t,Y+F[...,1]*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
L=[k for k in range(a,b+1) if os.path.exists(D+f'{s}_{k:02d}.png')]
for i,j in zip(L,L[1:]):
    n=4*(j-i); A,B=[cv2.imread(D+f'{s}_{k:02d}.png')[:,:,:3] for k in(i,j)]; g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(A,B)]
    cv2.imwrite(D+f'{s}_q{i*4:03d}.jpg',A,[1,94]); cv2.imwrite(D+f'{s}_q{j*4:03d}.jpg',B,[1,94])
    AB=dis.calc(g[0],g[1],None); BA=dis.calc(g[1],g[0],None); AB=cv2.GaussianBlur(AB,(0,0),3); BA=cv2.GaussianBlur(BA,(0,0),3)
    for q in range(1,n):
        t=q/n; Fa=warp(AB,AB,-t); Fb=warp(BA,BA,-(1-t)); Wa=warp(A,Fa,-t).astype(np.float32); Wb=warp(B,Fb,-(1-t)).astype(np.float32)
        d=np.abs(Wa-Wb).mean(2,keepdims=True); m=np.clip((d-14)/40,0,1); near=Wa if t<.5 else Wb
        O=(Wa*(1-t)+Wb*t)*(1-m)+near*m; cv2.imwrite(D+f'{s}_q{i*4+q:03d}.jpg',O.astype(np.uint8),[1,93])
