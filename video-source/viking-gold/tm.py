# script + silent draft timing (same pace as the race car voice), replaced by the real voice timing later
import json,re,math
L=["The worst way to keep Viking gold? Keep it.",
"Two guys sneak onto a farm when their metal detector goes crazy.",
"So they dig. Out comes a gold ring. Then a gold snake. Then three hundred silver coins.",
"It's been down there a thousand years, and it's worth millions.",
"Now, in England, the rule's easy. You tell the museum, the museum pays you for it, and you split it with the farmer.",
"He goes, split it?",
"So he shows the museum three coins and says, that's all of it. I swear.",
"She asks, nothing else? And his bag goes, clink.",
"Week two, nobody calls. Week six, he's selling coins out of his coat. By week ten, he's got a hot tub.",
"Then a cop knocks on the door. He stops breathing.",
"The cop says, sir, is that your van? You're blocking the road.",
"He laughs so hard, a coin falls out of his sleeve.",
"So they check his phone. He'd deleted every photo. The phone kept every photo.",
"Three hundred coins. In his hands. Smiling.",
"The judge gives him eight years. He won't pay it back, so they give him five more.",
"And here's the crazy part. If he'd asked the farmer first and made one phone call, he'd have gotten a share of millions. Legally.",
"Most of those coins are still missing. So somebody out there is about to learn."]
def wt(w): return .075+.026*len(re.sub(r"\W","",w))
t=0;W=[];O=[]
for l in L:
    s=t
    for w in l.split():
        W.append([w,round(t,3)]);t+=wt(w)+(.27 if w[-1] in'.?!' else .14 if w[-1]==',' else 0)
    O.append([round(s,3),0,l])
for i in range(len(O)):O[i][1]=O[i+1][0] if i+1<len(O) else round(t-.1,3)
D=O[-1][1]
env=[]
for n in range(int(D*60)+4):
    q=n/60;w=[x for x in W if x[1]<=q][-1];u=q-w[1];d=wt(w[0]);env.append(round(max(0,.55+.45*math.sin(u*38-1))*(1 if u<d else 0),2))
json.dump({'dur':D,'words':W,'lines':O},open('vo_dig/t.json','w'));json.dump(env,open('vo_dig/env.json','w'))
print(D,len(W));[print(i+1,o) for i,o in enumerate(O)]
