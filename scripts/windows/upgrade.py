"""Update the previous Windows package after the editor has explicitly stopped it."""
import fcntl, os, shutil, subprocess, sys, tempfile
from pathlib import Path
OLD='be3da0aa8b83cde5c2a2f0b9c6720517601f5c4e'

def upgrade(base,pack):
    os.umask(0o077)
    live=base/'live'
    if (base/'revision').read_text().strip()!=OLD or (live/'revision').read_text().strip()!=OLD:
        raise SystemExit('Phiên bản không khớp. Không thay đổi tệp.')
    if (live/'work/.phim60s-access/windows-youtube.json').exists():
        raise SystemExit('Chọn 6 để khóa lịch Windows trước khi cập nhật.')
    with (base/'ai.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        tmp=Path(tempfile.mkdtemp(prefix='upgrade.',dir=base))
        fresh=tmp/'source'
        fresh.mkdir()
        subprocess.run(['tar','-xzf',pack/'source.tar.gz','-C',fresh],check=True)
        subprocess.run([sys.executable,'-B',fresh/'scripts/verify.py'],check=True)
        paths=['work/hourly/independent.py','work/hourly/studio/editor.py','work/hourly/test_independent.py']
        for rel in paths:
            if (live/rel).is_symlink() or (live/rel).read_bytes()!=(base/'source'/rel).read_bytes():
                raise SystemExit('Bản làm việc có chỉnh sửa riêng. Giữ nguyên dữ liệu.')
            (tmp/'backup'/rel).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(live/rel,tmp/'backup'/rel)
        shutil.copyfile(base/'revision',tmp/'old-revision')
        old=tmp/'old-source'
        (base/'source').rename(old)
        try:
            fresh.rename(base/'source')
            for rel in paths:
                shutil.copyfile(base/'source'/rel,live/rel)
            for d in (base,live):shutil.copyfile(pack/'revision',d/'revision')
            subprocess.run([sys.executable,'-B',live/'scripts/verify.py'],check=True)
        except BaseException:
            if (base/'source').exists():(base/'source').rename(fresh)
            old.rename(base/'source')
            for rel in paths:shutil.copyfile(tmp/'backup'/rel,live/rel)
            for d in (base,live):shutil.copyfile(tmp/'old-revision',d/'revision')
            raise
        print('Đã cập nhật, giữ nguyên khóa và dữ liệu. Chọn 3 để chạy thử trước khi bật lịch.')
if __name__=='__main__':
    upgrade(Path('/opt/phim60s'),Path.cwd())
