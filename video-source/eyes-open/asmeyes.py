# join the two takes (no new recording)
import json,subprocess,base64,re,sys,os,numpy as np,wave
A_=["[shouting] [excited] [happy] A scientist TAPED a man's eyes OPEN, and SHOCKED him, just to see if he could still fall ASLEEP?!"]
B_=["[excited] He flashed LIGHTS in his face, blasted MUSIC in his ears, and ZAPPED his leg, over and over. The man yells, [panicked] \"Turn it OFF!\"",
"[curious] See, everyone thinks you need a dark, quiet room to fall asleep.",
"[mischievous] So he tried it on THREE men, and wired up their heads, so nobody could fake it.",
"[shocked] TWELVE minutes later, ALL three were ASLEEP, with their eyes WIDE open!",
"[amazed] Because he did it all to a BEAT. [playful] Flash, boom, zap. Flash, boom, zap.",
"[curious] And when nothing new happens, your brain gets BORED, [amused] and SHUTS the door.",
"[serious] That's why a long, empty road can put you to sleep.",
"[mischievous] Then the next volunteer sat down, saw the tape, and asked, [nervous] \"What happened to the LAST guy?\""]
def go(T,st,nm):
    b={"text":" ".join(T),"model_id":"eleven_v3","voice_settings":{"stability":st,"similarity_boost":.75}};print(len(b['text']),'chars')
    r=subprocess.run(['curl','-s','-m','100','-H','Content-Type: application/json','-d',json.dumps(b),'https://api.elevenlabs.io/v1/text-to-speech/zfc8CJQpe8Kqyl0vvCzo/with-timestamps?output_format=mp3_44100_128'],capture_output=True).stdout
    d=json.loads(r)
    if 'audio_base64' not in d:sys.exit(str(d)[:400])
    open(f'au/{nm}.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump(d['alignment'],open(f'au/{nm}_raw.json','w'));return nm
def cl(nm):
    a=json.load(open(f'au/{nm}_raw.json'));c2,s2,e2=[],[],[];dp=sk=0
    for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
        if c=='[':dp=1;continue
        if c==']':dp=0;sk=1;continue
        if dp or(sk and c==' '):continue
        sk=0;c2.append(c);s2.append(s);e2.append(e)
    return c2,s2,e2
dec=lambda nm:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'au/{nm}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
R=lambda z:np.sqrt((z[abs(z)>.02]**2).mean())
x,y=dec('eyes_p1'),dec('eyes_p2');SP=1.09;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={SP}','-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout,np.float32);x=x*R(y)/R(x)*10**(3/20);x=np.tanh(x/.9)*.9;off=len(x)/48000
o=np.concatenate([x,y]).astype(np.float32);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-b:a','256k','au/eyes.mp3'],input=o.tobytes(),check=True)
a,b=cl('eyes_p1'),cl('eyes_p2');a=(a[0],[q/SP for q in a[1]],[q/SP for q in a[2]]);m=lambda i,d:a[i]+([' '] if i==0 else [off])+([q+d for q in b[i]] if i else b[i])
json.dump({'characters':m(0,0),'character_start_times_seconds':m(1,off),'character_end_times_seconds':m(2,off)},open('au/eyes.json','w'))
L=[re.sub(r'\[[^\]]*\]\s*','',s) for s in A_+B_];json.dump([L,L],open('au/eyes_lines.json','w'));print('raw',off,len(y)/48000)
