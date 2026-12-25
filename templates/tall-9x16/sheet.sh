#!/bin/bash
# frame sheets to LOOK at. ./sheet.sh page.html 0 .5 1 ...   -> sheet.jpg (stills)   |   ./sheet.sh reel.mp4 -> sheet.jpg (8 frames a second)
export NODE_PATH=$(npm root -g); f=$1; shift
if [[ $f == *.mp4 ]]; then ffmpeg -nostdin -y -v error -i "$f" -vf "fps=4,scale=200:-2,tile=12x9:padding=3" -frames:v 1 sheet.jpg; else node render-tall.js $f t "$@" && montage -label '%t' st/*.jpg -tile 8x -geometry 240x427+4+4 sheet.jpg; fi; echo sheet.jpg
