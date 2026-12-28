import sherpa_onnx as so,numpy as np,wave,glob,json,sys
d='/tmp/claude-0/s/444843484569/scratchpad/asr/sherpa-onnx-whisper-small.en/'
r=so.OfflineRecognizer.from_whisper(encoder=glob.glob(d+'*encoder.int8.onnx')[0],decoder=glob.glob(d+'*decoder.int8.onnx')[0],tokens=glob.glob(d+'*tokens.txt')[0],num_threads=1)
w=wave.open(sys.argv[2]+'_16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
L=json.load(open('../vo_'+sys.argv[2]+'/t.json'))['lines']
for i in range(int(sys.argv[1]),len(L),3):
    x,y,t=L[i]; s=r.create_stream();s.accept_waveform(16000,a[int(max(0,x-.1)*16000):int((y+.15)*16000)]);r.decode_stream(s);print(i,s.result.text,flush=True)
