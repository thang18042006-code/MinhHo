"""Apply a versioned update only to pristine program files after a local stop."""
import fcntl, os, shutil, subprocess, sys, tempfile
from pathlib import Path
OLD={'c48770b54f1d2e8ac706a074778bb5fca3645636','be3da0aa8b83cde5c2a2f0b9c6720517601f5c4e','b80bc5552761998d9fbb17e88f656ad94330ed3b'}
def upgrade(base,pack):
    os.umask(0o077)
    live=base/'live'
    revision=(base/'revision').read_text().strip()
    if revision not in OLD or (live/'revision').read_text().strip()!=revision:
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
        paths=['work/hourly/'+name for name in ('independent.py','studio/editor.py','test_independent.py','studio/budget.py','studio/render.py',
                'test_vault.py','hourly.py','checkin.py','production.py','vault.py','approved.json','README.md','KHO.md')]
        paths+=['work/daily/direct/platform_api.py','scripts/verify.py','config/automations/morning.json','config/automations/youtube.json','config/channels.json']
        def content(src,rel):
            data=(src/rel).read_bytes()
            return data if rel.startswith('scripts/') else data.replace(b'/workspace/',(str(live)+'/').encode())
        for rel in paths:
            old=base/'source'/rel
            dest=live/rel
            if dest.is_symlink() or old.exists()!=dest.exists() or (old.exists() and dest.read_bytes()!=content(base/'source',rel)):
                raise SystemExit('Bản làm việc có chỉnh sửa riêng. Giữ nguyên dữ liệu.')
            if dest.exists():
                (tmp/'backup'/rel).parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(dest,tmp/'backup'/rel)
            content(fresh,rel)
        shutil.copyfile(base/'revision',tmp/'old-revision')
        old=tmp/'old-source'
        (base/'source').rename(old)
        try:
            fresh.rename(base/'source')
            for rel in paths:(live/rel).write_bytes(content(base/'source',rel))
            for d in (base,live):shutil.copyfile(pack/'revision',d/'revision')
            subprocess.run([sys.executable,'-B',live/'scripts/verify.py'],check=True)
        except BaseException:
            if (base/'source').exists():(base/'source').rename(fresh)
            old.rename(base/'source')
            for rel in paths:
                if (tmp/'backup'/rel).exists():shutil.copyfile(tmp/'backup'/rel,live/rel)
                else:(live/rel).unlink(missing_ok=True)
            for d in (base,live):shutil.copyfile(tmp/'old-revision',d/'revision')
            raise
        print('Đã cập nhật, giữ nguyên khóa và dữ liệu. Chọn 3 để chạy thử trước khi bật lịch.')
if __name__=='__main__':
    upgrade(Path('/opt/phim60s'),Path.cwd())
