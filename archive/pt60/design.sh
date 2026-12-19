set -e
node build.cjs
identify assets/*png
montage assets/avatar.png assets/sung-rong-cover.png -geometry 270x480+3+3 -tile 2x -background '#e4e1cd' first.jpg
montage assets/youtube.png assets/facebook.png -geometry 770x420+3+3 -tile 1x -background '#e4e1cd' second.jpg
