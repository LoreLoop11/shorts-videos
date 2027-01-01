"""Higher-energy layouts with the supplied skin image. usage: compose_hype.py RENDER_DIR SKIN OUT_DIR"""
import sys,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
D,K,O=sys.argv[1:4]; W,H=1920,1080; random.seed(7)
sk=Image.open(K).convert('RGBA'); front,back=sk.crop((40,40,152,264)),sk.crop((264,40,376,264)); bust=front.crop((0,0,112,112))
Z=5; CW,CH=420,440; OX,OY=154,90   # puppet canvas, in skin-image pixels
def mul(A,B): return (A[0]*B[0]+A[1]*B[3],A[0]*B[1]+A[1]*B[4],A[0]*B[2]+A[1]*B[5]+A[2],A[3]*B[0]+A[4]*B[3],A[3]*B[1]+A[4]*B[4],A[3]*B[2]+A[4]*B[5]+A[5])
def about(x,y,deg):
    c,n=math.cos(math.radians(deg)),math.sin(math.radians(deg)); return (c,-n,x-c*x+n*y,n,c,y-n*x-c*y)
def puppet(v,head,la,ra,ll,rl,behind=(),face=None):
    '''Cuts the supplied view at its joints and rotates the pieces; angles clockwise on screen, limbs are (shoulder/hip, elbow/knee).'''
    im=Image.new('RGBA',(CW*Z,CH*Z))
    def piece(box,M,dim=1):
        p=Image.new('RGBA',(CW,CH)); p.paste(v.crop(box),(box[0]+OX,box[1]+OY)); p=p.resize(im.size,Image.NEAREST)
        if face is not None and box==(28,0,84,56): f=face.crop((448,0,1344,PAD+896)).resize((56*Z,77*Z),Image.LANCZOS); p.paste(f,((28+OX)*Z,(OY-21)*Z),f)
        a,b,c,d,e,f=M; c,f=c*Z,f*Z; D_=a*e-b*d
        p=p.transform(im.size,Image.AFFINE,(e/D_,-b/D_,(b*f-e*c)/D_,-d/D_,a/D_,(d*c-a*f)/D_),Image.BICUBIC)
        if dim<1: al=p.getchannel('A'); p=ImageEnhance.Brightness(p.convert('RGB')).enhance(dim).convert('RGBA'); p.putalpha(al)
        im.alpha_composite(p)
    def limb(n):
        x0,y0,an,px={'la':(0,56,la,20),'ra':(84,56,ra,92),'ll':(28,140,ll,42),'rl':(56,140,rl,70)}[n]; k=.72 if n in behind else 1; cx=x0+14
        A=about(px+OX,y0+8+OY,an[0]); B=mul(A,about(cx+OX,y0+42+OY,an[1]))
        piece((x0,y0+30,x0+28,y0+84),B,k); piece((x0,y0,x0+28,y0+46),A,k)
    for n in behind: limb(n)
    for n in ('ll','rl'):
        if n not in behind: limb(n)
    piece((28,56,84,140),(1,0,0,0,1,0)); piece((28,0,84,56),about(56+OX,54+OY,head))
    for n in ('la','ra'):
        if n not in behind: limb(n)
    return im.crop(im.getbbox())
