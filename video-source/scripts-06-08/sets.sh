cd /tmp/claude-0/s/444843484569/scratchpad/v7; for s in $2; do timeout 280 ../bl/bin/python b.py $s $1 > log_$s 2>&1; done
