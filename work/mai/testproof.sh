set -e
bash test.sh "$@"
montage -tile 5x -geometry 210x373+1+1 -background "#888888" stills/??.jpg tmp/proof.jpg
