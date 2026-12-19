set -eu
file=/workspace/output/sung-rong-60s.mp4
ffprobe -v error -show_entries 'format=duration,bit_rate,size:stream=codec_name,codec_type,start_time,duration,width,height,r_frame_rate,channels,nb_frames' -of json "$file" >tmp/probe.json
python3 - <<'PY'
import json
p=json.load(open('tmp/probe.json'))
v,a=p['streams']
assert v['width']==1080 and v['height']==1920 and v['nb_frames']=='1440'
assert all(float(x['duration'])==60 for x in [v,a,p['format']])
print('60s 1080x1920 H.264 + stereo AAC',p['format'])
PY
ffmpeg -v error -xerror -threads 3 -i "$file" -vf "select='eq(n,0)+eq(n,175)+eq(n,355)+eq(n,471)+eq(n,608)+eq(n,763)+eq(n,908)+eq(n,1048)+eq(n,1139)+eq(n,1238)+eq(n,1292)+eq(n,1417)',scale=223:396,tile=4x3:padding=2:margin=2" -an -frames:v 1 -y tmp/montage.jpg
ffmpeg -loglevel info -xerror -i "$file" -vn -af 'ebur128=peak=true' -f null - 2>tmp/levels
tail -12 tmp/levels
