import numpy as np,wave,json,glob,shutil
w=wave.open('../vo2/vo.wav'); V=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32767; O=V.copy(); LN=json.load(open('../vo2/t.json'))['lines']; ch=np.zeros(len(V),bool)
for f in glob.glob('*.npy'):
    i=int(f[:-4]); a=np.load(f); s=int(round(LN[i][0]*24000)); a=a[:len(V)-s]; V[s:s+len(a)]=a; ch[s:s+len(a)]=1
print('peak',np.abs(V).max(),'untouched samples identical:',np.array_equal(V[~ch],O[~ch]),'lines changed',len(glob.glob('*.npy')))
o=wave.open('vo.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(24000);o.writeframes((np.clip(V,-.99,.99)*32767).astype('<i2').tobytes());o.close()
