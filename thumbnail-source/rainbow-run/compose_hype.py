"""Higher-energy layouts with the supplied skin image. usage: compose_hype.py RENDER_DIR SKIN OUT_DIR"""
import sys,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
D,K,O=sys.argv[1:4]; W,H=1920,1080; random.seed(7)
sk=Image.open(K).convert('RGBA'); front,back=sk.crop((40,40,152,264)),sk.crop((264,40,376,264)); bust=front.crop((0,0,112,112))
def layer(s,h,cx,cy,rot):
    s=s.resize((round(s.width*h/s.height),h),Image.NEAREST).rotate(rot,Image.BICUBIC,expand=True)
    L=Image.new('RGBA',(W,H)); L.paste(s,(int(cx-s.width/2),int(cy-s.height/2))); return L
def put(im,s,h,cx,cy,rot=0,rim=None,edge=0,trail=None):
    L=layer(s,h,cx,cy,rot); a=L.getchannel('A')
    if trail:
        for k in range(7,0,-1):
            G=ImageChops.offset(L,int(trail[0]*k),int(trail[1]*k)); im.paste(G,(0,0),G.getchannel('A').filter(ImageFilter.GaussianBlur(3+k)).point(lambda v,k=k:int(v*(.42-.05*k))))
    if rim: im.paste(rim,(0,0),a.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(26)))
    else: im.paste((0,0,0),(0,0),a.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.75)))
    if edge: im.paste((255,255,255),(0,0),a.filter(ImageFilter.MaxFilter(edge)))
    im.paste(L,(0,0),a)
def lines(im,cx,cy,r0,n,col,al,box):
    m=Image.new('L',(W,H)); q=ImageDraw.Draw(m)
    for i in range(n):
        t=2*math.pi*(i+random.random()*.7)/n; r=r0*random.uniform(1,1.6); w=random.uniform(.004,.014)
        q.polygon([(cx+r*math.cos(t),cy+r*math.sin(t))]+[(cx+2400*math.cos(t+s*w),cy+2400*math.sin(t+s*w)) for s in(-1,1)],fill=al)
    c=Image.new('L',(W,H)); c.paste(m.filter(ImageFilter.GaussianBlur(1)).crop(box),box[:2]); im.paste(col,(0,0),c)
def vignette(im,col,s):
    m=Image.new('L',(W,H),255); ImageDraw.Draw(m).ellipse((-120,-160,W+120,H+160),fill=0); im.paste(col,(0,0),m.filter(ImageFilter.GaussianBlur(170)).point(lambda v:int(v*s)))
def pop(i): return ImageEnhance.Contrast(ImageEnhance.Color(i).enhance(1.25)).enhance(1.12)
def text(im,t,cx,sz):
    F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',sz); ImageDraw.Draw(im).text((cx,97),t,font=F,fill='white',anchor='mm',stroke_width=15,stroke_fill='black')
# 1: split comparison
X=1210; im=Image.new('RGB',(W,H)); im.paste(pop(Image.open(f'{D}/easy.png').convert('RGB')),(0,0))
lines(im,990,620,430,60,(255,255,255),150,(0,190,X,H)); put(im,front,690,985,625,7,trail=(-16,5))
h=Image.new('RGB',(W,H)); h.paste(Image.open(f'{D}/hard.png').convert('RGB'),(X,0)); h=ImageEnhance.Brightness(ImageEnhance.Contrast(h.convert('L')).enhance(1.2)).enhance(1.3).convert('RGB')
red=Image.new('RGB',(W,H),(255,40,25)); h=Image.blend(h,ImageChops.multiply(h,red),.8)
lines(h,1560,760,330,46,(255,70,40),110,(X,190,W,H))
put(h,front,600,1560,800,38,rim=(120,0,0),trail=(-9,-22)); im.paste(h.crop((X,0,W,H)),(X,0))
d=ImageDraw.Draw(im); d.rectangle((0,0,X,190),fill='#5cf53c'); d.rectangle((X,0,W,190),fill='#ee2a1c'); d.rectangle((X-8,0,X+8,H),fill='white')
text(im,'Level 1',950,135); text(im,'Last Level',1566,118)
put(im,bust,1230,235,735,-9,edge=13); im.save(f'{O}/steve-speed-run-hype-1.jpg',quality=93)
# 2: reaction + course from behind
im=pop(Image.open(f'{D}/run.png').convert('RGB')); lines(im,1330,420,420,80,(255,255,255),170,(0,0,W,H))
vignette(im,(225,10,0),.95); put(im,back,620,1300,735,-6,trail=(5,20))
put(im,bust,1480,390,720,-10,rim=(255,45,10),edge=13); im.save(f'{O}/steve-speed-run-hype-2.jpg',quality=93)
