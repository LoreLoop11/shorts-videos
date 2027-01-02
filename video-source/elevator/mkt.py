import json,re,math
L=["You're stuck in an elevator 40 floors up, and the guy sent to save you just let go of the brake!",
"You hit the alarm, but he runs right past you, climbs onto the roof, and goes straight for the only thing holding you up.",
"And the second he pulls that lever, it gets so much worse. The elevator starts falling. But it's falling UP!",
"So you're flat on the floor screaming, \"Wrong way! Wrong way!\" watching the numbers climb. 41. 42. 43.",
"You even grab the emergency phone and beg him to stop, but he says, \"Almost there,\" and hangs up on you.",
"And somehow, two seconds later, ding! The doors open on a perfect floor, and you walk right out.",
"You see, there was something on the other end of your cable the whole time: a giant block of steel, and it weighs more than you and the elevator put together.",
"So it's like you're on a seesaw with a hippo. And that brake was the only thing holding the hippo up.",
"So when the guy on the roof let go, the hippo went down, you went up, and he hit the brake right at your floor."]
t=0;W=[];LN=[]
for l in L:
    s=t
    for w in l.split():
        k=re.sub(r"[^A-Za-z0-9']","",w); d=.105+.032*len(k); d={'41':.46,'42':.46,'43':.46,'40':.30}.get(k,d)
        if k=='ding': t+=.12;d=.38
        W.append([w,round(t,3),d]); t+=d
        if w[-1] in '.!?' or w[-2:] in('!"','."'): t+=.20
        elif w[-1] in ',:' or w[-2:]==',"': t+=.09
    LN.append([round(s,3),round(t-.08,3)])
dur=round(t+.12,3);N=int(dur*60)+4;env=[0]*N
for w,a,d in W:
    for i in range(int(a*60),min(N,int((a+d)*60))): u=(i/60-a)/d; env[i]=round(max(0,math.sin(u*math.pi*max(1,round(d/.17))))**.7 if math.sin(u*math.pi*max(1,round(d/.17)))>0 else .15,3)
json.dump({'dur':dur,'words':[[w,a] for w,a,d in W],'lines':LN},open('t.json','w'));json.dump(env,open('env.json','w'));print(dur,len(W),LN)
