# script + silent draft timing (same pace as the race car voice), replaced by the real voice timing later
import json,re,math
L=["If this groom steps off this balloon, his bride flies away.",
"Stop! His shoe stops one inch above the grass.",
"See that balloon? It's landed, but it's still full of hot air, still pulling up. The only thing holding it down is the weight in the basket. And he's two hundred pounds of it.",
"So nobody moves. Except Doug, the best man. I brought an anchor! It's inflatable. He's brought it to six weddings. Nobody's ever needed it.",
"Can't the pilot just let the air out? He's trying. The rope's stuck. And the wind is dragging them straight at the cake.",
"But they already landed. So why would it take off again? Look at this party balloon. It's tied to a cupcake, so it just sits there. Until somebody eats the cupcake.",
"The groom's the cupcake. If he gets off, up they go. Somebody can get off, if somebody just as heavy gets on. Just never off first.",
"So who else here weighs two hundred pounds? No. No way. Yep. The goat.",
"The goat jumps in. One shoe. Two shoes. The basket doesn't move.",
"He did it! He fixes his tie, feeling like a genius. And then, the goat sees the cake.",
"Stop! Six weddings I've waited for this! So he jumps back on. And now,"]
def wt(w): return .075+.026*len(re.sub(r"\W","",w))
t=0;W=[];O=[]
# breathing room for the action beats
XT={(0,'away.'):.25,(7,'way.'):.35,(7,'goat.'):.5,(8,'in.'):.75,(8,'shoe.'):.25,(8,'shoes.'):.35,(8,'move.'):.5,(9,'genius.'):.4,(9,'cake.'):.5,(10,'Stop!'):.45,(10,'this!'):1.0,(5,'eats'):.1,(5,'cupcake.'):.3,(6,'go.'):.3,(6,'first.'):.35,(1,'grass.'):.3}
for l in L:
    s=t
    for w in l.split():
        W.append([w,round(t,3)]);t+=1.18*(wt(w)+(.27 if w[-1] in'.?!' else .14 if w[-1]==',' else 0))+XT.get((len(O),w),0)
    O.append([round(s,3),0,l])
for i in range(len(O)):O[i][1]=O[i+1][0] if i+1<len(O) else round(t-.1,3)
D=O[-1][1]
env=[]
for n in range(int(D*60)+4):
    q=n/60;w=[x for x in W if x[1]<=q][-1];u=q-w[1];d=wt(w[0]);env.append(round(max(0,.55+.45*math.sin(u*38-1))*(1 if u<d else 0),2))
json.dump({'dur':D,'words':W,'lines':O},open('vo_ball/t.json','w'));json.dump(env,open('vo_ball/env.json','w'))
print(D,len(W));[print(i+1,o) for i,o in enumerate(O)]
