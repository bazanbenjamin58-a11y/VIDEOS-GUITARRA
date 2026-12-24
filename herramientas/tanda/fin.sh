cd /home/user/videos-guitarra; n=$1
s=$(date +%s); herramientas/render.sh $n > $SC/t16/fin$n.log 2>&1
f=$(ls listos/$n\ *.mp4); mkdir -p $SC/t16/r$n
python3 skill/videos-animados/motores/revisar.py "$f" $SC/t16/r$n > $SC/t16/rev$n.log 2>&1
v=$(bash $SC/t16/vol.sh $n)
grep -q "ALERTAS: ninguna" $SC/t16/rev$n.log && touch $SC/t16/niv$n
echo "== $n $(( $(date +%s)-s ))s $(grep -iE 'Duraci|ALERTA' $SC/t16/rev$n.log | tr '\n' '|') $v"
