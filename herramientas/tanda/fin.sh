# video final: render, volumen y revisión; la marca niv$n dice que quedó terminado
cd /home/user/videos-guitarra; n=$1; s=$(date +%s); mkdir -p $SC/t16/r$n
herramientas/render.sh $n > $SC/t16/fin$n.log 2>&1
grep -q "^OK" $SC/t16/fin$n.log || { echo "== $n FALLÓ $(tail -2 $SC/t16/fin$n.log | tr '\n' '|')"; exit 1; }
v=$(bash $SC/t16/vol.sh $n); f=$(ls listos/$n\ *.mp4)
python3 skill/videos-animados/motores/revisar.py "$f" $SC/t16/r$n > $SC/t16/rev$n.log 2>&1
grep -q "ALERTAS: ninguna" $SC/t16/rev$n.log && touch $SC/t16/niv$n
echo "== $n $(( $(date +%s)-s ))s $(grep -iE 'Duraci|ALERTA' $SC/t16/rev$n.log | tr '\n' '|') $v"
