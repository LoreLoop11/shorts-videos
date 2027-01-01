# cut2.py <nana|ball>: put the re-rendered parts into the picture and add the sound
import sys,subprocess
n=sys.argv[1]
if n=='nana':
    full='nana_full.mp4';R=[(384,700,'nanb_rp1'),(1080,1194,'nanb_rp2'),(1308,1422,'nanb_rp3'),(1490,1692,'nanb_r0'),(2466,2816,'nanb_rp6'),(2960,3196,'nanb_rp9'),(3546,3752,'nanb_rp11')];end=3951;rate='2900k';out='../ideas/nana_final2.mp4'
else:
    full='ball_full.mp4';R=[(0,228,'ball_re5'),(407,None,'ball_r0a'),(None,974,'ball_r0b'),(1646,1803,'ball_r1'),(2628,2820,'ball_re4'),(2820,3158,'ball_re0'),(3158,3496,'ball_re1'),(3496,3670,'ball_re2a'),(3670,3730,'ball_re3'),(3730,3833,'ball_re2b')];end=3833;rate='2950k';out='../ball/final3.mp4'
inp=['-i',full];seg=[];p=0;fl=[]
for a,z,f in R:
    if a is not None and a>p:seg.append(('f',p,a))
    inp+=['-i',f+'.mp4'];seg.append(('r',len(inp)//2-1,0))
    if z is not None:p=z
if p<end:seg.append(('f',p,end))
k=sum(s[0]=='f' for s in seg);fc=f"[0:v]split={k}"+''.join(f'[s{i}]' for i in range(k))+';';lab='';i=0
for s in seg:
    if s[0]=='f':fc+=f"[s{i}]trim=start_frame={s[1]}:end_frame={s[2]},setpts=PTS-STARTPTS[t{i}];";lab+=f'[t{i}]';i+=1
    else:lab+=f'[{s[1]}:v]'
inp+=['-i',f'../au/{n}_mix.wav']
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc+lab+f'concat=n={len(seg)}:v=1[v]','-map','[v]','-map',f'{len(inp)//2-1}:a','-r','60','-c:v','libx264','-crf','21','-maxrate',rate,'-bufsize','5800k','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k' if n=='ball' else '192k','-shortest','-movflags','+faststart',out],check=True);print(out,'ok')
