# cut the red underwater hull off the ship plates and record the waterline
import numpy as np,json; from PIL import Image
o={}
for n in('side','sideb','airship','airbare'):
    im=np.array(Image.open(f'../isl/p/{n}.png').convert('RGBA')).astype(float); h,w=im.shape[:2]; r,g,b,a=[im[...,i] for i in range(4)]
    red=(a>60)&(r>g*1.35)&(r>b*1.25)&(r>70)&(abs(g-b)<45); red[:int(h*(.60 if 's' ==n[0] else .535))]=0
    top=np.full(w,h)
    for x in range(w):
        k=np.where(red[:,x])[0]
        if len(k)>6: top[x]=k[0]
    xs=np.where(top<h)[0]; f=np.polyfit(xs,top[xs],5); pts=[]
    q=top[xs[0]:xs[-1]+1].astype(float); T=np.array([np.median(q[max(0,k-15):k+16]) for k in range(len(q))])
    if n[0]=='a':
        hp=[(234,1350),(400,1290),(560,1215),(700,1130),(850,1010),(980,880),(1080,760),(1132,705)]; hx=[150+p[0]/2 for p in hp]; hy=[620+p[1]/2 for p in hp]; xs=np.arange(int(hx[0]),int(hx[-1])+1); T=np.interp(xs,hx,hy); im[int(hy[0]):,:xs[0],3]=0; im[int(hy[-1]):,xs[-1]+1:,3]=0
    for i,x in enumerate(range(xs[0],xs[-1]+1)): im[min(h,int(T[i])+int(.004*h)):,x,3]=0
    # drop leftovers right of the bow under the line
    if n[0]=='s': im[int(T[-1])+8:,xs[-1]+1:,3]=0
    for x in range(xs[0],xs[-1]+1,max(1,(xs[-1]-xs[0])//16)): pts.append([round((x/w-.5)*1404,1),round((T[x-xs[0]]/h-.5)*2496,1)])
    Image.fromarray(im.astype('uint8')).save(f'p/{n}.png'); o[n]=pts; print(n,pts[0],pts[-1])
open('wl.js','w').write('window.WL='+json.dumps(o))
