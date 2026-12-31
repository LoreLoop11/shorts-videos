# sh2.sh <pit|jet> "times A" "times B" cols w : two browsers in parallel
cd /tmp/claude-0/s/444843484569/scratchpad/w3; n=$1; node -e "require('esbuild').buildSync({entryPoints:['$n.js'],bundle:true,format:'iife',outfile:'b_$n.js',logLevel:'error'})" || exit 1
sed "s#D+'o_'+NM#D+'o_'+NM+(process.env.OD||'')#g;s#o_\${NM}/#o_\${NM}\${process.env.OD||''}/#g" run3.js > run3s.js; rm -rf o_${n}a o_${n}b; (OD=a timeout 140 node run3s.js $n one $2 & OD=b timeout 140 node run3s.js $n one $3 & wait) 2>&1 | sort | uniq -c | head -12
montage o_${n}a/*.jpg o_${n}b/*.jpg -tile $4x -geometry $5x+3+3 ../ideas/$n.jpg
