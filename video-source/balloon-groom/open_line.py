# three takes of the opening line only, same narrator voice: intrigued, full voice, no whisper
import json,subprocess,base64,sys,os
T=['[intrigued] If this groom steps off this balloon... his bride FLIES AWAY!',
'[mischievously] If THIS groom steps off this balloon, his bride flies AWAY!',
'[curious] [dramatic tone] If this groom steps OFF this balloon... his bride flies away!']
k=int(sys.argv[1]);o=f'au/open{k}'
if os.path.exists(o+'.mp3'):sys.exit('exists')
b={"text":T[k],"model_id":"eleven_v3","voice_settings":{"stability":.5,"similarity_boost":.75}}
r=subprocess.run(['curl','-s','-m','90','-H','Content-Type: application/json','-d',json.dumps(b),'https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d:print(str(d)[:400]);sys.exit(1)
open(o+'.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(o+'.json','w'));print(k,len(T[k]),d['alignment']['character_end_times_seconds'][-1])