WT,SKIN=(255,255,255),sk.getpixel((40+28+7*4+3,31+14))[:3]
EYE,HAIR,BEARD,TONG=[front.getpixel(p)[:3] for p in((28+17,31),(28+20,3),(28+17,45),(28+28,38))]
PAD=336
def goofy(l,rr,mw,mt,tilt=0,r=1.72):
    '''Googly pop-out eyes and a droopy open mouth over the supplied face. l/rr = pupil directions, mw = mouth half-width, mt = mouth top.'''
    u=112; v=Image.new('RGBA',(1792,3584+PAD)); v.paste(front.resize((1792,3584),Image.NEAREST),(0,PAD)); d=ImageDraw.Draw(v)
    X=lambda x:448+x*u; Y=lambda y:PAD+y*u
    at=lambda x,y:front.getpixel((28+int(x*7)+3,int(y*7)+3))
    for c in(1,2,5,6): d.rectangle((X(c),Y(4),X(c+1)-1,Y(5)-1),fill=at(c,3.01))      # clear the flat eyes
    # mouth: arch, narrow on top, sagging corners
    def arch(g):
        up=[(4+(mw*.62+g)*math.cos(t),mt+1.0-(1.0+g)*math.sin(t)) for t in [math.pi*i/30 for i in range(31)]]
        lo=[(4-(mw+g),7.35),(4-(mw+g)*.8,7.75+g*.5),(4-mw*.3,7.55+g*.6),(4+mw*.3,7.55+g*.6),(4+(mw+g)*.8,7.75+g*.5),(4+(mw+g),7.35)]
        return [(X(x+tilt*(y-6)),min(Y(8)-1,Y(y))) for x,y in up+lo]
    d.polygon(arch(.24),fill=BEARD); d.polygon(arch(0),fill=(48,5,12))
    m=Image.new('L',v.size); ImageDraw.Draw(m).polygon(arch(0),fill=255)
    t=Image.new('RGBA',v.size); q=ImageDraw.Draw(t); q.ellipse((X(4-mw*.62),Y(6.45),X(4+mw*.62),Y(8.6)),fill=(226,82,92,255)); q.line((X(4),Y(6.8),X(4),Y(7.6)),fill=(178,48,62,255),width=14)
    q.rectangle((X(4-mw*.5),Y(mt-.2),X(4+mw*.5),Y(mt+.5)),fill=(250,250,250,255)); v.paste(t,(0,0),ImageChops.multiply(m,t.getchannel('A')))
    # eyes
    R=int(r*u); g=Image.radial_gradient('L').resize((R*4,R*4)).crop((int(R*1.3),int(R*1.35),int(R*1.3)+2*R,int(R*1.35)+2*R))
    ball=Image.merge('RGB',[g.point(lambda p,c=c:int(255-max(0,p-50)*c)) for c in(.75,.68,.42)])
    disc=Image.new('L',(2*R*2,2*R*2)); ImageDraw.Draw(disc).ellipse((4,4,4*R-4,4*R-4),fill=255); disc=disc.resize((2*R,2*R),Image.LANCZOS)
    keep=v.getchannel('A')
    for cx in(2.05,5.95):
        sh=Image.new('L',v.size); sh.paste(disc,(int(X(cx))-R,int(Y(.45))-R+38)); sh=ImageChops.multiply(sh.filter(ImageFilter.GaussianBlur(26)),keep); v.paste((25,10,10,255),(0,0),sh.point(lambda p:int(p*.6)))
    for cx,(dx,dy) in((2.05,l),(5.95,rr)):
        ex,ey=int(X(cx)),int(Y(.35)); v.paste(ball,(ex-R,ey-R),disc)
        px,py,k=ex+dx*R*.55,ey+dy*R*.55,R*.27; d.ellipse((px-k,py-k,px+k,py+k),fill=EYE); k*=.62; d.ellipse((px-k,py-k,px+k,py+k),fill=(12,8,26)); k2=k*.5; d.ellipse((px-k*1.1,py-k*1.1,px-k*1.1+2*k2,py-k*1.1+2*k2),fill=WT)
    return v
