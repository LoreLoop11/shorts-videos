import json
L=["A scientist taped a man's eyes open, and shocked him, just to see if he could still fall asleep!",
"He flashed lights in his face, blasted music in his ears, and zapped his leg, over and over. The man yells, \"Turn it off!\"",
"See, everyone thinks you need a dark, quiet room to fall asleep.",
"So he tried it on three men, and wired up their heads, so nobody could fake it.",
"Twelve minutes later, all three were asleep, with their eyes wide open!",
"Because he did it all to a beat. Flash, boom, zap. Flash, boom, zap.",
"And when nothing new happens, your brain gets bored, and shuts the door.",
"That's why a long, empty road can put you to sleep.",
"Then the next volunteer sat down, saw the tape, and asked, \"What happened to the last guy?\""]
t=0;W=[];N=[];D=[]
for s in L:
    a=t
    for w in s.split():
        W.append([w,round(t,3)]);d=.075+.0375*len(w.strip('.,!"?'));D.append((t,d));t+=d
        t+=.16 if w[-1] in'.!' or w.endswith('!"') else .07 if w[-1]==',' else 0
    N.append([round(a,3),round(t,3)])
SC=1.09;t*=SC;W=[[w,round(a*SC,3)] for w,a in W];N=[[round(a*SC,3),round(b*SC,3)] for a,b in N];D=[(a*SC,d*SC) for a,d in D]
dur=round(t+.05,3);e=[0]*(int(dur*60)+3)
import math
for a,d in D:
    for i in range(int(a*60),min(len(e),int((a+d)*60))): u=(i/60-a)/d;e[i]=round(.15+.85*math.sin(math.pi*u)**.8,3) if 0<u<1 else .1
json.dump({'dur':dur,'words':W,'lines':N},open('t.json','w'));json.dump(e,open('env.json','w'));print(dur,len(W));print(N)
