#!/bin/bash
# usage: ./check-reel.sh reel.mp4 [expected_seconds]   -> prints PASS or FAIL lines
f=$1; ok=1
v=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,codec_name -of csv=p=0 "$f")
a=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of csv=p=0 "$f")
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
sz=$(stat -c%s "$f")
[ "$v" = "h264,1920,1080,30/1" ] || { echo "FAIL video: $v (need h264,1920,1080,30/1)"; ok=0; }
[ "$a" = "aac" ] || { echo "FAIL audio: '$a'"; ok=0; }
awk -v d=$d 'BEGIN{exit !(d>=15 && d<=40)}' || { echo "FAIL length $d s (need 15 to 40)"; ok=0; }
[ -n "$2" ] && awk -v d=$d -v e=$2 'BEGIN{x=d-e; if(x<0)x=-x; exit !(x<0.2)}' || [ -z "$2" ] || { echo "FAIL length $d vs $2"; ok=0; }
[ $sz -lt 15000000 ] || { echo "FAIL size $sz (max 15 MB)"; ok=0; }
vol=$(ffmpeg -hide_banner -i "$f" -af volumedetect -vn -f null - 2>&1 | grep max_volume | sed 's/.*max_volume: //')
echo "length $d s, size $sz, max volume $vol"
[ $ok = 1 ] && echo PASS || { echo FAIL; exit 1; }
