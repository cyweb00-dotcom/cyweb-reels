#!/bin/bash
# Real motion blur: 240 pictures a second, 3 of every 4 blended into one 60 fps frame. About 10 minutes for 24 s.
# ./film.sh start SECONDS | ./film.sh wait SECONDS (up to 9 minutes, repeat until FRAMES READY) | ./film.sh join SECONDS reel-1.mp4 -> PASS
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); N=$(python3 -c "print(round(float('$2')*240))"); have(){ ls fr 2>/dev/null | wc -l; }
case $1 in
start) mkdir -p fr; for i in 0 1; do nohup node r.js r $i 2 $N 240 > render$i.log 2>&1 & done; echo started $N frames;;
wait) for i in $(seq 105); do pgrep -f "r.js r" >/dev/null || break; sleep 5; done; echo "$(have) of $N"; [ $(have) -ge $N ] && ! pgrep -f "r.js r" >/dev/null && echo FRAMES READY;;
join) [ $(have) -ge $N ] || { echo "FAIL: only $(have) of $N frames"; exit 1; }
 ffmpeg -nostdin -y -v error -framerate 240 -i fr/%05d.jpg -i mix.wav -t $2 -c:v libx264 -vf "tmix=frames=4:weights='1 1 1 0',select='not(mod(n-3\,4))',setpts=N/60/TB,fps=60" -r 60 -preset slow -crf 17 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -af loudnorm=I=-14.5:TP=-1.5 -ar 48000 -movflags +faststart "$3"
 ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$3" | grep -q "1080,1920,60/1" && ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$3" | grep -q aac && echo PASS || echo FAIL;;
esac
