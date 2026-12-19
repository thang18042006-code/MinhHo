set -eu
python3 reduce.py "$@"
node layout-test.cjs
node test.mjs
node pack/hang-doi.mjs check
cd pack
zip -q -0 ../pt60-new.zip *
unzip -t ../pt60-new.zip|tail -1
cp ../pt60-new.zip "$OUT/phim-trong-60s.zip.pending"
mv "$OUT/phim-trong-60s.zip.pending" "$OUT/phim-trong-60s.zip"
cp bat-dau.html "$OUT/phim-trong-60s/bat-dau.html"
cd ..
node verify.cjs
