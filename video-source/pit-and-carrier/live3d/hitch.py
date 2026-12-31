import subprocess,numpy as np,sys
f=sys.argv[1];p=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f,'-vf','scale=54:96','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(p,'u1').reshape(-1,96,54).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2))
m=np.array([np.median(d[max(0,i-4):i+5]) for i in range(len(d))])
s=[(round((i+1)/60,2),round(d[i],1),round(m[i],1)) for i in range(len(d)) if d[i]>3*m[i]+2]
print(len(a),'frames; jumps (time,diff,neighbours):',s)
print('repeated frames:',int((d<.02).sum()))
