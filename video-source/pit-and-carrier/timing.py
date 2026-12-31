import json,re
L={'pit':["Your job is to stand in front of a race car and hope it stops.","See, the tires can't come off until the car is in the air, and the only guy who can lift it is you.","So he comes in at fifty miles an hour, straight at your knees, and you're not allowed to move.","At first it's easy. He stops right on the line, you slide the jack under, lean back, and the whole car goes up.","Four new tires. Two seconds. You drop it, jump out of the way, and he's gone before you can even wave.","But then, with ten laps left, it starts to rain.","And now he's coming in way too fast, on the wrong tires.","He hits the brakes, the wheels lock, and the car just keeps sliding.","Everybody else jumps back.","But you can't, because you're the only thing he's aiming at.","So you hold out the jack, and you close your eyes.","And then, tink.","He stopped one inch from your knees.","And he leans out and screams, why are you standing so close?","You don't say anything. You just lift.","Two seconds later he's got rain tires, he passes everybody, and he wins the whole race.","He thanks his mom. He thanks his dog. He does not thank you.","But then a reporter asks, how do you always stop in the perfect spot?","And he says, easy, I just aim for that one guy.","So next Sunday,"],
'jet':["Your job is to stand right where the jets land.","See, from up there, the ship looks like a postage stamp, so you get a radio, and you talk every pilot down.","And if anything looks wrong, you hit the red button, and he's not allowed to land. Doesn't matter who he is.","At first it's easy. The hook grabs the wire, and he goes from a hundred and fifty to zero in two seconds.","You even give him a score, like he's a figure skater.","But then it gets dark.","And the last guy up there is the best pilot on the ship, and he really wants his dinner.","He's coming in low, he's coming in fast, and something looks wrong.","You tell him to go around. He says, relax, I've done this a thousand times.","So you hit the button, every light turns red, and you jump off the side of the ship.","And he screams right over your head.","Now you're lying in a net above the ocean, and he's yelling at you on the radio. I had that! I was perfect!","So you climb back up, you pick up the radio, and you say, sir, you forgot your wheels.","And then it's quiet for a really long time.","So he goes around. The wheels come down. And he lands it perfectly.","He climbs out, he walks right up to you, and he doesn't say a word. He just salutes.","And you still give him a two.","So tonight,"]}
def syl(w): return max(1,len(re.findall('[aeiouy]+',re.sub('e$','',w.lower()))))
for n,ls in L.items():
    t=0;W=[];O=[]
    for l in ls:
        s=t
        for w in l.split():
            W.append([w,round(t,3)]); t+=.101+.081*syl(w)+(.115 if w[-1]==',' else .175 if w[-1] in'.!?' else 0)
        O.append([round(s,3),round(t,3),l]); t+=.03
        if l.startswith('And then, tink'): t+=.30
        if 'really long time' in l: t+=.45
    json.dump({'dur':round(t+.05,3),'words':W,'lines':O},open(f'vo_{n}/t.json','w'))
    print(n,round(t,2),len(W))
    for i,l in enumerate(ls):
        a=[w for w in W if O[i][0]-1e-6<=w[1]<O[i][1]]; print(i+1,' '.join(f'{w}@{x:.2f}' if j%3==0 else w for j,(w,x) in enumerate(a)))
