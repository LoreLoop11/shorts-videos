import json,subprocess,base64,re,sys,os
OUT=sys.argv[1]
if os.path.exists(f'au/{OUT}.mp3'):sys.exit('exists')
T=["[excited] [happy] You're stuck in an elevator 40 floors up, and the guy sent to SAVE you just let GO of the BRAKE?!",
"[alarmed] You hit the alarm, but he runs RIGHT past you, climbs onto the roof, [suspicious] and goes straight for the ONLY thing holding you up.",
"[nervous] And the second he pulls that lever, it gets SO much worse. [panicked] The elevator starts FALLING. [amazed] But it's falling UP!",
"[panicked] So you're flat on the floor screaming, \"WRONG way! WRONG way!\" [tense] watching the numbers climb. 41. 42. 43.",
"[desperate] You even grab the emergency phone and BEG him to stop, [deadpan] but he says, \"Almost there,\" [annoyed] and hangs UP on you.",
"[surprised] And somehow, two seconds later, [happy] ding! [relieved] The doors open on a PERFECT floor, and you walk right out.",
"[curious] You see, there was something on the other end of your cable the whole time: [amazed] a GIANT block of steel, and it weighs more than you and the elevator put TOGETHER.",
"[amused] So it's like you're on a seesaw with a HIPPO. [serious] And that brake was the ONLY thing holding the hippo up.",
"[excited] So when the guy on the roof let go, the hippo went DOWN, you went UP, [satisfied] and he hit the brake RIGHT at your floor."]
b={"text":" ".join(T),"model_id":"eleven_v3","voice_settings":{"stability":.45,"similarity_boost":.75}};L=[re.sub(r'\[[^\]]*\]\s*','',s) for s in T];print(len(b['text']),'chars',sum(len(l.split()) for l in L),'words')
json.dump(b,open(f'au/{OUT}_req.json','w'))
r=subprocess.run(['curl','-s','-m','110','-H','Content-Type: application/json','-d',f'@au/{OUT}_req.json','https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d:print(str(d)[:500]);sys.exit(1)
open(f'au/{OUT}.mp3','wb').write(base64.b64decode(d['audio_base64']));a=d['alignment'];json.dump(a,open(f'au/{OUT}_raw.json','w'))
ch=a['characters'];st=a['character_start_times_seconds'];en=a['character_end_times_seconds'];c2=[];s2=[];e2=[];dp=0;sk=0
for c,s,e in zip(ch,st,en):
    if c=='[':dp=1;continue
    if c==']':dp=0;sk=1;continue
    if dp or(sk and c==' '):continue
    sk=0;c2.append(c);s2.append(s);e2.append(e)
json.dump({'characters':c2,'character_start_times_seconds':s2,'character_end_times_seconds':e2},open(f'au/{OUT}.json','w'));json.dump([L,L],open(f'au/{OUT}_lines.json','w'));print(en[-1],'s')
