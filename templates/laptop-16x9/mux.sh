#!/bin/bash
# usage: ./mux.sh frames_dir voice.mp3 sfx.wav seconds out.mp4   (voice may be "none")
set -e
F=$1; V=$2; S=$3; SEC=$4; O=$5
if [ "$V" = none ]; then
 ffmpeg -hide_banner -loglevel error -y -framerate 30 -i "$F/%05d.jpg" -i "$S" -filter_complex "[1:a]volume=2.2,alimiter=limit=0.95[a]" -map 0:v -map "[a]" \
  -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -c:a aac -b:a 192k -t "$SEC" -movflags +faststart "$O"
else
 ffmpeg -hide_banner -loglevel error -y -framerate 30 -i "$F/%05d.jpg" -i "$V" -i "$S" -filter_complex \
  "[1:a]aresample=44100,aformat=channel_layouts=stereo,adelay=300|300,volume=1.3[v];[2:a]volume=0.9[s];[v][s]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -c:a aac -b:a 192k -t "$SEC" -movflags +faststart "$O"
fi
SZ=$(stat -c%s "$O"); echo "size $SZ"
if [ "$SZ" -gt 15000000 ]; then echo "WARNING: over 15 MB, re-run with -crf 20"; fi
