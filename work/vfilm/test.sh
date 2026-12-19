set -e
"$KIT/.venv/bin/python" prep.py
node render.cjs "$@"