def shade(L,key=(255,246,225),rim=(120,225,255)):
    '''Soft key light and a rim so the cut-out sits in the 3D scene.'''
    a=L.getchannel('A'); g=Image.linear_gradient('L').resize((W,H)).point(lambda v:int(v*.34)); b=a.getbbox()
    if not b: return L
    gg=Image.new('L',(W,H)); gg.paste(Image.linear_gradient('L').resize((b[2]-b[0],b[3]-b[1])).point(lambda v:int(v*.17)),b[:2])
    C=ImageEnhance.Color(ImageEnhance.Brightness(L.convert('RGB')).enhance(1.1)).enhance(1.12); C.paste((12,6,50),(0,0),gg)
    inner=lambda dx,dy:ImageChops.subtract(a,ImageChops.offset(a,dx,dy)).filter(ImageFilter.GaussianBlur(3))
    C.paste(key,(0,0),inner(9,9).point(lambda v:int(v*.75))); C.paste(rim,(0,0),inner(-9,-3).point(lambda v:int(v*.7)))
    C=C.convert('RGBA'); C.putalpha(a); return C
sprint=puppet(front,7,(62,-95),(-58,-88),(38,42),(-62,72),behind=('la','ll'),face=goofy((.5,-.5),(.9,.1),1.5,4.5))
charge=puppet(back,-5,(48,70),(-62,-80),(24,-12),(-34,78),behind=('rl',))
flail=puppet(front,-14,(128,38),(-138,-30),(48,-62),(-40,70),face=goofy((-.6,-.7),(.7,-.7),1.9,4.3))
bust1,bust2=[f.crop((0,0,1792,PAD+1792)) for f in(goofy((-.15,-.85),(.95,.15),1.7,4.35),goofy((.35,-.8),(.6,.6),2.15,4.15,.06))]
def layer(s,h,cx,cy,rot):
    s=s.resize((round(s.width*h/s.height),h),Image.NEAREST).rotate(rot,Image.BICUBIC,expand=True)
    L=Image.new('RGBA',(W,H)); L.paste(s,(int(cx-s.width/2),int(cy-s.height/2))); return L
def put(im,s,h,cx,cy,rot=0,rim=None,edge=0,trail=None):
    L=layer(s,h,cx,cy,rot); L=shade(L,rim=(255,90,50) if rim else (120,225,255)); a=L.getchannel('A')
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
lines(im,990,620,430,60,(255,255,255),150,(0,190,X,H)); put(im,sprint,640,935,585,6,trail=(-17,4))
h=Image.new('RGB',(W,H)); h.paste(Image.open(f'{D}/hard.png').convert('RGB'),(X,0)); h=ImageEnhance.Brightness(ImageEnhance.Contrast(h.convert('L')).enhance(1.2)).enhance(1.3).convert('RGB')
red=Image.new('RGB',(W,H),(255,40,25)); h=Image.blend(h,ImageChops.multiply(h,red),.8)
lines(h,1560,760,330,46,(255,70,40),110,(X,190,W,H))
put(h,flail,640,1565,770,20,rim=(120,0,0),trail=(-9,-22)); im.paste(h.crop((X,0,W,H)),(X,0))
d=ImageDraw.Draw(im); d.rectangle((0,0,X,190),fill='#5cf53c'); d.rectangle((X,0,W,190),fill='#ee2a1c'); d.rectangle((X-8,0,X+8,H),fill='white')
text(im,'Level 1',950,135); text(im,'Last Level',1566,118)
put(im,bust1,1400,285,775,-9,edge=13); im.save(f'{O}/steve-speed-run-hype-1.jpg',quality=93)
# 2: reaction + course from behind
im=pop(Image.open(f'{D}/run.png').convert('RGB')); lines(im,1330,420,420,80,(255,255,255),170,(0,0,W,H))
vignette(im,(225,10,0),.95); put(im,charge,640,1300,745,-4,trail=(5,20))
put(im,bust2,1560,395,765,-10,rim=(255,45,10),edge=13); im.save(f'{O}/steve-speed-run-hype-2.jpg',quality=93)
if len(sys.argv)>4:
    S=Image.new('RGB',(1900,640),'#789')
    for i,p in enumerate((sprint,charge,flail)): p=p.resize((int(p.width*600/p.height),600)); S.paste(p,(20+i*630,20),p)
    S.save(sys.argv[4])
