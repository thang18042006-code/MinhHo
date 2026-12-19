"""Check the exact payload, without printing any matching secret text."""
import re,sys,hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
bad=[]
rules={
'credential': r'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[\w]{25,}|GOCSPX-[A-Za-z0-9_-]{14,}|AIza[A-Za-z0-9_-]{30,}|ya29\.[\w.-]{15,}|1//[A-Za-z0-9_-]{24,}|[0-9]{6,}-[a-zA-Z0-9_-]+\.apps\.googleusercontent\.com|sk-[a-zA-Z0-9_-]{32,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)',
'literal':r'''(?i)["']?(?:client_secret|access_token|refresh_token|api_key|password)["']?\s*[:=]\s*["'][\w.\-+/]{12,}["']''',
'url':r'(?i)https?://[^ /\n]{1,95}:[^ /\n]{1,150}@|[?&](?:access_token|upload_id|X-Amz-Signature|signature)=[a-zA-Z0-9._%-]{8,}|[a-z0-9]{17,}--[0-9]+--preview\.chatgpt\.site',
'private':r'(?i)[a-z0-9_+.-]{1,65}@(gmail\.com|yahoo\.com|outlook\.com|icloud\.com)|ccarenv_[A-Za-z0-9_]{9,}|\bAutomation_[0-9a-f]{28,}|\b(?:job_id|request_id)["\x27]?\s*[:=]\s*["\x27][a-f0-9]{20,}',
}
rules={k:re.compile(v) for k,v in rules.items()}
files=[]
for f in sorted(root.rglob('*')):
    parts=f.relative_to(root).parts
    if '.git' in parts or f.is_dir():continue
    path='/'.join(parts)
    if f.is_symlink() or any(k in parts for k in ('.venv','.phim60s-access','node_modules','direct-state','__pycache__','state','browsers','.env','packages','tmp')) or f.name.startswith('.env') or f.suffix in ('.p12','.key','.pem','.har','.onnx','.mp4','.sqlite','.pyc','.log','.zip','.pfx'):
        bad.append((path,'file type'));continue
    if path=='MANIFEST.sha256':continue
    data=f.read_bytes()
    files.append(hashlib.sha256(data).hexdigest()+'  '+path)
    if f.suffix in ('.png','.jpg','.woff2','.ttf','.wav'):continue
    try:s=data.decode('utf8')
    except UnicodeError:bad.append((path,'encoding'));continue
    if f.suffix=='.json':json.loads(s)
    if f.suffix=='.jsonl':
        for line in s.splitlines():json.loads(line)
    for k,pattern in rules.items():
        if pattern.search(s):bad.append((path,k))
if bad:
    for n,k in bad:print(k,n)
    sys.exit(1)
if '--manifest' in sys.argv:(root/'MANIFEST.sha256').write_text('\n'.join(files)+'\n')
print('Đã quét',len(files),'tệp. Không thấy chuỗi khớp mẫu bí mật đã cấu hình.')
