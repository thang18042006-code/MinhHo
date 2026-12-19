set -eu
python3 ../daily/check.py tmp/ghe.mp4
node verify.cjs
ffmpeg -nostdin -v error -y -i tmp/ghe.mp4 -vf "select='eq(n,9)+eq(n,149)+eq(n,280)+eq(n,398)+eq(n,512)+eq(n,762)+eq(n,877)+eq(n,966)+eq(n,1100)+eq(n,1200)+eq(n,1324)+eq(n,1399)',scale=216:384,tile=4x3" -frames:v 1 -q:v 2 tmp/finish.jpg
ffmpeg -nostdin -hide_banner -i tmp/ghe.mp4 -vn -af ebur128=peak=true -f null /dev/null 2>&1|tail -13
ffprobe -v error -show_entries format_tags=title,comment -of json tmp/ghe.mp4
