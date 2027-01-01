"""usage: compose.py RENDER_DIR OUT_DIR"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D,O=sys.argv[1:3]; W,H=1920,1080
def face(im,n,width,cx,top):
    f=Image.open(f'{D}/{n}.png').convert('RGBA'); f=f.crop(f.getbbox()); k=width/f.width
    f=f.resize((width,int(f.height*k)),Image.LANCZOS); a=Image.new('L',(W,H)); a.paste(f.getchannel('A'),(cx,top))
    sh=a.filter(ImageFilter.GaussianBlur(28)).point(lambda v:int(v*.65)); im.paste((0,0,0),(0,0),sh); im.paste(f,(cx,top),f)
def pop(i): return ImageEnhance.Contrast(ImageEnhance.Color(i).enhance(1.12)).enhance(1.07)
# 1: split comparison
im=Image.new('RGB',(W,H),'white'); X=1210
im.paste(pop(Image.open(f'{D}/easy.png').convert('RGB')),(0,0))
h=Image.open(f'{D}/hard.png').convert('L'); h=ImageEnhance.Brightness(ImageEnhance.Contrast(h).enhance(1.15)).enhance(1.25)
h=Image.blend(h,Image.effect_noise(h.size,60),.07).convert('RGB'); im.paste(h,(X,0))
d=ImageDraw.Draw(im); d.rectangle((0,0,X,190),fill='#5cf53c'); d.rectangle((X,0,W,190),fill='#ee2a1c'); d.rectangle((X-8,0,X+8,H),fill='white')
def text(t,cx,sz):
    F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',sz)
    s=Image.new('L',(W,H)); ImageDraw.Draw(s).text((cx+5,106),t,font=F,fill=200,anchor='mm',stroke_width=18); im.paste((0,0,0),(0,0),s.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(im).text((cx,97),t,font=F,fill='white',anchor='mm',stroke_width=13,stroke_fill='black')
text('Level 1',905,140); text('Last Level',1566,118)
# curved arrow, supersampled
A=Image.new('L',(W*2,H*2)); q=ImageDraw.Draw(A); p0,p1,p2=(1085,430),(1215,235),(1385,345)
L,Rr=[],[]
for i in range(41):
    t=i/40; x=(1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0]; y=(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]
    dx=2*(1-t)*(p1[0]-p0[0])+2*t*(p2[0]-p1[0]); dy=2*(1-t)*(p1[1]-p0[1])+2*t*(p2[1]-p1[1]); n=(dx*dx+dy*dy)**.5; w=5+22*t
    L.append((2*(x-dy/n*w),2*(y+dx/n*w))); Rr.append((2*(x+dy/n*w),2*(y-dx/n*w)))
q.polygon(L+Rr[::-1],fill=255); ux,uy=dx/n,dy/n
q.polygon([(2*(x-uy*62),2*(y+ux*62)),(2*(x+ux*95),2*(y+uy*95)),(2*(x+uy*62),2*(y-ux*62))],fill=255)
A=A.resize((W,H),Image.LANCZOS); im.paste((0,0,0),(0,0),A.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1))); im.paste((238,35,25),(0,0),A)
face(im,'face_gasp',820,-130,30); im.save(f'{O}/rainbow-run-thumbnail-1.jpg',quality=93)
# 2: reaction + course
im=pop(Image.open(f'{D}/run.png').convert('RGB')); face(im,'face_scream',900,-60,40); im.save(f'{O}/rainbow-run-thumbnail-2.jpg',quality=93)
