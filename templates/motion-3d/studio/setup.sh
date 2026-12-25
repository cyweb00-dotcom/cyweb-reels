#!/bin/bash
# After ../setup.sh. Prepares /tmp/hon with Blender (as a Python module). Prints STUDIO READY.
set -e; mkdir -p /tmp/hon && cp -r "$(dirname "$0")"/. /tmp/hon/ && cd /tmp/hon && mkdir -p r t out low
for f in fo sfx soundkit.py sfx7.py voice.py voice_ru.py make.sh sheet.sh; do ln -sfn /tmp/work/$f $f; done; sed 's#8123#8124#' /tmp/work/r.js > r.js; rm -f make.sh sheet.sh; cp /tmp/work/make.sh /tmp/work/sheet.sh .
python3 -c "import bpy" 2>/dev/null || pip install --break-system-packages -q bpy
export NODE_PATH=$(npm root -g); node lab.js
curl -s -o /dev/null http://127.0.0.1:8124/ || (nohup python3 -m http.server 8124 --bind 127.0.0.1 >/dev/null 2>&1 &)
python3 -c "import bpy;print('STUDIO READY')" | tail -1
