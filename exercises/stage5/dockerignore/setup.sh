# Makes files that must not reach the image. Given: do not edit.
mkdir -p .venv/lib raw
echo "not a real package" > .venv/lib/package.py
echo "password=learn-docker" > db.secret
echo "one raw export" > raw/export_2026_01.csv
echo "Made db.secret, .venv/ and raw/."
