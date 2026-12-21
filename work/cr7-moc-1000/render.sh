set -eu
for i in 0 480 960;do node render.cjs batch 24 "$i" "$((i+480))" >"review/run-$i.log" 2>&1 & done
wait
test "$(find frames -name '*.jpg' -size +3k|wc -l)" = 1440
echo "1440 frames done"
ffmpeg -hide_banner -loglevel error -nostdin -y -progress review/encode.log -framerate 24 -i frames/f%05d.jpg -vf 'scale=1080:1920:in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p,setsar=1' -c:v libx264 -crf 17 -preset veryfast -tune animation -maxrate 13500k -bufsize 24000k -g 48 -r 24 -threads 4 -color_primaries bt709 -colorspace bt709 -color_trc bt709 -an -t 60 picture.mp4
ffprobe -v error -show_entries stream=duration,width,height,nb_frames picture.mp4
