set -e
d=/workspace/output; file="$d/ap-luc-sau-gio-hoc.mp4"
ffprobe -v error -show_entries stream=codec_name,channels,width,height,r_frame_rate,nb_frames,duration -show_entries format=size -of json "$file"
ffmpeg -nostdin -hide_banner -loglevel error -xerror -y -i "$file" -map 0:v:0 -vf 'fps=1/4,scale=190:338,tile=6x3' -frames:v 1 tmp/final-sheet.jpg -map 0:a:0 -f null -
ffmpeg -nostdin -hide_banner -loglevel info -xerror -i "$file" -vf 'blackdetect=d=0.24:pix_th=0.016' -af 'ebur128=peak=true' -f null - >tmp/qa.log 2>&1
tail -18 tmp/qa.log; grep -E 'black_start:|Error|Invalid' tmp/qa.log | tail -8 || true
