#!/usr/bin/env bash
set -euo pipefail
umask 077
base=/opt/phim60s
export PATH=/usr/local/bin:/usr/bin:/bin
export OLLAMA_HOST=127.0.0.1:11560 OLLAMA_MODELS="$base/ai/models" OLLAMA_NO_CLOUD=1
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2
if [[ ${1:-} = import ]]; then
    here=$PWD
    cd "$base/live"
    exec python3 -B work/hourly/vault.py import "$here/DuPhong.zip"
fi
cd "$base/live"
source work/daily/env.sh
worker(){ python3 -B work/hourly/independent.py "$1"; }
case "${1:-}" in
  connect) exec python3 -B work/daily/direct/google_window.py;;
  stop|ready|activate) worker "$1";exit;;
  status)
    if [[ -f $base/events.log ]]; then tail -24 "$base/events.log"; fi
    worker status
    exit;;
  tick)
    exec >>"$base/events.log" 2>&1
    [[ -f work/.phim60s-access/windows-youtube.json && -f work/.phim60s-access/enabled.json ]] || exit 0
    minute=$(TZ=Asia/Ho_Chi_Minh date +%M)
    if [[ $minute =~ ^[25][0-9]$ ]]; then
        date -Is
        timeout -k 20s 8m python3 -B work/hourly/independent.py tick || echo "Kiểm tra nhật ký khung gần nhất."
    fi
    exit 0;;
  producer)
    exec >>"$base/events.log" 2>&1
    minute=$(TZ=Asia/Ho_Chi_Minh date +%M)
    # Rendering never owns the posting lock. Check for a new work window every ten minutes.
    [[ $minute =~ ^[0-5][01]$ ]] || exit 0
    [[ -f work/.phim60s-access/windows-youtube.json ]] || exit 0
    date -Is
    python3 -B work/hourly/production.py morning || true
    ;;
  preview|model) ;;
  *) exit 2;;
esac
exec 9>"$base/ai.lock"
flock -n 9 || { echo 'Đang có một lượt chạy.';exit 0; }
cd "$base/ai"
export HOME="$base/ai"
./bin/ollama serve >"$base/ai.log" 2>&1 & server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
for _ in {1..35}; do
    if curl --noproxy '*' -fsS --max-time 1 "http://$OLLAMA_HOST/api/version" >/dev/null 2>&1;then break;fi
    sleep 1
done
kill -0 "$server"
if [[ $1 = model ]]; then ./bin/ollama pull qwen3:8b; exit; fi
./bin/ollama show qwen3:8b >/dev/null
if [[ $1 = preview ]]; then
    trydir=$(mktemp -d "$base/trial.XXXXXXXX")
    python3 -B "$base/source/scripts/restore.py" "$trydir/preview"
    cd "$trydir/preview"
    cp "$base/revision" .
    for name in animation-skills/kit/{.venv,node_modules,vendor,browsers} .agents/skills/whiteboard-video/.venv work/vox/models/vi_VN-vais1000-medium.onnx; do
        ln -s "$base/live/$name" "$name"
    done
    source work/daily/env.sh
    echo "Thư mục thử nằm ở $PWD/output"
    worker preview
    cp tested "$base/live/tested"
    cd "$base"
    ln -sfn "$trydir/preview/output" "$base/xem-thu"
else
    cd "$base/live"
    timeout -k 20s 35m python3 -B work/hourly/production.py warm
fi
