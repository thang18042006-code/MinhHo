"""Package only the scanned Git snapshot, never the live installation."""
import hashlib, os, subprocess, sys, zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[2]
def git(*args):
    return subprocess.check_output(['git',*args],cwd=root)
def build(target):
    if target.is_relative_to(root) or target.exists():raise SystemExit('Chọn tệp mới bên ngoài repo.')
    if git('status','--porcelain'):raise SystemExit('Cần bản sao Git sạch.')
    for check in ('scan.py','verify.py'):
        subprocess.run([sys.executable,'-B',root/'scripts'/check],cwd=root,check=True)
    revision=git('rev-parse','HEAD').decode().strip()
    files={'source.tar.gz':git('archive','--format=tar.gz',revision),
           'revision':(revision+'\n').encode(),
           'HUONG-DAN.txt':(root/'docs/WINDOWS.md').read_bytes(),
           'Phim60S.cmd':(root/'scripts/windows/Phim60S.cmd').read_text().replace('\n','\r\n').encode(),
           'upgrade.py':(root/'scripts/windows/upgrade.py').read_bytes(),
           'install.sh':(root/'scripts/windows/install.sh').read_bytes()}
    files['checksums.txt']=''.join(hashlib.sha256(v).hexdigest()+'  '+k+'\n' for k,v in files.items()).encode()
    with zipfile.ZipFile(target,'x') as z:
        for name,data in files.items():z.writestr(name,data)
    print(revision,hashlib.sha256(target.read_bytes()).hexdigest())
if __name__=='__main__':build(Path(sys.argv[1]).resolve())
