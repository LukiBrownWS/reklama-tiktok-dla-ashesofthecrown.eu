#!/usr/bin/env bash
# Buduje film "Gdyby w 1403 były powiadomienia"
set -euo pipefail
cd "$(dirname "$0")/.."
NAZWA="${1:-ashes_tiktok_powiadomienia_v1}"
mkdir -p clip wideo
python3 prep.py
python3 powiadomienia/stills.py
python3 powiadomienia/audio.py
node powiadomienia/render.js
ffmpeg -y -v error -framerate 30 -i powiadomienia/out/f%04d.jpg -i powiadomienia/audio.wav -filter_complex \
"[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[b]scale=720:-2[c];[1:a]loudnorm=I=-14:TP=-1.5,aresample=44100,alimiter=limit=0.8:level=0,asplit[x][y]" \
-map "[a]" -map "[x]" -c:v libx264 -preset veryfast -crf 19 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "wideo/$NAZWA.mp4" \
-map "[c]" -map "[y]" -c:v libx264 -preset veryfast -b:v 2400k -maxrate 2600k -bufsize 5M -c:a aac -b:a 128k -movflags +faststart "wideo/${NAZWA}_discord.mp4"
echo "Gotowe: wideo/$NAZWA.mp4"
