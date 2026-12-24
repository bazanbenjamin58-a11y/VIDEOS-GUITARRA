# video final de uno viejo con fondos 3D, en $SC/va/listos (no toca listos/ del repositorio)
cd /home/user/videos-guitarra; export VIDEOS_ANIMADOS=$SC/va CAPAS=$SC/va/capas X264=${X264:-veryfast} CRF=${CRF:-16}; n=$1; s=$(date +%s); L=$SC/va/listos; mkdir -p $SC/va/rev/r$n
python3 herramientas/gemini_voz.py proyectos/$n/video.py Charon > $SC/t23/fin$n.log 2>&1
grep -q "^OK" $SC/t23/fin$n.log || { echo "== $n FALLÓ $(tail -2 $SC/t23/fin$n.log | tr '\n' '|')"; exit 1; }
f=$(ls $L/$n\ *.mp4); t=$SC/va/v$n.mp4
m(){ ffmpeg -hide_banner -i "$1" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak)" | grep -oE "\-?[0-9.]+" | tr '\n' ' '; }
a=$(m "$f"); i=${a%% *}; g=$(python3 -c "print(round(-15.0-($i),2))")
python3 -c "import sys;sys.exit(abs(-15.0-($i))<0.4)" && ffmpeg -v error -y -i "$f" -map 0 -c:v copy -af "volume=${g}dB,alimiter=limit=0.80:attack=3:release=60:level=disabled" -ar 44100 -c:a aac -b:a 192k -movflags +faststart "$t" && mv "$t" "$f"
LIVIANO=1 python3 skill/videos-animados/motores/revisar.py "$f" $SC/va/rev/r$n > $SC/t23/rev$n.log 2>&1
grep -q "ALERTAS: ninguna" $SC/t23/rev$n.log && touch $SC/t23/niv$n
echo "== $n $(( $(date +%s)-s ))s $(grep -iE 'Duraci|ALERTA' $SC/t23/rev$n.log | tr '\n' '|') vol $a -> $(m "$f")"
