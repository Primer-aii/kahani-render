#!/bin/bash
# finish.sh <parts dir>: join parts, encode H.264 + AAC master
cd "$(dirname "$0")"; P=${1:-parts}; ls "$P"/p*.mkv | grep -v tmp | sort | sed "s/.*/file '&'/" > /tmp/list.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/list.txt -i ../sound/mixed.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 22M -bufsize 40M -profile:v high -level 5.2 -pix_fmt yuv420p -g 60 -bf 2 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 60 -c:a aac -b:a 256k -ar 48000 -t $(python3 -c "import json;print(round(json.load(open('../sound/timing.json'))['duration']*60)/60)") -movflags +faststart -metadata title="Why He Cut His Own Elevator Rope" ../delivery/All-Safe-master-2K60.mp4
