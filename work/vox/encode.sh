set -eu
d=/workspace/output
for k in {1..90}; do
 if [ "$(find frames -type f -name '*.jpg' | wc -l)" -eq 1738 ]; then break; fi
 sleep 2
done
python3 - <<'PY'
from pathlib import Path
for i in range(1738):
 f=Path(f'frames/f{i:05}.jpg')
 assert f.is_file() and f.stat().st_size>9000, f
PY
ffmpeg -nostdin -hide_banner -loglevel error -progress tmp/progress -y -framerate 24 -start_number 0 -i frames/f%05d.jpg -i audio/mix.wav -vf "scale=1080:1920:in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p,setsar=1" -r 24 -c:v libx264 -preset veryfast -crf 19 -maxrate 6200k -bufsize 11000k -g 48 -color_primaries bt709 -colorspace bt709 -color_trc bt709 -threads 4 -c:a aac -b:a 192k -ar 48000 -af 'volume=1dB,alimiter=limit=0.87:level=0:latency=1' -metadata title="Áp lực sau giờ học" -metadata:s:a:0 language=vie -metadata comment="Câu chuyện hư cấu về đời sống sinh viên. Nhạc gốc. Giọng tổng hợp Piper vi_VN-vais1000-medium, VAIS-1000, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus. Đồ họa dựa trên Animation Skills của Artem Novitckii (MIT)." -movflags +faststart tmp/master.mp4
cp tmp/master.mp4 "$d/ap-luc-sau-gio-hoc.mp4"
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,width,height,nb_frames,r_frame_rate,sample_rate,channels,duration -of json "$d/ap-luc-sau-gio-hoc.mp4"
