# on-screen props that act out the narration in the banana ship video
import os
_ea=__file__; _xa=open(_ea.rsplit('/',1)[0]+'/exp9.py').read().split("clear()\nfor n in (os.environ")[0].replace('__file__','_ea')
exec(_xa); J={}
GD,GS='#ffc42e','#d9951a'
@A
def coin(): # lies flat, middle at the origin
    setm(cyl((0,0,0),.11,.026,GD,w=.008,v=40),mat(GD,.25)); setm(tor((0,0,.013),.092,.010,GS,w=0),mat(GS,.3)); text('$',(0,0,.014),.135,'#a86a10',(0,0,0),.004); text('$',(0,0,-.014),.135,'#a86a10',(pi,0,0),.004); export('coin')
@A
def mbag(): # a stuffed money bag standing on z=0, front toward -y
    SK='#c9a06a'; melt([blob((0,0,.17),(.27,.20,.18)),blob((-.10,0,.12),(.20,.18,.13)),blob((.11,0,.12),(.19,.18,.13)),blob((0,0,.30),(.19,.15,.12)),blob((0,0,.41),(.085,.075,.07))]+chain([(0,0,.43,.062),(0,0,.50,.085),(-.02,0,.55,.10)]),.012,6,lambda p:SK,.014)
    setm(tor((0,0,.435),.072,.017,'#e0304a',w=.006),mat('#e0304a',.5)); [rod((.05,-.07,.43),(.05+.05*k,-.11,.35),.010,'#e0304a',w=.004) for k in(.2,1.2)]
    text('EASY',(0,-.208,.222),.120,'#2a1c16'); text('MONEY',(0,-.206,.110),.120,'#2a1c16')
    for x,z,a in((-.07,.585,-.3),(.02,.60,.1),(.07,.575,.45)): o=B((x,.0,z),(.11,.012,.10),'#58b868',bev=.004,w=.006); o.rotation_euler=(.1,a,0)
    export('mbag')
@A
def loaf(): # banana bread on a board, one slice cut. x-z plane, board top near z=0
    CR2,IN='#a8612c','#f0cf8a'
    B((0,0,-.03),(1.02,.46,.045),'#d8a566',bev=.018,w=.012); cyl((.58,0,-.03),.055,.045,'#d8a566',w=.010,v=24)
    o=melt(chain([(-.14,0,.12,.145),(0,0,.125,.150),(.14,0,.125,.150),(.28,0,.12,.145)])+chain([(-.13,0,.22,.110),(.05,0,.245,.120),(.27,0,.22,.110)]),.013,6,lambda p:'#8a4a20' if p[2]>.285 else CR2,.014)
    for x,z in((-.05,.355),(.08,.365),(.21,.35)): setm(cyl((x,-.03,z),.062,.022,'#ffeeb0',(.25,0,0),w=.008,v=28),mat('#ffeeb0',.4)); [ico((x+.016*cos(a),-.033+.016*sin(a),z+.012),.005,'#8a5a20',1,1,0,0) for a in(0,2.1,4.2)]
    o=melt([blob((-.40,-.02,.12),(.045,.155,.135)),blob((-.40,-.02,.20),(.045,.125,.095))],.010,5,lambda p:CR2,.012)
    o=melt([blob((-.425,-.02,.12),(.032,.130,.110)),blob((-.425,-.02,.195),(.032,.102,.072))],.010,5,lambda p:IN,0)
    random.seed(3); [ico((R(-.15,.30),-.135-.008*R(0,1),R(.06,.20)),.012,'#6a3616',1,1,0,0) for i in range(12)]
    export('loaf')
