# cs.sh out cols width times... : stills in 3 parallel browsers
cd /tmp/claude-0/s/444843484569/scratchpad/w3; o=$1;c=$2;w=$3;shift 3; python3 mkclk.py; rm -rf o_drck[abc]; A=("" "" ""); i=0; for t in $@; do k=$((i%3)); A[$k]="${A[$k]} $t"; i=$((i+1)); done
n=0; for k in a b c; do [ -n "${A[$n]}" ] && (OD=ck$k timeout 110 node run_dr.js cloak one ${A[$n]} 2>&1 | grep -v "404" | head -6) & n=$((n+1)); done; wait
python3 - "$o" $c $w $@ <<'P'
import sys,glob,os,subprocess
o,c,w,*T=sys.argv[1:];F=[]
L={k:sorted(glob.glob(f'o_drck{k}/*.jpg')) for k in 'abc'};
for i,t in enumerate(T):
    k='abc'[i%3]
    if i//3<len(L[k]):F+=['-label',t,L[k][i//3]]
subprocess.run(['montage',*F,'-tile',f'{c}x','-geometry',f'{w}x+3+3','../ideas/'+o+'.jpg'])
P
