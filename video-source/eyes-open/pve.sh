# pv.sh out.jpg cols width sec... : stills in 3 processes
cd /tmp/claude-0/s/444843484569/scratchpad/w3; O=$1;C=$2;Wd=$3;shift 3; python3 mkeyes.py
A=($@);n=${#A[@]};rm -rf o_dre0 o_dre1 o_dre2; for j in 0 1 2; do B=();for((i=j;i<n;i+=3));do B+=(${A[i]});done; [ ${#B[@]} -gt 0 ] && (OD=e$j timeout 75 node run_dr.js eyes one ${B[@]} 2>&1 | grep -v "^$" | sort | uniq -c | head -8)& done; wait
F=();for((i=0;i<n;i++));do F+=(o_dre$((i%3))/$(printf %03d $((i/3))).jpg);done; montage ${F[@]} -tile ${C}x -geometry ${Wd}x+4+4 ck/$O
