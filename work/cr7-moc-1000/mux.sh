set -e
ffmpeg -nostdin -v error -y -i picture.mp4 -i mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -ar 48000 -ac 2 -b:a 256k -t 60 -movflags +faststart -metadata title='Cristiano Ronaldo | Từng bước đến bàn thắng thứ 1.000' -metadata artist='Phim 60S' -metadata:s:a:0 language=vie -metadata comment='Đồ họa 3D minh họa. Biên tập có AI. Giọng tổng hợp Piper VAIS-1000 CC BY 4.0. Nhạc phonk phối mới theo Shchedryk của Mykola Leontovych. Nguồn Saudi Pro League, Znews, VietNamNet, Messi vs Ronaldo.' CR7-1000.mp4
ffprobe -v error -show_entries stream=duration,width,height,nb_frames,codec_name,channels,sample_rate,r_frame_rate:format=size,duration -of json CR7-1000.mp4|tee review/final.json
ffmpeg -v error -y -i CR7-1000.mp4 -vf 'fps=1/2.5,scale=194:344,tile=6x4:padding=2' -frames:v 1 review/output.jpg &
ffmpeg -hide_banner -i CR7-1000.mp4 -vn -af loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json -f null - 2>review/final-sound.log &
wait
grep -e input_i -e input_tp review/final-sound.log
