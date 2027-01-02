# several readings of ONLY the line the man in the chair yells
import json,subprocess,base64,os,sys
if os.path.exists('au/eyes_off.mp3'):sys.exit('exists')
b={"text":"[yelling, desperate] Turn it OFF!\n\n[panicking, frantic] Turn it off! Turn it OFF!\n\n[shouting, at his limit] TURN it OFF!\n\n[screaming in frustration] Aagh, turn it OFF!","model_id":"eleven_v3","voice_settings":{"stability":.3,"similarity_boost":.75}}
r=subprocess.run(['curl','-s','-m','90','-H','Content-Type: application/json','-d',json.dumps(b),'https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d:sys.exit(str(d)[:400])
open('au/eyes_off.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open('au/eyes_off_raw.json','w'));print(len(b['text']),'characters')
