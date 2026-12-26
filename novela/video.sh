#!/bin/bash
# bash video.sh filme_ep1.html trilha.wav saida.mp4  (duas metades ao mesmo tempo)
cd "$(dirname "$0")"; T=$(mktemp -d)
for i in 0 1; do PARTE=$i/2 FILME=$1 python3 render.py video $T/$i.mp4 & done; wait
printf "file '$T/0.mp4'\nfile '$T/1.mp4'\n" > $T/l; ffmpeg -y -v error -f concat -safe 0 -i $T/l -i "$2" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
