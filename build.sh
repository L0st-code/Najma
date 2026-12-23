#!/usr/bin/env bash
set -euo pipefail
python3 -X utf8 sources/build.py Regular
python3 -X utf8 sources/build.py Bold
cp out/Najma-Regular.ttf fonts/ttf/
cp out/Najma-Bold.ttf fonts/ttf/
cp out/Najma-Regular.woff2 fonts/webfonts/
cp out/Najma-Bold.woff2 fonts/webfonts/
