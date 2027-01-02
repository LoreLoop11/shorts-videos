# several readings of ONLY the two words the soldier shouts
import json,subprocess,base64,os,sys
if os.path.exists('au/plane_go.mp3'):sys.exit('exists')
b={"text":"[alarmed] [urgent] Oh no... get OUT!\n\n[scared, breathless] We gotta go... GET OUT!\n\n[panicking] Get out! Get OUT!\n\n[yelling urgently] Everybody, get OUT!","model_id":"eleven_v3","voice_settings":{"stability":.3,"similarity_boost":.75}}
r=subprocess.run(['curl','-s','-m','90','-H','Content-Type: application/json','-d',json.dumps(b),'https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d:sys.exit(str(d)[:400])
open('au/plane_go.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open('au/plane_go_raw.json','w'));print(len(b['text']),'characters',d['alignment']['character_end_times_seconds'][-1],'s')
