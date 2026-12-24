# nivela a -15 LUFS sin volver a comprimir la imagen
cd /home/user/videos-guitarra; n=$1; f=$(ls listos/$n\ *.mp4); t=$SC/t16/v$n.mp4
m(){ ffmpeg -hide_banner -i "$1" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak)" | grep -oE "\-?[0-9.]+" | tr '\n' ' '; }
a=$(m "$f"); i=${a%% *}; g=$(python3 -c "print(round(-15.0-($i),2))")
python3 -c "import sys;sys.exit(abs(-15.0-($i))>=0.4)" && { echo "$n ya nivelado $a"; exit; }
ffmpeg -v error -y -i "$f" -map 0 -c:v copy -af "volume=${g}dB,alimiter=limit=0.80:attack=3:release=60:level=disabled" -ar 44100 -c:a aac -b:a 192k -movflags +faststart "$t" && mv "$t" "$f"
echo "$n antes $a despues $(m "$f")"
