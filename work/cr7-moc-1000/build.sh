set -e
cat start.html arena.js graphics.js > film/index.html
node render.cjs 0 2.3 4.87 8.1 10.2 11.34 12.7 14.9 17.4 19 22.3 24.7 28.6 31.8 35.4 38.7 41.6 44.4 48.8 52.18 56.06 58.9 59.38 59.9
montage stills/*.jpg -geometry 213x379+1+1 -tile 6x4 -background "#444444" review/contact.jpg
