import json,subprocess,base64,sys
L=json.load(open('lines.json'));mdl=sys.argv[1];out=sys.argv[2]
b={"text":"\n\n".join(L),"model_id":mdl,"voice_settings":{"stability":.5,"similarity_boost":.75}}
json.dump(b,open('req.json','w'))
r=subprocess.run(['curl','-s','-m','100','-H','Content-Type: application/json','-d','@req.json','https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d: print(str(d)[:400]);sys.exit(1)
open(out+'.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(out+'.json','w'));print(out,len(d['alignment']['characters']),d['alignment']['character_end_times_seconds'][-1])
