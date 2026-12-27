#!/bin/bash
# ./sheet.sh 0 .5 1.2 ...      stills of scene.html at these seconds  -> sheet.jpg
# ./sheet.sh film.mp4          24 pictures of a finished video        -> sheet.jpg
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g)
if [[ $1 == *.mp4 ]]; then d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); ffmpeg -nostdin -y -v error -i "$1" -vf "fps=24/$d,scale=250:-1,tile=8x3" -frames:v 1 sheet.jpg
else node r.js t "$@"; montage st/*.jpg -tile 8x -geometry 250x444+3+3 sheet.jpg; fi; echo "look at sheet.jpg"
