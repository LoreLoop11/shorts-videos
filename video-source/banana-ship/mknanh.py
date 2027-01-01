# banana ship with a triple-hook opening: one-banana picture, big words, spoken line (built on top of nana.js)
s=open('nana.js').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# the yellow creeps outward from the banana from the very first moment
r("const e0=(x>0?(d<1.55?1:d<2.3?.55:0):0)","const cr=E(P(t,.05,he));const e0=(x>0?(d<1.55+1.0*cr?1:d<2.3+1.5*cr?.55:0):.55*E(P(cr*3.1-d+.35,0,.5)))")
# the banana throbs like an alarm
r("o=put('ban1',b,[0,.25+.5*h,.1],1.25)","o=put('ban1',b,[0,.25+.5*h,.1],1.25*(1+.16*(h<1?Math.pow(Math.max(0,sin(TT*9.5)),3)*Math.min(1,TT*8)*(TT<8?1:0):0)))")
r("if(t<he+.3)lamp(0,[b[0],b[1]-.5,b[2]+.1],'#ffd84a',5,3.5)","if(t<he+.3)lamp(0,[b[0],b[1]-.5,b[2]+.1],'#ffd84a',5+5*Math.pow(Math.max(0,sin(t*9.5)),2)*Math.min(1,t*8),3.5);window.HB=b")
r("[he-.1,[.26,-4.3,1.55]]","[.55,[.24,-4.75,1.50]],[he-.1,[.30,-4.05,1.60]]")
k=s.index('function over(){');i=s.index('{',k)
s=s[:k]+"function over(){hook();"+s[i+1:]
s=s.replace("function over(){hook();",r"""const hook=()=>{const t=TT,he=w_(1,'here'),sv=w_(1,'seven'),mu=w_(1,'mush'),yo=w_(2,'see');if(t>yo+.1)return;const g=cv.getContext('2d');g.save();g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
 const out=1-E(P(t,yo-.12,yo+.05));
 const tx=(s,x,y,z,c,k=1,r=0)=>{if(k<=.01)return;g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);g.font=`900 ${z}px LF`;g.shadowColor='rgba(0,0,0,.45)';g.shadowOffsetY=10;g.shadowBlur=14;g.strokeStyle='#17131c';g.lineWidth=z*.25;g.strokeText(s,0,0);g.shadowColor='transparent';g.fillStyle=c;g.fillText(s,0,0);g.restore()};
 const th=1+.05*Math.pow(Math.max(0,sin(t*9.5)),3)*Math.min(1,t*8);tx('1 BANANA =',540,215,140,'#ffd92e',th*out,-.03);tx('SHIP RUINED',540,352,132,'#ff3b30',out,-.03);
 const k=pp_(t,sv-.05)*out;if(k>0){const u=P(t,sv,mu+.02),n=Math.round(7e6*Math.pow(u,2.2)),hit=Math.max(0,t-mu-.02),b=1+(hit>0?.16*Math.exp(-hit*7)*cos(hit*24):0);g.save();g.translate(540,530);g.rotate(.02+(u<1&&u>0?.012*sin(t*60):0));g.scale(k*b,k*b);g.fillStyle='#17131c';g.beginPath();g.roundRect(-422,-72,844,144,30);g.fill();g.fillStyle=u<1?'#fff6dc':'#ffb52e';g.beginPath();g.roundRect(-411,-61,822,122,22);g.fill();g.fillStyle='#17131c';g.font='900 62px LF';g.textAlign='left';g.fillText('MUSHY',-380,5);g.textAlign='right';g.font='900 84px LF';g.fillText(n.toLocaleString('en-US'),380,6);g.restore()}
 g.restore()};const w_=(...a)=>a_(...a),pp_=(t,a)=>t<a?0:BK(P(t,a,a+.24));
function over(){hook();""",1)
open('nanh.js','w').write(s)
