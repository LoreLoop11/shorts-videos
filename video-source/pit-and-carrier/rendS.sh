# silent full render: rendS.sh name outfile
cd /tmp/claude-0/s/444843484569/scratchpad/v7; n=$1; rm -f ${n}_ok
for q in 0 1 2 3; do node run.r.js $n full 4 $q > r_$n$q.log 2>&1 & done; wait
for q in 0 1 2 3; do echo "file '${n}_seg$q.mp4'"; done > l_$n.txt
ffmpeg -y -v error -f concat -safe 0 -i l_$n.txt -c copy ${n}_v.mp4
ffmpeg -y -v error -i ${n}_v.mp4 -an -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -movflags +faststart $2.mp4; echo ok > ${n}_ok
