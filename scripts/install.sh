#!/usr/bin/env bash
# Run only in the isolated working copy created by restore.py.
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
test -L animation-skills/codex/kit || { echo "Dùng scripts/restore.py trước."; exit 1; }
for x in python3 node npm ffmpeg ffprobe montage curl sha256sum; do command -v "$x" >/dev/null; done
source work/daily/env.sh
export ONNXRUNTIME_NODE_INSTALL_CUDA=skip GL=swiftshader DO_NOT_TRACK=1
python3 -m venv "$KIT/.venv"
"$KIT/.venv/bin/python" -m pip install -r config/voice-requirements.txt
wb=.agents/skills/whiteboard-video
python3 -m venv "$wb/.venv"
"$wb/.venv/bin/python" -m pip install -r config/board-requirements.txt
"$wb/.venv/bin/python" "$wb/scripts/prepare_env.py" --check
python3 - <<'PY'
import hashlib,json,subprocess
from pathlib import Path
v=json.load(open('config/dependencies.json'))['voice']
f=Path('work/vox/models')/v['file']
if hashlib.sha256(Path(str(f)+'.json').read_bytes()).hexdigest()!=v['config_sha256']:raise SystemExit('Sai cấu hình giọng đọc')
if not f.exists():
    tmp=f.with_suffix('.part')
    subprocess.run(['curl','--proto','=https','-fsSL','--retry','3','-o',str(tmp),v['url']],check=True)
    if hashlib.sha256(tmp.read_bytes()).hexdigest()!=v['sha256']:raise SystemExit('Sai phiên bản giọng đọc')
    tmp.replace(f)
if hashlib.sha256(f.read_bytes()).hexdigest()!=v['sha256']:raise SystemExit('Cần kiểm tra lại tệp ONNX')
PY
bash "$KIT/setup.sh"
(cd "$KIT/hyperframes" && npm ci --no-fund --no-audit)
CODEX_HOME="$PWD/.agents" python3 animation-skills/codex/register.py
python3 scripts/verify.py
