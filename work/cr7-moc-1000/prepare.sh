#!/usr/bin/env bash
# Chạy bên trong bản khôi phục riêng. Không gửi video.
set -euo pipefail
umask 077
cd "$(dirname "$0")"
: "${KIT:?Cần source work/daily/env.sh trong thư mục đã khôi phục}"
test -f "$KIT/node_modules/three/build/three.module.js"
test -f ../tech/models/vi_VN-vais1000-medium.onnx
for p in film frames stills clips review picture.mp4 CR7-1000.mp4 voice.wav mix.wav track.wav voice.srt times.json; do
  if [[ -e "$p" || -L "$p" ]]; then
    echo "Đã có dữ liệu. Dùng bản khôi phục sạch để tránh ghi đè." >&2
    exit 1
  fi
done
mkdir -p film/fonts film/vendor frames stills clips review
cp "$KIT/node_modules/three/build/three.module.js" film/vendor/three.js
cp "$KIT/fonts/archivo-black-400-normal.woff2" film/fonts/archivo.woff2
cp ../tech/assets/{BeBlack,BeExtraBold,BeSemiBold,Lora,LoraI}.ttf film/fonts/
cat start.html arena.js graphics.js > film/index.html
