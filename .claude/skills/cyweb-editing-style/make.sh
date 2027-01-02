#!/bin/bash
# make.sh FILM_FOLDER OUT.mp4 : sound -> check -> render -> proof. FILM_FOLDER is a changed copy of starter/.
set -e; export HYPERFRAMES_NO_TELEMETRY=1; P=/tmp/cyweb-venv/bin/python; S="$(cd "$(dirname "$0")" && pwd)"; export KIT="${KIT:-$S/../../../templates/motion-3d}"; KIT="$(cd "$KIT" && pwd)"
F="$(cd "$1" && pwd)"; O="$(realpath -m "$2")"
$P "$F/sound.py"; cd "$F"; hyperframes check
hyperframes render -o "$O" --fps 30 --max-bitrate 14M --quiet
ffprobe -v error -show_entries stream=codec_type,width,height:format=duration,size -of compact "$O"; echo "RENDER DONE: now run study.py on it and look at the sheets"
