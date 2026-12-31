# script + silent draft timing (same pace as the race car voice), replaced by the real voice timing later
import json,re,math
L=["The best seat on a plane? The one you give back.",
"This flight's got eight people too many, so the crew starts offering cash. Five hundred bucks. Nobody moves.",
"One guy's hand shoots up, a little too fast. And the granny next to him pulls it right back down. Not yet, honey.",
"The guy across the aisle is cracking up. You'd sleep at the airport for five hundred bucks?",
"One thousand. Nobody. Two thousand. A dad starts packing. Five thousand. Now everybody's staring at everybody.",
"Then the flight attendant stops right at his seat. Sir, I'm gonna need your. Everyone freezes. Tray table up.",
"Then the speaker clicks. Ten. Thousand. Dollars.",
"Granny lets go of his hand. He's gone. And granny's already in front of him.",
"And the guy who laughed the hardest? They're still one seat short. And he checked in last.",
"See, in America, airlines can sell more tickets than seats. But they have to ask for volunteers first, and there's no limit on what they can offer.",
"If nobody bites, they pick somebody. And that can get you four times your ticket, up to about two grand.",
"And this really happened. In twenty twenty two, people flying out of Michigan said they were offered ten grand each.",
"So he never missed his flight. He just got paid to take the next one. Because."]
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
json.dump({'dur':D,'words':W,'lines':O},open('vo_seat/t.json','w'));json.dump(env,open('vo_seat/env.json','w'))
print(D,len(W));[print(i+1,o) for i,o in enumerate(O)]
