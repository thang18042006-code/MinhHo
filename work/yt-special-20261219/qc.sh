set -euo pipefail
p=tmp/tantara-60s.mp4
ffprobe -v error -show_entries 'stream=codec_name,width,height,duration,r_frame_rate,nb_frames,channels,sample_rate:format=duration,size' -of compact "$p"
ffmpeg -hide_banner -nostdin -loglevel error -xerror -i "$p" -vf 'fps=1/2,scale=202:360,tile=6x5' -frames:v 1 -y tmp/filmstrip.jpg
ffmpeg -hide_banner -nostdin -xerror -i "$p" -filter:a ebur128=peak=true -f null - 2>tmp/quality.log
tail -n 14 tmp/quality.log
python3 - <<'PY'
import json
from pathlib import Path
times=json.loads(Path('times.json').read_text())
caps=[l for scene in times for l in scene['captions']]
assert all(0<=l['s']<l['e']<=60 and (i==0 or caps[i-1]['e']<=l['s']) for i,l in enumerate(caps))
assert [s.splitlines()[-1] for s in Path('loi.srt').read_text().strip().split('\n\n')]==[l['text'] for l in caps]
print(len(caps),'subtitles verified')
PY
