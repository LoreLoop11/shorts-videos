"""Places the supplied skin image, unredrawn, on the course renders. usage: compose_skin.py RENDER_DIR SKIN OUT_DIR"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D,K,O=sys.argv[1:4]; W,H=1920,1080
sk=Image.open(K).convert('RGBA'); print(sk.size,sk.getpixel((2,2)))
front,back=sk.crop((40,40,152,264)),sk.crop((264,40,376,264))
if sk.getpixel((2,2))[3]>0:   # opaque background: mask to the figure outline
    m=Image.new('L',(112,224)); q=ImageDraw.Draw(m); q.rectangle((28,0,83,55),fill=255); q.rectangle((0,56,111,139),fill=255); q.rectangle((28,140,83,223),fill=255)
    front.putalpha(m); back.putalpha(m)
def put(im,s,h,cx,top,rot=0,glow=16,ground=False):
    k=h/s.height; s=s.resize((round(s.width*k),h),Image.NEAREST).rotate(rot,Image.BICUBIC,expand=True)
    L=Image.new('RGBA',(W,H)); L.paste(s,(int(cx-s.width/2),top)); a=L.getchannel('A')
    if ground:
        g=Image.new('L',(W,H)); y=top+h; w=s.width*.42; ImageDraw.Draw(g).ellipse((cx-w,y-32,cx+w,y+26),fill=170); im.paste((0,0,0),(0,0),g.filter(ImageFilter.GaussianBlur(12)))
    im.paste((0,0,0),(0,0),a.filter(ImageFilter.GaussianBlur(glow)).point(lambda v:int(v*.7))); im.paste(L,(0,0),a)
def pop(i): return ImageEnhance.Contrast(ImageEnhance.Color(i).enhance(1.12)).enhance(1.07)
def text(im,t,cx,sz):
    F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',sz)
    ImageDraw.Draw(im).text((cx,97),t,font=F,fill='white',anchor='mm',stroke_width=14,stroke_fill='black')
bust=front.crop((0,0,112,112))
# 1: split comparison
X=1210; im=pop(Image.open(f'{D}/easy.png').convert('RGB')); c=Image.new('RGB',(W,H)); c.paste(im,(0,0)); im=c
put(im,front,690,985,275,ground=True)
h=Image.new('RGB',(W,H)); h.paste(Image.open(f'{D}/hard.png').convert('RGB'),(X,0)); put(h,front,560,1540,500,24)
g=ImageEnhance.Brightness(ImageEnhance.Contrast(h.convert('L')).enhance(1.15)).enhance(1.3); g=Image.blend(g,Image.effect_noise(g.size,60),.07).convert('RGB')
im.paste(g.crop((X,0,W,H)),(X,0))
d=ImageDraw.Draw(im); d.rectangle((0,0,X,190),fill='#5cf53c'); d.rectangle((X,0,W,190),fill='#ee2a1c'); d.rectangle((X-8,0,X+8,H),fill='white')
text(im,'Level 1',935,135); text(im,'Last Level',1566,118)
A=Image.new('L',(W*2,H*2)); q=ImageDraw.Draw(A); p0,p1,p2=(1100,420),(1215,235),(1370,335); L,R=[],[]
for i in range(41):
    t=i/40; x,y=[(1-t)**2*a+2*t*(1-t)*b+t*t*e for a,b,e in zip(p0,p1,p2)]; dx,dy=[2*(1-t)*(b-a)+2*t*(e-b) for a,b,e in zip(p0,p1,p2)]
    n=(dx*dx+dy*dy)**.5; w=5+22*t; L.append((2*(x-dy/n*w),2*(y+dx/n*w))); R.append((2*(x+dy/n*w),2*(y-dx/n*w)))
u,v=dx/n,dy/n; q.polygon(L+R[::-1],fill=255); q.polygon([(2*(x-v*62),2*(y+u*62)),(2*(x+u*95),2*(y+v*95)),(2*(x+v*62),2*(y-u*62))],fill=255)
A=A.resize((W,H),Image.LANCZOS); im.paste((0,0,0),(0,0),A.filter(ImageFilter.MaxFilter(15))); im.paste((238,35,25),(0,0),A)
put(im,bust,1120,285,70,-5,30); im.save(f'{O}/steve-speed-run-thumbnail-1.jpg',quality=93)
# 2: reaction + course from behind
im=pop(Image.open(f'{D}/run.png').convert('RGB')); put(im,back,600,1300,430,ground=True); put(im,bust,1240,400,60,-6,30)
im.save(f'{O}/steve-speed-run-thumbnail-2.jpg',quality=93)
