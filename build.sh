#!/usr/bin/env bash
set -euo pipefail
python3 -X utf8 sources/build.py Regular
python3 -X utf8 sources/build.py Bold
gftools builder sources/config.yaml
