#!/bin/bash
# After ../setup.sh. Prepares /tmp/bt. Prints BEAT READY.
set -e; mkdir -p /tmp/bt && cp -r "$(dirname "$0")"/. /tmp/bt/ && cd /tmp/bt && chmod +x *.sh
for f in fo sfx soundkit.py sfx7.py voice.py voice_ru.py logo.png; do ln -sfn /tmp/work/$f $f; done
curl -s -o /dev/null http://127.0.0.1:8127/ || (nohup python3 -m http.server 8127 --bind 127.0.0.1 >/dev/null 2>&1 &)
python3 music.py 893 12 23.1; sleep 1; export NODE_PATH=$(npm root -g); node r.js t 0 && echo BEAT READY
