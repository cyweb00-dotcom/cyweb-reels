#!/bin/bash
# ./make.sh start SECONDS      starts rendering in the background (about 15 minutes for 22 s). Safe to run again: it only makes missing frames.
# ./make.sh wait SECONDS       waits up to 9 minutes; repeat until it says FRAMES READY
# ./make.sh join SECONDS reel-1.mp4     picture + mix.wav -> PASS
# After a fix, delete only the changed frames (fr/<second*60>.jpg) and start again.
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); N=$(python3 -c "print(round(float('$2')*60))")
have(){ ls fr 2>/dev/null | wc -l; }
case $1 in
start) mkdir -p fr; for i in 0 1; do nohup node r.js r $i 2 $N 60 > render$i.log 2>&1 & done; echo started $N frames;;
wait) for i in $(seq 105); do pgrep -f "r.js r" >/dev/null || break; sleep 5; done; echo "$(have) of $N"; [ $(have) -ge $N ] && ! pgrep -f "r.js r" >/dev/null && echo FRAMES READY;;
join) [ $(have) -ge $N ] || { echo "FAIL: only $(have) of $N frames"; exit 1; }
 ffmpeg -nostdin -y -v error -framerate 60 -i fr/%05d.jpg -i mix.wav -t $2 -c:v libx264 -vf "hqdn3d=1.5:1.5:3:3" -preset slow -crf 19 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -af loudnorm=I=-15:TP=-1.5 -ar 48000 -movflags +faststart "$3"
 ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$3" | grep -q "1080,1920,60/1" && ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$3" | grep -q aac && echo PASS || echo FAIL;;
esac
