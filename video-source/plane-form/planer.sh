cd /tmp/claude-0/s/444843484569/scratchpad/w3; N=$(python3 -c "import json;print(int(json.load(open('../vo_plane/t.json'))['dur']*60))"); Q=24
for i in $(seq 0 $((Q-1))); do echo "$((N*i/Q)) $((N*(i+1)/Q)) $(printf %02d $i)"; done | xargs -P4 -L1 sh -c 'node runr.js plane full $0 $1 $2 2>&1 | tail -1'
for i in $(seq -w 0 $((Q-1))); do echo "file plane_r$i.mp4"; done > planel.txt; ffmpeg -v error -y -f concat -i planel.txt -c copy plane_full.mp4; echo rendered
