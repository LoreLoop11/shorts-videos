import json,subprocess,base64,sys,os,re
n=sys.argv[1]
if os.path.exists(f'au/{n}.mp3'): sys.exit('exists')
o='au/'+n+'_t0.json'
if not os.path.exists(o): json.dump(json.load(open(f'vo_{n}/t.json')),open(o,'w'))
L=[l[2] for l in json.load(open(o))['lines']]
Q={'seat':[('down. Not yet, honey.','down. "Not yet, honey."'),('up. You\'d sleep at the airport for five hundred bucks?','up. "You\'d sleep at the airport for five hundred bucks?!"'),('seat. Sir, I\'m gonna need your. Everyone freezes. Tray table up.','seat. "Sir, I\'m gonna need your..." Everyone freezes. "Tray table up."'),('take the next one. Because.','take the next one. Because...')],
'pit':[('screams, why are you standing so close?','screams, "Why are you standing so close?!"'),('asks, how do you always stop in the perfect spot?','asks, "How do you always stop in the perfect spot?"'),('says, easy, I just aim for that one guy.','says, "Easy. I just aim for that one guy."')],
'jet':[('says, relax, I\'ve done this a thousand times.','says, "Relax, I\'ve done this a thousand times."'),('I had that! I was perfect!','"I had that! I was perfect!"'),('you say, sir, you forgot your wheels.','you say, "Sir... you forgot your wheels."')]}[n]
T=[]
for l in L:
    m=l
    for a,b in Q:
        if a in m: m=m.replace(a,b);print('ok',a[:20])
    T.append(m)
json.dump([L,T],open(f'au/{n}_lines.json','w'))
b={"text":"\n\n".join(T),"model_id":"eleven_multilingual_v2","voice_settings":{"stability":.5,"similarity_boost":.75}}
print(len(b['text']),'chars')
json.dump(b,open(f'au/{n}_req.json','w'))
r=subprocess.run(['curl','-s','-m','110','-H','Content-Type: application/json','-d',f'@au/{n}_req.json','https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d: print(str(d)[:400]);sys.exit(1)
open(f'au/{n}.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(f'au/{n}.json','w'));print(n,d['alignment']['character_end_times_seconds'][-1])
