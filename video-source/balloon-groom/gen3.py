# acted take: emotion tags on every beat (same narrator voice)
import json,subprocess,base64,re,sys,os
if os.path.exists('au/ball3.mp3'):sys.exit('exists')
L=json.load(open('au/v2take/ball_lines.json'))[0]
T=['[nervous] [fast] If this groom steps off this balloon, his bride FLIES AWAY!',
'[terrified] [shouting] "STOP!" [tense whisper] His shoe stops ONE inch above the grass.',
"[alarmed] See that balloon? It's landed, but it's STILL full of hot air, still pulling UP! The only thing holding it down is the weight in the basket. [worried] And he's two hundred pounds of it.",
"[tense] So nobody moves. [sighs] Except Doug, the best man. [excited] [shouting] \"I brought an ANCHOR!\" [deadpan] It's inflatable. He's brought it to six weddings. Nobody's ever needed it.",
"[panicked] Can't the pilot just let the air out?! He's TRYING! The rope's STUCK! And the wind is dragging them straight at the CAKE!",
"[confused] But they already landed. So why would it take off again? [curious] Look at this party balloon. It's tied to a cupcake, so it just sits there. Until somebody EATS the cupcake!",
"[shocked] The groom's the cupcake! If he gets off, UP they go! [serious] Somebody can get off, if somebody just as heavy gets on. Just NEVER off first.",
"[suspicious] So who else here weighs two hundred pounds? [shocked] \"No, no WAY.\" [deadpan] Yep. The goat.",
"[excited] The goat jumps IN! [nervous whisper] One shoe. Two shoes. [amazed] The basket doesn't move!",
"[cheering] He DID it! [smug] He fixes his tie, feeling like a genius. [dread] And then, the goat sees the CAKE!",
"[screaming] \"STOP! Six weddings I've WAITED for this!\" [panicked] So he jumps back on! And now,"]
strip=lambda s:re.sub(r'\[[^\]]*\]\s*','',s)
for a,b in zip(L,T):assert len(a.split())==len(strip(b).split()),(a,strip(b))
b={"text":"\n\n".join(T),"model_id":"eleven_v3","voice_settings":{"stability":.5,"similarity_boost":.75}};json.dump(b,open('au/ball3_req.json','w'));print(len(b['text']),'chars')
r=subprocess.run(['curl','-s','-m','170','-H','Content-Type: application/json','-d','@au/ball3_req.json','https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d:print(str(d)[:500]);sys.exit(1)
open('au/ball3.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open('au/ball3_raw.json','w'));json.dump([L,T],open('au/ball3_lines.json','w'));A=d['alignment'];print(''.join(A['characters'])[:300],A['character_end_times_seconds'][-1])
