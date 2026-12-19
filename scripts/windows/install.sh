#!/usr/bin/env bash
# Run from the extracted kit under Ubuntu 24.04 in WSL 2.
set -euo pipefail
umask 077
export PATH=/usr/local/bin:/usr/bin:/bin
dir=/opt/phim60s
cd "$(dirname "$0")"
test "$(uname -m)" = x86_64 || { echo 'Cần Windows x64.'; exit 1; }
test "$(id -u)" != 0 || { echo 'Hãy mở Ubuntu để tạo tài khoản Linux thường.'; exit 1; }
sha256sum -c checksums.txt
grep -Eq '^[a-f0-9]{40}$' revision
if [[ -e $dir/revision ]] && ! cmp -s revision "$dir/revision"; then
    echo 'Đã có phiên bản khác. Dừng để giữ lịch sử, video và khóa.'; exit 1
fi
sudo apt-get update
sudo apt-get install -y --no-install-recommends ca-certificates curl python3 python3-venv ffmpeg nodejs npm unzip zstd imagemagick libsndfile1 libcairo2 libgl1 libglib2.0-0t64 libnss3 libnspr4 libatk1.0-0t64 libatk-bridge2.0-0t64 libcups2t64 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2t64 libpango-1.0-0 libcairo2 libx11-xcb1 libgtk-3-0t64 fonts-liberation
if [[ ! -d $dir ]]; then sudo install -d -m 700 -o "$(id -u)" -g "$(id -g)" "$dir"; fi
test -O "$dir" && test ! -L "$dir"
cp revision "$dir/"
if [[ ! -d $dir/source ]]; then
    stage=$(mktemp -d "$dir/stage.XXXXXXXX")
    tar -xzf source.tar.gz -C "$stage"
    python3 -B "$stage/scripts/verify.py"
    mv "$stage" "$dir/source"
fi
cd "$dir"
if [[ ! -d live ]]; then python3 -B source/scripts/restore.py "$dir/live"; fi
cp revision live/
cd live
source work/daily/env.sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2
wb=.agents/skills/whiteboard-video
python3 -m venv "$KIT/.venv"
"$KIT/.venv/bin/python" -m pip install -r config/voice-requirements.txt
python3 -m venv "$wb/.venv"
"$wb/.venv/bin/python" -m pip install -r config/board-requirements.txt
"$wb/.venv/bin/python" "$wb/scripts/prepare_env.py" --check
(cd "$KIT"; npm ci --no-fund --no-audit; ./node_modules/.bin/playwright install chromium)
download_checked(){
    local dest=$1 sha=$2 url=$3
    if ! test -f "$dest"; then
        curl --proto '=https' -fsSL --retry 3 -o "$dest.part" "$url"
        echo "$sha  $dest.part" |sha256sum -c -
        mv "$dest.part" "$dest"
    fi
    echo "$sha  $dest" |sha256sum -c -
}
mkdir -p "$KIT/vendor" "$dir/ai"
download_checked "$KIT/vendor/gsap.min.js" 28033e449a31ebcc396e5be8b13b63152bf03094288fb5867034321927bce087 https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js
read -r model sha url < <(python3 -c 'import json; v=json.load(open("config/dependencies.json"))["voice"];print(v["file"],v["sha256"],v["url"])')
download_checked "work/vox/models/$model" "$sha" "$url"
python3 -B scripts/verify.py
cd "$dir/ai"
if [[ ! -e .installed ]]; then
    download_checked ollama.tar.zst 0c19ca9dd31b1c942442ddbe2eb901a9961ee55d127e3d0828f34cb4beef2245 https://github.com/ollama/ollama/releases/download/v0.40.24/ollama-linux-amd64.tar.zst
    tar --zstd -xf ollama.tar.zst
    test -x bin/ollama
    touch .installed
    rm ollama.tar.zst
fi
bash "$dir/source/scripts/windows/run.sh" model
echo 'Đã cài xong. Chưa bật lịch.'
