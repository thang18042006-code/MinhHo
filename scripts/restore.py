"""Build an isolated working copy. No external connection, credential or job is created."""
from pathlib import Path
import argparse,hashlib,os,shutil,re,stat
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('dest',type=Path)
dest=parser.parse_args().dest.resolve()
if dest==root or root in dest.parents or dest==Path('/') or not re.fullmatch(r'[/A-Za-z0-9_.-]+',str(dest)):
    raise SystemExit('Chọn thư mục trống bên ngoài bản sao, không có khoảng trắng.')
if dest.exists() and any(dest.iterdir()):raise SystemExit('Thư mục đích đã có dữ liệu. Giữ nguyên để tránh ghi đè.')
os.umask(0o077)
def sha(data):return hashlib.sha256(data).hexdigest()
manifest=root/'MANIFEST.sha256'
entries=[]
for line in manifest.read_text().splitlines():
    digest,rel=line.split('  ',1)
    f=root/rel
    if f.is_symlink() or not f.is_file() or not f.resolve().is_relative_to(root) or '..' in Path(rel).parts or Path(rel).is_absolute() or sha(f.read_bytes())!=digest:
        raise SystemExit('Sai tệp trong bản sao '+rel)
    entries.append(rel)
fb='work/daily/direct/facebook.js'
before=sha((root/fb).read_bytes())
after=sha((root/fb).read_text().replace('/workspace/',str(dest)+'/').encode())
for rel in entries:
    if not rel.startswith(('work/','animation-skills/','.agents/','config/','scripts/','docs/','licenses/','brand/')):continue
    old=root/rel
    f=dest/rel
    f.parent.mkdir(parents=True,exist_ok=True)
    if f.suffix in {'.md','.json','.js','.cjs','.sh','.txt','.py','.html','.mjs','.yaml'} and not rel.startswith('scripts/'):
        f.write_text(old.read_text().replace('/workspace/',str(dest)+'/').replace(before,after))
    else:shutil.copyfile(old,f)
    if f.suffix=='.sh' or old.stat().st_mode & stat.S_IXUSR:f.chmod(0o700)
for d in ['work/tmp','work/daily/direct-state','work/hourly/state','work/vox/packages','output']:
    (dest/d).mkdir(parents=True,exist_ok=True)
(dest/'animation-skills/codex/kit').symlink_to('../kit')
shutil.copyfile(dest/'config/history.seed.jsonl',dest/'work/daily/history.jsonl')
for project in ['vox','tech','vfilm','mai','20261219-1130','yt-special-20261219']:
    d=dest/'work'/project
    for folder in ['tmp','stills','audio','frames','ref']:(d/folder).mkdir(exist_ok=True)
    if project!='vox':(d/'models').symlink_to('../vox/models')
fixture=dest/'work/hourly/checks/board'
for k in ['audio','assets','times.json','loi.srt']:(fixture/k).symlink_to('../../../yt-special-20261219/'+k)
for k in ['tmp','boards']:(fixture/k).mkdir(exist_ok=True)
print('Đã khôi phục vào',dest)
print('Không có quyền đăng. Lịch từ bản sao chưa được kích hoạt.')
