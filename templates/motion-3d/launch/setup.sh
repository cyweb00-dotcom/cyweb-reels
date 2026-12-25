#!/bin/bash
# After ../setup.sh. Prepares /tmp/mo. Prints LAUNCH READY.
set -e; mkdir -p /tmp/mo && cp -r "$(dirname "$0")"/. /tmp/mo/ && cd /tmp/mo && chmod +x *.sh
for f in fo sfx soundkit.py sfx7.py voice.py voice_ru.py logo.png; do ln -sfn /tmp/work/$f $f; done; sed 's#8123#8126#' /tmp/work/r.js > r.js; cp /tmp/work/sheet.sh .
curl -s -o /dev/null http://127.0.0.1:8126/ || (nohup python3 -m http.server 8126 --bind 127.0.0.1 >/dev/null 2>&1 &)
sleep 1; export NODE_PATH=$(npm root -g); node r.js t 0 && echo LAUNCH READY
