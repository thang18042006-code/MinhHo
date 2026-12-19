set -eu
source /workspace/work/daily/env.sh
python3 /workspace/work/daily/slot_key.py "$1"
dst="/workspace/work/$1"
if test -d "$dst"; then echo "Thư mục $dst đã tồn tại. Kiểm tra tiến độ và tiếp tục trong thư mục này."; exit 1; fi
mkdir "$dst"
mkdir "$dst"/{audio,tmp,stills,frames,ref}
cp -r /workspace/work/tech/{assets,land.json,speak.py,render.cjs,prep.py,test.sh,batch.sh,encode.sh,produce.sh,low.js,film.js,mix.py,subs.js} "$dst"
# Match the Reels audio specification on new episodes, preserving previous files.
sed -i -E 's/-b:a [0-9]+k/-b:a 160k -ac 2/g; s/-b:v [0-9]+k/-b:v 775k/g' "$dst/encode.sh"
cp /workspace/work/daily/direct/post.example.json "$dst/post.json"
sed -i "s/KEY_OF_SLOT/$1/g" "$dst/post.json"
ln -s ../vox/models "$dst/models"
printf '%s\n' "$dst"
