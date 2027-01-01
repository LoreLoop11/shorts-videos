# banana ship narration: one flowing read, emotion inside the sentences, no shouting or whispering
import json,subprocess,base64,re,sys,os
OUT=sys.argv[1]
if os.path.exists(f'au/{OUT}.mp3'):sys.exit('exists')
T=['[intense] If you leave this ONE banana in here, seven MILLION others turn to mush!',
"[curious] You see, these bananas are asleep, and they'll pay you just to walk around with a flashlight and make sure nobody wakes up.",
"[serious] The only rule is, nothing yellow stays in this room.",
"[happy] So the first night, you eat some noodles, the cook yawns, so YOU yawn, and you go to bed thinking it's the easiest money of your life!",
"[uneasy] But the next morning, it smells like... banana bread.",
"[nervous] So you climb down and follow the smell, and it's getting warmer, and WARMER, and then your flashlight lands on one... yellow... banana.",
"[relieved] So you reach out to grab it, [alarmed] and the whole FLOOR tips sideways!",
"[amazed] Because it turns out, this room's been on a SHIP this whole time, a thousand miles from land!",
"[panicked] And now that banana's flying straight into the green ones, and you've got to find it FAST!",
"[serious] Because a ripe banana breathes out a gas that tells the others to wake up. [curious] Remember that yawn? One goes, then the next one goes, and every banana that wakes up makes MORE gas, and more heat, until the whole ship goes!",
"[urgent] So you dig, and you dig, and you GRAB it, and you throw it right out the window!",
"[proud] You did it. You just saved seven million bananas! [dread] Until the cook walks in and says, [cheerful] \"Hey, you dropped this!\" [worried] And"]
strip=lambda s:re.sub(r'\[[^\]]*\]\s*','',s)
L=[strip(s).replace('...','').replace('ONE banana','one banana').replace('MILLION','million').replace('YOU','you').replace('WARMER','warmer').replace('FLOOR','floor').replace('SHIP','ship').replace('FAST','fast').replace('MORE','more').replace('GRAB','grab') for s in T]
b={"text":" ".join(T),"model_id":"eleven_v3","voice_settings":{"stability":.5,"similarity_boost":.75}};print(len(b['text']),'chars',sum(len(l.split()) for l in L),'words')
json.dump(b,open(f'au/{OUT}_req.json','w'))
r=subprocess.run(['curl','-s','-m','170','-H','Content-Type: application/json','-d',f'@au/{OUT}_req.json','https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d:print(str(d)[:500]);sys.exit(1)
open(f'au/{OUT}.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(f'au/{OUT}_raw.json','w'));json.dump([L,T],open(f'au/{OUT}_lines.json','w'));print(d['alignment']['character_end_times_seconds'][-1],'s')
