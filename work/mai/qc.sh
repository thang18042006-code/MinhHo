set -eu
python3 check.py
node verify.cjs
ffmpeg -hide_banner -loglevel error -y -i tmp/mai.mp4 -vf "select='eq(n,9)+eq(n,150)+eq(n,373)+eq(n,460)+eq(n,611)+eq(n,774)+eq(n,897)+eq(n,1011)+eq(n,1130)+eq(n,1222)+eq(n,1367)+eq(n,1422)',scale=207:368,tile=4x3" -frames:v 1 -q:v 2 tmp/final-review.jpg
ffmpeg -hide_banner -i tmp/mai.mp4 -vn -af ebur128=peak=true -f null /dev/null 2>&1 | tail -13
