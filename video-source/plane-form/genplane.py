import json,subprocess,base64,re,sys,os
OUT=sys.argv[1]
if os.path.exists(f'au/{OUT}.mp3'):sys.exit('exists')
T=["[excited] [happy] The army told TEN soldiers their plane was CRASHING, just to see if they could fill out a FORM?!",
"[alarmed] The propeller STOPS, the plane DROPS, and the captain yells, [panicked] \"We're going DOWN!\"",
"[panicked] Everybody's SCREAMING. [suspicious] And that's when an officer walks down the aisle, [deadpan] handing out insurance paperwork.",
"[curious] See, everyone thinks they'd stay calm in an emergency. [excited] So the army gave another group the SAME form, sitting safely on the ground.",
"[amazed] And the guys in the plane got WAY more of it wrong.",
"[serious] Because when you're TERRIFIED, your brain throws out EVERYTHING except one thing. [panicked] Get OUT!",
"[relieved] Then the plane just levels out, and lands. [shocked] The whole crash was FAKE!",
"[mischievous] So the army loads up the next group. [excited] The propeller stops, the plane drops, the forms come out. [confused] But THIS time, NOBODY'S scared.",
"[amused] Because a guy from the first flight had left a WARNING on his sick bag. [excited] It said,"]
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
