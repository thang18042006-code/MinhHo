import json,hashlib,sys,os,re,shutil,subprocess,datetime
from pathlib import Path
d=Path.cwd()
key=d.name
from slot_key import valid_slot
if not valid_slot(key) and key!='tech': raise ValueError('Invalid episode key')
src=d/'tmp/artemis.mp4'
if len(sys.argv)>1:src=d/sys.argv[1]
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_type,codec_name,height,width,nb_frames,duration','-of','json',str(src)]))
v,a=p['streams']
assert v['codec_name']=='h264' and a['codec_name']=='aac'
assert (v['width'],v['height'])==(1080,1920)
assert all(abs(float(q['duration'])-60)<0.01 for q in (p['format'],v,a))
assert int(p['format']['size']) < (150000000 if valid_slot(key) else 7350001)
times=json.loads(Path('times.json').read_text())
sub=[q for i in times for q in i['captions']]
assert all(q['s']<q['e']<=60 and q['s']>=0 for q in sub)
assert all(q['e']<=r['s'] for q,r in zip(sub,sub[1:]))
assert all(q['text'] in Path('loi.srt').read_text() for q in sub)
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(src),'-f','null','-'],check=True)
name='artemis-laser-60s' if key=='tech' else 'phim-'+key
out=Path(os.environ['OUT'])
out.mkdir(exist_ok=True,parents=True)
for srcfile,suffix in [(src,'mp4'),(d/'loi.srt','srt'),(d/'noi-dung.txt','txt')]:
 dest=out/(name+'.'+suffix)
 if dest.is_file() and dest.read_bytes()!=srcfile.read_bytes():raise RuntimeError('Không ghi đè bản đã lưu '+str(dest))
 if not dest.exists():shutil.copyfile(srcfile,dest)
print(name,v,a,src.stat().st_size,hashlib.sha256(src.read_bytes()).hexdigest())
