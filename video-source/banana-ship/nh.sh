for p in a b c d; do [ -s nanh_r$p.mp4 ] || true; done
while pgrep -f "runr.js nanh" >/dev/null || pgrep -f "runr.js hook" >/dev/null; do sleep 2; done
ffprobe -v error hook_rc.mp4 2>/dev/null || node runr.js hook full 158 237 c
for p in "0 80 a" "80 160 b" "160 240 c" "240 318 d"; do set -- $p; ffprobe -v error nanh_r$3.mp4 2>/dev/null || echo $p; done | xargs -r -P4 -L1 sh -c 'node runr.js nanh full $0 $1 $2 2>&1 | tail -1'
ffmpeg -v error -y -f concat -i hl.txt -i ../au/hook5.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -r 60 -c:a aac -b:a 256k -movflags +faststart hook5.mp4
for q in a b c d; do echo "file nanh_r$q.mp4"; done > nl.txt; ffmpeg -v error -y -f concat -i nl.txt -c copy nanh_open.mp4
ffmpeg -v error -y -i nana_full.mp4 -i nanb_r0.mp4 -i nanh_open.mp4 -i ../au/nanh_mix.wav -filter_complex "[0:v]split=2[a][b];[a]trim=start_frame=318:end_frame=1490,setpts=PTS-STARTPTS[a1];[b]trim=start_frame=1692,setpts=PTS-STARTPTS[b1];[2:v][a1][1:v][b1]concat=n=4:v=1[v]" -map "[v]" -map 3:a -r 60 -c:v libx264 -crf 21 -maxrate 2900k -bufsize 5800k -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart nanh_final.mp4
ls -la hook5.mp4 nanh_final.mp4; for f in hook5 nanh_final; do ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 $f.mp4; done
ffmpeg -v error -y -ss 2.9 -i hook5.mp4 -vf "fps=20,crop=1080:900:0:600,scale=230:-1,tile=8x2" -frames:v 1 ck/h6.jpg
ffmpeg -v error -y -i nanh_final.mp4 -t 6 -vf "fps=4,scale=230:-1,tile=8x3" -frames:v 1 ck/nf.jpg
ffmpeg -v error -y -ss 5.1 -i nanh_final.mp4 -vf "fps=30,scale=230:-1,tile=8x1" -frames:v 1 ck/nj.jpg
python3 - <<'P'
import subprocess,numpy as np
for f in('hook5','nanh_final'):
    q=subprocess.run(['ffmpeg','-v','error','-i',f+'.mp4','-vf','scale=90:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    x=np.frombuffer(q,np.uint8).reshape(-1,160,90).astype(np.float32);d=np.abs(np.diff(x[:600],axis=0)).mean((1,2));o=np.argsort(-d)[:6];print(f,len(x),[(round((i+1)/60,2),round(float(d[i]),1)) for i in o],'frozen',int((d<.02).sum()),'join',d[316:320] if len(d)>320 else '')
P
echo finished
