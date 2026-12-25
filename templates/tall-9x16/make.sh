#!/bin/bash
# usage: ./make.sh page.html mix.wav seconds out.mp4      renders 120 fps, blends to 60 fps (soft motion blur), checks the file
export NODE_PATH=$(npm root -g)
set -e; P=$1; A=$2; S=$3; O=$4; N=$(python3 -c "print(round($S*120))"); H=$((N/2)); rm -rf fr
node render-tall.js $P r 0 $H 120 & a=$!; node render-tall.js $P r $H $N 120 & b=$!; wait $a; wait $b
[ "$(ls fr | wc -l)" = "$N" ] || { echo "FAIL frames missing"; exit 1; }
for q in 17 20 23; do ffmpeg -nostdin -y -v error -framerate 120 -i fr/%05d.jpg -i $A -vf "tmix=frames=2,fps=60,noise=c0s=2:c0f=t,format=yuv420p" -af "loudnorm=I=-14:TP=-1.2:LRA=7,aresample=44100" -c:v libx264 -crf $q -preset medium -c:a aac -b:a 160k -t $S -movflags +faststart "$O"; [ $(stat -c%s "$O") -lt 24000000 ] && break; done
[ "$(ffprobe -v error -select_streams v -show_entries stream=codec_name,width,height,r_frame_rate -of csv=p=0 "$O")" = "h264,1080,1920,60/1" ] && [ $(stat -c%s "$O") -lt 24000000 ] && echo "PASS $(stat -c%s "$O") bytes" || { echo FAIL; exit 1; }
