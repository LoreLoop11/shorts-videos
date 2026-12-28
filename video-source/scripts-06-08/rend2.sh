for n in bird2 rock2; do for q in 0 1 2 3; do node run.js $n full 4 $q > r_$n$q.log 2>&1 & done; wait
for q in 0 1 2 3; do echo "file '${n}_seg$q.mp4'"; done > l_$n.txt
ffmpeg -y -v error -f concat -safe 0 -i l_$n.txt -c copy ${n}_v.mp4; echo done > ${n}_ok; done