def dial(r,ticks,dy=0): # clock face toward -y, middle at the origin
    cyl((0,-.050-dy,0),r,.02,'#fffaf0',(H,0,0),w=.006,v=56)
    for i in range(ticks): a=i*2*pi/ticks; big=i%(ticks//4)==0; rod((r*.90*sin(a),-.064-dy,r*.90*cos(a)),(r*(.70 if big else .80)*sin(a),-.064-dy,r*(.70 if big else .80)*cos(a)),.013 if big else .007,'#2a1c16',w=0)
@A
def swatch(): # big stopwatch
    setm(cyl((0,0,0),.34,.10,'#e0a420',(H,0,0),w=.016,v=64,bev=.02),mat('#ffc42e',.25)); dial(.275,20)
    setm(cyl((0,0,.385),.055,.09,GS,w=.010,v=28),mat(GS,.3)); setm(cyl((0,0,.455),.085,.06,'#e0304a',w=.010,v=32,bev=.01),mat('#e0304a',.35)); setm(tor((0,0,.50),.055,.014,GS,(H,0,0),w=.006),mat(GS,.3))
    o=cyl((.265,0,.265),.045,.09,'#e0304a',(0,pi/4,0),w=.010,v=24)
    # red slice: nearly out of time
    V=[(0,-.0625,0)]+[(.255*sin(a),-.0625,.255*cos(a)) for a in[-.95+i*.95/12 for i in range(13)]]; mesh('r',V,[(0,i+2,i+1) for i in range(12)],mat('#ff8a8a',.6)); export('swatch')
@A
def shand(): rod((0,-.078,-.05),(0,-.078,.225),.012,'#e0202e',w=.004); cyl((0,-.080,0),.030,.02,'#2a1c16',(H,0,0),w=0,v=24); export('shand')
@A
def aclock(): # alarm clock on two legs
    setm(cyl((0,0,0),.33,.16,'#e0304a',(H,0,0),w=.016,v=64,bev=.03),mat('#e8384a',.25)); 
    dial(.265,12,.035); text('WAKE UP',(0,-.104,-.105),.088,'#e0202e',ex=.005)
    for s in(-1,1):
        rod((s*.20,0,-.26),(s*.27,0,-.41),.030,GS,w=.009); ico((s*.275,0,-.42),.040,GS,2,1,.008,0)
        o=melt([blob((s*.20,0,.345),(.135,.115,.10))],.011,5,lambda p:GD,.012); o.rotation_euler=(0,0,0); setm(o,mat(GD,.22)); rod((s*.13,0,.24),(s*.19,0,.33),.018,GS,w=.006)
    rod((0,0,.32),(0,0,.45),.014,'#8a94a8',w=.006); setm(tor((0,0,.50),.085,.016,'#8a94a8',(H,0,0),w=.007),mat('#8a94a8',.3)); export('aclock')
@A
def ahand(): rod((0,-.116,0),(.10,-.116,.075),.015,'#2a1c16',w=0); rod((0,-.116,0),(-.055,-.116,.17),.011,'#2a1c16',w=0); cyl((0,-.118,0),.024,.02,'#2a1c16',(H,0,0),w=0,v=20); export('ahand')
@A
def troph(): # golden banana trophy, held by the stem: z=0 is the bottom
    B((0,0,.085),(.60,.24,.17),'#5a3a2a',bev=.016,w=.012); slab((0,-.126,.088),(.55,.125,.012),GD,.02,.004); text('7,000,000 SAVED',(0,-.136,.088),.062,'#2a1c16',ex=.004)
    for r,z,h in((.13,.19,.04),(.045,.26,.12),(.075,.33,.03)): setm(cyl((0,0,z),r,h,GD,w=.010,v=40,bev=.006),mat(GD,.2))
    o=ban((-.10,0,.505),(0,-.95,0),.52,.085,GD,.014,24,20,stem=GS); setm(o,mat(GD,.16)); 
    rod((-.045,-.076,.425),(.06,-.082,.36),.010,'#fff3c0',w=0); export('troph')
clear()
for n in (os.environ['AS'].split(',') if os.environ.get('AS') else J):
    clear(); random.seed(21); J[n]()
