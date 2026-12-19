set -e
node render.cjs batch 24 0 480 >tmp/f1 2>&1 & a=$!
node render.cjs batch 24 480 960 >tmp/f2 2>&1 & b=$!
node render.cjs batch 24 960 1440 >tmp/f3 2>&1 & c=$!
wait $a $b $c
tail -n 2 tmp/f{1,2,3}
find frames -name '*.jpg' |wc -l
