set -eu
ffprobe -v error -show_entries format=size,duration:stream=codec_name,width,height,nb_frames,duration -of json sung-rong-network.mp4 > network-probe.json
python3 - <<'PY'
import json
probe=json.load(open('network-probe.json'))
v,a=probe['streams']
assert (v['width'],v['height'],v['nb_frames'])==(1080,1920,'1440')
assert all(float(q['duration'])==60 for q in [v,a,probe['format']])
assert 4*((int(probe['format']['size'])+2)//3)<(16*2**20-8192)
print('Size, resolution and duration verified.')
PY
ffmpeg -hide_banner -v error -xerror -i sung-rong-network.mp4 -f null -
