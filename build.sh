#!/usr/bin/env bash
# Buduje film od zera. Wynik: wideo/NAZWA.mp4 i wideo/NAZWA_discord.mp4
set -euo pipefail
cd "$(dirname "$0")"
NAZWA="${1:-ashes_tiktok_nowa}"
mkdir -p clip out wideo
rm -f out/f*.jpg
python3 prep.py
python3 page.py
python3 audio.py
node render.js
ffmpeg -y -v error -framerate 30 -i out/f%04d.jpg -i audio.wav -filter_complex \
"[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[b]scale=720:-2[c];[1:a]loudnorm=I=-14:TP=-1.5,aresample=44100,alimiter=limit=0.8:level=0,asplit[x][y]" \
-map "[a]" -map "[x]" -c:v libx264 -preset veryfast -crf 19 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "wideo/$NAZWA.mp4" \
-map "[c]" -map "[y]" -c:v libx264 -preset veryfast -b:v 3M -maxrate 3.2M -bufsize 6M -c:a aac -b:a 128k -movflags +faststart "wideo/${NAZWA}_discord.mp4"
echo "Gotowe: wideo/$NAZWA.mp4"
