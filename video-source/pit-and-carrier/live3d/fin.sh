cd /tmp/claude-0/s/444843484569/scratchpad/w3; n=$1; out=$2
ffmpeg -v error -y -i ${n}_full.mp4 -i ../au/${n}_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -threads 2 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $out
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 $out; ls -la $out
ffmpeg -hide_banner -nostats -i $out -vf "blackdetect=d=0.03:pix_th=0.12,freezedetect=n=0.0004:d=0.25" -an -f null - 2>&1 | grep -E "black_start|freeze_"
