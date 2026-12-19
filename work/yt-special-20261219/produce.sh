set -e
bash batch.sh
test "$(find frames -name '*.jpg' |wc -l)" -eq 1440
test -s audio/mix.wav
bash encode.sh
ffprobe -v error -show_entries format=size,duration:stream=codec_name,width,height,nb_frames,duration -of json tmp/tantara-60s.mp4
