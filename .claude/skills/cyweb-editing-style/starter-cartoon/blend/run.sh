#!/bin/bash
# draws the whole film; safe to start again, it goes on where it stopped
cd "$(dirname "$0")/.."; rm -f blend/o/*.lock; mkdir -p blend/o
L=$(python3 -c "
f=[i for i in range(870) if not 254<=i<=277];print(*[i for i in f if i%4==0],*[i for i in f if i%4==2],*[i for i in f if i%2])")
for p in 1 2; do /tmp/bpyenv/bin/python blend/film.py blend/d blend/o .6667 8 $L > blend/log$p.txt 2>&1 & sleep 5; done; wait; ls blend/o/*.jpg | wc -l
