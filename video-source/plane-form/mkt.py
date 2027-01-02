import json
L=["The army told ten soldiers their plane was crashing, just to see if they could fill out a form.",
"The propeller stops, the plane drops, and the captain yells, \"We're going down!\"",
"Everybody's screaming. And that's when an officer walks down the aisle, handing out insurance paperwork.",
"See, everyone thinks they'd stay calm in an emergency. So the army gave another group the same form, sitting safely on the ground.",
"And the guys in the plane got way more of it wrong.",
"Because when you're terrified, your brain throws out everything except one thing. Get out!",
"Then the plane just levels out, and lands. The whole crash was fake.",
"So the army loads up the next group. The propeller stops, the plane drops, the forms come out. But this time, nobody's scared.",
"Because a guy from the first flight had left a warning on his sick bag. It said,"]
t=0;W=[];N=[];D=[]
for s in L:
    a=t
    for w in s.split():
        W.append([w,round(t,3)]);d=.075+.0375*len(w.strip('.,!"?'));D.append((t,d));t+=d
        t+=.16 if w[-1] in'.!' or w.endswith('!"') else .07 if w[-1]==',' else 0
    N.append([round(a,3),round(t,3)])
dur=round(t+.05,3);e=[0]*(int(dur*60)+3)
import math
for a,d in D:
    for i in range(int(a*60),min(len(e),int((a+d)*60))): u=(i/60-a)/d;e[i]=round(.15+.85*math.sin(math.pi*u)**.8,3) if 0<u<1 else .1
json.dump({'dur':dur,'words':W,'lines':N},open('t.json','w'));json.dump(e,open('env.json','w'));print(dur,len(W));print(N)
